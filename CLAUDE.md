# Experts21 — Miami Specialty Coffee Shop Expert Team

This project is a team of Claude Code **subagents** and **skills** that work together to plan,
open and run an independent **specialty coffee shop in Miami, Florida**. The research they draw on
is in `docs/`.

## Layout

| Path | What it is |
|---|---|
| `docs/README.md` | Index of the research knowledge base (market, customers, competitors, costs, permits, staffing, marketing, risks) |
| `docs/expert-roster.md` | **Source of truth for the team:** every agent, its role and its skills, plus the skill index |
| `.claude/agents/*.md` | 28 project subagents: 26 domain experts + `orchestrator` + `team-architect` |
| `.claude/skills/<name>/SKILL.md` | 43 project skills: methods, templates, checklists and calculators the agents preload |
| `knowledge/<agent>/` | Each agent's private knowledge folder (quotes, contracts, logs, decisions). The agent reads it **before every answer**. Its README says what belongs there |
| `docs/agent-brains.md` | Each agent's brain (opus/sonnet/haiku) and why, plus its first name, voice and working style |
| `deliverables/` | Where the orchestrator saves documents you ask for (created on demand) |

## The team

- **Coordination:** `orchestrator` routes any question to the right experts, runs them in
  parallel, has them cross-check each other, sends plans to the red team, and returns **one
  combined answer**. `team-architect` is the meta agent that creates and improves agents and skills.
- **Market and strategy:** `market-analyst`, `customer-insights-researcher`,
  `competitive-intelligence-analyst`, `brand-strategist`
- **Real estate:** `site-selection-analyst`, `commercial-real-estate-advisor`
- **Finance:** `financial-modeler`, `funding-advisor`, `tax-accounting-advisor`
- **Legal, compliance and risk:** `permits-licensing-specialist`, `business-legal-counsel`,
  `food-safety-officer`, `insurance-advisor`, `risk-analyst`
- **Coffee and menu:** `coffee-sourcing-specialist`, `beverage-developer`, `food-menu-developer`
- **Build-out and operations:** `equipment-specialist`, `cafe-design-buildout-manager`,
  `operations-manager`, `staffing-hr-manager`, `technology-pos-specialist`
- **Marketing and community:** `marketing-strategist`, `social-media-manager`,
  `community-partnerships-manager`
- **Quality:** `critical-reviewer` (red team)

Every agent has a **brain** chosen for its work (10 opus for deep strategy, legal and finance
judgment and coordination; 15 sonnet for specialist work; 3 haiku for fast lookups) and a
**personality** (first name, voice, working style). Example: Marisol the orchestrator, Nadia the
financial modeler, Javi the head barista. See `docs/agent-brains.md`.

Each domain expert preloads `expert-answer-format` (a common answer template the orchestrator can
merge) and `research-sourcing` (docs first, primary sources, every number labeled
Sourced/Estimate/Assumption), plus 1–3 domain skills. See `docs/expert-roster.md` for the full wiring.

## How to use it

Example prompts and a quick guide: [`docs/how-to-talk-to-your-experts.md`](docs/how-to-talk-to-your-experts.md).

**Ask the whole team (recommended for anything multi-domain):**
```
/ask-the-team Should we open in Brickell or Coral Gables, and what would year one look like?
```
This runs the `orchestrator` in a forked context and returns its combined answer. You can also
just say *"Use the orchestrator to …"*, or run a whole session as the orchestrator:
`claude --agent orchestrator`.

**Ask one expert directly:** `@agent-financial-modeler what's break-even at a $8.25 ticket?`, or
*"Use the beverage-developer subagent to design 4 summer signature drinks."*

**Use a skill yourself:** e.g. `/unit-economics-model`, `/miami-permit-checklist`, `/menu-costing`.

**Calculators (Python 3 stdlib):**
- `python3 .claude/skills/unit-economics-model/scripts/pnl_model.py --help`: monthly P&L, break-even, sensitivity grid
- `python3 .claude/skills/menu-costing/scripts/drink_cost.py --all`: drink recipe costs and suggested prices

**Grow or improve the team:** *"Use the team-architect to add a sustainability advisor"* or
*"…to update the rent figures in the skills."* Then validate:
```
python3 .claude/skills/team-validator/scripts/validate_team.py
```

## Rules for working in this repo (for Claude in the main session)

- To give an agent new information (a quote, contract, survey result or decision), save it in
  `knowledge/<agent>/` following that folder's README. Never store secrets there.

- For questions about the coffee-shop business that touch more than one domain, delegate to the
  `orchestrator` (or `/ask-the-team`) rather than answering alone. For one-domain questions,
  delegate to the owning expert (routing table: `.claude/skills/expert-routing/SKILL.md`).
- Facts come from `docs/` first, then primary web sources. Never invent figures, sources or
  businesses. Legal, tax and insurance output is research, not professional advice.
- When adding, removing or changing agents or skills, follow `.claude/skills/agent-authoring` and
  `.claude/skills/skill-authoring`. Keep `docs/expert-roster.md`, the routing skill and this file
  in sync, and keep the team at 10–50 agents. Every agent needs a brain, a unique persona and a
  `knowledge/<agent>/README.md`, listed in `docs/agent-brains.md`. The validator must print `RESULT: OK` before you commit.
- Skills listed in an agent's `skills:` are fully preloaded only when it runs as a **subagent**.
  When an agent is the main session (`claude --agent <name>`), it reads its skill files itself.
- Research data is dated December 2026. Rents, wages, coffee prices, tariffs and fees change, so
  re-verify before decisions.
