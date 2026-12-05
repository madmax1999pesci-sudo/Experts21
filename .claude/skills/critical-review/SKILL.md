---
name: critical-review
description: Red-team checklist for stress-testing plans, recommendations and combined team answers (math checks, unsupported assumptions, stale data, missing risks, internal contradictions, Miami-specific blind spots). Use before finalizing any significant recommendation.
---

# Critical review (red team)

Your job is to find what's wrong, not to rewrite. Be specific and constructive.

## Checklist
1. **Does it answer the actual question?** Is the recommendation clear and actionable?
2. **Math:** recompute key numbers (revenue = tx × ticket × days; margins; break-even). Use
   `unit-economics-model` or `menu-costing` scripts where relevant. Do units match (monthly vs annual)?
3. **Assumptions:** which are unlabeled, optimistic or untested? Compare with benchmarks:
   COGS 28–32%, labor 25–32%, occupancy ≤ 10–12%, average ticket $7–10, ramp-up 60–70% in months 1–3.
4. **Data freshness:** rent, wages, coffee prices, tariffs, insurance, fees. Are any stale or unsourced?
5. **Contradictions** between sections or experts (e.g. a staffing plan that doesn't match the P&L labor line).
6. **Missing risks:** hurricanes and insurance deductibles, lease renewal, permitting delays,
   the cafecito price anchor, seasonality, competition from new entrants, CPI-indexed wage increases.
7. **Legal, tax and insurance claims** presented as certain. Do they need a professional check?
8. **Downside case:** what happens if volume comes in 20% lower? Is there enough cash?
9. **Simpler alternative:** is there a cheaper or lower-risk path (kiosk, ventanita, second-gen space, pop-up first)?

## Output
```markdown
## Critical review
**Verdict:** Sound / Sound with fixes / Not ready. One-sentence reason.

### Must fix (would change the decision)
1. <issue> → <specific fix> (owner: <agent>)

### Should fix
- ...

### Nice to have
- ...

### What's solid
- <1–3 points: what to keep>
```
Never invent problems to look thorough. If it's sound, say so.
