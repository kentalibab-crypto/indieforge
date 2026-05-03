---
name: invoice-generator-stripe-wise-crypto
description: Generate professional PDF invoices and payment links for any method — Stripe, Wise, PayPal, USDT (TRC-20/ERC-20), bank transfer with IBAN. Tracks status, sends reminders, exports for tax. Use after milestone delivery or end of month for hourly retainers.
when_to_use: When client work is done and payment is due. Also for upfront 50% on new projects, monthly retainer batches, and one-off "send me an invoice for the bonus task" requests.
---

# Invoice Generator (Stripe + Wise + Crypto)

Eastern European reality: clients pay via the method THEY have, not the one you wish they had. This skill supports all of them in one workflow.

## Supported payment methods

| Method | Setup time | Fee to receive | Best for |
|---|---|---|---|
| Stripe | 30 min (e-residency) | 2.9% + €0.25 | EU/US clients, recurring |
| Wise | 15 min | 0.5-1.5% conversion | International transfers, hourly retainers |
| PayPal | 10 min | 4-5% | Last resort, fastest sender setup |
| USDT (TRC-20) | 5 min (any wallet) | <$1 network fee | Crypto-native clients, fast settlement |
| USDT (ERC-20) | 5 min | $5-30 network fee | Same, when client only has Ethereum |
| Bank IBAN (UA/PL/EE) | 5 min | 0% | Local clients, large amounts |
| Monobank/PrivatBank link | 5 min | 0% | Ukrainian clients, small amounts |

## What you get per invoice

A PDF with:
- Your company/sole-trader info (configurable per entity — UA / PL / EE)
- Client info (auto-pulled from `clients.yaml`)
- Line items (project, hours/units, rate, amount)
- Currency (EUR/USD/UAH/PLN)
- Subtotal, VAT (if applicable), total
- Payment instructions for the chosen method
- Due date (configurable, default 14 days)
- Unique invoice number (sequential, no gaps — tax compliant)

Plus a `payment_link.txt` you paste into TG/email.

## Setup

```bash
# 1. Configure entity
cp .env.example .env
# Fill: COMPANY_NAME, COMPANY_ADDRESS, COMPANY_TAX_ID, IBAN, USDT_WALLET, etc.

# 2. Configure client list (uses same clients.yaml as tg-dashboard skill)

# 3. Test
python scripts/invoice.py --test
```

## Usage

```bash
# Hourly invoice for last month
python scripts/invoice.py \
  --client "Denis Milko" \
  --project "1Legion" \
  --hours 14.5 \
  --rate 10 \
  --method wise \
  --due 14d

# Fixed-price milestone
python scripts/invoice.py \
  --client "Олександр Коренева" \
  --project "LoRa-mesh ETAP 0" \
  --amount 700 \
  --currency USD \
  --method usdt-trc20 \
  --due 7d \
  --description "ETAP 0: Demo prototype, 50% advance"

# Monthly retainer batch
python scripts/invoice.py --batch monthly --month 2026-04
# Generates one invoice per active retainer client
```

## How Claude should use this

When the user says:
- "send Denis an invoice for last month"
- "generate invoice for Олександр ETAP 0 50% advance"
- "run monthly invoice batch"
- "/invoice <client>"

— Run the appropriate command, show the PDF preview, and offer to:
1. Send via TG/email with cover message
2. Save to `D:/<vault>/Invoices/YYYY-MM-DD - <client> - <invoice#>.pdf`
3. Update `D:/<vault>/Finance/invoices.csv` with state (issued/paid/overdue)

## Invoice state tracking

Every invoice has a state in `data/invoices.json`:

```json
{
  "INV-2026-042": {
    "client": "Denis Milko",
    "amount": 145.00,
    "currency": "USD",
    "method": "wise",
    "issued": "2026-05-02",
    "due": "2026-05-16",
    "status": "issued",
    "reminders_sent": 0
  }
}
```

States: `draft → issued → reminded → paid → archived` or `→ overdue → recovered`.

Auto-reminders (configurable):
- Day before due: gentle nudge
- Day after due: polite reminder
- 7 days overdue: firmer reminder + offer payment plan
- 14 days overdue: escalate (you decide what — pause work, formal letter, etc.)

## Tax export

Quarterly:
```bash
python scripts/invoice.py --export-tax --quarter 2026-Q1 --entity UA
```

Generates:
- `2026-Q1-revenue.csv` — invoice number, date, client, amount, currency, EUR equivalent at issue date
- `2026-Q1-summary.txt` — total revenue, breakdown by client, breakdown by currency
- `2026-Q1-fop-declaration.xml` (UA only) — auto-fill for Diia FOP report

## Currency conversion

Auto-pulls daily ECB rates for invoice → EUR conversion (for tax purposes if you're EU). Cached locally at `data/fx_rates.json`.

For USDT: uses 1 USDT = 1 USD (stablecoin assumption). Configurable if you want CoinGecko live rate.

## Anti-fraud / security

- USDT wallet addresses validated via checksum before generating link
- Stripe payment links use signed URLs (expire after due date + 7 days)
- PDF metadata stripped of system info (no leaked path/username)
- Optional: digital signature via OpenSSL if `SIGN=1` in .env (some clients require this)

## Real-world example

Used for the Legion / DevinIT project ($10/h hourly retainer):

```bash
$ python scripts/invoice.py --client "Denis Milko" --hours 14.5 --rate 10 --method wise --due 14d

Invoice INV-2026-042 generated:
  PDF: D:/ObsidianVault/Invoices/2026-05-02 - Denis Milko - INV-2026-042.pdf
  Amount: $145.00 USD
  Method: Wise (paymentlink: https://wise.com/pay/r/...)
  Due: 2026-05-16

Send via TG to @DevinITLab? [y/N]
```

## What this is NOT

- Not accounting software (use Wave/Bonsai/Anara for full books)
- Not a contract generator (separate skill or use Bonsai)
- Not a tax advisor (always verify with local accountant)

## License

Paid pack — single-user commercial license. PDF templates customizable. Lifetime updates.
