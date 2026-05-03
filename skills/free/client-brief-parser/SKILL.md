---
name: client-brief-parser
description: Parse messy client briefs from Upwork, Freelancehunt, email, or Telegram into a structured spec.md with TODOs, scope boundaries, tech stack assumptions, and unanswered questions. Use at project kickoff before writing a single line of code.
when_to_use: Right after a client sends a project description (text, voice transcript, PDF) and before you commit to scope, price, or timeline
---

# Client Brief Parser

Most freelance disasters start with vague briefs that get "interpreted" instead of clarified. This skill forces structure on day one.

## Input

Any of:
- Pasted text from Upwork/FH/Telegram
- PDF (drag into Claude Code)
- Voice transcript (run through Whisper first)
- Email forward

## Output: `spec.md`

```markdown
# <Client Name> — <Project Working Title>

**Source:** <Upwork link / TG message / email>
**Received:** YYYY-MM-DD HH:MM
**Stated budget:** <USD amount or "TBD">
**Stated deadline:** <date or "TBD">

## What they actually said (verbatim quote)

> <exact words from client, italicized>

## What I think they want (my interpretation)

<2-3 sentences in your own words>

## Scope (must-have)

- [ ] Concrete deliverable 1
- [ ] Concrete deliverable 2
- ...

## Out of scope (explicit)

- Anything that sounds related but they didn't ask for
- Common scope-creep items I want to flag before quoting

## Tech stack assumptions

- Frontend: <if specified, else: "to be confirmed">
- Backend: <...>
- Database: <...>
- Hosting: <...>

If they said "modern stack" or "use what works" — I propose: <my default for this project type>

## Open questions (block quote before answering)

1. ❓ What's the actual deadline (you said "soon" — when is "soon")?
2. ❓ Do you have brand guidelines / Figma / existing site I should match?
3. ❓ How do you want to receive the work — Git repo, ZIP, deploy by me?
4. ❓ Who owns the IP after delivery?
5. ❓ Payment terms — fixed price upfront, milestones, or hourly?
6. ❓ Communication channel — keep TG, switch to Slack, weekly call?

## Risks I see

- Risk 1: <e.g. they want React but mentioned WordPress — incompatible>
- Risk 2: <e.g. timeline of 3 days for 2 weeks of work>
- Risk 3: <e.g. budget vague — could be $200 or $5000>

## My proposal (draft)

**Effort estimate:** <X hours / Y days>
**Price:** $<amount> (fixed) or $<rate>/h (T&M)
**Timeline:** <weeks> from approval, conditioned on getting answers to open questions within 24h

**What I will deliver:**
1. <concrete artifact>
2. <concrete artifact>

**Payment:** 50% upfront, 50% on delivery. Wise/Stripe/USDT.

## Next step

Send back questions 1-6 above. Wait for answers. Do not start work.
```

## How Claude should use this

When the user says:
- "new client just wrote, parse their brief"
- "got an Upwork brief, what do I quote"
- "/brief <pasted text>"
- "kickoff for <client name>"

— Read the input thoroughly. Generate the full `spec.md` to `D:/<vault>/Projects/<client-name>.md`. **Always include the verbatim quote** so the user can compare client's actual words to your interpretation. Always include 5-7 open questions even if the brief seems detailed (there's always something).

## Why structured questioning saves money

Vague briefs cause:
- Underquoting → resentment → delayed/poor delivery
- Overquoting → losing the bid
- Mid-project scope expansion → conflict
- Mismatched expectations → bad review

Structured questions cost 10 minutes upfront. Solve all four problems before they happen.

## Templates by project type

The skill ships with templates:
- `templates/web-fullstack.md`
- `templates/wordpress-site.md`
- `templates/telegram-bot.md`
- `templates/ai-integration.md`
- `templates/embedded-firmware.md`
- `templates/data-scraping.md`

Each has tailored questions specific to that project type (e.g. WordPress template asks about hosting access, theme customization scope, plugin licenses).

## Real example

Brief from Upwork (raw):
> "Need someone to fix our WP site — homepage looks broken on mobile, also add a contact form, and make it faster. Budget flexible. Need it ASAP."

Parsed output asked:
1. Which mobile? (iOS Safari? Android Chrome? Specific viewport?)
2. What does "broken" mean — layout shift, missing elements, console errors?
3. Contact form — fields, where do submissions go, spam protection?
4. "Faster" — current Lighthouse score, target score?
5. "Budget flexible" — under $500, under $2000, over $2000?
6. "ASAP" — by Friday, end of month, sometime?
7. Existing theme / page builder — Elementor, Divi, custom?
8. Access — FTP, SSH, WP admin only?

Client answered → quoted $1,200 instead of guessed $400. Project went smoothly because there was no ambiguity.
