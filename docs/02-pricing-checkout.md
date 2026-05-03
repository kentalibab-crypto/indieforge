# Pricing & Checkout — Setup Playbook

## Decision: Gumroad first, Stripe-direct in 3 months

**Why Gumroad:**
- 0% fixed monthly cost (10% per-sale fee)
- 5-min setup, no LLC needed at start
- Built-in EU VAT MOSS compliance (saves 6+ hours)
- License key delivery built-in
- Customer support handled (refund disputes, fraud)
- Affiliate program built-in for later
- Existing trust signal (creators recognize Gumroad)

**Move to Stripe-direct when:**
- Monthly sales > $1,500 (Gumroad fees > $150/mo, Stripe ~$45)
- Have EU/UA/PL/EE entity registered
- Want full control of customer email list (Gumroad limits this)

## Gumroad product setup checklist

### Pre-launch
- [ ] Register Gumroad creator account (kentalibab@gmail.com)
- [ ] Verify identity (passport / driver license)
- [ ] Connect bank account (Wise USD account works for non-US creators)
- [ ] Set tax info (W8-BEN if non-US, automatic for EU residents)

### Product creation
- [ ] Product name: "IndieForge Pro Pack — Production-tested Claude Code skills for solo freelancers"
- [ ] Price: $79 USD (set "pay what you want, minimum $79")
- [ ] Currency conversion: enable for EUR/UAH/PLN auto-display
- [ ] Cover image: 1280x720 banner from `/landing/og-image.png`
- [ ] Preview video: 60-90s screen recording of pre-delivery-checklist + tg-daily-digest in action
- [ ] Description: copy from README "Why pay" section + free pack callout

### Delivery
- [ ] Upload `indieforge-pro-pack-v1.zip` (paid skills + scripts + setup guide)
- [ ] Upload `setup-guide.pdf` (5-page onboarding doc)
- [ ] License key generation: enable, format `IF-XXXX-XXXX-XXXX` (Gumroad built-in)
- [ ] Welcome email template:
  ```
  Hi {{customer_first_name}},
  
  Welcome to IndieForge Pro. Your license key: {{license_key}}
  
  Quick start (3 minutes):
  1. Download the ZIP from this page
  2. Extract to ~/.claude/skills/
  3. Join the Discord: <invite link>
  4. Reply to this email with your client setup question — I'll help personally
  
  Lifetime updates: I'll email you when new skills or versions drop.
  
  Stuck? Reply to this email. I read every one.
  
  - Olga
  ```

### Post-purchase upsell
- [ ] Add "Studio waitlist" cross-sell on receipt page (free, just email opt-in)
- [ ] Add "Buy a friend a copy at 30% off" referral link

### Refund policy
- [ ] Set Gumroad refund window: 30 days
- [ ] Refund email template: friendly, no friction, ask 1 optional question for feedback

## Pricing strategy details

### Why $79 (validated via 3-segment thinking)

**Buyer perspective ("would I pay $79 for this?"):**
- Above $50 threshold = perceived as "professional tool, not impulse"
- Below $99 = no manager approval needed for B2B buyers
- Compare to: Plutio $228/yr, HoneyBook $468/yr — $79 looks cheap
- 1 hour saved/week × $30/h × 4 weeks = $120/mo opportunity cost recovered

**Founder math ("does this work for me?"):**
- Gumroad fee 10% = $7.90 per sale, net $71.10
- Target 100 sales/month launch → $7,110/mo gross
- After 12 months operating + Studio launch: 200 packs/mo = $14,220/mo
- Studio at $19/mo subscriptions: 50 → 200 → 500 customers ramp = $9,500/mo MRR by month 12
- Combined Year 1 target: $200K+ revenue

**Competitor comparison:**
| Product | Price | Format | Fit |
|---|---|---|---|
| mattpocock/skills | Free | Open repo | Generic dev |
| davila7/templates | Free | aitmpl.com browser | Generic dev |
| Plutio | $19/mo | Web SaaS | All freelancers |
| HoneyBook | $39/mo | Web SaaS | US service providers |
| ConvertKit Creator | $25/mo | Email tool | Newsletter creators |
| Bonsai Workflow | $24/mo | Web SaaS | Generalist |
| **IndieForge Pro** | **$79 once** | Skills pack | **Solo TG-first freelancers** |

$79 is the only one-time payment in the "indie freelancer ops" category. Differentiation by pricing model alone.

### Tiered pricing — explicitly NOT doing

Resisting the urge to launch with multiple tiers (Basic/Pro/Premium). Reasons:
- Choice paralysis hurts conversion at launch
- Free vs Paid is enough segmentation initially
- Tiers can come later when there's data on what people actually want
- Single tier = simpler marketing message

### Country-specific pricing (later, Q3 2026)

