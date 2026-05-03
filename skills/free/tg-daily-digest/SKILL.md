---
name: tg-daily-digest
description: Pull last 24 hours of messages across all your client Telegram chats and produce one consolidated digest. Highlights what each client said, what they need from you, and unanswered questions. Use every morning to start the day with clarity instead of scrolling through five chats.
when_to_use: Morning routine, end-of-day wrap, after a long break (vacation/sick), or any time you need to know "what did each client say recently" without manually opening five conversations
---

# TG Daily Digest

If you run 5+ clients via Telegram, you lose hours scrolling chats to figure out what's pending. This skill reads the last 24h across all your client chats and produces one structured digest.

## What you get (per client)

- Last message timestamp + sender
- Unread count
- 1-3 sentence summary of what they're asking/saying
- Open questions (anything ending in `?`)
- Items that look urgent (keywords: "urgent", "терміново", "ASAP", "сьогодні", "deadline")
- Files/screenshots they sent (filename + brief description)

## Output format

```markdown
# Daily Digest — 2026-05-02

## Active conversations (5)

### Denis Milko (DevinIT) — last message 11:16, 0 unread
**Summary:** Acknowledged your fix delivery, asked you to pause until they decide next steps. Communication concerns raised.
**Open questions:** None.
**Action:** Wait for their next message. Do not start new tasks on 1Legion.

### Олександр Коренева (LoRa) — last message 13:37, 0 unread
**Summary:** Sent updated concept document with 4 files describing "Автономний Інфо-Крепость" — full LoRa platform vision. Requested your changes/comments.
**Open questions:** Implicit — does the proposed scope work for them?
**Action:** Wait for response to your $700/3-week ETAP 0 proposal. Bump in 24h if silent.

### Ace Bedford (Real Estate) — last message yesterday 23:01, 0 unread
**Summary:** Sprint 1 verified locally, all tests pass. Sent 5 questions for sprint 2 (GitHub org, Clerk keys, brand, MLS state, cloud provider).
**Open questions:** All 5 of the above.
**Action:** Reply with your preferences when convenient (he said "no hurry"). Suggest Hetzner for staging.

[continues per client...]

## Suggested priorities for today

1. Reply to Ace with the 5 sprint-2 answers (low-effort, unblocks his work)
2. Wait for Denis to write next — do nothing on 1Legion
3. Wait for Олександр to read the doc — bump in 24h if silent
```

## Setup

1. Generate Telegram API credentials at https://my.telegram.org/apps (free, takes 2 min)
2. Save `api_id` and `api_hash` to `.env` in your project:
   ```
   TG_API_ID=12345678
   TG_API_HASH=abcdef0123456789abcdef0123456789
   TG_PHONE=+380501234567
   ```
3. Configure which chats are "client chats" in `clients.yaml`:
   ```yaml
   clients:
     - name: Denis Milko
       chat_id_or_username: DevinITLab
       project: 1Legion
     - name: Олександр Коренева
       chat_id_or_username: -1001234567890
       project: LoRa-mesh
   ```
4. Run `python scripts/digest.py --since 24h`

First run will prompt for SMS code. Session is cached afterwards (no re-auth needed).

## Implementation

Uses [Telethon](https://github.com/LonamiWebs/Telethon) (open-source MIT TG client) + Anthropic API for summary. Total runtime: ~30 seconds for 5-10 clients.

The digest script:
1. Reads each configured chat via Telethon
2. Pulls messages newer than 24h
3. For each client, sends messages to Claude with summary prompt
4. Extracts open questions via regex on `?` + signal keywords
5. Outputs markdown to stdout AND appends to `D:/<vault>/Daily/YYYY-MM-DD.md`

## How Claude should use this

When the user says:
- "morning" / "доброго ранку"
- "what did clients say" / "що клієнти писали"
- "/digest" or "/morning"
- "catch me up"

— Run `python scripts/digest.py` via Bash, present the output formatted, and offer to draft replies for the highest-priority items.

## Privacy

Your TG session and chat content stay 100% local. The script only sends message text to Claude API for summarization (per Anthropic's data policy: 30-day retention, no training, no human review on standard tier).

If you don't want any third-party API call: configure `--summarizer local` to use Ollama + qwen3:4b instead. Slightly worse quality, fully offline.

## Real-world impact

Before: 25-40 minutes every morning scrolling chats, missing things.
After: 30 seconds reading the digest, clarity on day's priorities.

That's 3-4 hours/week saved. At a $30/h freelance rate = $400-500/month opportunity cost recovered.
