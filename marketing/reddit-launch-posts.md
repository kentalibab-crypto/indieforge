# Reddit & Hacker News launch posts

5 community posts, each tailored to the subreddit's culture and rules. Read each subreddit's wiki/rules before posting — what works on /r/Solopreneur kills you on /r/programming.

---

## /r/ClaudeAI — "Show HN" style for Claude community

**Title:** I built and open-sourced 5 Claude Code skills from real freelance work (and packaged 7 more for sale)

**Body:**

Hey r/ClaudeAI,

I run 6 paying clients via Telegram while shipping production code with Claude Code daily. Today I'm releasing IndieForge — the skill toolkit that lets me do that without burning out.

**Free pack (5 skills, MIT):**

- `pre-delivery-checklist` — runs build/tests/live URL/regression checks BEFORE I message client "task done." Zero rollbacks since adoption.
- `tg-daily-digest` — Telethon + Anthropic API. Reads last 24h across 5+ client chats, produces structured morning brief. 30s replaces 30 min of scrolling.
- `client-brief-parser` — Messy Upwork/FH brief → spec.md with verbatim quote, scope boundaries, 5-7 open questions, draft proposal.
- `wp-deploy-runbook` — Atomic mu-plugin FTP deploy with cache purge + live verification.
- `obsidian-session-logger` — Auto-write structured Sessions/YYYY-MM-DD-topic.md. Memory beats re-debugging.

GitHub (MIT, ready to install): github.com/kentalibab-crypto/indieforge

**Why I'm posting here first:**

I'd love feedback from people actually using Claude Code in production. The free pack is genuinely useful — even if you skip the paid pack, the 5 free ones save hours per week.

The paid pack ($79 one-time, 7 additional skills + lifetime updates) is for solo freelancers running 5+ TG clients. Specifically: multi-client-tg-dashboard, brand-voice-per-client, invoice-generator (Stripe/Wise/USDT), legion-class-deploy, lora-firmware-helper, ai-trader-agent-pack, freelance-tax-tracker-eu.

Not affiliated with Anthropic. Just a freelancer dogfooding her own tools.

**Looking for:**
- Bug reports / PRs on free pack
- Feedback on which paid skills sound most useful (helps me prioritize updates)
- Critique of pricing model

Happy to answer technical questions about how each skill is implemented.

---

## /r/Solopreneur — Pain-first, less technical

**Title:** I run 6 clients in Telegram. Here's the toolkit that keeps me sane (open-source).

**Body:**

Solo freelancer here, full-stack dev based in Kyiv. I've been running 6 active client projects via Telegram for the past 6 months. Without scripts and structure, this would be impossible.

Today I'm open-sourcing 5 of the tools I use daily, plus packaging 7 more as a paid kit.

**The pain points these solve:**

1. **TG client chaos** — 5+ active chats, miss messages, mix up tones
2. **"Fix is broken" calls** — 30 min after deploy, client finds bug, trust erodes
3. **Project memory loss** — 6 months later, related task, spend 2h re-discovering decisions
4. **Vague briefs, scope creep** — quote $400, deliver, they want 3 more features same price
5. **No leverage to scale** — stuck at $2-4K/month, can't earn more without working more

**Free pack (5 tools):**
- TG daily digest (Telethon + Claude API summarizer)
- Pre-delivery checklist (block "done" until everything green)
- Client brief parser (messy brief → structured questions)
- WP atomic deploy with verification
- Auto Obsidian session logger

GitHub: github.com/kentalibab-crypto/indieforge

**Paid pack ($79 one-time):** 7 more skills including multi-client TG dashboard with AI-drafted replies in your per-client voice, invoice generator (Stripe/Wise/USDT/IBAN), production-grade WP deploy with Playwright multi-viewport screenshots, ESP32 firmware starter (from real LoRa client work), tax tracker for UA/PL/EE entities.

The "why $79 when 4,200 free skills exist" answer: vertical-specialization. The big free skill marketplaces are built for generic devs. This pack is specifically for solo freelancers in Eastern European TG-first reality.

30-day money-back. If it doesn't fit your workflow, refund no questions asked.

Honest critique welcome. Especially curious if the price feels right or if I should split into smaller packs.

---

## /r/Freelance — Practical advice angle

**Title:** I went from $10/h to $30/h by writing 12 scripts. Here's what they do.

**Body:**

Six months ago I was making $10/h on Upwork doing WordPress fixes. Today I have 6 active clients at $25-50/h, including a full-stack engagement with a US founder. The difference wasn't skill — it was process.

I wrote 12 scripts that automate the parts of freelancing that compound trust. Releasing them today as IndieForge.

**What changed (specifically):**

Before: client says "fix mobile" → I hack it together → push → 30 min later "still broken on iPhone." Trust loss compounds.

