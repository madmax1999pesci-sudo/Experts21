---
name: skill-authoring
description: How to create or improve an Experts21 project skill in .claude/skills/[name]/SKILL.md (frontmatter fields, description triggers, progressive disclosure, scripts with CLAUDE_SKILL_DIR, wiring to agents, roster updates). Use when adding or editing a skill.
---

# Authoring Experts21 skills

Official reference: https://code.claude.com/docs/en/skills

## Location and structure
```
.claude/skills/<skill-name>/
├── SKILL.md            # required; < 500 lines; overview + instructions
├── reference.md        # optional detail, loaded only when linked and needed
└── scripts/tool.py     # optional; executed, not loaded (Python 3 stdlib only)
```
The folder name is the skill name: lowercase-hyphenated, matching the frontmatter `name`.

## Frontmatter
```yaml
---
name: skill-name
description: <What it does + when to use it. Key use case first. Under ~300 characters ideally; hard cap 1,536 with when_to_use.>
allowed-tools: Bash(python3 "${CLAUDE_SKILL_DIR}/scripts/[tool].py" *)   # only if it runs a script
---
```
Other supported fields: `when_to_use`, `argument-hint`, `arguments`, `disable-model-invocation`,
`user-invocable`, `disallowed-tools`, `model`, `effort`, `context: fork` + `agent: <agent>` +
`background`, `hooks`, `paths`, `shell`, `metadata`.
- **Don't** set `disable-model-invocation: true` on a skill that agents preload: it can't be preloaded.
- Use `context: fork` + `agent:` only for task-style entry points (like `ask-the-team`), never for
  reference or guideline skills.
- Angle brackets in descriptions render as entities. Use `[name]` instead.
- Substitutions: `$ARGUMENTS`, `$0`, `$1`, `${CLAUDE_SKILL_DIR}`, `${CLAUDE_PROJECT_DIR}`.

## Content guidelines
- Write standing instructions (the content stays in context): checklists, templates, decision tables,
  benchmark numbers with sources and dates.
- Point to `docs/` for facts instead of duplicating long passages. Repeat only key numbers.
- Label numbers Sourced / Estimate. Date anything that changes often.
- Put calculators in `scripts/` and test them (`python3 script.py --help` and a sample run).

## Wiring
1. Add the skill to the `skills:` list of every agent that should preload it.
2. Add it to the agent's row and the skill index in `docs/expert-roster.md`.
3. Run `python3 .claude/skills/team-validator/scripts/validate_team.py`. It fails on skills no
   agent uses (unless they are entry points that fork to an agent) and on missing skills.
