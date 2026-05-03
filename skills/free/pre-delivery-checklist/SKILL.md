---
name: pre-delivery-checklist
description: Run all verification checks before sending code, deploy, or files to a client. Blocks delivery if any check fails. Use before any "task done, sending now" message in TG/email/Slack.
when_to_use: Before reporting completion of paid client work — code commit, file delivery, deploy notification, or status update saying "done"
---

# Pre-Delivery Checklist

Sends nothing to the client until everything is green. Saves you from "oh wait there's a bug" follow-ups that erode trust.

## What this does

Before you message a client "task done, please review", this skill runs the complete verification pipeline:

1. **Build / Typecheck** — does the code compile?
2. **Tests** — do existing tests still pass?
3. **Linter** — no obvious code smell?
4. **Live URL check** — for web changes, does the live URL return 200?
5. **Screenshot diff** — does the rendered page match expected (if specified)?
6. **Browser console** — zero errors / warnings?
7. **Regressions** — previous fixes still working?

If ANY step fails — output is `BLOCKED: <reason>`. You do not send the message.
If ALL pass — output is `GREEN: ready to deliver`. You compose and send the client message.

## Configuration

Place a `tester.config.json` at project root:

```json
{
  "project": "legion",
  "checks": {
    "build": "npm run build",
    "typecheck": "npm run typecheck",
    "tests": "npm test",
    "linter": "npm run lint",
    "live_urls": [
      { "url": "https://example.com/?cb={version}", "expect_status": 200 },
      { "url": "https://example.com/page-2/?cb={version}", "expect_status": 200 }
    ],
    "browser_checks": [
      {
        "url": "https://example.com/?cb={version}",
        "viewport": [1280, 800],
        "selector": ".hero h1",
        "expect_text": "Welcome"
      }
    ],
    "regressions": [
      { "url": "https://example.com/contact/", "selector": ".contacts-grid .card", "expect_count": 4 }
    ]
  },
  "version_param": "v9",
  "skip": []
}
```

Run with `python scripts/tester.py --project <name>`.

## Output format

```
✓ build passed (3.2s)
✓ typecheck passed (1.8s)
✓ tests: 36/36 passed
✓ live URL https://example.com/?cb=v9 returned 200 (240ms)
✓ browser check: .hero h1 contains "Welcome"
✓ regression: contacts grid has 4 cards (matched)

GREEN: ready to deliver
```

If anything fails:

```
✓ build passed
✓ typecheck passed
✗ tests: 35/36 passed (1 FAILED: legion.action_block_at_1024)
- skipped remaining checks

BLOCKED: 1 test failed. Do not deliver.
Run with --verbose to see failure details.
```

## How Claude should use this

When the user (you) says any of:
- "deploy and send to client"
- "ship this to <client>"
- "task done, write the TG message"
- "/done"

— FIRST run `python scripts/tester.py --project <name>` via Bash. ONLY if output starts with `GREEN:` proceed to compose the client message. If `BLOCKED:` — fix the failing checks before anything else.

Never compose a delivery message based on assumption that things work. Always verify.

## Why this matters

Client trust compounds. Every "oh wait, there's a bug, give me 5 min" message reduces:
- perceived professionalism
- willingness to refer you
- price they're willing to pay next time

Pre-delivery checklist costs 30-60 seconds. Erosion of trust costs hundreds of dollars over time.

## Customization

Skip checks that don't apply (mobile-only, no live URL, etc.) via `skip` array. Add new checks via plugins in `scripts/checks/`.

## Real example

This is the exact workflow used by the founder for the Legion project (~$10/h DevinIT contract). After integrating this skill, "fix arrived broken" complaints went from 2-3 per week to zero.

Verified output for that project:
```
$ python scripts/tester.py --project legion
✓ 36/36 passed
✓ no regressions
✓ live URLs all 200
GREEN: ready to deliver
```
