"""Auto-write Sessions/YYYY-MM-DD-topic.md from a session description."""
import argparse
import os
import re
import sys
from datetime import datetime
from pathlib import Path

try:
    from anthropic import Anthropic
except ImportError:
    print("ERROR: pip install anthropic", file=sys.stderr)
    sys.exit(1)


def slugify(text, max_len=50):
    text = text.lower().strip()
    text = re.sub(r"[^\w\s-]", "", text, flags=re.UNICODE)
    text = re.sub(r"[-\s]+", "-", text)
    return text[:max_len].strip("-")


def structure_with_llm(description, project, status, anthropic):
    prompt = f"""You are structuring a freelance work session into an Obsidian session log.

Project: {project}
Status: {status}
Session description (raw notes from the freelancer):

\"\"\"
{description}
\"\"\"

Produce a JSON object with these keys:
- title: 5-10 word session title (no emoji, no fluff)
- short_topic: 3-5 word slug-friendly topic for filename (Ukrainian or English, lowercase, hyphens)
- done: list of 3-7 concrete actions taken (concise bullets)
- decisions: list of 1-4 key architectural or strategic choices made WITH reasoning
- blockers: list of 0-3 pending items, what's blocking, where to pick up next session
- links: list of file paths, URLs, commit hashes, deploys mentioned in description

Return ONLY valid JSON."""

    import json
    response = anthropic.messages.create(
        model="claude-opus-4-7",
        max_tokens=1500,
        messages=[{"role": "user", "content": prompt}]
    )
    text = response.content[0].text.strip()
    text = re.sub(r"^```(?:json)?\s*|\s*```$", "", text)
    return json.loads(text)


def render_session(date, project, status, parsed):
    out = [
        "---",
        f"date: {date}",
        f"project: {project}",
        f"status: {status}",
        "---",
        "",
        f"# {parsed['title']}",
        "",
        "## Що зроблено",
        "",
    ]
    for item in parsed.get("done", []):
        out.append(f"- {item}")
    out.append("")

    if parsed.get("decisions"):
        out.append("## Рішення")
        out.append("")
        for d in parsed["decisions"]:
            out.append(f"- {d}")
        out.append("")

    if parsed.get("blockers"):
        out.append("## Блокери / наступні кроки")
        out.append("")
        for b in parsed["blockers"]:
            out.append(f"- {b}")
        out.append("")

    if parsed.get("links"):
        out.append("## Посилання")
        out.append("")
        for l in parsed["links"]:
            out.append(f"- {l}")
        out.append("")

    return "\n".join(out)


def main():
    parser = argparse.ArgumentParser(description="Write structured session log to Obsidian Sessions/")
    parser.add_argument("--description", help="Raw session notes (or --description-file)")
    parser.add_argument("--description-file", help="Path to raw notes file")
    parser.add_argument("--project", required=True, help="Project name (matches Projects/<name>.md)")
    parser.add_argument("--status", default="done", choices=["in-progress", "done", "blocked"])
    parser.add_argument("--vault", default=os.environ.get("OBSIDIAN_VAULT", "D:/ObsidianVault"),
                        help="Path to Obsidian vault")
    parser.add_argument("--dry-run", action="store_true", help="Print only, don't write file")
    args = parser.parse_args()

    if args.description_file:
        description = Path(args.description_file).read_text(encoding="utf-8")
    elif args.description:
        description = args.description
    else:
        print("Reading session description from stdin (Ctrl+D / Ctrl+Z to finish)...", file=sys.stderr)
        description = sys.stdin.read()

    if len(description.strip()) < 30:
        sys.exit("ERROR: description too short (< 30 chars). Tell me what happened in the session.")

    anthropic_key = os.environ.get("ANTHROPIC_API_KEY")
    if not anthropic_key:
        sys.exit("ERROR: ANTHROPIC_API_KEY env var not set")

    anthropic = Anthropic(api_key=anthropic_key)

    print("Structuring session with Claude...", file=sys.stderr)
    parsed = structure_with_llm(description, args.project, args.status, anthropic)

    date = datetime.now().strftime("%Y-%m-%d")
    topic_slug = slugify(parsed.get("short_topic", parsed["title"]))
    filename = f"{date} - {topic_slug}.md"

    sessions_dir = Path(args.vault) / "Sessions"
    sessions_dir.mkdir(parents=True, exist_ok=True)
    out_path = sessions_dir / filename

    content = render_session(date, args.project, args.status, parsed)

    if args.dry_run:
        print(content)
        print(f"\n[dry-run] Would write to: {out_path}", file=sys.stderr)
    else:
        if out_path.exists():
            backup = out_path.with_suffix(f".bak-{int(datetime.now().timestamp())}.md")
            out_path.rename(backup)
            print(f"  (existing file backed up to {backup.name})", file=sys.stderr)
        out_path.write_text(content, encoding="utf-8")
        print(f"✓ Session log saved to {out_path}")
        print(f"  Title: {parsed['title']}")
        print(f"  Done: {len(parsed.get('done', []))} items")
        print(f"  Decisions: {len(parsed.get('decisions', []))}")
        print(f"  Blockers: {len(parsed.get('blockers', []))}")


if __name__ == "__main__":
    main()