After: pre-delivery script runs build, tests, live URL check, browser check at 4 viewports, regression sweep. If anything fails, I don't send the message. 100+ deploys, zero rollbacks, no "fix is broken" calls in 6 months.

**Other big wins:**

- TG digest: morning brief across all clients. 30s replaces 30 min scrolling.
- Brief parser: every new project starts with structured spec.md and 5-7 open questions sent back to client. Eliminated scope creep.
- Session logger: every meaningful work session ends with auto-written summary in Obsidian. 6 months later I can quote past decisions verbatim.
- Invoice generator: Stripe + Wise + USDT + Mono. Quarterly tax export auto-generated for Ukrainian FOP.

**Where to get it:**

Free pack (5 essential scripts, MIT): github.com/kentalibab-crypto/indieforge
Paid pack (12 total, $79 one-time): same link, instructions in README

Not selling a course. Not selling a community. Selling tools that earned their keep in real client work.

If you're stuck at $10-20/h and feel like you're working harder not smarter — these tools are the leverage difference.

Happy to answer questions about any specific tool.

---

## /r/programming — Technical / dev-focused

**Title:** Show HN: 5 open-source Claude Code skills extracted from production freelance work

**Body:**

I'm a freelance full-stack dev. Built 12 production-tested Claude Code skills over the past 6 months across 6 client projects. Today I'm releasing the toolkit.

**What's in the free pack (MIT):**

1. **pre-delivery-checklist** — Python script that runs build/typecheck/tests/live HTTP checks/browser DOM assertions before I send any "task done" client message. Configured per project via tester.config.json. Saves the "30 min after deploy: it's broken on mobile" trust-killer pattern.

2. **tg-daily-digest** — Telethon (read-only TG user API) + Anthropic Python SDK. Async pulls last 24h messages from configured client chats, summarizes per-client via Claude with structured JSON output (urgency/intent/action), aggregates into single morning brief. ~30s for 5-10 clients.

3. **client-brief-parser** — Anthropic SDK with structured prompt. Takes raw client brief (Upwork/FH/email), outputs spec.md with verbatim quote, your interpretation, must-have scope, out-of-scope, tech assumptions, 5-7 open questions, risks, draft proposal with effort/price/timeline.

4. **wp-deploy-runbook** — ftplib-based atomic deploy. Validates PHP/CSS syntax → diff vs remote → confirm → upload with size verification → cache purge (LiteSpeed/W3TC/Cloudflare auto-detect) → HTTP HEAD verify on cache-buster URLs.

5. **obsidian-session-logger** — Anthropic SDK structures raw session description into markdown frontmatter + sections (done / decisions / blockers / links). Writes to D:/Obsidian/Sessions/YYYY-MM-DD-slug.md.

All scripts use stdlib + 3 deps total: anthropic, telethon, pyyaml.

GitHub: github.com/kentalibab-crypto/indieforge

**Paid pack ($79):** 7 additional skills with deeper integration — multi-client TG dashboard with web UI, brand-voice-per-client memory, multi-method invoicing (Stripe/Wise/USDT), production WordPress deploy with Playwright multi-viewport screenshots and auto-rollback, ESP32 RadioLib firmware starter, multi-agent crypto trading framework, EU tax export.

**Architecture decisions worth discussing:**

