# IndieForge — Strategy Document v1

**Date:** 2026-05-02
**Founder:** Olga Martynyuk (kentalibab-crypto / kentalibab)
**Status:** Pre-launch

## Vision

Premium AI workflow tooling for indie developers and freelancers running 5+ clients via Telegram. Production-tested in real client work, not generic dev tools.

## Market Opportunity

**Validated demand:**
- 4,200+ Claude Code skills exist (per claudemarketplaces.com, May 2026)
- mattpocock/skills: 29.5k stars (free, MIT)
- davila7/claude-code-templates: 25.7k stars (free)
- Plutio: $19/mo subscription, 50k+ paying solopreneurs

**Validated gaps:**
- Zero premium/paid Claude Code skill packs (everyone gives free)
- Zero TG-first operations tools (all web-first CRMs)
- Eastern European freelancer market underserved (Plutio/HoneyBook target US)

**TAM estimation (rough):**
- Claude Code seats globally: ~500K active devs (Anthropic Q1 2026 numbers)
- Freelance solo devs / indie hackers: ~2M globally
- Eastern European TG-first freelancers: ~300K (FH 30K active + Habr/dev Telegram)
- Conversion 1% paying = 5K-30K addressable customers
- ARPU $79 + $19/mo recurring = $300-500 per customer/year
- Realistic Year 1 target: 200 paying customers = $60K ARR

## Customer Persona — "Andriy"

- 27 years old, full-stack dev, Lviv/Kyiv/Warsaw
- Earns $1,500-4,000/mo from 5-8 clients via FH/Upwork/direct
- Working from home, alone
- Tools: VSCode/Cursor, Telegram (5+ active chats), Notion/Obsidian, GitHub
- Uses Claude Code for paid clients
- Pain: client chaos in TG, manual deploys, memory loss across projects, no time for marketing
- Willing to pay: $50-200 one-time for a tool that saves 5+ hours/week

## Product Line

### v1 — "Freelance Ops Pack" (one-time $79)
Launch: Week 1-2 of May 2026

**Free tier (5 skills, MIT):**
1. `tg-daily-digest` — summarize last 24h across N TG chats into one update
2. `pre-delivery-checklist` — automated tester before sending to client
3. `client-brief-parser` — Upwork/FH brief → spec.md with TODOs
4. `wp-deploy-runbook` — WordPress mu-plugin FTP deploy with cache purge
5. `obsidian-session-logger` — auto-save session summary to Obsidian

