---
title: "What I learned shipping 6 client projects with Claude Code (and the toolkit I built along the way)"
published: false
description: "Real-world lessons from running 6 paying clients via Telegram while shipping production code daily with Claude Code. Plus: the open-source skills pack that emerged from this workflow."
tags: claude, freelance, ai, productivity
canonical_url: https://indieforge.dev/blog/lessons-from-6-clients
cover_image: https://indieforge.dev/blog/lessons-from-6-clients-cover.png
---

# What I learned shipping 6 client projects with Claude Code

I'm a full-stack freelancer in Eastern Europe. In May 2026, I have six paying clients running concurrently through Telegram:

- **DevinIT-Denis** — WordPress / Tilda fixes for a kids' entertainment center chain
- **LoRa-mesh** — ESP32 firmware for outdoor mesh communication devices
- **Ace Bedford** — full-stack Real Estate platform (Next.js + Fastify + multi-DB)
- **7stamp** — AI-powered sales system
- **Інфотрейд** — Binotel call center analysis with Whisper + GPT
- **EscapeHour** — Windows backup service in C#

That's roughly $2,500-4,000/month at the moment, with each client expecting timely deploys, daily updates in TG, and zero "fix is broken" follow-ups.

This is a tactical writeup of what makes that workflow possible — specifically with Claude Code as the daily driver — and the open-source skills pack I'm releasing today (`IndieForge`) that captures the core of it.

## The core problem of solo work at this scale

When you have one client, you can wing it. Five chats, three time zones, a bug in production at 11PM, a brief in Russian about LoRa frame chunking, an Englsh sprint plan from a US founder — you cannot wing it.

Three failure modes show up:

1. **Client chaos in TG.** You miss a message in chat #4 because chat #2 is on fire. You answer chat #1 in the tone you use for chat #5. Trust erodes.
2. **"Fix is broken" follow-ups.** You ship, then 30 minutes later: "doesn't work on mobile." Trust erodes harder.
3. **Memory loss across projects.** Six weeks later a client comes back with a related task. You spend two hours re-discovering what was decided. You're paying yourself $0/h for that re-discovery.

Each failure has the same root cause: lack of **structure and persistence** in your operations. Claude Code, used naively, doesn't fix this. Used with the right scaffolding, it does.

## What "the right scaffolding" looks like

Five concrete pieces, in order of impact:

### 1. Pre-delivery checklist that blocks shipping

Before any "task done, please review" message, an automated pipeline runs:

- Build / typecheck
- Tests pass
- Live URL returns 200 with a cache-buster
- Browser check (selector + text match) on critical pages
- Regression check on previous fixes still working

If anything fails → `BLOCKED`. You do not send the message. You fix the failure first.

```python
$ python scripts/tester.py --project legion
✓ build passed (3.2s)
✓ tests: 36/36 passed
✓ live URL returned 200 (231ms)
✓ regression: contacts grid has 4 cards (matched)

GREEN: ready to deliver
```

Sounds obvious. Almost no freelancer does it. The ones who do charge 2-3x more, partly because they don't make the "oops, my fix broke prod" mistake.

This is `pre-delivery-checklist` in the IndieForge free pack.

### 2. Daily TG digest

Every morning, a script reads the last 24 hours across all client chats (via Telethon) and produces one structured brief:

```markdown
### Denis Milko (DevinIT) — last message 11:16, 0 unread
Summary: Acknowledged your fix delivery, asked you to pause until they decide next steps. Communication concerns raised.
Action: Wait for their next message. Do not start new tasks on 1Legion.

### Олександр (LoRa) — last message 13:37, 0 unread
Summary: Sent updated concept document with 4 files describing full LoRa platform vision. Requested your changes/comments.
Action: Wait for response to your $700/3-week ETAP 0 proposal. Bump in 24h if silent.

### Ace Bedford — last message yesterday 23:01, 0 unread
Summary: Sprint 1 verified locally. Sent 5 questions for sprint 2.
Action: Reply with preferences when convenient. Suggest Hetzner for staging.
```

30 seconds of reading replaces 25-40 minutes of scrolling. That's 3-4 hours/week recovered.

This is `tg-daily-digest`.

### 3. Structured client briefs (no more vague kickoffs)

Most freelance disasters start with vague briefs that get "interpreted" instead of clarified. The fix:

When a brief lands (Upwork, FH, TG message), parse it into a structured `spec.md`:

