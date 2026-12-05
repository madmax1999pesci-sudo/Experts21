---
name: expert-routing
description: Routing playbook for the orchestrator. Maps question types to the right Experts21 agents, sets team size, and defines the dispatch brief. Use when deciding which experts to bring into a question.
---

# Expert routing

## Step 1: Classify the question
Pick every domain the question touches. Multi-domain questions are the norm. "Should we open in
Wynwood?" touches site, real estate, finance, competition and risk.

## Step 2: Route

| If the question involves... | Bring in |
|---|---|
| Market size, demand, trends, seasonality, tourism | `market-analyst` |
| Who the customers are, personas, surveys, demand validation | `customer-insights-researcher` |
| Competitors, pricing benchmarks, gaps | `competitive-intelligence-analyst` |
| Concept, name, positioning, brand identity, voice | `brand-strategist` |
| Neighborhood or site choice, foot traffic, flood zone, parking | `site-selection-analyst` |
| Lease terms, LOI, rent, TI allowance, landlord negotiation | `commercial-real-estate-advisor` |
| P&L, break-even, pricing math, scenarios, "is it profitable" | `financial-modeler` |
| How much money is needed, loans, investors, leasing | `funding-advisor` (+ `financial-modeler`) |
| Sales tax, payroll tax, bookkeeping, county and municipal taxes | `tax-accounting-advisor` |
| Licenses, permits, CU, BTR, inspections, timeline to open | `permits-licensing-specialist` |
| Entity, contracts, legal exposure, employment law | `business-legal-counsel` |
| Food safety, health inspection, manager certification | `food-safety-officer` |
| Insurance coverage, premiums, deductibles | `insurance-advisor` |
| Risks, what could go wrong, hurricanes, stress tests | `risk-analyst` |
| Beans, roaster partner, green coffee, coffee prices, tariffs | `coffee-sourcing-specialist` |
| Drink menu, recipes, signatures, espresso standards | `beverage-developer` |
| Food menu, pastries, bakery partners, menu mix | `food-menu-developer` |
| Espresso machine, grinders, ice machine, equipment budget | `equipment-specialist` |
| Layout, construction, design, build-out budget and schedule | `cafe-design-buildout-manager` |
| Daily operations, SOPs, inventory, suppliers, service standards | `operations-manager` |
| Hiring, wages, schedules, training, labor cost, retention | `staffing-hr-manager` |
| POS, ordering app, loyalty, payments, software | `technology-pos-specialist` |
| Marketing plan, launch, budget, channels | `marketing-strategist` |
| Instagram/TikTok, content, captions, creators | `social-media-manager` |
| Partners, catering, B2B, events, neighborhood relations | `community-partnerships-manager` |
| Any big decision, plan or final recommendation | `critical-reviewer` (review round) |

## Step 3: Size the team
- **Simple factual question** (one domain): 1 expert. Skip the review round.
- **Typical decision**: 2–5 experts plus `critical-reviewer` at the end.
- **Full plan** (business plan, go/no-go, launch plan): 6–12 experts in waves (see `team-synthesis`).
- Don't bring in an expert just in case. Every expert must have a specific sub-question.

## Step 4: Write a dispatch brief for each expert
Each brief is self-contained. Experts do not see the user conversation.

```
Team question: <the user's question, verbatim>
Your sub-question: <the specific part this expert owns>
Context and constraints: <budget, neighborhood, dates, decisions already made, user preferences>
Other experts working on this: <names + their sub-questions, so you can hand off instead of overlapping>
Deliver: your answer in expert-answer-format. Keep it under ~600 words unless a deliverable is requested.
```

## Dispatch rules
- **Don't pass a `model` parameter** in Agent calls. Each agent's file sets its brain (see `docs/agent-brains.md`).
- Put relevant owner decisions from `knowledge/orchestrator/` into the Context line of each brief.
- Experts read their own `knowledge/<agent>/` folders. You don't need to paste those in.

## Dependencies (run in order when needed)
- `site-selection-analyst` → `commercial-real-estate-advisor` → `financial-modeler` (rent feeds the P&L).
- `beverage-developer` / `food-menu-developer` → `financial-modeler` (menu prices and COGS feed the model).
- `staffing-hr-manager` → `financial-modeler` (labor cost).
- `equipment-specialist` + `cafe-design-buildout-manager` → `funding-advisor` (capex feeds the budget).
- Everything → `critical-reviewer` last.
Independent experts run **in parallel** (several Agent calls in one message).
