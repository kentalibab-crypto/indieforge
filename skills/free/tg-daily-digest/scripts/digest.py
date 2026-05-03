"""Read last 24h across configured TG client chats and produce one structured digest."""
import argparse
import asyncio
import json
import os
import re
import sys
from datetime import datetime, timedelta, timezone
from pathlib import Path

try:
    import yaml
except ImportError:
    print("ERROR: pip install pyyaml", file=sys.stderr)
    sys.exit(1)

try:
    from telethon import TelegramClient
    from telethon.tl.types import User, Channel, Chat
except ImportError:
    print("ERROR: pip install telethon", file=sys.stderr)
    sys.exit(1)

try:
    from anthropic import Anthropic
except ImportError:
    print("ERROR: pip install anthropic", file=sys.stderr)
    sys.exit(1)


SIGNAL_KEYWORDS = [
    "urgent", "терміново", "срочно", "asap", "сьогодні", "сегодня",
    "deadline", "дедлайн", "блокер", "blocker", "fix is broken",
    "не працює", "не работает", "пошкоджено"
]

QUESTION_PATTERN = re.compile(r"[^.?!\n]*\?")


def load_config(path):
    with open(path, "r", encoding="utf-8") as f:
        return yaml.safe_load(f)


def extract_questions(text):
    questions = []
    for m in QUESTION_PATTERN.finditer(text):
        q = m.group().strip()
        if 8 <= len(q) <= 240:
            questions.append(q)
    return questions[:5]


def find_signals(text):
    lower = text.lower()
    return [kw for kw in SIGNAL_KEYWORDS if kw in lower]


async def collect_messages(client, chat_id_or_username, since):
    entity = await client.get_entity(chat_id_or_username)
    messages = []
    async for msg in client.iter_messages(entity, limit=200):
        if msg.date < since:
            break
        if msg.text:
            messages.append({
                "ts": msg.date.isoformat(),
                "from_me": msg.out,
                "sender": getattr(msg.sender, "first_name", "Unknown") if msg.sender else "Unknown",
                "text": msg.text,
            })
    return list(reversed(messages))


def summarize(client_name, project, messages, anthropic):
    if not messages:
        return {"summary": "No messages in window.", "questions": [], "signals": [], "action": "—"}

    convo = "\n".join(
        f"[{m['sender']}{'  (you)' if m['from_me'] else ''}]: {m['text'][:600]}"
        for m in messages
    )

    prompt = f"""You are summarizing a Telegram conversation between a freelancer and their client.

Client: {client_name}
Project: {project}
Last 24h messages (chronological):

{convo}

Produce a JSON object with these keys:
- summary: 1-2 sentences on what happened
- their_intent: what client wants from freelancer next (one phrase)
- action: what freelancer should do next (one phrase)
- urgency: low | medium | high

Return only the JSON, no prose around it."""

    response = anthropic.messages.create(
        model="claude-opus-4-7",
        max_tokens=400,
        messages=[{"role": "user", "content": prompt}]
    )
    text = response.content[0].text.strip()
    text = re.sub(r"^```(?:json)?\s*|\s*```$", "", text)
    try:
        ai_json = json.loads(text)
    except json.JSONDecodeError:
        ai_json = {"summary": text[:300], "their_intent": "—", "action": "—", "urgency": "low"}

    questions = []
    signals = set()
    last_msg = None
    unread = 0
    for m in messages:
        if not m["from_me"]:
            last_msg = m
            unread += 1
            questions.extend(extract_questions(m["text"]))
            for s in find_signals(m["text"]):
                signals.add(s)
        else:
            unread = 0

    return {
        "summary": ai_json.get("summary", ""),
        "their_intent": ai_json.get("their_intent", ""),
        "action": ai_json.get("action", ""),
        "urgency": ai_json.get("urgency", "low"),
        "questions": questions[:5],
        "signals": sorted(signals),
        "last_msg_ts": last_msg["ts"] if last_msg else None,
        "unread": unread,
        "total_messages": len(messages),
    }


