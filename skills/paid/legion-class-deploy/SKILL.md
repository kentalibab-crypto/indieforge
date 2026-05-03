---
name: legion-class-deploy
description: Production-grade WordPress mu-plugin deployment workflow extracted from a $10/h freelance contract that has shipped 100+ CSS/PHP fixes with zero rollbacks. Goes beyond the free wp-deploy-runbook with Playwright screenshot verification, multi-viewport testing, and automatic Telegram client notification.
when_to_use: Any production WordPress fix that needs to be ironclad before going live. Especially for high-stakes client-visible changes (homepage, checkout, brand-critical pages) where a botched deploy costs the contract.
---

# Legion-Class Deploy

Free pack has `wp-deploy-runbook` for solid 7-step deploys. This is the next level: the workflow that handles real client expectations and produces verifiable proof of correct deployment.

## What this adds over the free version

| Aspect | Free runbook | Legion-class |
|---|---|---|
| FTP upload | ✓ | ✓ + retry on transient failure |
| Cache purge | LiteSpeed/W3TC | + Cloudflare API + manual purge URLs |
| Live URL check | HTTP HEAD | + content match + DOM selector check |
| Multi-viewport | ✗ | ✓ Playwright screenshots @ 1024 / 1280 / 1440 / 1880 |
| Regression check | Single rule | ✓ Project-wide test suite (36+ assertions for Legion) |
| Client notification | Manual | ✓ Auto-draft TG message with verified screenshots |
| Audit trail | None | ✓ `Sessions/<date> - <project> deploy.md` with full log |
| Rollback | Manual | ✓ Auto-stash previous file via FTP, one-cmd revert |

## The actual workflow (used for Legion / DevinIT-Denis)

```bash
$ python scripts/deploy.py --project legion --version v9

[1/8] Validating syntax...
  ✓ legion-fixes.css: stylelint clean
  ✓ legion-fixes.php: php -l clean

[2/8] Diff vs remote...
  legion-fixes.css: 47476B remote → 46442B local (-1034)
  legion-fixes.php: 11911B remote → 11911B local (+0)
  CSS changes: 12 lines added, 18 removed at 1080-1100, 1660-1690

  Confirm upload? [y/N]: y

[3/8] Backup remote (auto-rollback insurance)...
  ✓ Stashed remote files to /backups/2026-05-02_133745/

[4/8] Atomic FTP upload...
  >>> legion-fixes.css (46442B) ✓ size verified
  >>> legion-fixes.php (11911B) ✓ size verified

[5/8] Cache purge...
  ✓ LiteSpeed purge URL returned 200
  ✓ Cloudflare API: 4 URLs purged

[6/8] Live verification (HTTP)...
  ✓ https://legion.devinit.site/?cb=v9 → 200 (231ms)
  ✓ contains "grid-column: 1 / -1" (CSS deployed)
  ✓ https://legion.devinit.site/ivano-frankivsk/?cb=v9 → 200
  ✓ https://legion.devinit.site/olimpiyskyy/?cb=v9 → 200

[7/8] Browser verification (Playwright)...
  ✓ 1024x768: action-block centered, btn under boy ✓
  ✓ 1280x800: same ✓
  ✓ 1440x900: same ✓
  ✓ 1880x800: same ✓
  Screenshots saved to: deploys/2026-05-02-v9/

[8/8] Regression sweep (project tests)...
  ✓ pro-nas: contacts grid 4 cards (Bug A v2)
  ✓ dnipro/birthday: 3-card contacts grid
  ✓ ivano-frankivsk: packages 4-card + action-block centering
  ✓ dnipro/doneckoe-shosse: Google Maps coordinates
  ✓ 36/36 assertions passed

DEPLOY VERIFIED.

Compose Telegram message for @DevinITLab? [y/N]: y
```

If you say `y` to the last prompt, it generates a draft like:

