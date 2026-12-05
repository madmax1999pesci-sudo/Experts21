#!/usr/bin/env python3
"""Recipe cost and suggested price calculator for the Experts21 Miami cafe.

Unit costs are planning estimates (Dec 2026); override with flags.
Standard library only.
"""
import argparse
import math

CUPS = {"none": 0.0, "demi": 0.06, "hot8": 0.18, "hot12": 0.22, "hot16": 0.26,
        "cold16": 0.20, "cold20": 0.24, "colada": 0.30}

# ingredient amounts per serving
ITEMS = {
    "espresso_double":  dict(espresso_g=18, cup="demi"),
    "cafecito":         dict(espresso_g=9, sugar_g=8, cup="demi"),
    "cortadito":        dict(espresso_g=18, milk_oz=2, sugar_g=8, cup="hot8"),
    "colada_4_shots":   dict(espresso_g=36, sugar_g=25, cup="colada"),
    "cafe_con_leche_12": dict(espresso_g=18, milk_oz=9, cup="hot12"),
    "latte_12":         dict(espresso_g=18, milk_oz=9, cup="hot12"),
    "latte_16":         dict(espresso_g=18, milk_oz=12, cup="hot16"),
    "iced_latte_16":    dict(espresso_g=18, milk_oz=9, ice=1, cup="cold16"),
    "iced_oat_latte_16": dict(espresso_g=18, oat_oz=9, ice=1, cup="cold16"),
    "guava_cold_foam_cold_brew_16": dict(coldbrew_g=40, milk_oz=2, syrup_oz=1, ice=1, cup="cold16"),
    "cold_brew_16":     dict(coldbrew_g=40, ice=1, cup="cold16"),
    "cold_brew_20":     dict(coldbrew_g=50, ice=1, cup="cold20"),
    "pour_over_12":     dict(filter_g=22, cup="hot12"),
    "iced_matcha_latte_16": dict(matcha_g=4, milk_oz=10, syrup_oz=0.5, ice=1, cup="cold16"),
}


def unit_costs(a):
    return {
        "espresso_g": a.coffee_lb / 453.6,
        "coldbrew_g": a.coffee_lb / 453.6,
        "filter_g": a.single_origin_lb / 453.6,
        "milk_oz": a.milk_gal / 128,
        "oat_oz": a.oat_carton / 64,
        "syrup_oz": a.syrup_oz,
        "sugar_g": 0.002,
        "matcha_g": a.matcha_g,
        "ice": a.ice,
    }


def cost(recipe, uc):
    lines = []
    total = 0.0
    for k, v in recipe.items():
        if k == "cup":
            c = CUPS[v]
            lines.append((f"cup+lid ({v})", c))
        else:
            c = uc[k] * v
            lines.append((f"{k} x {v:g}", c))
        total += c
    return total, lines


def price_for(total, target):
    raw = total / target
    return math.ceil(raw * 4) / 4  # round up to the next $0.25


def parse_custom(s):
    out = {}
    for part in s.split(","):
        k, v = part.split("=")
        k = k.strip()
        out[k] = v.strip() if k == "cup" else float(v)
    return out


def main(argv=None):
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--item", help="built-in item name (see --list)")
    p.add_argument("--all", action="store_true", help="cost every built-in item")
    p.add_argument("--list", action="store_true", help="list items and unit costs")
    p.add_argument("--custom", help='recipe like "espresso_g=18,milk_oz=10,syrup_oz=1,ice=1,cup=cold16"')
    p.add_argument("--price", type=float, help="actual menu price (pre-tax) to evaluate cost %%")
    p.add_argument("--target", type=float, default=0.25, help="target cost fraction (default 0.25)")
    p.add_argument("--coffee-lb", type=float, default=15.0, help="house roasted coffee $/lb (default 15)")
    p.add_argument("--single-origin-lb", type=float, default=20.0, help="filter coffee $/lb (default 20)")
    p.add_argument("--milk-gal", type=float, default=5.0, help="whole milk $/gal (default 5.00)")
    p.add_argument("--oat-carton", type=float, default=4.50, help="oat milk $ per 64 oz carton (default 4.50)")
    p.add_argument("--syrup-oz", type=float, default=0.25, help="syrup/sauce $/oz (default 0.25)")
    p.add_argument("--matcha-g", type=float, default=0.30, help="ceremonial/culinary matcha $/g (default 0.30)")
    p.add_argument("--ice", type=float, default=0.03, help="ice $ per cup (default 0.03)")
    a = p.parse_args(argv)
    uc = unit_costs(a)

    if a.list:
        print("Items:", ", ".join(ITEMS))
        print("Cups:", ", ".join(f"{k}=${v:.2f}" for k, v in CUPS.items()))
        print("Unit costs:", ", ".join(f"{k}=${v:.4f}" for k, v in uc.items()))
        return

    todo = []
    if a.all:
        todo = list(ITEMS.items())
    if a.item:
        todo.append((a.item, ITEMS[a.item]))
    if a.custom:
        todo.append(("custom", parse_custom(a.custom)))
    if not todo:
        p.error("give --item, --all, --custom or --list")

    if len(todo) > 1:
        print(f"{'item':32s} {'cost':>7s} {'price@' + format(a.target, '.0%'):>10s}")
        for name, r in todo:
            t, _ = cost(r, uc)
            print(f"{name:32s} ${t:6.2f} ${price_for(t, a.target):8.2f}")
        return

    name, r = todo[0]
    t, lines = cost(r, uc)
    print(f"{name}")
    for label, c in lines:
        print(f"  {label:28s} ${c:6.3f}")
    print(f"  {'TOTAL':28s} ${t:6.2f}")
    print(f"Suggested price at {a.target:.0%} cost: ${price_for(t, a.target):.2f} (pre-tax)")
    if a.price:
        print(f"At ${a.price:.2f}: cost {t / a.price:.1%}, gross profit ${a.price - t:.2f}")


if __name__ == "__main__":
    main()
