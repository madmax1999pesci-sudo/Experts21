---
name: site-evaluation
description: Weighted scorecard to evaluate and compare Miami café sites and neighborhoods (traffic, demographics, competition, access, rent, flood risk, zoning, 2nd-gen space). Use for neighborhood choice or comparing specific addresses.
---

# Site evaluation scorecard

Score each criterion 1–5, multiply by its weight and sum. Compare 3–5 sites side by side.

| Criterion | Weight | What a 5 looks like | Data sources |
|---|---|---|---|
| Morning foot and vehicle traffic | 15% | Busy commute path, office or transit node, visible corner | Placer.ai/CoStar if available; hand counts 7–10am on weekdays and weekends |
| Target customer density | 15% | Many target segments within 0.5 mi (residents + daytime) | Census ACS, Miami DDA, campus data |
| Competitive intensity | 10% | Demand but no strong specialty café within 0.25 mi | `competitor-teardown` |
| Occupancy cost vs expected sales | 15% | All-in rent ≤ 10–12% of projected revenue | Listings, broker; `financial-modeler` |
| Access and parking | 10% | Parking or a pickup lane, walk-up window possible, shade | Site visit |
| Visibility and signage | 5% | Corner, frontage, signage allowed | Site visit, landlord |
| Space fit | 10% | 900–1,500 sq ft, **second-generation** food space (grease trap, plumbing, power) | Listing, inspection |
| Zoning and permits | 5% | Café use allowed by right; outdoor seating permissible | Miami 21 / municipal code; `permits-licensing-specialist` |
| Flood and storm risk | 10% | FEMA zone X, not ground-floor in AE/VE, no flood history | FEMA Flood Map Service Center, Miami-Dade flood maps |
| Seasonality exposure | 5% | Year-round resident and office demand | `market-analyst` |

## Neighborhood notes (Dec 2026, verify)
- **Wynwood:** high tourist and event traffic; rent $60–100+; volatile foot traffic; crowded with specialty.
- **Brickell/Downtown:** dense professionals; $68–70+; strong weekday mornings; parking hard.
- **Coral Gables/Coconut Grove:** affluent and established; tightest vacancy; $85–100+ in the Grove.
- **Miami Beach:** tourists; resort taxes; new entrants (Black Sheep).
- **Emerging / underserved (to validate):** Little River, Little Haiti, North Miami, Miami Shores,
  Doral, Kendall, Westchester, Hialeah. Lower rent, fewer specialty competitors, more Cuban-coffee competition.

## Red flags
Lease rates that need >350 transactions/day to break even · no grease trap and the landlord won't
fund one · AE/VE flood zone at grade · use not permitted or needs a variance · no parking and no
pedestrian flow.
