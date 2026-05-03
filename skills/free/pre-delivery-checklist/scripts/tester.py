"""Pre-delivery verification pipeline. Blocks delivery if any check fails."""
import argparse
import json
import os
import subprocess
import sys
import time
from pathlib import Path
from urllib.parse import urlencode
from urllib.request import Request, urlopen
from urllib.error import URLError

CONFIG_FILE = "tester.config.json"
TIMEOUT_SEC = 30


class CheckResult:
    def __init__(self, name, passed, detail="", duration_ms=0):
        self.name = name
        self.passed = passed
        self.detail = detail
        self.duration_ms = duration_ms

    def __str__(self):
        sym = "✓" if self.passed else "✗"
        d = f" ({self.duration_ms}ms)" if self.duration_ms else ""
        return f"{sym} {self.name}{d}: {self.detail}".rstrip(": ")


def load_config(path):
    if not Path(path).exists():
        sys.exit(f"FATAL: {path} not found. Create tester.config.json at project root.")
    with open(path, "r", encoding="utf-8") as f:
        return json.load(f)


def run_cmd(name, cmd):
    start = time.time()
    try:
        result = subprocess.run(
            cmd, shell=True, capture_output=True, text=True, timeout=TIMEOUT_SEC
        )
        elapsed = int((time.time() - start) * 1000)
        if result.returncode == 0:
            return CheckResult(name, True, "passed", elapsed)
        tail = (result.stderr or result.stdout).strip().splitlines()[-3:]
        return CheckResult(name, False, " | ".join(tail), elapsed)
    except subprocess.TimeoutExpired:
        return CheckResult(name, False, f"timeout after {TIMEOUT_SEC}s")
    except Exception as e:
        return CheckResult(name, False, str(e))


def check_url(url, expect_status=200, expect_contains=None):
    start = time.time()
    try:
        req = Request(url, headers={"User-Agent": "IndieForge-Tester/1.0"})
        with urlopen(req, timeout=TIMEOUT_SEC) as resp:
            elapsed = int((time.time() - start) * 1000)
            if resp.status != expect_status:
                return CheckResult(url, False, f"got {resp.status}, expected {expect_status}", elapsed)
            if expect_contains:
                body = resp.read(1024 * 1024).decode("utf-8", errors="replace")
                if expect_contains not in body:
                    return CheckResult(url, False, f"missing '{expect_contains}'", elapsed)
                return CheckResult(url, True, f"{resp.status} + contains '{expect_contains}'", elapsed)
            return CheckResult(url, True, str(resp.status), elapsed)
    except URLError as e:
        return CheckResult(url, False, f"unreachable: {e.reason}")
    except Exception as e:
        return CheckResult(url, False, str(e))


def run_checks(config, version, verbose=False):
    results = []
    checks = config.get("checks", {})
    skip = set(config.get("skip", []))

    for cmd_name in ("build", "typecheck", "tests", "linter"):
        if cmd_name in skip or cmd_name not in checks:
            continue
        results.append(run_cmd(cmd_name, checks[cmd_name]))
        if not results[-1].passed and not verbose:
            return results

    for url_check in checks.get("live_urls", []):
        if "live_urls" in skip:
            break
        url = url_check["url"].format(version=version)
        results.append(check_url(url, url_check.get("expect_status", 200), url_check.get("expect_contains")))

    for browser_check in checks.get("browser_checks", []):
        if "browser_checks" in skip:
            break
        url = browser_check["url"].format(version=version)
        results.append(check_url(url, 200, browser_check.get("expect_text")))

    for regression in checks.get("regressions", []):
        if "regressions" in skip:
            break
        results.append(check_url(regression["url"], 200))

    return results


def main():
    parser = argparse.ArgumentParser(description="Pre-delivery verification pipeline")
    parser.add_argument("--project", default="default", help="Project name (label only)")
    parser.add_argument("--config", default=CONFIG_FILE, help="Path to tester.config.json")
    parser.add_argument("--version", default=None, help="Cache-buster value (default: timestamp)")
    parser.add_argument("--verbose", action="store_true", help="Run all checks even if early one fails")
    args = parser.parse_args()

    version = args.version or f"v{int(time.time())}"
    config = load_config(args.config)

    print(f"\n[IndieForge tester] project={args.project} version={version}\n")

    results = run_checks(config, version, args.verbose)

    for r in results:
        print(r)

    failed = [r for r in results if not r.passed]
    print()
    if failed:
        print(f"BLOCKED: {len(failed)} check(s) failed. Do not deliver.")
        if not args.verbose:
            print("Run with --verbose to see all check results.")
        sys.exit(1)

    print(f"GREEN: ready to deliver ({len(results)} checks passed)")
    sys.exit(0)


if __name__ == "__main__":
    main()