- Verbatim quote of what the client said
- Your interpretation in your own words
- Scope (must-have)
- Out of scope (explicit)
- Tech stack assumptions
- 5-7 open questions the brief didn't answer
- Risks you see
- Draft proposal (effort, price, timeline)

Send back the open questions. Wait for answers. Don't quote, don't start work.

The 10 minutes you spend on structured questions saves you from the $400 quote that should have been $1,200 (or vice versa).

This is `client-brief-parser`.

### 4. Atomic deploy runbook

For WordPress/PHP/CSS work especially, the manual FileZilla → ctrl-F5 → "is it deployed?" dance is where bugs creep in. Replace it with a 7-step runbook:

1. Validate syntax (stylelint, php -l)
2. Show diff vs remote (catch unintended changes)
3. Confirm before upload
4. Atomic FTP upload (size verification)
5. Purge cache (LiteSpeed/W3TC/Cloudflare auto-detect)
6. Verify live (HTTP HEAD + content match with cache-buster)
7. Only after all green: compose client message

This has shipped 100+ fixes for the Legion / DevinIT-Denis project — zero rollbacks.

This is `wp-deploy-runbook`.

### 5. Session logging in Obsidian

Every meaningful work session ends with a structured log to `Sessions/YYYY-MM-DD - <topic>.md`:

- What was done (concrete bullets)
- Decisions taken + reasoning
- Blockers / next steps
- Links to artifacts (commits, deploys, screenshots)

After six months, you have searchable history. Six weeks later, when a client comes back with a related task, you find the answer in 30 seconds.

This is `obsidian-session-logger`.

## What I tried that didn't work

For honesty's sake, here's what failed:

- **Notion as a CRM.** Slow, page-load lag killed the daily-use loop. Abandoned after 2 weeks.
- **Manual checklists in a TXT file.** Got stale within 3 weeks. Discipline alone isn't a system.
- **Hiring a VA for TG triage.** Too much context to transfer; slower than doing it myself.
- **n8n workflows.** Great for one-off integrations, brittle for daily use, weird recovery from API quota errors.
- **Trying to make Slack work for clients.** Eastern European clients live in Telegram. Fighting that adds friction every day.

What worked: tools that integrate where I actually live (TG + Obsidian + Claude Code), are file-based (Git-friendly), and fail loudly when something goes wrong (not silently).

## The paid skills (and why I'm releasing them)

Five of the skills above are MIT-licensed in the free pack: [github.com/kentalibab-crypto/indieforge](https://github.com/kentalibab-crypto/indieforge).

Seven more are in the paid pack ($79 one-time):

- `multi-client-tg-dashboard` — pulls all chats into one prioritized timeline, drafts replies in your voice
- `brand-voice-per-client` — maintains different tones per client memory
- `invoice-generator-stripe-wise-crypto` — payment links any method (incl. USDT for Eastern European reality)
- `legion-class-deploy` — the production runbook above, with my actual config + helpers
- `lora-firmware-helper` — ESP32 + RadioLib starter, saved me 2 weeks on the LoRa project
- `ai-trader-agent-pack` — multi-agent crypto framework I'm using for personal trading
- `freelance-tax-tracker-eu` — Wise/PrivatBank/Monobank → quarterly export for UA/PL/EE entities

Why pay $79 when 4,200+ free skills exist?

Because the free ones are built for "generic developers." The paid pack is built for the very specific niche of "solo freelancer running 5+ TG clients in Eastern Europe / similar markets." It's vertical-specialized, production-tested, comes with founder support and lifetime updates.

If your hourly rate is above $4 and the pack saves you a single hour, it's paid for itself.

## What's next

The skills pack is v1. The next product is **Studio** — a TG-first multi-client operations dashboard ($19/month SaaS), launching Month 2-3 of 2026. Same vertical, deeper integration.

Pack buyers get early access + locked-in launch pricing.

If any of this resonates, the free pack is here:

→ [github.com/kentalibab-crypto/indieforge](https://github.com/kentalibab-crypto/indieforge)

Paid pack:

→ [indieforge.dev](https://indieforge.dev)

Newsletter for ongoing tactics:

→ [indieforge.dev/newsletter](https://indieforge.dev/newsletter)

I'm @kentalibab on Twitter/X — happy to answer questions there or via DM.

---

*Building solo. Building for solo. No VC, no enterprise pivot.*
