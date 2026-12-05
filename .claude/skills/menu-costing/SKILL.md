---
name: menu-costing
description: Recipe-level cost and pricing calculator for drinks and food (ingredient cost per serving, cup and packaging, target cost %, suggested price), with a runnable Python script and default Miami cost assumptions. Use when costing or pricing any menu item.
allowed-tools: Bash(python3 "${CLAUDE_SKILL_DIR}/scripts/drink_cost.py" *)
---

# Menu costing

## Calculator
```bash
python3 "${CLAUDE_SKILL_DIR}/scripts/drink_cost.py" --list                 # built-in items, default costs
python3 "${CLAUDE_SKILL_DIR}/scripts/drink_cost.py" --item iced_latte_16
python3 "${CLAUDE_SKILL_DIR}/scripts/drink_cost.py" --all --target 0.25    # all items at 25% target cost
python3 "${CLAUDE_SKILL_DIR}/scripts/drink_cost.py" --custom "espresso_g=18,milk_oz=10,syrup_oz=1,cup=cold16" --price 7.25
python3 "${CLAUDE_SKILL_DIR}/scripts/drink_cost.py" --coffee-lb 16 --milk-gal 5.5 --all   # change unit costs
```

Default unit costs are **estimates (Dec 2026)**: coffee $15/lb roasted, whole milk $5/gal,
oat milk $4.50 per 64 oz carton, syrup $0.25/oz, cups and lids hot12 $0.22 / hot16 $0.26 /
cold16 $0.20 / cold20 $0.24, ice $0.03/cup. Replace them with supplier quotes.

## Pricing rules
- **Target beverage cost 20–28%** of the pre-tax price. Blended COGS including food ≈ 28–32%.
- Prices are pre-tax. Florida 7% sales tax is added on top (unless prices are posted tax-included;
  decide this explicitly).
- Price endings and the ladder: keep size steps of $0.50–$1.00. Charge add-ons (alt milk,
  extra shot, cold foam) at $0.75–$1.25. They are high margin.
- **Cafecito anchor:** consider a specialty cortadito or colada at an accessible price ($3–$4.50)
  even at a lower margin, as a traffic driver.
- Recheck costs when coffee, dairy or cup prices move more than 10%.
