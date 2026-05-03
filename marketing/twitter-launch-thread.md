# Twitter/X Launch Thread

**Posting plan:** First thread on launch day. Pin to profile. Repost mattpocock + davila7 with quote-tweet.

---

## Thread (10 tweets)

**1/ 🧵**

I run 6 paying clients via Telegram while shipping production code with Claude Code daily.

Today I'm releasing the exact toolkit that lets me do that without burning out:

→ IndieForge: 5 free Claude Code skills + paid pack ($79)

Built for solo freelancers, not for "team collaboration."

[Image: dashboard screenshot or skills repo]

---

**2/ The free pack (5 skills, MIT):**

• `pre-delivery-checklist` — block "task done" message until everything is green
• `tg-daily-digest` — 30s morning brief across all client chats
• `client-brief-parser` — Upwork brief → structured spec.md with TODOs
• `wp-deploy-runbook` — safe FTP deploy with cache purge + verify
• `obsidian-session-logger` — auto-save what was decided + blockers

GitHub: github.com/kentalibab-crypto/indieforge

---

**3/ Why a paid pack when 4,200 free skills exist?**

Free skills are great. They're also:
- Generic (built for "any dev")
- Untested at client scale
- No support, no SLA
- No vertical depth

The paid pack is the opposite of all four.

---

**4/ Production-tested means specifically:**

Every paid skill has shipped work for at least one of these clients:
• DevinIT-Denis (WordPress / Tilda, $10/h)
• LoRa-mesh (ESP32 firmware)
• Ace Bedford (full-stack Real Estate)
• 7stamp (AI sales)
• Інфотрейд (call center AI)

Real money flowed because the skills worked.

---

**5/ Sample skill: `pre-delivery-checklist`**

Before any "deploy done, please review" TG message, runs:
✓ build / typecheck
✓ tests
✓ live URL returns 200
✓ browser check (selector + text match)
✓ regression check vs previous fixes

If anything fails → BLOCKED. You don't send.

Trust compounds.

---

**6/ Sample skill: `tg-daily-digest`**

Reads last 24h across all your client TG chats via Telethon.

Outputs:
• Last message + unread count per client
• 1-3 sentence summary of what they're asking
• Open questions extracted
• Suggested daily priorities

30s read replaces 25-40 min of scrolling. ~3-4 hours/week saved.

---

**7/ Why TG-first matters in 2026:**

CRMs (Plutio $19/mo, HoneyBook $39/mo) ignore Telegram entirely.

But for ~500K+ Eastern European / Polish / Baltic / Caucasus freelancers, TG IS the OS:
• Client convo
• File delivery  
• Voice notes
• Even payments via crypto bots

We don't fight that. We embrace it.

---

**8/ The roadmap:**

Today: Skills pack v1 (5 free + 7 paid)
Month 2-3: "Studio" — TG-first ops dashboard ($19/mo SaaS)
Month 6+: Course "From 5 clients to $10K/mo"

Pack buyers get early access + locked-in launch pricing on Studio.

---

**9/ Pricing:**

Free pack: $0 (MIT, public repo)
Paid pack: $79 one-time (lifetime updates, Discord, 30d money-back)
Studio: $19/mo (Month 2-3)

No upsells, no enterprise tier, no rug-pull. If you don't get value in 30 days — refund, no questions.

---

**10/ Get the free pack now:**

→ github.com/kentalibab-crypto/indieforge

Buy the paid pack:
→ indieforge.dev (links to Gumroad)

Sign up for Studio waitlist + weekly newsletter:
→ indieforge.dev/newsletter

Built solo. Built for solo. RT if your clients live in your TG.

---

## Quote-tweets to seed

**To Matt Pocock (@mpocock1):**
> "Inspired by your skills repo (29.5k ⭐!) — just released a vertical-specialized pack for solo freelancers managing 5+ TG clients. Production-tested across 6 paying gigs. 5 skills MIT, paid pack $79. github.com/kentalibab-crypto/indieforge"

**To David Vila (@davila7) / aitmpl:**
> "Loved the templates browser at aitmpl.com. Built something complementary — vertical pack for indie freelancers running TG-first ops. 5 free + 7 paid. github.com/kentalibab-crypto/indieforge"

**To Anthropic (@AnthropicAI):**
> "Real freelancers are paying real bills with Claude Code today. Just released 12 production-tested skills derived from 6 active client projects. Open-source pack here: github.com/kentalibab-crypto/indieforge"

---

## Posting cadence

Day 1: Thread + 3 quote-tweets
Day 2: Reply-thread to first tweet sharing first sale (if any)
Day 3: "Ask me anything about freelance ops" tweet
Day 7: First metrics post — downloads, sales, signups
Day 14: Build-in-public update (revenue + lessons)

---

## Engagement hooks (reply with these to people interacting)

Q: "Why $79 specifically?"
A: "Below $99 = no approval needed for buyer. Above $50 = perceived as professional tool. 100 sales/month at $79 covers founder time. Lower = unsustainable. Higher = lower conversion."

Q: "Can I see the paid skills before buying?"
A: "Yes — README on GitHub describes each. 30-day money-back if it doesn't fit. Founder genuinely prefers refund > unhappy customer."

Q: "Do you have a free trial of the paid pack?"
A: "30 days money-back is the trial. We'd rather have low-friction refund than low-friction trial that locks you in."

Q: "What if I don't use TG?"
A: "Most skills are channel-agnostic (deploy, brief parser, session logger). The TG-specific ones (digest, dashboard) won't help. ~70% value still applies."

Q: "Will this work in [country]?"
A: "Stripe + Wise + USDT all supported in payment skill. Discord/email/code ship globally. Founder is UA-based, also operates via PL/EE entities."
