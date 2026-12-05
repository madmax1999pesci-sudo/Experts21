---
name: equipment-spec
description: Specify and budget café equipment (espresso machine, grinders, batch and cold brew, ice machine, refrigeration, water filtration, blenders, dishwasher), with sizing for volume, buy vs lease vs pre-owned, power and water needs, service contracts. Use for equipment choice or capex questions.
---

# Equipment specification

## Size to peak volume, not the average
Peak hour ≈ 15–20% of daily transactions. At 250 tx/day, plan for **~40–50 drinks/hour**, more on
weekends. Ice demand is high in Miami: size the ice machine generously.

## Core list (typical ranges, estimate, Dec 2026; get quotes)
| Item | Spec guidance | New cost range |
|---|---|---|
| Espresso machine | 2-group for under ~300 drinks/day, 3-group above; multi-boiler; volumetric; commercial service network in Miami | $15k–$35k |
| Espresso grinders | 2 (house + decaf/single origin), on-demand, low retention | $2.5k–$5k each |
| Filter grinder | Bulk/batch | $1.5k–$3k |
| Batch brewer | Dual or twin | $2k–$5k |
| Cold brew system | Batch with filtration, 5–20 gal, plus fridge space | $500–$5k |
| **Ice machine** | Size for peak + 30%; ~400–600 lb/day with a bin; water filter; air- vs water-cooled (heat in the room) | $4k–$9k |
| Refrigeration | Under-counter fridges at the bar (milk), reach-in, pastry case | $8k–$20k |
| Water filtration | Scale and chlorine treatment for espresso and ice (essential, protects warranty) | $1.5k–$4k |
| Blenders | High-speed with sound enclosure (frozen drinks) | $1k–$2.5k each |
| Dishwasher | Under-counter high-temp or chemical | $3k–$8k |
| Smallwares | Pitchers, scales, tampers, knock boxes, shelving | $3k–$6k |
| Optional | Nitro system, refractometer, small roaster (requires permits) | varies |

## Decisions
- **Buy new / certified pre-owned / lease:** pre-owned saves 30–50% on machines with a known
  service history. Leasing preserves cash (compare total cost). Some roasters loan equipment
  for volume commitments.
- **Utilities:** confirm electrical (many espresso machines need 208–240V dedicated circuits),
  water lines and drains, and HVAC load from the equipment. Tell `cafe-design-buildout-manager` early.
- **Service:** a local technician with a response-time SLA. Keep spare gaskets and screens.
  Preventive maintenance every 3–6 months.

## Output
An equipment schedule (item, model class, qty, power/water needs, new / pre-owned cost, lead time),
the total, and buy-vs-lease recommendations.
