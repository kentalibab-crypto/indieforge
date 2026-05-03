---
name: multi-client-tg-dashboard
description: Pull all your client Telegram chats into one prioritized timeline with AI-drafted reply suggestions in your voice. Tracks unread, blocked, and waiting-on-you state per client. Use as your primary client interface — replaces scrolling through 5+ TG chats.
when_to_use: As the always-open dashboard during work hours. Specifically when starting work, after lunch break, before sending any client message, or whenever you feel "I have no idea what's going on with client X"
---

# Multi-Client TG Dashboard

The free `tg-daily-digest` is a snapshot. This is a live cockpit.

## What you get

A single web dashboard (Vanilla JS + ESPAsyncWebServer-style local Python server) showing:

### Top: priority queue

The 5 most important things to do today, ranked by:
1. Client paying you the most (revenue weight)
2. Client who's blocked waiting for you (unblock weight)
3. Deadlines closest (urgency weight)
4. Time since last reply (responsiveness weight)

Each item shows: client, what they need, suggested action (1-line).

### Middle: timeline view

All client chats merged into one chronological feed, color-coded per client. Filterable by:
- Client (dropdown)
- State: unread / waiting on you / blocked / done
- Type: text / file / voice / payment

### Bottom: draft assistant

For any item, click "draft reply" → AI generates response in YOUR voice (uses brand-voice-per-client memory). Edit and send via Telethon.

## How it differs from free `tg-daily-digest`

| Aspect | Free digest | Paid dashboard |
|---|---|---|
| Mode | Static morning summary | Live 24/7 dashboard |
| Update | Manual run (script) | Auto-refresh every 60s |
| Reply drafting | None | Per-message in your voice |
| Prioritization | None (just listed) | Revenue + unblock + urgency weighted |
| Memory | Per-session | Persistent (knows what was promised, by when) |
| Send | None | Send via Telethon directly |
| UI | Markdown to terminal | Browser at localhost:7777 |

## Architecture

```
[Telegram Bot/User API]
        ↓ Telethon (long-poll)
[Local Python server at :7777]
        ↓ SSE stream
[Vanilla JS dashboard in browser]
        ↓ POST /draft
[Claude API call with client memory + brand voice]
        ↓ user edits + clicks send
[Telethon → Telegram]
```

All data stays local except for Claude API calls (just message text, no PII beyond what's already in TG).

## Setup

```bash
cd ~/.claude/skills/multi-client-tg-dashboard
pip install -r requirements.txt
cp .env.example .env  # add TG_API_ID, TG_API_HASH, ANTHROPIC_API_KEY
python server.py
```

Open http://localhost:7777. First run: SMS auth via Telethon.

Configure clients in `clients.yaml` (same format as `tg-daily-digest`).

## Memory persistence

Each client gets a memory file at `data/memory/<client-slug>.md`:

```markdown
---
client: Denis Milko
project: 1Legion
revenue_per_month: 200 USD
preferred_lang: uk
preferred_tone: professional, brief, no emojis
payment_method: Wise → bank
---

## Open commitments

- Fix action-block on / and /ivano-frankivsk/ (status: blocked, awaiting Denis's go-ahead 02.05)
- cc-section title <br> rendering (delivered 01.05)

## Communication preferences

- Replies under 200 words preferred
- Screenshots > text descriptions
- Don't suggest calls (he prefers async)
- Confirm via TG before deploy

## History

- 2026-04-23: Bug A v2 contacts grid fix
- 2026-04-30: cc-section + cc-card fix
- 2026-05-01: action-block centering v8 deployed
- 2026-05-02: Denis paused, requested better communication
```

This memory feeds into draft generation so replies maintain context across weeks.

## Brand voice integration

Pairs with `brand-voice-per-client` skill (separate paid skill). Each client memory references a voice profile:

- Denis: professional, brief, technical, no emojis, Ukrainian preferred
- Олександр: warm, technical depth, mix Ukrainian/Russian, occasional emoji
- Ace: casual professional, English, async-friendly, GitHub-native

When you click "draft reply" — the dashboard pulls the right voice for the right client. No more accidentally writing to Denis like he's Ace.

## Privacy notes

- Telethon session file (`session.session`) — keep secure, never commit
- Client memories — local only, encrypted at rest with `cryptography` library if `ENCRYPT=1` in .env
- Anthropic API calls — only message text + persona prompt, no PII enrichment

## Cost

- Anthropic API: ~$0.50-2/day for moderate usage (50-200 draft requests)
- Self-hosted: $0 (runs on your existing dev machine)
- Optional: deploy to a Hetzner Cloud €5/month box if you want it accessible from phone

## Real-world impact

For the founder running 6 clients:
- Average response time to client messages: 4h → 35 min
- Time spent in TG context-switching daily: 2h → 25 min
- "I forgot to reply to X" incidents: ~3/week → 0
- Client retention: improved (qualitative — clients comment on responsiveness)

## What this skill is NOT

- Not a CRM (no pipeline tracking, no deal stages)
- Not a help desk (single-operator, not multi-agent support)
- Not a marketing automation (no broadcast, no campaigns)
- Not a generic "TG client" (specifically for solo freelancers managing 5-15 paying clients)

## Roadmap

v1.0 (now): Basic dashboard + draft assistant + memory
v1.1 (Q3 2026): Voice transcription (forwarded TG voice notes → text → draft reply)
v1.2 (Q4 2026): Calendar integration (auto-block "deep work" time when no clients are blocked)
v2.0 (2027): "Studio" — hosted SaaS version at $19/mo if you don't want to self-host

## License

Paid pack — single-user commercial license. Source code included; redistribution prohibited. Lifetime updates.
