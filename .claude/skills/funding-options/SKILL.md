---
name: funding-options
description: Compare funding sources for an independent Miami café (SBA 7(a)/504/microloans, equipment leasing, landlord TI, investors, friends and family, revenue-based financing) and build the capital stack and lender package. Use for financing and investor questions.
---

# Funding options (research; confirm current terms with lenders)

## Capital stack sources
| Source | Typical use | Notes |
|---|---|---|
| Owner equity | 10–30% of project | Lenders usually require owner injection (often ~10%+ for SBA) |
| SBA 7(a) loan | Working capital, buildout, equipment | Most common for cafés. Rates float over prime. Personal guarantee required. Check current SBA caps and rates at sba.gov |
| SBA 504 | Real estate or major fixed assets | Less relevant unless buying property |
| SBA Microloan | Up to $50k | Via intermediaries. Useful for equipment and inventory |
| Equipment leasing/financing | Espresso machine, grinders | Preserves cash. Compare total cost to the purchase price |
| Landlord TI allowance | Buildout | Often the cheapest money. See `lease-negotiation` |
| Friends and family / angel | Equity or convertible note | Put terms in writing, with an attorney |
| Revenue-based financing / MCA | Avoid for startup | Very expensive effective rates |
| Grants / local programs | Small amounts | Check Miami-Dade Strive305, Miami DDA, local CDFIs |

## Lender package checklist
Business plan with the `financial-modeler` P&L (3 scenarios, 3 years) · startup budget and uses of
funds · signed LOI or lease · owner résumé (coffee or F&B experience matters) · personal financial
statement and credit · collateral list · 2–3 years of personal tax returns.

## Debt capacity rule of thumb
Monthly debt service should stay **under ~50% of base-case operating profit**. The thin
base-case margin (~$3k/month in `docs/05`) means heavy debt is risky. Prefer more equity, a TI
allowance or a smaller format. Run `unit-economics-model` with `--debt`.

## Output
Recommended capital stack (sources, amounts, terms, monthly payment), the effect on break-even,
and the risks (personal guarantee exposure).
