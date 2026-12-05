---
name: inventory-management
description: Inventory and supplier management for a café (par levels, order cadence, FIFO, waste tracking, counts, COGS control, supplier list for Miami covering coffee, dairy, alt milks, bakery, paper goods, ice backup). Use for ordering, suppliers, waste or COGS-control questions.
---

# Inventory and supplier management

## Categories and cadence (typical)
| Category | Supplier type | Order cadence | Notes |
|---|---|---|---|
| Coffee | Roaster | 1–2×/week | Roast date ≤ 7 days on delivery |
| Dairy + alt milks | Dairy distributor / foodservice (e.g. broadline distributors, cash & carry) | 2–3×/week | Cold chain; check temperature on receipt |
| Pastry / food | Local licensed bakery | Daily | Par by weekday; track waste |
| Syrups, sauces, matcha, tea | Distributor | Weekly–biweekly | Shelf life once opened |
| Cups, lids, straws, bags | Paper supplier | Biweekly–monthly | Bulky: storage space. **Miami-Dade and city rules on plastic straws and polystyrene: check before buying** |
| Cleaning and chemicals | Distributor | Monthly | SDS sheets on site |
| Ice backup | Bagged-ice supplier | On call | For machine failure or peak days |

## Par levels
Par = (average daily use × days until next delivery) + safety stock (~20–30%). Set pars per
weekday. Review every 2 weeks with POS data.

## Counting and COGS
- **Weekly counts** of high-value items (coffee, milk, alt milk, pastry, cups). Full count monthly.
- COGS = beginning inventory + purchases − ending inventory. Compare with **theoretical COGS**
  (POS sales × recipe costs from `menu-costing`). A gap above 2–3 points means waste, theft,
  over-pouring or recipe drift.
- Waste log for pastries, milk and mistakes. Review weekly.

## Controls
FIFO and date labels · receiving check (count, temperature, quality) against the invoice ·
approved supplier list · two quotes for major categories each year · watch for price hikes
(coffee, dairy) and pass them through with `menu-costing`.
