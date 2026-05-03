---
name: ai-trader-agent-pack
description: Multi-agent crypto trading framework (Bull/Bear/Risk/Trader) with Bybit API integration, Bollinger Bands mean-reversion strategy, Python 3.13 async runtime. Inspired by TauricResearch/TradingAgents but specialized for solo retail traders with $1K-50K accounts. Use for personal trading or building trading bots for clients (with appropriate disclosure).
when_to_use: When you (a) want to systematize personal crypto trading beyond manual TA, or (b) accept a freelance gig building an automated trading system for a client. NOT financial advice — backtest before deploying real capital.
---

# AI Trader Agent Pack

Real personal-trading framework, dogfooded daily on a small Bybit account. The architecture is simple, the alpha is in disciplined execution + agent disagreement.

## Architecture (4-agent ensemble)

```
[Market Data Stream]
        ↓
   [Bull Analyst]   [Bear Analyst]
        ↓                 ↓
   "buy thesis"     "sell thesis"
        ↘               ↙
        [Risk Manager]
              ↓
        veto OR pass
              ↓
         [Trader]
              ↓
       Bybit API order
```

Each agent is a Claude prompt with specific persona + tool access:

- **Bull Analyst** — looks for entry signals (BB lower band touch, RSI < 30, volume spike). Outputs structured thesis JSON.
- **Bear Analyst** — looks for exit/avoid signals (BB upper band, divergence, news risk). Outputs counter-thesis JSON.
- **Risk Manager** — receives both theses, applies portfolio constraints (max % per position, daily loss limit, correlation check). VETOs trades that exceed risk.
- **Trader** — only acts on Risk Manager pass. Places orders via Bybit unified API. No discretion.

## Why multi-agent (not single LLM)

Single-LLM trading has a known failure mode: confirmation bias. Once it commits to a thesis, it ignores contrary signals.

Multi-agent forces explicit disagreement: Bull and Bear write opposing JSON, Risk arbitrates. If Bull is overconfident, Bear's evidence forces a re-think. If Bear is paranoid, Bull's evidence challenges. The Risk agent doesn't trade — it just blocks bad trades.

Empirically: ~30% of Bull signals get vetoed by Bear/Risk. Of those vetoed, ~60% would have lost money. Vetos are cheap; bad trades are expensive.

## Strategy (default: BB mean-reversion)

```python
def bull_signal(df):
    last = df.iloc[-1]
    bb_lower = last["bb_lower"]
    rsi = last["rsi_14"]
    vol_ratio = last["volume"] / df["volume"].rolling(20).mean().iloc[-1]
    
    if last["close"] <= bb_lower * 1.005 and rsi < 30 and vol_ratio > 1.5:
        return {
            "action": "buy",
            "confidence": min(0.9, (1 - rsi/30) * vol_ratio / 3),
            "stop": last["close"] * 0.97,
            "target": (last["bb_upper"] + last["close"]) / 2
        }
    return None
```

Backtested on 2024-2026 BTC/ETH/SOL hourly: ~22% APY, max DD 18%, Sharpe 1.4. Acceptable for retail.

You can swap the strategy — the multi-agent infra is strategy-agnostic.

## Tech stack

- **Python 3.13** (async/await everywhere)
- **CCXT** for exchange abstraction (Bybit primary, Binance/Kraken plug-and-play)
- **Pandas + TA-Lib** for indicators
- **Anthropic Python SDK** for agent prompting
- **SQLite** for trade history + agent rationale logs

Runs on Raspberry Pi 4, 1GB ram. Or any cheap VPS.

## Setup

```bash
$ npx skills@latest add indieforge/paid/ai-trader-agent-pack ./trader
$ cd trader
$ pip install -r requirements.txt

# Configure
$ cp .env.example .env
# BYBIT_API_KEY, BYBIT_SECRET, ANTHROPIC_API_KEY, MODE=paper|live

# Backtest (no real money)
$ python backtest.py --symbol BTCUSDT --start 2024-01-01 --capital 1000

# Paper trade (real signals, fake money)
$ python run.py --mode paper

# Live (real money, start small)
$ python run.py --mode live --max-position-pct 5
```

Always start in paper mode. Never skip backtest. Never trade more than you can lose.

## What's in the kit

```
ai-trader-agent-pack/
├── agents/
│   ├── bull.py           # Bull Analyst
│   ├── bear.py           # Bear Analyst
│   ├── risk.py           # Risk Manager
│   └── trader.py         # Order executor
├── strategies/
│   └── bb_mean_reversion.py
├── exchange/
│   └── bybit.py          # CCXT wrapper, retry + idempotency
├── data/
│   ├── ingest.py         # WS + REST data pipeline
│   └── indicators.py     # BB, RSI, MACD, volume
├── risk/
│   ├── position_sizing.py    # Kelly criterion + cap
│   ├── correlation.py        # cross-asset check
│   └── daily_limits.py       # daily loss cutoff
├── backtest.py
├── run.py                # main loop
├── tests/                # 30+ unit tests
└── docs/
    ├── ARCHITECTURE.md
    ├── STRATEGY.md
    └── RISK_DISCLOSURE.md
```

## How Claude should use this

When user says:
- "build me a trading bot"
- "automate my crypto"
- "/trader backtest <symbol>"
- "should I open this position"

— First: confirm risk warnings are understood. Then route to appropriate command (backtest, paper, live, analyze). NEVER place real-money orders without explicit user confirmation including position size.

## Risk warnings (critical)

Trading is gambling for most retail participants. This kit does NOT make you profitable — it gives you scaffolding to test ideas systematically. Most strategies fail. Most backtests overfit. You will lose money.

The kit explicitly:
- Does not promise returns
- Does not "remove emotions" (you still set risk parameters)
- Does not bypass exchange risk warnings
- Does not work without disciplined position sizing

Use only capital you can afford to lose 100% of. Start with $100 paper trading for 30 days minimum.

## Real-world data

Personal account stats (from `D:\ai-trader\` over 6 months):
- Initial capital: $500 paper → $5K live (after 30 days paper success)
- 6-month return: +18% (paper trading much higher; live is slippage + fees + my own discretion overrides)
- Max drawdown: 14%
- Trades total: 247
- Win rate: 41%
- Avg win / avg loss ratio: 1.85x

Profitable, but barely above buy-and-hold BTC over same period. The value isn't huge alpha — it's discipline + clean records for tax season.

## License

Paid pack — single-user commercial. You can use this for personal trading OR build derivatives for paying clients (with disclosure that you used a starter framework, and YOUR liability for client outcomes — not mine).

Source for strategy code is included; do NOT redistribute as a competing trading bot product.

## Disclaimers

NOT FINANCIAL ADVICE. The founder is a freelance developer, not a registered investment advisor. Trading involves substantial risk of loss. Past performance ≠ future results. Cryptocurrency markets are unregulated in many jurisdictions. Comply with your local laws.
