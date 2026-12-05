---
name: market-sizing
description: Method for sizing the coffee market around a Miami café (TAM/SAM/SOM, trade-area demand, capture rate) and sanity-checking revenue targets. Use for market size, demand or revenue-potential questions.
---

# Market sizing for a single café

## Top-down (context only)
- Florida coffee & snack shops: about $3.7B (IBISWorld 2026). Miami-Dade is about 13% of
  Florida's population. Scaling by population gives a rough county figure. Label it **Estimate**.

## Bottom-up trade-area demand (preferred for one store)
1. **Define the trade area:** walking shop ~0.25–0.5 mi; drive/pickup shop ~1–3 mi or a
   5–10 minute drive. Include daytime population (offices, campuses) as well as residents.
2. **Count people** by segment (residents 18+, daytime workers, students, visitors). Sources:
   Census ACS block groups, Miami DDA reports, university enrollment, hotel room counts.
3. **Coffee-shop visits per person:** use NCA out-of-home and specialty shares (47% past-day
   specialty, national) × frequency assumptions by segment (e.g. professionals 3×/week,
   residents 1×/week, tourists 1–2× per stay). Label these **Assumptions**.
4. **Specialty share** of those visits (vs Cuban ventanitas, Starbucks/Dunkin').
5. **Fair share** = specialty visits ÷ number of specialty cafés in the area (weighted by
   quality and convenience). Then adjust ±30% for your concept's strength.
6. **Convert to transactions/day** and compare with break-even (~195–230/day in the team model,
   `docs/05-operating-costs.md`).

## Output
- A table: segment → population → visits/week → specialty share → our capture → transactions/day.
- A low / base / high range, not a point estimate.
- The verdict: does the trade area plausibly support **≥ 250 transactions/day** (base case)?

## Sanity checks
- A strong single café rarely exceeds ~500–600 transactions/day. Higher numbers need a drive-thru
  or a transit hub.
- Seasonality: tourist-heavy areas drop sharply in summer; resident and office areas swing less.
