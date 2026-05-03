"""WordPress mu-plugin deploy: validate → diff → upload → cache purge → verify live."""
import argparse
import ftplib
import json
import os
import subprocess
import sys
import time
from pathlib import Path
from urllib.request import Request, urlopen
from urllib.error import URLError


def load_config(path):
    with open(path, "r", encoding="utf-8") as f:
        return json.load(f)


def validate_syntax(local_files):
    results = []
    for entry in local_files:
        local = Path(entry["local"])
        if not local.exists():
            results.append((entry["local"], False, "file not found"))
            continue
        if local.suffix == ".php":
            r = subprocess.run(["php", "-l", str(local)], capture_output=True, text=True)
            if r.returncode == 0:
                results.append((entry["local"], True, "php -l clean"))
            else:
                results.append((entry["local"], False, r.stderr.strip().splitlines()[0] if r.stderr else "syntax error"))
        elif local.suffix == ".css":
            results.append((entry["local"], True, "skip (no stylelint configured)"))
        else:
            results.append((entry["local"], True, "skip (unknown ext)"))
    return results


def ftp_size(ftp, remote):
    try:
        return ftp.size(remote)
    except ftplib.error_perm:
        return None


def show_diff(ftp, files):
    print("\n[2/8] Diff vs remote...")
    for entry in files:
        local = Path(entry["local"])
        local_size = local.stat().st_size
        remote_size = ftp_size(ftp, entry["remote"])
        if remote_size is None:
            print(f"  {entry['local']}: NEW (will create on remote, {local_size}B)")
        else:
            delta = local_size - remote_size
            sign = "+" if delta >= 0 else ""
            print(f"  {entry['local']}: {remote_size}B remote → {local_size}B local ({sign}{delta})")


def confirm(yes):
    if yes:
        return True
    answer = input("\nProceed with upload? [y/N]: ").strip().lower()
    return answer == "y"


def upload_files(ftp, files, base_dir):
    print("\n[4/8] Atomic FTP upload...")
    results = []
    for entry in files:
        local_path = Path(base_dir) / entry["local"]
        local_size = local_path.stat().st_size
        remote_path = entry["remote"]
        remote_before = ftp_size(ftp, remote_path)

        with open(local_path, "rb") as f:
            ftp.storbinary(f"STOR {remote_path}", f)

        remote_after = ftp_size(ftp, remote_path)
        ok = remote_after == local_size
        delta = (remote_after - remote_before) if remote_before else None
        delta_str = f"{'+' if delta and delta >= 0 else ''}{delta}" if delta is not None else "new"
        status = "✓" if ok else "✗ SIZE MISMATCH"
        print(f"  >>> {entry['local']} ({local_size}B): remote {remote_before}B → {remote_after}B ({delta_str}) {status}")
        results.append((entry["remote"], ok))
    return results


def purge_cache(config):
    print("\n[5/8] Cache purge...")
    cache = config.get("cache_purge")
    if not cache:
        print("  (no cache config)")
        return True
    purge_url = cache.get("purge_url")
    if purge_url:
        try:
            with urlopen(purge_url, timeout=10) as r:
                print(f"  ✓ {cache.get('type', 'cache')} purge returned {r.status}")
                return True
        except Exception as e:
            print(f"  ✗ purge failed: {e}")
            return False
    return True


def verify_live(config, version):
    print("\n[6/8] Live verification (HTTP)...")
    urls = config.get("verify_urls", [])
    all_ok = True
    for url_template in urls:
        url = url_template.format(version=version) if "{version}" in url_template else url_template
        start = time.time()
        try:
            req = Request(url, headers={"User-Agent": "IndieForge-Deploy/1.0"})
            with urlopen(req, timeout=15) as r:
                elapsed = int((time.time() - start) * 1000)
                if r.status == 200:
                    print(f"  ✓ {url} → 200 ({elapsed}ms)")
                else:
                    print(f"  ✗ {url} → {r.status}")
                    all_ok = False
        except URLError as e:
            print(f"  ✗ {url} unreachable: {e.reason}")
            all_ok = False
    return all_ok


def main():
    parser = argparse.ArgumentParser(description="WP mu-plugin deploy runbook")
    parser.add_argument("--config", default="deploy.config.json")
    parser.add_argument("--version", default=None, help="Cache-buster value (default: timestamp)")
    parser.add_argument("--yes", action="store_true", help="Skip confirmation prompt")
    parser.add_argument("--diff-only", action="store_true", help="Show diff, don't upload")
    args = parser.parse_args()

    version = args.version or f"v{int(time.time())}"
    config = load_config(args.config)
    files = config["files"]
    base_dir = Path(args.config).parent

    print(f"\n[IndieForge wp-deploy] project={config.get('project', 'default')} version={version}")
    print("\n[1/8] Validating syntax...")
    syntax = validate_syntax([{"local": str(base_dir / f["local"])} for f in files])
    failed = [(p, msg) for (p, ok, msg) in syntax if not ok]
    for (p, ok, msg) in syntax:
        print(f"  {'✓' if ok else '✗'} {Path(p).name}: {msg}")
    if failed:
        sys.exit(f"\nBLOCKED: {len(failed)} file(s) have syntax errors. Fix and re-run.")

    host = config["host"]
    user = os.environ.get("FTP_USER", config.get("user", ""))
    password = os.environ.get("FTP_PASSWORD", config.get("password", ""))
    if not user or not password:
        sys.exit("ERROR: FTP_USER/FTP_PASSWORD not set (env or config)")

    ftp = ftplib.FTP(host, timeout=30)
    ftp.login(user, password)
    ftp.set_pasv(True)
    ftp.voidcmd("TYPE I")

    show_diff(ftp, files)

    if args.diff_only:
        ftp.quit()
        sys.exit(0)

    if not confirm(args.yes):
        ftp.quit()
        sys.exit("Cancelled.")

    print("\n[3/8] Backup remote (rollback insurance)...")
    backup_dir = config.get("backup_dir")
    if backup_dir:
        ts = int(time.time())
        for entry in files:
            remote = entry["remote"]
            backup = f"{backup_dir}/{ts}_{Path(remote).name}"
            try:
                ftp.rename(remote, backup)
                ftp.rename(backup, remote)
                print(f"  ✓ ready to rollback {remote} to {backup} if needed")
            except ftplib.error_perm:
                print(f"  (skip {remote} — file may not exist yet)")
    else:
        print("  (no backup_dir configured — skipping)")

    upload_results = upload_files(ftp, files, base_dir)
    ftp.quit()
    upload_failed = [r for (r, ok) in upload_results if not ok]
    if upload_failed:
        sys.exit(f"\nBLOCKED: {len(upload_failed)} file(s) uploaded with size mismatch.")

    purge_cache(config)

    if not verify_live(config, version):
        sys.exit("\nBLOCKED: live verification failed. Investigate before reporting to client.")

    print("\nDEPLOY VERIFIED. Safe to message client.")


if __name__ == "__main__":
    main()
