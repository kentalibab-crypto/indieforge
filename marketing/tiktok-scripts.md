# TikTok / Shorts / Reels — Launch Video Scripts

5 short-form video scripts for IndieForge launch. Optimized for 15-30 seconds, vertical 9:16, no music required (fits screen recording style).

Posting plan: 1 video per day for first week, then 2-3 per week sustained. Same scripts repurposed across TikTok / Instagram Reels / YouTube Shorts / X video.

---

## Video 1 — "I Run 6 Clients in Telegram. Here's My Daily Brief."

**Length:** 25 seconds
**Format:** Screen recording + voiceover, monotone "tech freelancer" energy

**Hook (0-3s):**
[Screen: TG with 6 chat avatars stacked]
*Text overlay: "I run 6 paying clients in Telegram. This is how I don't lose my mind every morning."*

**Setup (3-8s):**
[Screen: terminal opening]
"I built a script that reads the last 24 hours of every client chat..."

**Action (8-20s):**
[Screen: `python digest.py --hours 24` running, output streaming]
"...summarizes what each client said, what they're asking for, what's urgent, and what I should do today."

[Screen: digest.md output highlighted]
"30 seconds. Six clients. Done."

**Payoff (20-25s):**
[Screen: GitHub repo URL]
*Text overlay: "Free pack. github.com/kentalibab-crypto/indieforge"*

"Five skills like this in the free pack. Link in bio."

---

## Video 2 — "How I Stopped Sending Broken Code to Clients"

**Length:** 22 seconds
**Format:** Screen recording, dramatic-ish

**Hook (0-3s):**
[Screen: TG message "fix is broken" from a client]
*Text overlay: "30 minutes after deploy. Trust gone."*

**Pain (3-8s):**
"Every freelancer has done this. You ship, client tests, finds a bug. Trust erodes."

**Solution intro (8-12s):**
[Screen: opening tester.config.json]
"So I wrote a checklist that runs before any 'task done' message."

**Action (12-20s):**
[Screen: `python tester.py --project legion` outputs streaming GREEN checks]
"Build, tests, live URL, browser checks, regressions. If anything fails, I don't send. 100+ deploys, zero rollbacks."

**Payoff (20-22s):**
*Text overlay: "Free pack — github.com/kentalibab-crypto/indieforge"*

---

## Video 3 — "Vague Brief? Here's How to Quote It Right."

**Length:** 28 seconds
**Format:** Screen recording with side-by-side compare

**Hook (0-3s):**
[Screen: Upwork-style brief: "Need WP fix, mobile broken, ASAP, budget flexible"]
*Text overlay: "This brief just lost you $800."*

**Setup (3-8s):**
"$400 quote, scope creep, 3 'quick fixes' added later. We've all been here."

**Action (8-22s):**
[Screen: `python parser.py --brief "..." --out spec.md`]
"I paste the brief into a script. It outputs a structured spec with 5-7 questions the client didn't answer."

[Screen: spec.md showing open questions]
"Send those back. Wait. Re-quote properly. Difference: $400 → $1,200."

**Payoff (22-28s):**
*Text overlay: "client-brief-parser · free · github.com/kentalibab-crypto/indieforge"*

---

## Video 4 — "I Built a Forge for Claude Code Skills"

**Length:** 30 seconds
**Format:** Landing page screen-rec showcasing the forge aesthetic

**Hook (0-3s):**
[Screen: indieforge.dev hero with sparks animation, anvil glow]
*Text overlay: "I made a forge for Claude Code skills."*

**Setup (3-10s):**
"4,200 free Claude skills exist. None are built for solo freelancers."

[Screen: scrolling problem section "Telegram chaos / fix is broken / memory loss"]
"So I packaged the 12 skills I dogfood every day."

**Build moment (10-22s):**
[Screen: scrolling through 12 iron-stamp skill cards]
"Five free, MIT. Seven premium, $79 one-time. Lifetime updates."

[Screen: skill stamps highlighted: pre-delivery-checklist, tg-daily-digest, multi-client-tg-dashboard...]

