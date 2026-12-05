---
name: risk-register
description: Build and maintain a scored risk register for the Miami café (likelihood × impact, owner, mitigation, trigger/early-warning, residual risk) and run scenario stress tests. Use for "what could go wrong", risk prioritization or plan stress-testing.
---

# Risk register

Starting point: the 12 ranked risks in `docs/09-risks.md` (rent/lease, thin margins, hurricanes and
insurance, competition, cafecito price anchor, coffee prices and tariffs, permitting delays,
seasonality, heat and access, tax and compliance, key people, undercapitalization).

## Scoring
- **Likelihood** 1–5 (rare → almost certain within 3 years).
- **Impact** 1–5 (minor → business-ending). Express impact in $ or weeks of closure where possible.
- **Score = L × I.** 15–25 critical · 8–14 high · 4–7 medium · 1–3 low.

## Register columns
| ID | Risk | Category | L | I | Score | Early-warning trigger | Mitigation (before) | Response (if it happens) | Owner (role/agent) | Residual score |

## Stress tests (run with `unit-economics-model` / `financial-modeler`)
- Volume −20% (slow ramp or a new competitor next door).
- Rent +15% at renewal; or a 50% renewal increase (the Coconut Grove precedent).
- Minimum wage +4% a year from 2028 (CPI).
- Coffee and dairy cost +20% (futures or tariff spike).
- 3-week hurricane closure with a 72-hour business interruption waiting period and a 5% named-storm deductible.
- Permit delay of +3 months (rent paid, no revenue).
For each: monthly cash impact, months of runway consumed, and survival (Y/N) with the planned reserve.

## Rules
- Every critical or high risk needs a named owner and a concrete early-warning metric.
- Review monthly before opening, quarterly after.
- Don't list generic risks without Miami-specific evidence or numbers.
