---
name: wp-deploy-runbook
description: Safe, repeatable WordPress mu-plugin deploy via FTP with cache purge and live verification. Validates CSS/PHP syntax before upload, deploys atomically, purges LiteSpeed/W3TC/Cloudflare cache, then runs HTTP HEAD with cache-bust to verify the change is live. Use for any WordPress fix-and-deploy cycle.
when_to_use: Whenever you change CSS or PHP for a WordPress client and need to push it to production. Replaces the manual FileZilla + clear-cache + ctrl-F5 dance.
---

# WordPress Deploy Runbook

The 7-step workflow that has shipped 100+ fixes to production WordPress sites without rollback or "fix is broken" client complaints.

## Why mu-plugins (must-use plugins)

Editing theme files directly is a mistake — they get overwritten on theme update. Editing through WP admin's plugin editor is also a mistake — no version control, no syntax validation.

mu-plugins live at `wp-content/mu-plugins/<your-fix>.php` and:
- Auto-load on every page (no activation needed)
- Survive theme/plugin updates
- Are file-based (Git-friendly)
- Run before regular plugins (priority advantage)

## The 7 steps

### 1. Configure once per project

```python
# deploy.config.json
{
  "host": "hn504190.ftp.tools",
  "user": "hn504190_legion",
  "remote_dir": "/wp-content/mu-plugins",
  "files": [
    { "local": "legion-fixes.css", "remote": "legion-fixes.css" },
    { "local": "legion-fixes.php", "remote": "legion-fixes.php" }
  ],
  "cache_purge": {
    "type": "litespeed",
    "purge_url": "https://example.com/?lsp=1"
  },
  "verify_urls": [
    "https://example.com/?cb={version}",
    "https://example.com/page-2/?cb={version}"
  ]
}
```

Password lives in `.env`, never committed.

### 2. Validate syntax locally

Before any FTP byte goes out:
```bash
# CSS via stylelint
npx stylelint legion-fixes.css

# PHP via lint
php -l legion-fixes.php
```

If either fails — STOP. Don't deploy broken syntax to production.

### 3. Show diff vs remote

```bash
python scripts/deploy.py --diff
```

Output:
```
legion-fixes.css: 47476B remote → 46442B local (delta -1034)
legion-fixes.php: 11911B remote → 11911B local (delta +0)

CSS changes: 12 lines added, 18 removed at lines 1080-1100, 1660-1690
```

This catches "I'm about to deploy something I didn't intend to change."

### 4. Confirm before upload

The script asks: `Upload these 2 files? [y/N]:` — this is the last chance to say no.

For automation in CI: pass `--yes` to skip.

### 5. Atomic FTP upload

```bash
python scripts/deploy.py --upload
```

Uses passive mode binary transfer. Reports remote file size before/after to confirm transfer integrity.

```
>>> legion-fixes.css (46442B)
   remote BEFORE: 47476B
   remote AFTER:  46442B  delta=-1034 ✓ size matches local
>>> legion-fixes.php (11911B)
   remote BEFORE: 11911B
   remote AFTER:  11911B  delta=+0 ✓ size matches local
```

### 6. Purge cache

```bash
python scripts/deploy.py --purge
```

Auto-detects cache plugin from config:
- LiteSpeed: HTTP GET to purge URL
- W3 Total Cache: HTTP GET to flush page cache URL
- Cloudflare: API call to purge URL list (requires API token)
- WP Super Cache: HTTP GET to delete cache page

If you're not sure what cache the host uses, check Response Headers for `X-LiteSpeed-Cache`, `cf-cache-status`, etc.

### 7. Verify live

```bash
python scripts/deploy.py --verify
```

For each URL in `verify_urls`:
1. Append a cache-buster query param (`?cb=v9`)
2. HTTP HEAD request, check status 200
3. HTTP GET, check expected content (CSS rule, PHP output) is present
4. Optional: Playwright/Puppeteer screenshot diff

```
✓ https://example.com/?cb=v9 returned 200 (231ms)
✓ contains "grid-column: 1 / -1" (CSS deployed)
✓ https://example.com/page-2/?cb=v9 returned 200 (198ms)

DEPLOY VERIFIED. Safe to message client.
```

If any URL fails — alert the user immediately. Do NOT report success to the client.

## Full one-shot command

```bash
python scripts/deploy.py --project legion --all
```

Runs validate → diff → confirm → upload → purge → verify in sequence. Aborts on any failure.

## How Claude should use this

When the user says:
- "deploy the legion fix"
- "ship to prod"
- "/deploy <project>"
- "send the CSS to the live site"

— Run the full pipeline. Show the user each step's output. ONLY after `DEPLOY VERIFIED` proceed to write the client message.

If any step fails — investigate root cause, fix, re-run. Never partial-deploy.

## What NOT to do

- ❌ Don't deploy directly via FileZilla GUI ("clicked the wrong file")
- ❌ Don't trust "site is updated" without HTTP verification (cache might still serve old)
- ❌ Don't skip syntax validation ("I checked it visually")
- ❌ Don't skip the diff step ("I know what I changed")
- ❌ Don't message client "deployed" before verification step

Each "don't" maps to a real disaster from real client work. The runbook exists because each one happened at least once.

## Real example

This exact runbook deploys to `legion.devinit.site` for the Legion / DevinIT-Denis client. Last 30 deploys: 30/30 verified successful, zero rollbacks.
