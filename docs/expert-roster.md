# Experts21 — Expert Roster

The source of truth for the Experts21 agent team. Every agent here exists as a project
subagent in `.claude/agents/<name>.md`. Every skill exists as a project skill in
`.claude/skills/<skill>/SKILL.md`. The **Skills** column lists the skills preloaded into each
agent through its `skills:` frontmatter field.

The validator (`python3 .claude/skills/team-validator/scripts/validate_team.py`) checks that this
file, the agent files and the skill folders stay in sync. Run it after any change.

**Mission:** help plan, open and run an independent specialty coffee shop in Miami, Florida.
**Shared knowledge base:** the research in [`docs/`](README.md). Each agent also has a private
folder at `knowledge/<agent>/`, read before every answer.
**Brains and personalities:** see [agent-brains.md](agent-brains.md) for each agent's model,
first name, voice and working style.

Every domain expert also preloads two shared skills: `expert-answer-format` and `research-sourcing`.
They are not repeated in the table below.

## Coordination

| Agent | Role | Skills |
|---|---|---|
| `orchestrator` | Takes any question, picks the experts, runs them (in parallel, plus a cross-review round when needed) and returns one combined answer | expert-routing, team-synthesis, expert-answer-format, research-sourcing |
| `team-architect` | Meta agent: creates new agents and skills, improves existing ones, keeps the roster and validator green | agent-authoring, skill-authoring, team-validator |

## Market and strategy

| Agent | Role | Skills |
|---|---|---|
| `market-analyst` | Market size, demand trends, demographics, tourism, seasonality | miami-market-data, market-sizing |
| `customer-insights-researcher` | Customer segments, personas, surveys, interviews, validating demand | miami-market-data, customer-research |
| `competitive-intelligence-analyst` | Competitor mapping, teardown, pricing surveys, white-space gaps | miami-market-data, competitor-teardown |
| `brand-strategist` | Positioning, concept, name, identity, bilingual brand voice | brand-positioning, brand-voice-bilingual, customer-research |

## Real estate and site

| Agent | Role | Skills |
|---|---|---|
| `site-selection-analyst` | Neighborhood and site scoring, foot traffic, access, flood zone | miami-market-data, site-evaluation |
| `commercial-real-estate-advisor` | Lease terms, LOIs, TI allowances, rent negotiation | lease-negotiation, site-evaluation |

## Finance

| Agent | Role | Skills |
|---|---|---|
| `financial-modeler` | P&L, unit economics, break-even, scenarios, pricing math | unit-economics-model, startup-budget |
| `funding-advisor` | Startup budget, capital stack, SBA loans, equipment leasing, investor pitch | funding-options, startup-budget |
| `tax-accounting-advisor` | Sales tax, county and municipal taxes, payroll taxes, bookkeeping setup | florida-tax-compliance |

## Legal, compliance and risk

| Agent | Role | Skills |
|---|---|---|
| `permits-licensing-specialist` | State, county and city licenses and permits, sequence, timeline | miami-permit-checklist |
| `business-legal-counsel` | Entity formation, contracts, lease review, employment law (research, not legal advice) | business-formation, lease-negotiation, employment-compliance-florida |
| `food-safety-officer` | Food safety plan, certified manager and handler training, inspections | food-safety-plan, miami-permit-checklist |
| `insurance-advisor` | Insurance program: property, liability, workers' comp, flood, business interruption | insurance-coverage-review, hurricane-preparedness |
| `risk-analyst` | Risk register, scenario stress tests, hurricane continuity, early warnings | risk-register, hurricane-preparedness |

## Coffee and menu

| Agent | Role | Skills |
|---|---|---|
| `coffee-sourcing-specialist` | Roaster partner or green coffee buying, price and tariff exposure, quality control | coffee-sourcing, menu-costing |
| `beverage-developer` | Head barista: drink menu, Cuban-specialty signatures, recipes, dial-in standards | drink-recipe-development, menu-costing |
| `food-menu-developer` | Food program, bakery partners, menu engineering, attach rate | menu-engineering, menu-costing |

## Build-out and operations