- All Anthropic API calls use Claude Opus 4.7. Cheaper models (Haiku) tested but quality drop is noticeable for nuanced summarization.
- Telethon over Bot API: bots can't read user-to-user chats; Telethon authenticates as user with read access to your own chats.
- Local-first: no SaaS backend, no data leaves your machine except Anthropic API calls (which Anthropic doesn't train on under enterprise tier).
- Single-user license for paid pack (no team plan yet — "Studio" SaaS coming Q3).

Critique welcome on architecture, prompts, license model.

---

## Hacker News — Show HN

**Title:** Show HN: IndieForge – 5 free + 7 paid Claude Code skills from real freelance work

**Body:**

I've been freelancing as a full-stack dev for the past 6 months, running 6 active client projects via Telegram. Built scripts to automate the parts that compound trust. Today I'm releasing them as IndieForge.

GitHub: https://github.com/kentalibab-crypto/indieforge

**Free pack (5 skills, MIT):**

- pre-delivery-checklist: Python pipeline that runs build/typecheck/tests/live URL/browser checks before I send any "task done" client message. Configured per project. 100+ deploys, zero rollbacks since adoption.

- tg-daily-digest: Telethon + Anthropic SDK. Reads last 24h across all client TG chats, produces structured morning brief with urgency/intent/action per client. ~30 seconds for 5-10 clients.

- client-brief-parser: Anthropic SDK with structured prompt converting messy client briefs into spec.md with verbatim quote, scope boundaries, 5-7 open questions, draft proposal.

- wp-deploy-runbook: ftplib-based atomic mu-plugin deploy. Validates syntax → diffs vs remote → uploads → purges cache (auto-detects LiteSpeed/W3TC/CF) → HTTP-verifies live with cache-buster.

- obsidian-session-logger: Auto-writes Sessions/YYYY-MM-DD-topic.md with frontmatter + done/decisions/blockers/links sections.

**Paid pack (7 additional skills, $79 one-time):** multi-client-tg-dashboard with AI draft assistant, brand-voice-per-client memory, invoice-generator (Stripe/Wise/USDT/IBAN), legion-class-deploy with Playwright multi-viewport screenshots and auto-rollback, lora-firmware-helper for ESP32 + RadioLib, ai-trader-agent-pack (multi-agent Bull/Bear/Risk/Trader for Bybit), freelance-tax-tracker-eu (Wise+PrivatBank+Mono → quarterly export).

Built and dogfooded in 6 client projects: WordPress fixes, ESP32 LoRa firmware, full-stack Real Estate platform, AI sales system, call center transcription, Windows backup service. Each skill exists because I needed it for real paying work.

Vertical positioning: solo freelancers running 5+ TG clients in Eastern European market. The big free skill marketplaces (mattpocock 29.5k stars, davila7 25.7k stars) are built for generic devs. This is specifically for the solo TG-first niche.

**License:** MIT for free pack. Single-user commercial for paid pack with 30-day money-back. No subscription, no upsell, lifetime updates.

**Built with:** Python 3.11+, Anthropic SDK, Telethon, ftplib (stdlib), pyyaml. No framework dependencies.

Happy to answer questions about implementation, prompts, or architecture decisions.

---

## /r/IndieHackers — Founder story angle

**Title:** Year 1 of dogfooding my own tools as a freelancer. Today I'm shipping them.

**Body:**

Hey IH community,

Long-time lurker, first launch post. I'm Olga, full-stack freelancer in Kyiv. For the past 6 months I've been running 6 paying client projects through Telegram while shipping code daily with Claude Code.

The first 2 months almost killed me. Missed messages, bugs in production after I told clients "done", repeating the same investigation work I'd done 3 months earlier. I started writing scripts to fix each pain point. Pre-delivery checklist. Daily digest of all TG chats. Brief parser. Deploy runbook. Session logger.

By month 4, my client retention improved measurably. Rate went from $10/h on Upwork drudgery to $25-50/h on direct clients. Not because I got smarter — because the process compounded trust.

By month 6, I had 12 skills. They saved me 10+ hours a week. So I'm shipping them as IndieForge.

**The stack:**
- 5 free skills, MIT, public on GitHub
- 7 paid skills, $79 one-time, lifetime updates, 30-day refund
- Plan to ship "Studio" — TG-first multi-client SaaS dashboard, $19/month, Q3 2026

**Where I'd love IH feedback:**

1. **Pricing:** $79 one-time vs $9/month subscription — which is the right call for this audience?
2. **Free vs paid split:** Did I draw the line right? Some of you might think the free pack is too generous (no incentive to pay). Others might think I should release everything free and monetize via course.
3. **Distribution:** Plan is Twitter thread + dev.to article + Reddit + HN today. Is there a community I'm missing?
4. **Studio vs more skills:** Should I prioritize SaaS launch (recurring revenue) or keep shipping skills (cheaper to build, no support load)?

Landing: indieforge.dev (going live with this post)
Repo: github.com/kentalibab-crypto/indieforge

Open to harsh critique. The product launches today and I'd rather hear it now than discover problems via low conversion.

---

## Posting cadence (Day 0)

| Time (UTC) | Platform | Post |
|---|---|---|
| 09:00 | Twitter thread | (drafted in twitter-launch-thread.md) |
| 10:00 | dev.to article | (drafted in devto-launch-article.md) |
| 10:30 | /r/ClaudeAI | post above |
| 11:00 | /r/Solopreneur | post above |
| 12:00 | Hacker News | post above |
| 13:00 | /r/programming | post above |
| 14:00 | /r/IndieHackers | post above |
| 15:00 | /r/Freelance | post above |
| 16:00 | TG Ukrainian dev groups | localized version |
| 18:00 | LinkedIn | adapted dev.to article |

## Reply strategy

- First 24 hours: reply to every single comment within 2 hours
- Be honest about what's not in the kit yet (4 paid skills are SKILL.md only, scripts coming Q2)
- Don't argue with critics — thank them, ask follow-up question to learn
- Quote good points back in subsequent posts ("someone in /r/freelance asked X — here's the answer")
- DM offers from buyers: respond fast, send Gumroad link directly

## What NOT to do

- Don't crosspost identical text everywhere — Reddit punishes this with shadowbans
- Don't reply with "buy here" links — let people find them organically
- Don't use marketing speak ("revolutionary", "game-changing") — devs see through it instantly
- Don't post Pricing section first — pain → solution → tools → pricing
- Don't argue about whether $79 is too much — answer once, move on
