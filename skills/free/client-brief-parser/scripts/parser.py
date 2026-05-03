"""Parse messy client brief (text/PDF/transcript) into structured spec.md."""
import argparse
import json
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


PROJECT_TYPE_HINTS = {
    "wordpress": ["wordpress", "wp", "вордпрес", "elementor", "divi"],
    "telegram_bot": ["telegram bot", "tg бот", "telebot", "aiogram"],
    "ai_integration": ["openai", "claude", "gpt", "llm", "ai agent", "штучний інтелект"],
    "embedded": ["esp32", "arduino", "stm32", "firmware", "прошивка", "lora"],
    "data_scraping": ["scraping", "scrapy", "selenium", "парсинг"],
    "fullstack_web": ["next.js", "react", "vue", "fastapi", "django", "fullstack"],
    "mobile_app": ["android", "ios", "react native", "flutter"],
}

DEFAULT_QUESTIONS = [
    "What's the actual deadline (if you said 'soon' — when is 'soon')?",
    "Do you have brand guidelines / Figma / existing site I should match?",
    "How do you want to receive the work — Git repo, ZIP, deploy by me?",
    "Who owns the IP after delivery?",
    "Payment terms — fixed price upfront, milestones, or hourly?",
    "Communication channel — keep TG, switch to Slack, weekly async update?",
    "What does 'done' look like — specific test cases or deliverables?",
]


def detect_project_type(text):
    lower = text.lower()
    scores = {}
    for ptype, keywords in PROJECT_TYPE_HINTS.items():
        scores[ptype] = sum(1 for kw in keywords if kw in lower)
    best = max(scores.items(), key=lambda x: x[1])
    return best[0] if best[1] > 0 else "fullstack_web"


def parse_with_llm(brief, project_type, anthropic):
    prompt = f"""You are a senior freelancer parsing a client brief. Project type detected: {project_type}.

Brief (verbatim):
\"\"\"
{brief}
\"\"\"

Produce a JSON object with these keys:
- title: 2-5 word working project title
- interpretation: your understanding of what they want (2-3 sentences)
- scope_must: list of 4-7 concrete deliverables they explicitly want
- scope_out: list of 3-5 things that sound related but were NOT requested (preempt scope creep)
- tech_assumptions: dict {{frontend, backend, database, hosting}} — your defaults for this project type
- open_questions: list of 5-8 specific questions the brief doesn't answer (about deadline, scope, payment, IP, brand, communication, deliverables format)
- risks: list of 2-4 specific risks (e.g. budget unclear, timeline unrealistic, tech mismatch)
- effort_estimate: hours range as string (e.g. "20-30 hours")
- price_estimate: USD range as string (e.g. "$800-1200 fixed" or "$25-40/h T&M")
- timeline: weeks as string (e.g. "2-3 weeks")

Return ONLY the JSON, no prose around it."""

    response = anthropic.messages.create(
        model="claude-opus-4-7",
        max_tokens=2000,
        messages=[{"role": "user", "content": prompt}]
    )
    text = response.content[0].text.strip()
    text = re.sub(r"^```(?:json)?\s*|\s*```$", "", text)
    return json.loads(text)


def render_spec(brief, parsed, project_type, source):
    today = datetime.now().strftime("%Y-%m-%d %H:%M")
    out = [
        f"# {parsed['title']}",
        "",
        f"**Source:** {source}",
        f"**Received:** {today}",
        f"**Project type:** {project_type.replace('_', ' ').title()}",
        "",
        "## What they actually said (verbatim quote)",
        "",
        "> " + brief.replace("\n", "\n> "),
        "",
        "## What I think they want (my interpretation)",
        "",
        parsed["interpretation"],
        "",
        "## Scope (must-have)",
        "",
    ]
    for item in parsed["scope_must"]:
        out.append(f"- [ ] {item}")
    out.append("")
    out.append("## Out of scope (explicit)")
    out.append("")
    for item in parsed["scope_out"]:
        out.append(f"- {item}")
    out.append("")

    out.append("## Tech stack assumptions")
    out.append("")
    tech = parsed.get("tech_assumptions", {})
    for k in ("frontend", "backend", "database", "hosting"):
        v = tech.get(k, "to be confirmed")
        out.append(f"- **{k.capitalize()}:** {v}")
    out.append("")

    out.append("## Open questions (block quote before answering)")
    out.append("")
    for i, q in enumerate(parsed["open_questions"], 1):
        out.append(f"{i}. ❓ {q}")
    out.append("")

    out.append("## Risks I see")
    out.append("")
    for r in parsed["risks"]:
        out.append(f"- {r}")
    out.append("")

    out.append("## My proposal (draft)")
    out.append("")
    out.append(f"**Effort estimate:** {parsed.get('effort_estimate', 'TBD')}")
    out.append(f"**Price:** {parsed.get('price_estimate', 'TBD')}")
    out.append(f"**Timeline:** {parsed.get('timeline', 'TBD')} from approval, conditioned on getting answers to open questions within 24h")
    out.append("")
    out.append("**What I will deliver:**")
    for i, item in enumerate(parsed["scope_must"], 1):
        out.append(f"{i}. {item}")
    out.append("")
    out.append("**Payment:** 50% upfront, 50% on delivery. Wise/Stripe/USDT.")
    out.append("")

    out.append("## Next step")
    out.append("")
    out.append("Send back questions above. Wait for answers. Do not start work.")
    out.append("")

    return "\n".join(out)


def main():
    parser = argparse.ArgumentParser(description="Parse client brief into structured spec.md")
    parser.add_argument("--brief", help="Brief text (or use --brief-file)")
    parser.add_argument("--brief-file", help="Path to brief text file")
    parser.add_argument("--source", default="Telegram", help="Where the brief came from")
    parser.add_argument("--out", default="spec.md", help="Output path")
    parser.add_argument("--project-type", default=None, help="Force project type")
    args = parser.parse_args()

    if args.brief_file:
        brief = Path(args.brief_file).read_text(encoding="utf-8")
    elif args.brief:
        brief = args.brief
    else:
        sys.exit("ERROR: provide --brief or --brief-file")

    if len(brief.strip()) < 20:
        sys.exit("ERROR: brief too short (< 20 chars)")

    anthropic_key = os.environ.get("ANTHROPIC_API_KEY")
    if not anthropic_key:
        sys.exit("ERROR: ANTHROPIC_API_KEY env var not set")

    anthropic = Anthropic(api_key=anthropic_key)
    project_type = args.project_type or detect_project_type(brief)
    print(f"Detected project type: {project_type}", file=sys.stderr)

    print("Parsing with Claude...", file=sys.stderr)
    parsed = parse_with_llm(brief, project_type, anthropic)
    spec = render_spec(brief, parsed, project_type, args.source)

    out_path = Path(args.out)
    out_path.write_text(spec, encoding="utf-8")
    print(f"\n✓ Spec written to {out_path}")
    print(f"  Title: {parsed['title']}")
    print(f"  Open questions: {len(parsed['open_questions'])}")
    print(f"  Effort: {parsed.get('effort_estimate', 'TBD')}")
    print(f"  Price: {parsed.get('price_estimate', 'TBD')}")
    print(f"\nNext: review {out_path}, send open questions to client, wait for answers.")


if __name__ == "__main__":
    main()