Use Gumroad's PPP discounts:
- 30% off for: UA, GE, AM, BY, MD, KG, UZ, KZ, TJ
- 20% off for: PL, RO, BG, RS, BA, ME, AL, MK
- 10% off for: ES, GR, PT, IT, HR
- Full price: US, UK, DE, FR, NL, SE, NO, DK, CH, AT, AU, CA

Reasoning: $79 is fine for $50+/h freelancers in Western Europe. Same $79 = a week of meals for a Ukrainian freelancer. PPP keeps the product accessible.

## Launch sequence (Day 0 to Day 30)

### Day -3 (pre-launch prep)
- [ ] Final QA on all 5 free skills
- [ ] Record 90-second demo video for landing + Gumroad
- [ ] Prepare Twitter thread (10 tweets, drafted in /marketing/twitter-launch-thread.md)
- [ ] Prepare dev.to article (drafted in /marketing/devto-launch-article.md)
- [ ] Domain registration: indieforge.dev ($12/yr Cloudflare)
- [ ] DNS: Cloudflare Pages for landing, GitHub Pages fallback

### Day 0 (launch)
- [ ] 9:00 UTC: Push GitHub repo public
- [ ] 9:30 UTC: Deploy landing page to indieforge.dev
- [ ] 10:00 UTC: Tweet thread + 3 quote-tweets (Matt Pocock, davila7, Anthropic)
- [ ] 10:30 UTC: Post dev.to article
- [ ] 11:00 UTC: Post to /r/ClaudeAI, /r/Solopreneur, /r/Freelance
- [ ] 12:00 UTC: Post to Indie Hackers
- [ ] 14:00 UTC: Post to Hacker News (Show HN)
- [ ] 16:00 UTC: TG channels — Ukrainian dev groups, indie hackers UA chat
- [ ] 18:00 UTC: Email personal network (~50 contacts)

### Day 1-7 (compound)
- [ ] Daily: respond to every comment/DM personally
- [ ] Daily: build-in-public tweet (downloads, signups, sales numbers)
- [ ] Day 3: "metrics so far" Twitter thread
- [ ] Day 5: Email list welcome sequence (3-email onboarding)
- [ ] Day 7: First metrics post — what worked, what didn't

### Day 8-30 (sustained)
- [ ] Weekly: newsletter to email list
- [ ] Weekly: 1 new free skill or major update (compounds GitHub stars)
- [ ] Bi-weekly: dev.to / Medium article on freelance tactics
- [ ] Day 14: AMA on /r/ClaudeAI
- [ ] Day 21: Reach out to 10 podcasters for guest spots
- [ ] Day 30: 1-month retro post + roadmap reveal

## Conversion targets (realistic)

| Metric | Day 7 | Day 30 | Day 90 |
|---|---|---|---|
| Tweet impressions | 50K | 200K | 1M |
| Landing visits | 2K | 8K | 30K |
| Free pack downloads | 500 | 2.5K | 10K |
| Email signups | 300 | 1.5K | 6K |
| GitHub stars | 200 | 1K | 5K |
| Paid pack sales | 20 | 100 | 400 |
| Revenue ($79 × sales × 0.9) | $1,422 | $7,110 | $28,440 |
| Studio waitlist | 100 | 800 | 3K |

## What to do if launch flops

If Day 7 < 50 free downloads or < 5 sales:

**Diagnose:**
- Is messaging unclear? (A/B test landing copy)
- Is price wrong? (Drop to $49 with launch discount?)
- Is product unclear? (Add 60s demo video front and center)
- Is distribution wrong? (Different communities, paid ads?)

**Don't:**
- Don't immediately drop the project — give 30 days minimum
- Don't change the core thesis (TG-first, vertical-specialized)
- Don't add more skills hoping that fixes adoption (the 5 free are enough; adoption issue is marketing)

**Do:**
- Reach out to 10 actual freelancers from Ukrainian/Polish/Eastern Europe communities, ask "would you pay $79 for this?" — fix the gap if any
- Consider lower paid pack price ($49) for first 100 buyers as launch discount
- Pivot to "Free pack only + Studio direct" if Studio waitlist is hot

## Long-term vision (12 months)

| Quarter | Milestone | Revenue target |
|---|---|---|
| Q2 2026 | Pack launch, free + paid | $20K (gross, year-to-date) |
| Q3 2026 | Studio MVP launch ($19/mo) | $50K YTD |
| Q4 2026 | Studio Team plan, course launch | $120K YTD |
| Q1 2027 | First hire (community/support) | $200K YTD run rate |

## Key risks to revenue

1. **Anthropic launches official premium marketplace** — would commoditize paid skills
   - Mitigation: pivot toward Studio (own infrastructure), course (own content)
2. **Gumroad shuts down or changes terms** — happened to creators before
   - Mitigation: backup checkout via Lemon Squeezy + own Stripe
3. **Currency volatility (UAH/EUR)** — affects founder takehome
   - Mitigation: price in USD only, Wise USD multi-currency account
4. **Single-founder bottleneck** — burn out
   - Mitigation: Discord community-driven support, ship less frequently if needed