**Paid tier (7 skills, $79):**
6. `multi-client-tg-dashboard` — pull all TG client chats, prioritize, draft replies
7. `brand-voice-per-client` — maintain different communication styles per client
8. `invoice-generator-stripe-wise-crypto` — payment links for any method
9. `legion-class-deploy` — production CSS/PHP deploy with screenshot verification (Olga's actual workflow)
10. `lora-firmware-helper` — ESP32 PlatformIO + RadioLib starter kit
11. `ai-trader-agent-pack` — multi-agent crypto trading framework
12. `freelance-tax-tracker-eu` — Wise/PrivatBank/Monobank → quarterly tax export

Includes:
- Lifetime updates (skills evolve)
- Discord access (founder + community)
- Email support (48h response)
- 30-day money-back

### v2 — "Studio" (SaaS $19/mo)
Launch: Month 2-3

TG-first multi-client operations dashboard:
- Pulls all TG client chats via Bot API into unified timeline
- AI assistant drafts replies in client-specific voice
- Pre-delivery tester runs before any code goes out
- Memory of client preferences, payment status, deadlines
- Daily digest to phone: "what each client needs from you today"
- Invoice tracker: Stripe + Wise + crypto in one view
- Hosted on Cloudflare Workers (cheap to run)

Pricing tiers:
- Free: 2 clients, basic features
- Pro $19/mo: unlimited clients, AI assistant, voice memory
- Team $49/mo: 3 seats, shared client memory

### v3 — Future expansion (Month 6+)
- Course "From 5 clients to $10K/mo" ($299)
- Done-for-you setup service ($499 one-time)
- White-label "Studio" for agencies ($199/mo)

## Competitive Landscape

| Competitor | Price | Strengths | Weaknesses |
|---|---|---|---|
| mattpocock/skills | Free | 29.5k stars, brand | No vertical focus, no support |
| davila7/templates | Free | aitmpl.com browser | Generic, no curation |
| claudemarketplaces.com | Free | Aggregator | Read-only, no products |
| Plutio | $19/mo | Mature CRM | Web-only, no TG, $228/yr |
| HoneyBook | $39/mo | Beautiful UX | US-focused, no AI |
| ClickUp | $7-19/mo | Power | Steep learning curve |

**My differentiation:**
1. Production-tested (real Olga client portfolio: Legion, LoRa, Ace Bedford)
2. TG-first (rest are web-first)
3. AI-native (Claude Code integration baked-in)
4. Eastern European pricing/support
5. Indie/freelancer focus, not "team collaboration"

## Pricing Strategy

**Loss-leader → premium → SaaS funnel:**

1. Free skills (5) → email signup, Discord join
2. Paid pack ($79) one-time → revenue + qualification
3. Studio SaaS ($19/mo) → recurring revenue, 6-month payback

**Why $79 for pack (not $29 or $149):**
- Above $50 = "professional tool" perception
- Below $99 = no approval needed for buyer
- 100 sales/month at $79 = $7,900 (realistic launch)
- Bundle math: 7 skills × $11 = $77 (each skill perceived $11+ value)

**Why $19/mo for Studio:**
- Match Plutio (validated price point)
- Below psychological $20 threshold
- 200 customers × $19 = $3,800 MRR = $45.6K ARR

## Go-to-Market

### Channel 1: Indie Hackers / Twitter/X (Week 1-2)
- Launch tweet thread: "How I built 7 production-grade Claude Code skills for freelancers"
- Show real Legion deploy demo
- Free pack download → email
- 100K impressions target via repost from mattpocock/davila7 (cold outreach)

### Channel 2: dev.to / Hacker News (Week 1-3)
- Article: "What I learned shipping 6 client projects with Claude Code"
- Open-source release of free skills → SEO
- Submit to /r/ClaudeAI, /r/Solopreneur

### Channel 3: Telegram Ukrainian dev communities (Week 2-4)
- Post in IT Ukrainian groups
- Localize landing page (UA + EN)
- Discount for Ukrainian buyers ($59 first 100)

### Channel 4: Founder content (ongoing)
- YouTube: "Day in the life of an AI-augmented freelancer"
- Newsletter weekly: "AI tooling for indie hackers"
- Build in public (Twitter daily)

### Conversion targets

| Stage | Number | Conv % |
|---|---|---|
| Tweet impressions | 100K | — |
| Landing visits | 5,000 | 5% |
| Free pack downloads | 1,500 | 30% |
| Email signups | 1,200 | 80% |
| Paid pack ($79) | 100 | 8.3% |
| Studio trial | 250 | 20% (of email) |
| Studio paid ($19/mo) | 50 | 20% (of trial) |

Year 1: 1,200 paid pack ($94,800) + 600 SaaS subs ($136K ARR) = $230K total

## Risks

1. **Market saturation:** 4,200 free skills makes paid hard.
   - Mitigation: vertical focus + support + production proof
2. **Anthropic launches own marketplace:** Could disrupt.
   - Mitigation: TG OS (Studio) doesn't depend on Anthropic
3. **Single founder bottleneck:** Olga doing all dev + marketing + support.
   - Mitigation: Discord community for peer support, Stripe for autopilot billing
4. **Currency/payment risks (Ukraine):** Wise/PayPal restrictions.
   - Mitigation: Stripe via Polish/Estonian e-residency entity, crypto fallback
5. **Trademark "Claude":** Anthropic owns name.
   - Mitigation: Don't use "Claude" in product name. "IndieForge" + "for Claude Code" tagline.

## Success Metrics

**Month 1:**
- 1,000 free pack downloads
- 30 paid sales ($2,370 MRR)
- 200 email subscribers
- 5 customer interviews

**Month 3:**
- 5,000 free pack downloads
- 150 paid sales cumulative ($11,850)
- Studio MVP live with 20 paying

**Month 6:**
- 1,000 paid pack sales cumulative ($79,000)
- Studio: 100 paying ($1,900 MRR = $22.8K ARR)
- 1,500 email list
- 1,000 Discord members

**Year 1:**
- $200K+ revenue
- 5,000+ active customers across products
- 1 hire (community/support)

## Decision: Commit

I'm committing to IndieForge. Building now.

## Next Steps

1. Domain check: indieforge.dev / indieforge.io / getindieforge.com
2. Landing page (vanilla HTML, fast deploy to Cloudflare Pages)
3. GitHub repo: kentalibab-crypto/indieforge or new org
4. Skills v1 (5 free) — write SKILL.md files
5. Paid pack pricing/checkout (Gumroad first, Stripe later)
6. Marketing assets (Twitter thread, dev.to article)
