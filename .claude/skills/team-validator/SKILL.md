---
name: team-validator
description: Validate the Experts21 team configuration. Checks agent and skill frontmatter, agent↔skill wiring, roster sync with docs/expert-roster.md, agent count limits, and dangling references. Use after creating or editing any agent, skill or the roster.
allowed-tools: Bash(python3 "${CLAUDE_SKILL_DIR}/scripts/validate_team.py" *)
---

# Team validator

Run from anywhere inside the project:

```bash
python3 "${CLAUDE_SKILL_DIR}/scripts/validate_team.py"
python3 "${CLAUDE_SKILL_DIR}/scripts/validate_team.py" --root /path/to/project
```

## What it checks
- Every `.claude/agents/*.md` has frontmatter on line 1, `name` = filename, a `description`, a valid `color`.
- Every agent's `skills:` entry exists as `.claude/skills/<skill>/SKILL.md`, and no preloaded skill
  has `disable-model-invocation: true`.
- Every skill has `name` = folder name and a `description` ≤ 1,536 characters. Every script
  referenced through `${CLAUDE_SKILL_DIR}` exists.
- Every skill is preloaded by at least one agent, or is an entry point (`context: fork` with an
  existing `agent:`).
- `docs/expert-roster.md`: the set of agents in the roster tables equals the agent files. Each agent's
  listed skills match its `skills:` (ignoring the shared `expert-answer-format` and `research-sourcing`).
  The skill index equals the skill folders.
- Total agents within 10–50.
- Every agent has a `model:` and a unique first name in `## Who you are`, and has `knowledge/<agent>/README.md` referenced in its body.
- `docs/agent-brains.md`: one row per agent, with the brain matching the agent's `model:` and the name matching its persona.
- Warnings: backticked agent-like names in agent bodies or the routing skill that don't exist.

Exit code 0 means valid (warnings allowed). 1 means errors. Fix every error before committing.
