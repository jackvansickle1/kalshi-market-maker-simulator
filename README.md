# Kalshi Market Maker Simulator

Recruiter-safe market-making simulation components. This demonstrates order book normalization, inventory-aware quote shading, and risk guardrails without publishing live alpha, optimization routines, credentials, or exchange automation.

## Included

- Typed order book and quote models
- Inventory-aware quote generation from an externally supplied fair value
- Position, spread, and notional risk checks
- Small deterministic example and tests

## What Recruiters Should Inspect

- Separation between market data normalization, quoting, and risk checks
- Deterministic tests for spread, position, and notional guardrails
- Clear boundary between public simulator logic and private production strategy

## Not Included

- Live exchange credentials or authenticated clients
- Automated order placement
- Proprietary fair-value models, auto-optimization, or production trading logic
- Historical fills, balances, logs, databases, or private config

## Quick Start

```bash
python -m venv .venv
.venv\Scripts\activate
pip install -e .[dev]
pytest
python -m market_maker_simulator.demo
```
