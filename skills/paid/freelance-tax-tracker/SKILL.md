---
name: freelance-tax-tracker-eu
description: Quarterly tax export for Eastern European freelancers operating as Ukrainian FOP (sole prop), Polish JDG, or Estonian e-residency company. Aggregates Wise/PrivatBank/Monobank/Stripe/USDT income, applies correct EUR conversion at receipt date, generates filing-ready summaries. Use end of each quarter to prepare returns without spending a weekend in spreadsheets.
when_to_use: End of every calendar quarter (Apr 1, Jul 1, Oct 1, Jan 1) for prep work. Also any time you need a "how much did I actually earn this year" snapshot for visa applications, mortgage approval, or investor pitches.
---

# Freelance Tax Tracker (EU)

The quarterly nightmare for solo freelancers: 5+ payment methods, 3+ currencies, 50+ transactions, due by 20th of next month. This kit reduces it to 30 minutes.

## Supported entities

| Country | Entity type | Tax authority | Filing format |
|---|---|---|---|
| Ukraine | ФОП Group 3 (5%) | DPS via Дiя | XML for Дiя FOP |
| Ukraine | ФОП Group 2 (income tax) | DPS | XML for Дiя FOP |
| Poland | JDG (sole prop) | KAS via mojePIT | CSV for ePłatnik |
| Estonia | OÜ (e-residency company) | EMTA | XML for OSS |
| EU general | OSS (selling to EU consumers) | Local OSS portal | OSS quarterly XML |

If you operate in another country, the CSV export format works — your accountant fills in the country-specific filing.

## Income source connectors

| Source | API/Method | Lookback |
|---|---|---|
| Wise | Official API (free) | 90 days rolling |
| PrivatBank | OpenBank API or PB24 export | Per-statement download |
| Monobank | Monobank Public API (free, 60s rate limit) | 31 days per call (paginate) |
| Stripe | Stripe Transfer/Payout API | All time |
| Gumroad | Gumroad sales API | All time |
| USDT TRC-20 | Tronscan API | All time |
| USDT ERC-20 | Etherscan API | All time |
| Manual | CSV import | Whatever you provide |

All connectors use READ-ONLY API keys. Never write/transfer credentials needed.

## Workflow

### 1. Configure once

`config.yaml`:
```yaml
entity:
  type: ua_fop_group_3
  tax_id: "1234567890"  # ИПН/РНОКПП
  rate: 0.05  # 5% єдиний податок
  
sources:
  wise:
    api_token_env: WISE_TOKEN
  monobank:
    api_token_env: MONO_TOKEN
    accounts: ["uah-fop", "usd"]
  stripe:
    api_token_env: STRIPE_TOKEN
  usdt_trc20:
    wallet: "TYour-Tron-Wallet-Address"
    
output_dir: "D:/ObsidianVault/Finance/"
```

### 2. Run quarterly

```bash
$ python scripts/tax_export.py --quarter 2026-Q1

[Tax Tracker] Pulling income for 2026-Q1 (Jan 1 - Mar 31)...

[Wise]      24 transactions, $4,820 USD = €4,432
[Monobank]  18 transactions, ₴52,000 UAH = €1,278  
[Stripe]    8 transfers, €1,200 EUR
[USDT-TRC]  3 inflows, 1,500 USDT = €1,380
            
Total income (EUR): €8,290.50
Tax owed (5% UA FOP): ₴16,580 UAH (= €407)

Outputs:
  D:/ObsidianVault/Finance/2026-Q1-revenue.csv
  D:/ObsidianVault/Finance/2026-Q1-summary.txt
  D:/ObsidianVault/Finance/2026-Q1-fop-declaration.xml
```

### 3. Review + file

- Open `2026-Q1-revenue.csv` — verify all transactions look right
- Open `2026-Q1-summary.txt` — sanity-check totals match what you remember
- Open `2026-Q1-fop-declaration.xml` — load into Дiя FOP, review, e-sign, submit

Total elapsed: 30-45 min review + 10 min Дiя submission.

## Currency conversion logic

For EU-incident reporting (your accountant needs everything in EUR):

- Pull ECB daily rates from official feed (free, JSON)
- For each transaction: use rate from the day you received the money (not the day you spent it, not month-end)
- Cache locally at `data/fx_rates.json`
- USDT assumed 1:1 with USD (stablecoin baseline)

For Ukrainian FOP specifically:
- Use NBU rate of receipt day (not ECB)
- Round per Дiя rules

The script auto-detects entity type from config and applies the right rate source.

## What it WON'T do

- ❌ File the return for you (you e-sign and submit manually — security boundary)
- ❌ Calculate VAT/MOSS (different skill, more complex)
- ❌ Track expenses (just income — different domain)
- ❌ Replace your accountant (use this AS PREP for accountant or self-filing)

## Edge cases handled

- **Refunds:** subtract from same-quarter income (Wise/Stripe refund events)
- **Chargebacks:** flag and exclude from income, alert user
- **Cross-quarter transactions:** assigned by booking date, not initiation
- **Crypto-to-bank conversions:** treated as currency exchange (not income event)
- **Forwarded payments via Wise → bank:** counted once at Wise inflow
- **Tax already withheld** (some platforms): subtracted from owed tax

## Privacy

Everything runs locally. Only API calls go to:
- ECB / NBU for rates (public, no auth)
- Each payment provider you authorized

NO data goes to third-party servers, NO data persists outside your machine. Reports are markdown/CSV in your Obsidian vault.

## How Claude should use this

When the user says:
- "tax time"
- "prepare Q1 declaration"
- "/tax export"
- "how much did I make last quarter"

— Run the appropriate command. NEVER auto-submit returns. Always show the human-readable summary first, ask for review confirmation before generating XML/CSV outputs.

## Real-world impact

Founder personal experience: Q1 2026 declaration:
- Before this skill: 6-7 hours of spreadsheet work, 2-3 errors caught by accountant
- With this skill: 35 min review + 10 min Дiя submission, 0 errors

At a $30/h freelance rate that's $200+ recovered per quarter, $800+ per year. The skill pays for itself on quarter 1.

## Compliance disclaimer

This tool helps PREPARE filings. It does NOT constitute tax or legal advice. Always verify outputs with a qualified local accountant before submission. Tax laws change; this skill aims for accuracy but the user is responsible for their own compliance.

## License

Paid pack — single-user commercial license. The output formats are auto-generated by your data — they're yours to do whatever with. The script itself is not for redistribution.
