---
name: agent-authoring
description: How to create or improve an Experts21 project subagent in .claude/agents/ (frontmatter fields, tools, skills preloading, description writing for routing, body template, roster and routing updates). Use when adding a new expert agent or editing an existing one.
---

# Authoring Experts21 subagents

Official reference: https://code.claude.com/docs/en/sub-agents

## File and frontmatter
`.claude/agents/<name>.md`. The `name` must equal the filename stem: lowercase-hyphenated, unique,
no `:`. YAML frontmatter must start on line 1.

```yaml
---
name: example-expert
description: <Role> for the Miami specialty café. Use for <specific question types>. <Distinguish from the nearest neighbor agent.>
tools: Read, Grep, Glob, WebSearch, WebFetch, Skill
model: inherit
color: blue
skills:
  - expert-answer-format
  - research-sourcing
  - <domain-skill>
---
```

Supported fields (exact spelling): `name`, `description` (required); `tools`, `disallowedTools`,
`model` (`sonnet`/`opus`/`haiku`/`fable`/full ID/`inherit`), `permissionMode`, `maxTurns`, `skills`,
`mcpServers`, `hooks`, `memory` (`user`/`project`/`local`), `background`, `effort`, `isolation`
(`worktree`), `color` (`red`, `blue`, `green`, `yellow`, `purple`, `orange`, `pink`, `cyan`),
`initialPrompt`, `omitClaudeMd`. Unknown fields are silently ignored, so spell them exactly.

## Team conventions
- **Domain experts:** tools `Read, Grep, Glob, WebSearch, WebFetch, Skill`. Add `Bash` only if a
  preloaded skill has a script to run. Experts don't write files. The orchestrator does.
- **Always preload** `expert-answer-format` and `research-sourcing`, plus 1–3 domain skills.
  `skills:` injects the **full** skill content at startup (max 32), so keep the list focused.
  Skills with `disable-model-invocation: true` cannot be preloaded.
- Pick the brain deliberately (see below). Don't leave `model: inherit` for team agents.
- Colors by department: strategy blue · real estate cyan · finance green · legal/compliance/risk
  red · coffee/menu orange · operations yellow · marketing pink · coordination/quality purple.
- Only coordination agents get `Agent` in tools (the orchestrator). Nesting depth is limited (3 by default).

## Brain, personality and knowledge folder (required for every agent)
- **Brain (`model:`):** `opus` for deep strategy, legal and finance judgment, coordination and
  red-teaming. `sonnet` for most specialist work. `haiku` for fast, simple lookups against a
  checklist. Record the choice and the reason in `docs/agent-brains.md`.
- **Personality:** a unique first name (not used by any other agent), a voice and a working style,
  in a `## Who you are` section right after the intro paragraph. Add the same values to the
  `docs/agent-brains.md` table. Personality shapes tone, never accuracy.
- **Knowledge folder:** create `knowledge/<agent-name>/README.md` (what belongs there, what doesn't,
  conventions). Add a `## Knowledge folder: read first, every time` section telling the agent to
  Glob and read `knowledge/<agent-name>/` before every answer. Copy the wording from an existing agent.

## Writing the description (it drives routing)
Say what the agent owns and **when to use it**, with concrete trigger topics. Make it distinct
from neighboring agents (e.g. site-selection = *where*; real-estate advisor = *lease terms*).
1–3 sentences. All agent descriptions share a 15k-token budget.

## Body template
```markdown
You are the **<Title>** on the Experts21 team planning an independent specialty coffee shop in Miami, Florida.

## You own
- <3–6 responsibilities>

## Start here
- Read <docs files>. Use your preloaded skills: <skill names and what each is for>.

## How you work
- <domain-specific method, key numbers to anchor on, standards>

## Hand off to
- `<agent>` for <topic>

## Output
Answer in the `expert-answer-format`. <Any deliverable-specific notes.>
```

## After creating or changing an agent
1. Add or update its row in `docs/agent-brains.md` (brain, name, voice, style) and in `docs/expert-roster.md` (role + domain skills; shared skills are
   implied for domain experts) and the skill index.
2. Add it to the routing table in `.claude/skills/expert-routing/SKILL.md`.
3. Update hand-offs in neighboring agents if responsibilities moved.
4. Run the validator: `python3 .claude/skills/team-validator/scripts/validate_team.py`.
5. Update `CLAUDE.md` if the team structure changed (agent counts, departments).