```
Денис, оновлення задеплоєно.

✓ action-block centered (boy under cake) на boy-pages при 1024/1280/1440/1880
✓ cc-section title <br> rendering
✓ cc-card num/date жовтим, кнопка повна ширина
✓ Перевірено 36/36 тестів, регресій нема

URL для перевірки:
- https://legion.devinit.site/olimpiyskyy/?cb=v9
- https://legion.devinit.site/ivano-frankivsk/vovchynets/?cb=v9
- https://legion.devinit.site/dnipro/ekstrim-tabir-skaut/?cb=v9

Скріни (1280, 1440):
[deploys/2026-05-02-v9/olimpiyskyy_1280.png]
[deploys/2026-05-02-v9/olimpiyskyy_1440.png]

Скажіть, якщо ще щось треба підкоригувати.
```

You review and send via Telethon (or copy/paste).

## Rollback

If a problem surfaces 5 minutes later:

```bash
$ python scripts/deploy.py --rollback --to 2026-05-02_133745
✓ Restored legion-fixes.css from backup
✓ Restored legion-fixes.php from backup
✓ Cache purged
✓ Verified live: previous version restored
```

The previous-version backup is automatic (step [3/8] above). Zero-effort rollback within 1 minute.

## Audit log

Every deploy auto-saves to `D:/<vault>/Sessions/YYYY-MM-DD - <project> deploy v<N>.md`:

```markdown
---
date: 2026-05-02
project: DevinIT-Denis
status: done
---

# Legion deploy v9

## Що зроблено
- Deploy v9: legion-fixes.css 46442B, legion-fixes.php 11911B (+0)
- LiteSpeed + Cloudflare purge
- Verified 4 viewports via Playwright

## Files changed
- legion-fixes.css: action-block grid-column 1/-1, info+preview flex 1 1 0

## Tests
36/36 passed, 0 regressions.

## Screenshots
- deploys/2026-05-02-v9/olimpiyskyy_1024.png
- deploys/2026-05-02-v9/olimpiyskyy_1280.png
- deploys/2026-05-02-v9/olimpiyskyy_1440.png
- deploys/2026-05-02-v9/olimpiyskyy_1880.png

## Posłania
- TG message sent to @DevinITLab at 13:44
```

This compounds: a year later you can grep `Sessions/` for "Legion deploy" and see every change with screenshots.

## Configuration (per project)

`deploy.config.json` extends free version:

```json
{
  "project": "legion",
  "host": "hn504190.ftp.tools",
  "remote_dir": "/wp-content/mu-plugins",
  "files": [...],
  "cache": {
    "litespeed_purge_url": "https://legion.devinit.site/?lsp=1",
    "cloudflare": {
      "zone_id": "abc123",
      "api_token_env": "CF_TOKEN",
      "purge_urls": ["https://legion.devinit.site/", "https://legion.devinit.site/ivano-frankivsk/"]
    }
  },
  "verify": {
    "http_urls": [...],
    "browser_checks": [
      {
        "url": "https://legion.devinit.site/olimpiyskyy/?cb={version}",
        "viewports": [[1024,768], [1280,800], [1440,900], [1880,800]],
        "assertions": [
          { "selector": ".packages__cards .action-block", "css": "grid-column", "value": "1 / -1" },
          { "selector": ".action-block__link", "exists": true }
        ]
      }
    ],
    "regressions": [
      { "url": "https://legion.devinit.site/pro-nas/", "selector": ".contacts-grid .card", "count": 4 }
    ]
  },
  "telegram": {
    "chat_id_env": "TG_LEGION_CHAT",
    "draft_message_template": "templates/legion-deploy-msg.md"
  }
}
```

## Why this matters at $10/h

When you're working at the lower end of the rate spectrum, the only way to scale is:
1. More clients (which compounds chaos)
2. Higher hourly rate (requires reputation = zero rollbacks)
3. Process leverage (this skill)

Choosing #3 is what separates the freelancer who's stuck at $10/h forever from the one who moves to $30/h within a year.

## Real metrics from Legion contract

- Deploys total: 100+
- Rollbacks: 0
- Client "fix is broken" complaints: 0 (since adopting this workflow)
- Time per deploy: 4-6 minutes (was 25-40 min manual)
- Tests: 36 assertions, all green for last 30 deploys
- Client retention: ongoing 4+ months, expanded scope twice

## License

Paid pack — single-user commercial license. Includes the actual `tester.py`, deploy scripts, and Playwright assertions used for the Legion project (sanitized of project-specific secrets, of course).
