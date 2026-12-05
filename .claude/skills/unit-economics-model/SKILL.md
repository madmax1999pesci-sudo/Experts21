---
name: unit-economics-model
description: Monthly P&L, break-even and scenario model for the Miami café, with a runnable Python calculator preset to the team base case. Use for profitability, break-even, pricing impact, rent or labor sensitivity questions.
allowed-tools: Bash(python3 "${CLAUDE_SKILL_DIR}/scripts/pnl_model.py" *)
---

# Unit economics model

## Calculator
Run the bundled model (Python 3 standard library only):

```bash
python3 "${CLAUDE_SKILL_DIR}/scripts/pnl_model.py"                  # base case (docs/05)
python3 "${CLAUDE_SKILL_DIR}/scripts/pnl_model.py" --tx 300 --ticket 8.25 --rent 9500
python3 "${CLAUDE_SKILL_DIR}/scripts/pnl_model.py" --sensitivity     # tx/day × ticket grid
python3 "${CLAUDE_SKILL_DIR}/scripts/pnl_model.py" --help
```

Inputs (defaults = team base case from `docs/05-operating-costs.md`):
`--tx` 250 transactions/day · `--ticket` $7.50 · `--days` 30 · `--cogs` 0.30 · `--card` 0.03 ·
`--labor` 19500/month · `--rent` 8000 (all-in NNN) · `--utilities` 1500 · `--insurance` 1200 ·
`--marketing` 1500 · `--software` 600 · `--repairs` 800 · `--supplies` 900 · `--admin` 500 ·
`--debt` 0 (monthly loan payment, shown below operating profit).

It prints the P&L with % of revenue, operating profit, profit after debt service, break-even
revenue and transactions/day, and prime cost %.

## Benchmarks to judge results
COGS 28–32% · labor 25–32% · prime cost ≤ 60% · occupancy ≤ 10–12% (Miami often 14%+) ·
operating margin 10–20% good, 5–10% thin · average ticket $7–$10+.

## Rules
- Always state the inputs you changed and why (Sourced / Estimate / Assumption).
- Show **low / base / high** scenarios. Never a single point.
- Labor isn't fully fixed: when you raise volume a lot (> +25%), raise `--labor` too
  (about +$1,000/month per extra 25 transactions/day at peak, estimate).
- Year 1 ramp-up: assume months 1–3 at ~60–70% of steady-state volume.
- Annual view = monthly × 12, with a summer dip (−15–25% Jun–Sep) for tourist-heavy sites.