| Agent | Role | Skills |
|---|---|---|
| `equipment-specialist` | Espresso machine, grinders, ice, refrigeration, water: specs, buy vs lease | equipment-spec |
| `cafe-design-buildout-manager` | Layout, bar workflow, contractor and permit schedule, budget control | buildout-planning, equipment-spec |
| `operations-manager` | SOPs, opening and closing, inventory, suppliers, quality and service standards | sop-writer, inventory-management |
| `staffing-hr-manager` | Org chart, schedule, labor cost, hiring, training, retention, wage compliance | staffing-plan, hiring-and-training, employment-compliance-florida |
| `technology-pos-specialist` | POS, online ordering, loyalty, payments, Wi-Fi, scheduling and accounting tools | tech-stack-selection |

## Marketing and community

| Agent | Role | Skills |
|---|---|---|
| `marketing-strategist` | Marketing plan, budget, channels, pre-opening and launch campaign, KPIs | marketing-plan, launch-campaign, brand-positioning |
| `social-media-manager` | Instagram, TikTok and Google content calendars, bilingual captions, creators | social-content-calendar, brand-voice-bilingual |
| `community-partnerships-manager` | Local partners, B2B and catering, events (Art Basel, festivals), neighborhood relations | partnerships-and-events |

## Quality control

| Agent | Role | Skills |
|---|---|---|
| `critical-reviewer` | Red team: stress-tests plans and combined answers for weak assumptions, math errors and missing risks | critical-review, risk-register |

**Total: 28 agents** (26 domain experts + orchestrator + team-architect).

## Entry-point skill

| Skill | Purpose |
|---|---|
| `ask-the-team` | `/ask-the-team <question>` runs the `orchestrator` in a forked context and returns the combined answer |

## Skill index

| Skill | Used by |
|---|---|
| expert-answer-format | all domain experts, orchestrator |
| research-sourcing | all domain experts, orchestrator |
| miami-market-data | market-analyst, customer-insights-researcher, competitive-intelligence-analyst, site-selection-analyst |
| market-sizing | market-analyst |
| customer-research | customer-insights-researcher, brand-strategist |
| competitor-teardown | competitive-intelligence-analyst |
| brand-positioning | brand-strategist, marketing-strategist |
| brand-voice-bilingual | brand-strategist, social-media-manager |
| site-evaluation | site-selection-analyst, commercial-real-estate-advisor |
| lease-negotiation | commercial-real-estate-advisor, business-legal-counsel |
| unit-economics-model | financial-modeler |
| startup-budget | financial-modeler, funding-advisor |
| funding-options | funding-advisor |
| florida-tax-compliance | tax-accounting-advisor |
| miami-permit-checklist | permits-licensing-specialist, food-safety-officer |
| business-formation | business-legal-counsel |
| employment-compliance-florida | business-legal-counsel, staffing-hr-manager |
| food-safety-plan | food-safety-officer |
| insurance-coverage-review | insurance-advisor |
| hurricane-preparedness | insurance-advisor, risk-analyst |
| risk-register | risk-analyst, critical-reviewer |
| coffee-sourcing | coffee-sourcing-specialist |
| menu-costing | coffee-sourcing-specialist, beverage-developer, food-menu-developer |
| drink-recipe-development | beverage-developer |
| menu-engineering | food-menu-developer |
| equipment-spec | equipment-specialist, cafe-design-buildout-manager |
| buildout-planning | cafe-design-buildout-manager |
| sop-writer | operations-manager |
| inventory-management | operations-manager |
| staffing-plan | staffing-hr-manager |
| hiring-and-training | staffing-hr-manager |
| tech-stack-selection | technology-pos-specialist |
| marketing-plan | marketing-strategist |
| launch-campaign | marketing-strategist |
| social-content-calendar | social-media-manager |
| partnerships-and-events | community-partnerships-manager |
| critical-review | critical-reviewer |
| expert-routing | orchestrator |
| team-synthesis | orchestrator |
| agent-authoring | team-architect |
| skill-authoring | team-architect |
| team-validator | team-architect |
| ask-the-team | entry point for users; runs orchestrator |

**Total: 43 skills.**
