# How to Talk to Your Experts

There are three ways to use the Experts21 team in Claude Code. The full roster is in
[expert-roster.md](expert-roster.md).

| You want... | Use | Example |
|---|---|---|
| One combined answer from several experts | `/ask-the-team` (runs the `orchestrator`) | `/ask-the-team Should we add beer and wine?` |
| An answer from one specific expert | `@agent-<name>`, or "Use the `<name>` subagent to..." | `@agent-financial-modeler What's break-even at a $8 ticket?` |
| To grow or change the team | The `team-architect` agent | "Use the team-architect to add a sustainability advisor" |

---

## 1. Ask the whole team

Start your message with `/ask-the-team`, followed by your question:

```
/ask-the-team <your question>
```

The `orchestrator` picks the experts and runs the independent ones in parallel. Then it runs
any follow-up work, such as rent feeding into the profit model, and has experts review each
other when they disagree. For bigger decisions it sends the draft to `critical-reviewer`. You
get **one combined answer**, with the experts consulted listed at the end.

Other ways to do the same thing:

- Plain language: `Use the orchestrator to figure out whether we can open by next October.`
- @-mention: `@agent-orchestrator What should our opening-week plan look like?`
- A whole session as the orchestrator: start Claude Code with `claude --agent orchestrator`,
  then ask normally.

**Tips for good team answers**
- Give the facts you already know: budget, neighborhood, size, dates, decisions already made.
  Experts can't ask you follow-up questions mid-run, so they state assumptions instead.
- Say what you want back: "a short recommendation", "a 1-page plan" or "a table".
- If you want a document saved, say so: "save it to `deliverables/…`". The orchestrator writes
  files only when asked.

---

## 2. Example prompts that bring several experts together

Each example lists the experts the orchestrator will **likely** bring in, based on its routing
table (`.claude/skills/expert-routing/SKILL.md`). It decides the final set at run time.

### Example 1: Choosing between two neighborhoods
```
/ask-the-team We have about $400k and want a ~1,200 sq ft café with seating. Compare Brickell
and Coral Gables. Which gives us a better shot at being profitable in year one? Include rent,
expected traffic, competition, permit differences and the main risks, and end with a clear
recommendation.
```
**Likely experts:** `site-selection-analyst`, `market-analyst`, `competitive-intelligence-analyst`,
`commercial-real-estate-advisor`, `financial-modeler`, `permits-licensing-specialist`
(City of Miami vs Coral Gables), `risk-analyst`, then `critical-reviewer`.
**Why it needs coordination:** rent and traffic from the site and real-estate experts feed the
financial model. The orchestrator runs those in order and then reconciles the numbers.

### Example 2: A Cuban-specialty signature menu that still makes money
```
/ask-the-team Design our opening drink and food menu around a "Miami-born specialty coffee"
concept: specialty cortaditos and coladas, iced-first, tropical seasonal signatures, and
pastelitos from a local bakery. Price every item, keep beverage cost under 28%, and tell me
how the menu changes our average ticket and break-even.
```
**Likely experts:** `beverage-developer`, `food-menu-developer`, `coffee-sourcing-specialist`,
`competitive-intelligence-analyst` (price benchmarks), `customer-insights-researcher`
(the cafecito price anchor), `financial-modeler`, and `permits-licensing-specialist`, because
the food scope decides whether the DBPR or FDACS license applies.
**Why it needs coordination:** recipe costs come from the menu-costing calculator, then flow into
the profit model. The food scope also affects licensing and equipment.

### Example 3: Getting from signed lease to opening day
```
/ask-the-team Assume we sign a lease on a second-generation café space in Wynwood on
March 1. Build a week-by-week plan to opening day: permits and inspections, buildout and
equipment, hiring and training, and the pre-opening marketing campaign. Flag the critical
path, the total cash needed before we open, and what could delay us. Save the plan to
deliverables/opening-plan.md.
```
**Likely experts:** `permits-licensing-specialist`, `cafe-design-buildout-manager`,
`equipment-specialist`, `staffing-hr-manager`, `marketing-strategist`, `food-safety-officer`,
`funding-advisor`, `risk-analyst`, then `critical-reviewer`.
**Why it needs coordination:** permit timing drives construction, which drives hiring and
the launch campaign. The orchestrator merges these timelines into one schedule and one cash plan.

### Example 4: Hurricane-season stress test
```
/ask-the-team It's our first August open. A hurricane is forecast to hit Miami in 5 days.
Walk us through what to do before, during and after, what our insurance will and won't
cover, and how much cash we need on hand to survive a 3-week closure.
```
**Likely experts:** `risk-analyst`, `insurance-advisor`, `operations-manager`,
`food-safety-officer`, `financial-modeler`, `staffing-hr-manager` (staff pay and
communication), `community-partnerships-manager` (reopening and goodwill).
**Why it needs coordination:** the closure cost from the financial model has to be weighed
against insurance deductibles and waiting periods. Food-safety and operations steps go into
one checklist.

---

## 3. Ask one specific expert

When you know who owns the topic, ask them directly. You get their answer in the standard
expert format (bottom line, numbers with their basis, risks, hand-offs, confidence, sources).

**@-mention** (type `@` and pick from the list, or type it directly):
```
@agent-financial-modeler What's our break-even at a $8.25 average ticket and $9,000/month rent?
```
```
@agent-beverage-developer Create four summer signature drinks using guava, coconut or
passion fruit, with recipe cards and costs.
```
```
@agent-permits-licensing-specialist We're in unincorporated Miami-Dade. What's the exact
order of licenses and permits, and how long will it take?
```

**Plain language:**
```
Use the social-media-manager subagent to write a two-week bilingual Instagram calendar
for our soft opening.
```

**A whole session as one expert:**
```
claude --agent staffing-hr-manager
```

**Which expert owns what?** See the routing table in `.claude/skills/expert-routing/SKILL.md`
or the roster in [expert-roster.md](expert-roster.md). If a single expert's answer lists
**hand-offs** to other experts, that's a sign the question needs the team. Rerun it with
`/ask-the-team`.

---

## 4. Give an expert new information

Each agent reads its own folder, `knowledge/<agent-name>/`, before every answer. Drop in what
it should know, such as a landlord's LOI for Gloria (`commercial-real-estate-advisor`), roaster
price lists for Luz (`coffee-sourcing-specialist`) or survey results for Camila
(`customer-insights-researcher`). Each folder's `README.md` says what belongs there. Never
store secrets.

Agents sign their answers with their first names. See [agent-brains.md](agent-brains.md) for
who is who and which model each one runs on.

## 5. Use a skill or calculator yourself

Skills can be called directly as slash commands:
```
/miami-permit-checklist
/unit-economics-model What happens at 300 transactions a day?
/menu-costing iced oat latte 16 oz at $6.75
```

The calculators also run from a terminal:
```bash
python3 .claude/skills/unit-economics-model/scripts/pnl_model.py --tx 300 --ticket 8 --sensitivity
```
```bash
python3 .claude/skills/menu-costing/scripts/drink_cost.py --all --target 0.25
```

---

## 6. Change the team

```
Use the team-architect to add a "sustainability-advisor" agent for packaging, waste and
green certifications, with its own skill, and wire it into the routing table.
```
```
Use the team-architect to update all rent figures in the skills with Q1 2027 data.
```
After any change, check that the team still holds together:
```bash
python3 .claude/skills/team-validator/scripts/validate_team.py
```
