# Local development setup

This guide is for running IndieForge on your own VM/laptop before going live. Tested on Windows 11 + WSL2 Ubuntu 22.04, macOS Sonoma, and Ubuntu 24.04.

## Prerequisites

| Tool | Version | Why |
|---|---|---|
| Python | 3.11+ | All scripts (digest, parser, logger, deploy, tester) |
| Git | any | Repo, commits |
| Node.js | 22 LTS | Optional — only if you serve the landing locally |
| PHP CLI | 8.0+ | Optional — only for `wp-deploy-runbook` syntax validation |

## 30-second setup

```bash
git clone https://github.com/kentalibab-crypto/indieforge.git
cd indieforge
python -m venv .venv
source .venv/bin/activate    # or .venv\Scripts\activate on Windows PowerShell
pip install -r requirements.txt
cp .env.example .env
# fill in API keys (see below)
```

## API keys you need

Edit `.env`:

```bash
# Anthropic API (digest, parser, logger, brand-voice)
ANTHROPIC_API_KEY=sk-ant-api03-...

# Telegram (digest, multi-client-tg-dashboard)
# Get from https://my.telegram.org/apps (free, 2 min)
TG_API_ID=12345678
TG_API_HASH=abcdef0123456789abcdef0123456789

# Optional: deploy runbook
FTP_USER=your_ftp_user
FTP_PASSWORD=your_ftp_password

# Optional: where digest saves daily files
OBSIDIAN_VAULT=D:/ObsidianVault
```

## Test each free skill

```bash
# 1. Pre-delivery checklist (no API needed, just tester.config.json)
cd skills/free/pre-delivery-checklist/scripts
python tester.py --project legion

# 2. TG daily digest (requires TG creds + Anthropic key)
cd skills/free/tg-daily-digest/scripts
cp clients.example.yaml clients.yaml
# edit clients.yaml with your real TG handles
python digest.py --hours 24

# 3. Client brief parser (requires Anthropic key only)
cd skills/free/client-brief-parser/scripts
echo "Need WP fix, mobile broken, ASAP, budget flexible" | python parser.py --brief - --out /tmp/spec.md
cat /tmp/spec.md

# 4. Obsidian session logger (requires Anthropic key + Obsidian vault path)
cd skills/free/obsidian-session-logger/scripts
echo "Today fixed action-block centering on 4 viewports, deployed v8 to legion. Денис paused project after delivery, communication concerns." | \
  python logger.py --project DevinIT-Denis --status blocked --description -

# 5. WP deploy runbook (requires deploy.config.json with FTP creds)
cd skills/free/wp-deploy-runbook/scripts
python deploy.py --config /path/to/your/deploy.config.json --diff-only
```

## Run the landing page locally

```bash
cd landing
python -m http.server 8000
# open http://localhost:8000
```

For hot-reload during design tweaks:

```bash
npm install -g browser-sync
browser-sync start --server "landing" --files "landing/**/*"
```

## Deploy landing to Cloudflare Pages

```bash
# 1. Install Wrangler CLI
npm install -g wrangler
wrangler login

# 2. Deploy
wrangler pages deploy landing --project-name indieforge

# 3. Add custom domain (after registering indieforge.dev)
wrangler pages domain add indieforge.dev --project-name indieforge
```

Or via GitHub: connect Cloudflare Pages to your indieforge repo, set build directory to `landing`, deploy automatically on push.

## Run tests

```bash
# Unit tests for individual scripts (when added)
pytest

# Integration test: simulate full digest workflow
python scripts/test_digest_dry_run.py
```

## Folder structure

