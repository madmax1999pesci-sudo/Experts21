#!/usr/bin/env python3
"""Monthly P&L and break-even model for the Experts21 Miami café.

Defaults reproduce the base case in docs/05-operating-costs.md
(250 tx/day x $7.50 x 30 days = $56,250/month -> ~$3,150 operating profit).
Standard library only.
"""
import argparse

FIXED_LINES = [
    ("labor", "Labor (crew + GM + payroll taxes)"),
    ("rent", "Occupancy (base rent + NNN)"),
    ("utilities", "Utilities"),
    ("insurance", "Insurance"),
    ("marketing", "Marketing"),
    ("software", "Software / POS / music"),
    ("repairs", "Repairs & maintenance"),
    ("supplies", "Supplies / cleaning / misc"),
    ("admin", "Accounting & legal"),
]


def parse_args(argv=None):
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("--tx", type=float, default=250, help="transactions per day (default 250)")
    p.add_argument("--ticket", type=float, default=7.50, help="average ticket $ (default 7.50)")
    p.add_argument("--days", type=float, default=30, help="open days per month (default 30)")
    p.add_argument("--cogs", type=float, default=0.30, help="COGS as fraction of revenue (default 0.30)")
    p.add_argument("--card", type=float, default=0.03, help="card fees as fraction of revenue (default 0.03)")
    p.add_argument("--labor", type=float, default=19500)
    p.add_argument("--rent", type=float, default=8000)
    p.add_argument("--utilities", type=float, default=1500)
    p.add_argument("--insurance", type=float, default=1200)
    p.add_argument("--marketing", type=float, default=1500)
    p.add_argument("--software", type=float, default=600)
    p.add_argument("--repairs", type=float, default=800)
    p.add_argument("--supplies", type=float, default=900)
    p.add_argument("--admin", type=float, default=500)
    p.add_argument("--debt", type=float, default=0, help="monthly debt service $ (default 0)")
    p.add_argument("--sensitivity", action="store_true", help="print tx/day x ticket operating-margin grid")
    return p.parse_args(argv)


def model(a):
    revenue = a.tx * a.ticket * a.days
    cogs = revenue * a.cogs
    card = revenue * a.card
    fixed = {k: getattr(a, k) for k, _ in FIXED_LINES}
    total_fixed = sum(fixed.values())
    op_profit = revenue - cogs - card - total_fixed
    contrib = 1 - a.cogs - a.card
    be_rev = total_fixed / contrib if contrib > 0 else float("inf")
    be_tx = be_rev / (a.ticket * a.days) if a.ticket and a.days else float("inf")
    be_rev_debt = (total_fixed + a.debt) / contrib if contrib > 0 else float("inf")
    return {
        "revenue": revenue, "cogs": cogs, "card": card, "fixed": fixed,
        "total_fixed": total_fixed, "op_profit": op_profit,
        "after_debt": op_profit - a.debt, "be_rev": be_rev, "be_tx": be_tx,
        "be_tx_debt": be_rev_debt / (a.ticket * a.days),
        "prime": (cogs + a.labor) / revenue if revenue else 0,
        "occupancy": a.rent / revenue if revenue else 0,
    }


def pct(x, rev):
    return f"{(x / rev * 100):5.1f}%" if rev else "   n/a"


def report(a, r):
    rev = r["revenue"]
    print(f"Inputs: {a.tx:g} tx/day x ${a.ticket:.2f} x {a.days:g} days | COGS {a.cogs:.0%} | card {a.card:.0%}")
    print(f"{'Line':40s} {'$/month':>12s} {'% rev':>7s}")
    print("-" * 61)
    print(f"{'Revenue':40s} {rev:12,.0f} {pct(rev, rev)}")
    print(f"{'COGS':40s} {r['cogs']:12,.0f} {pct(r['cogs'], rev)}")
    print(f"{'Card processing':40s} {r['card']:12,.0f} {pct(r['card'], rev)}")
    for k, label in FIXED_LINES:
        print(f"{label:40s} {r['fixed'][k]:12,.0f} {pct(r['fixed'][k], rev)}")
    print("-" * 61)
    print(f"{'Operating profit':40s} {r['op_profit']:12,.0f} {pct(r['op_profit'], rev)}")
    if a.debt:
        print(f"{'Debt service':40s} {a.debt:12,.0f} {pct(a.debt, rev)}")
        print(f"{'Profit after debt service':40s} {r['after_debt']:12,.0f} {pct(r['after_debt'], rev)}")
    print()
    print(f"Prime cost (COGS + labor): {r['prime']:.1%}   Occupancy: {r['occupancy']:.1%}")
    print(f"Break-even revenue: ${r['be_rev']:,.0f}/month  = {r['be_tx']:.0f} tx/day at ${a.ticket:.2f}")
    if a.debt:
        print(f"Break-even incl. debt service: {r['be_tx_debt']:.0f} tx/day")
    print(f"Annualized: revenue ${rev * 12:,.0f}, operating profit ${r['op_profit'] * 12:,.0f}")


def sensitivity(a):
    txs = [150, 200, 250, 300, 350, 400]
    tickets = [6.50, 7.00, 7.50, 8.00, 8.50, 9.00]
    print("\nOperating margin by tx/day (rows) x average ticket (cols); fixed costs held constant")
    print(f"{'tx/day':>7s} " + " ".join(f"${t:>6.2f}" for t in tickets))
    for tx in txs:
        cells = []
        for t in tickets:
            a2 = argparse.Namespace(**vars(a)); a2.tx = tx; a2.ticket = t
            r = model(a2)
            cells.append(f"{r['op_profit'] / r['revenue'] * 100:6.1f}%")
        print(f"{tx:7d} " + " ".join(cells))


def main(argv=None):
    a = parse_args(argv)
    r = model(a)
    report(a, r)
    if a.sensitivity:
        sensitivity(a)


if __name__ == "__main__":
    main()