**Payoff (22-30s):**
[Screen: zoom on price tag $79]
"$79. Pay once. Keep forever. Indieforge.dev. Link in bio."

---

## Video 5 — "Why I'm Charging $79 for Skills That Are Free Elsewhere"

**Length:** 28 seconds
**Format:** Talking head OR voiceover over landing/repo screens

**Hook (0-3s):**
*Text overlay: "Why pay $79 when 4,200 skills are free?"*

**Reality (3-12s):**
"Free skills are great if you have time to hunt and configure. They're built for generic devs at generic jobs."

[Screen: tabs of mattpocock/skills, davila7/templates]
"Mattpocock. Davila7. Aitmpl. All amazing. All generic."

**Differentiation (12-22s):**
[Screen: indieforge stamps grid with serial numbers]
"My pack is vertical. Solo freelancers running 5+ TG clients. Production-tested in 6 paying gigs. Founder support. Lifetime updates."

[Screen: $79 price tag]
"At any rate above $4/h, the math works."

**Payoff (22-28s):**
*Text overlay: "30-day money back. If it doesn't fit, you keep your money."*

---

## Bonus — Story-driven launch announcement

**Length:** 60 seconds (longer for launch announcement)
**Format:** Talking head + b-roll of clients in TG, code, deploys

**0-5s:** "I'm Olga. Full-stack freelancer in Kyiv. Today I'm launching IndieForge."

**5-15s:** "Six months ago I was drowning in 6 client projects via Telegram. Missing messages. Sending broken fixes. Re-debugging things I'd already solved."

**15-30s:** "I started building scripts to fix each pain point. Pre-delivery checklist. TG digest. Brief parser. Deploy runbook. Session logger."

**30-45s:** "After six months, I had 12 skills. They saved me 10+ hours a week. Increased my rate from $10/h to $30/h on new projects. So I'm shipping them as IndieForge."

**45-55s:** "Five free, MIT. Seven premium, $79 one-time, lifetime updates. Built solo. Built for solo."

**55-60s:** "Indieforge.dev. Link in bio. Take the pack."

---

## Posting hashtags (mix per platform)

**TikTok:** #freelancing #aitools #claudeai #indiehacker #buildinpublic #productivity #devtools

**Instagram Reels:** #aitools #freelancelife #productivity #saas #indiehacker

**YouTube Shorts:** #ai #claude #freelancer #productivity #tools

**X/Twitter video:** #BuildInPublic #ClaudeCode #IndieHacker #Freelancing

---

## Recording tips

1. **Use OBS Studio (free)** for screen recording at 1080×1920 vertical (set canvas, crop window)
2. **Voiceover separate** — record audio in Audacity, layer on top in DaVinci Resolve (free)
3. **Keep screen text BIG** — viewers watch on phones in 5 seconds
4. **First 3 seconds matter most** — open with the pain, not the brand
5. **End with clear CTA** — same overlay every video so viewers learn the link
6. **Don't use copyrighted music** — TikTok flags algorithmically, kills reach. Use silent or platform-provided sounds only.

## Equipment (minimum)

- Decent USB mic (Razer Seiren Mini ~$50, or Maono PD200X ~$70)
- Phone or webcam for talking-head shots (1080p+)
- Decent lighting — even a $20 ring light works
- Quiet room (or use Krisp for noise removal — free tier sufficient)

Post processing:
- DaVinci Resolve (free, professional)
- CapCut (free, mobile-friendly)

## Schedule (first 7 days)

| Day | Video | Platform priority |
|---|---|---|
| 0 (launch) | Bonus 60s announcement | Twitter, LinkedIn, TikTok |
| 1 | Video 1 (TG digest) | TikTok, Reels |
| 2 | Video 4 (forge tour) | TikTok, Reels |
| 3 | Video 2 (pre-delivery) | TikTok, Shorts |
| 4 | Video 3 (brief parser) | TikTok, LinkedIn |
| 5 | Video 5 (why $79) | All |
| 6 | "Day 7 metrics" Twitter video | X only |
| 7 | Q&A / replies recap | TikTok |