def render_digest(date, results):
    lines = [f"# Daily Digest — {date}", ""]
    active = [r for r in results if r["report"]["total_messages"] > 0]
    inactive = [r for r in results if r["report"]["total_messages"] == 0]

    if not active:
        lines.append("_No client messages in the last 24h. Quiet day._")
        return "\n".join(lines)

    lines.append(f"## Active conversations ({len(active)})")
    lines.append("")

    by_urgency = {"high": [], "medium": [], "low": []}
    for r in active:
        by_urgency[r["report"]["urgency"]].append(r)

    for urgency in ("high", "medium", "low"):
        for r in by_urgency[urgency]:
            rep = r["report"]
            lines.append(f"### {r['client']} ({r['project']}) — last {rep['last_msg_ts']}, {rep['unread']} unread")
            lines.append(f"**Summary:** {rep['summary']}")
            if rep["their_intent"]:
                lines.append(f"**They want:** {rep['their_intent']}")
            if rep["action"]:
                lines.append(f"**Action:** {rep['action']}")
            if rep["urgency"] != "low":
                lines.append(f"**Urgency:** {rep['urgency'].upper()}")
            if rep["signals"]:
                lines.append(f"**Signals:** {', '.join(rep['signals'])}")
            if rep["questions"]:
                lines.append("**Open questions:**")
                for q in rep["questions"]:
                    lines.append(f"  - {q}")
            lines.append("")

    if inactive:
        lines.append(f"## Quiet ({len(inactive)})")
        lines.append(", ".join(r["client"] for r in inactive))
        lines.append("")

    priorities = []
    for r in active:
        rep = r["report"]
        if rep["urgency"] == "high":
            priorities.append(f"1. **{r['client']}** — {rep['action']} (urgent)")
        elif rep["urgency"] == "medium" and rep["unread"] > 0:
            priorities.append(f"2. **{r['client']}** — {rep['action']}")

    if priorities:
        lines.append("## Suggested priorities for today")
        for p in priorities[:5]:
            lines.append(p)

    return "\n".join(lines)


async def main_async(args):
    config = load_config(args.config)

    api_id = int(os.environ.get("TG_API_ID", config.get("tg_api_id", 0)))
    api_hash = os.environ.get("TG_API_HASH", config.get("tg_api_hash", ""))
    if not api_id or not api_hash:
        sys.exit("ERROR: TG_API_ID/TG_API_HASH not set (env or config)")

    anthropic_key = os.environ.get("ANTHROPIC_API_KEY")
    if not anthropic_key:
        sys.exit("ERROR: ANTHROPIC_API_KEY env var not set")

    session_name = config.get("session", "digest_session")
    anthropic = Anthropic(api_key=anthropic_key)
    since = datetime.now(timezone.utc) - timedelta(hours=args.hours)

    client = TelegramClient(session_name, api_id, api_hash)
    await client.start()

    results = []
    for c in config.get("clients", []):
        try:
            messages = await collect_messages(client, c["chat_id_or_username"], since)
            report = summarize(c["name"], c.get("project", "—"), messages, anthropic)
            results.append({"client": c["name"], "project": c.get("project", "—"), "report": report})
            print(f"  ✓ {c['name']}: {report['total_messages']} messages, urgency={report['urgency']}", file=sys.stderr)
        except Exception as e:
            print(f"  ✗ {c['name']}: {e}", file=sys.stderr)
            results.append({"client": c["name"], "project": c.get("project", "—"),
                            "report": {"summary": f"Error: {e}", "their_intent": "", "action": "",
                                       "urgency": "low", "questions": [], "signals": [],
                                       "last_msg_ts": None, "unread": 0, "total_messages": 0}})

    await client.disconnect()

    today = datetime.now().strftime("%Y-%m-%d")
    digest = render_digest(today, results)
    print(digest)

    if args.save_to:
        out_dir = Path(args.save_to)
        out_dir.mkdir(parents=True, exist_ok=True)
        out_file = out_dir / f"{today}.md"
        out_file.write_text(digest, encoding="utf-8")
        print(f"\nSaved to {out_file}", file=sys.stderr)


def main():
    parser = argparse.ArgumentParser(description="TG Daily Digest")
    parser.add_argument("--config", default="clients.yaml", help="Path to clients.yaml")
    parser.add_argument("--hours", type=int, default=24, help="Lookback window in hours")
    parser.add_argument("--save-to", default=None, help="Folder to save digest md (e.g. D:/ObsidianVault/Daily/)")
    args = parser.parse_args()
    asyncio.run(main_async(args))


if __name__ == "__main__":
    main()
