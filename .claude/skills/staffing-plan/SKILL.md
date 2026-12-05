---
name: staffing-plan
description: Build the café staffing plan (org chart, roles, schedule by daypart, labor hours, labor cost % with Florida $15 minimum wage and tip credit, peak coverage, owner role). Use for headcount, scheduling or labor-cost questions.
---

# Staffing plan

Base reference: `docs/07-staffing.md` (GM + 2 shift leads + 5–7 baristas + 1–2 support, labor
≈ $18–21k/month ≈ 33–37% of $56k revenue: above the 25–32% benchmark).

## Build it from the demand curve
1. Hours open (e.g. 7am–6pm, 7 days = 77 hours/week).
2. Transactions by hour (POS data, or assume peak 7–10am ≈ 45% of the weekday; weekend brunch peak).
3. Coverage rule of thumb: about 1 barista per 25–35 drinks/hour at peak, minimum 2 on the floor
   at all times (safety, breaks, food-manager rule if 4+ handle food).
4. Add open and close setup (30–60 min each), prep, deliveries, and training hours.
5. Labor hours × wage + payroll taxes (~10%) + workers' comp → monthly cost.
   Compare with revenue (`unit-economics-model`).

## Pay assumptions (Dec 2026, see `employment-compliance-florida`)
Minimum $15.00 · tipped cash wage $11.98 (tip credit $3.02, with notice and records) ·
market barista $16–18 + tips · shift lead $18–21 · GM $55–70k salary (estimates).
Tip credit decision: lowers labor % but adds compliance burden and can hurt recruiting. Model both.

## Output
| Role | # | Hours/week | Rate | Monthly cost |
Plus a weekly schedule grid (days × dayparts, people per slot), labor % at low/base/high volume,
and levers: owner shifts, split shifts, cross-training, scheduling software, tip-credit choice.
