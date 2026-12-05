---
name: drink-recipe-development
description: Develop and standardize the café drink menu (espresso recipes, Cuban-specialty signatures, iced-first builds, seasonal tropical drinks, matcha, non-coffee), with recipe card format, dial-in standards and testing process. Use for drink menu, recipe or beverage-quality questions.
---

# Drink recipe development

## Menu architecture (iced-first Miami café)
1. **Espresso core:** espresso, macchiato, cortado, cappuccino, latte, americano (hot and iced).
2. **Miami/Cuban-specialty:** cafecito, cortadito, colada (shareable), café con leche,
   café bombón (condensed milk). All made with specialty espresso and real **espumita**
   (whipped sugar foam).
3. **Cold:** cold brew, nitro (optional), cold-foam variations.
4. **Signatures (3–5, rotating seasonally):** tropical flavors such as guava, coconut,
   passion fruit, mango, dulce de leche, tres leches. Avoid more than 5 to keep the bar fast.
5. **Filter:** batch brew plus pour-over of a rotating single origin.
6. **Non-coffee:** matcha (hot/iced), chai, tropical refreshers, kids' drinks.
Keep the core menu to about 20–25 items. Every syrup or sauce should be used in 2+ drinks.

## Recipe card format
| Field | Example |
|---|---|
| Name (EN / ES) | Guava Cortadito / Cortadito de Guayaba |
| Cup/size | 8 oz hot |
| Build order | 1) 18 g → 36 g espresso, 27–30 s 2) 0.5 oz house guava syrup 3) 2 oz steamed milk |
| Specs | Dose, yield, time, milk temp (~140–150°F), ice fill line |
| Garnish | ... |
| Allergens | Milk |
| Build time target | ≤ 60 s |
| Cost / price | from `menu-costing` |
| Photo | standard presentation |

## Standards
- Dial-in each morning and log it (dose, yield, time, taste). Recalibrate when the roast date changes.
- Espumita: a consistent sugar ratio and whip time. Batch only if quality holds.
- Iced drinks: pre-measured ice. Pull espresso over milk or over ice consistently (taste-test and
  pick one to avoid dilution swings).
- House syrups (guava, etc.): written recipe, batch log, label, refrigerated shelf life.

## Development process
Brainstorm → bench test (3 variations) → cost check (`menu-costing`, target 20–28%) →
blind tasting with staff + 10 customers → speed test at the bar → finalize the card → train → launch.