```
indieforge/
├── README.md                       ← repo entrypoint
├── LICENSE                         ← MIT (free) + commercial (paid)
├── CONTRIBUTING.md                 ← how to PR free pack
├── requirements.txt                ← all Python deps
├── .env.example                    ← template (never commit .env)
├── docs/
│   ├── 01-strategy.md              ← business plan
│   ├── 02-pricing-checkout.md      ← Gumroad playbook
│   └── 03-local-dev-setup.md       ← this file
├── landing/
│   └── index.html                  ← single-file masterpiece, deploy to Cloudflare Pages
├── skills/
│   ├── free/                       ← MIT, public
│   │   ├── pre-delivery-checklist/
│   │   │   ├── SKILL.md
│   │   │   └── scripts/tester.py
│   │   ├── tg-daily-digest/
│   │   │   ├── SKILL.md
│   │   │   └── scripts/digest.py + clients.example.yaml
│   │   ├── client-brief-parser/
│   │   │   ├── SKILL.md
│   │   │   └── scripts/parser.py
│   │   ├── wp-deploy-runbook/
│   │   │   ├── SKILL.md
│   │   │   └── scripts/deploy.py
│   │   └── obsidian-session-logger/
│   │       ├── SKILL.md
│   │       └── scripts/logger.py
│   └── paid/                       ← commercial license, ZIP delivery via Gumroad
│       └── (7 skills with SKILL.md, scripts redacted from public repo)
└── marketing/
    ├── twitter-launch-thread.md
    ├── devto-launch-article.md
    ├── tiktok-scripts.md
    ├── reddit-launch-posts.md
    └── hackernews-show-hn.md
```

## Pre-launch checklist

Before pushing to public GitHub and deploying landing:

- [ ] `.env` is in `.gitignore` (verify with `git status` — should not appear)
- [ ] Tested all 5 free skills locally with real API keys
- [ ] Personal API keys removed from any committed file
- [ ] README.md links updated (replace placeholder GitHub URL)
- [ ] Landing page renders correctly at 1024 / 1280 / 1440 / 1880 viewport
- [ ] Twitter thread reviewed for typos
- [ ] dev.to article reviewed
- [ ] TikTok scripts ready
- [ ] Gumroad product page draft ready (waiting on demo video)
- [ ] Demo video script ready

## Deployment day workflow

```bash
# 1. Final review
git status
git diff

# 2. Final commit
git add .
git commit -m "ready for v1 launch"

# 3. Push public
git remote add origin git@github.com:kentalibab-crypto/indieforge.git
git push -u origin main

# 4. Cloudflare Pages auto-deploys landing within 90 seconds

# 5. Verify landing live
curl -sI https://indieforge.dev | head -5

# 6. Post Twitter thread (drafted in marketing/twitter-launch-thread.md)

# 7. Post dev.to article (drafted in marketing/devto-launch-article.md)

# 8. Post Reddit + HN + IH (drafted in marketing/)

# 9. Email personal network
```

## Troubleshooting

### Telethon SMS code prompt on first run
Expected. Telethon authenticates via SMS the first time. Session is cached afterwards (no re-auth).

### Anthropic API rate limit
Free tier: 5 RPM, 25K tokens/day. Pro tier: much higher. For digest (5-10 clients summarized = ~10 API calls), free tier is enough for 1-2 runs/day.

### FTP timeout on deploy.py
Some shared hosts block long-lived FTP connections. Pass `--config` with `timeout: 60` (default 30) to extend.

### "Module not found" after pip install
Make sure venv is activated. Verify with `which python` (should point to .venv/bin/python).

## Going live (production)

When you're ready to launch:

1. Register `indieforge.dev` (Cloudflare $10/yr)
2. Create GitHub repo `kentalibab-crypto/indieforge` (public, MIT for free pack)
3. Push everything from `D:\IndieForge\` (this folder) to repo
4. Connect Cloudflare Pages to repo, set build dir = `landing`
5. Add custom domain in Cloudflare dashboard
6. Set up Gumroad product (see `docs/02-pricing-checkout.md`)
7. Record 60-90s demo video (ScreenStudio for Mac / OBS for Win)
8. Upload paid skills ZIP + setup PDF to Gumroad
9. Schedule Twitter thread + dev.to article for launch day
10. Reply to every comment personally for first 7 days

Detailed Day 0-30 plan in `docs/02-pricing-checkout.md`.
