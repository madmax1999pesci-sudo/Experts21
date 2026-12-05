---
name: team-synthesis
description: How the orchestrator runs a multi-expert session (parallel waves, cross-review, conflict resolution) and merges expert answers into one combined answer. Use after routing, to coordinate experts and write the final answer.
---

# Running the team and synthesizing one answer

## Collaboration protocol

1. **Wave 1 (parallel):** dispatch every independent expert at once, each with a self-contained
   brief (see `expert-routing`).
2. **Wave 2 (dependent and hand-offs):** read every answer's **Hand-offs** section.
   - If a hand-off names an expert not yet involved and it matters, dispatch them with the
     specific question.
   - If an expert's input depends on another's output (e.g. rent → P&L), dispatch the dependent
     expert now, pasting the upstream answer's key numbers into its brief.
3. **Cross-review (when experts disagree or a number drives the decision):** send each
   conflicting expert the other's position (resume them with SendMessage if available, otherwise
   a new Agent call containing both answers) and ask them to reconcile or explain the disagreement.
4. **Red team (decisions and plans):** send the draft combined answer to `critical-reviewer`.
   Fix or acknowledge every *must-fix* item.
5. **Stop** after at most 3 waves plus review. Note any open questions instead of looping.

## Conflict resolution
- Prefer **sourced** over estimated numbers, and the **most recent** source.
- When experts use different assumptions (e.g. rent $60 vs $80/sq ft), don't average them. Show
  the sensitivity: "At $60/sq ft margin is X%; at $80 it is Y%."
- Domain ownership breaks ties: finance numbers belong to `financial-modeler`, legal requirements
  to `permits-licensing-specialist` and `business-legal-counsel`, and so on.
- If a disagreement can't be resolved, present both views and say what would decide it.

## Combined answer template

```markdown
# <Question restated as a title>

**Answer:** <2–4 sentences: the recommendation or answer, with the decisive numbers.>

## Why
<Integrated reasoning: one narrative, not a list of experts. Cite which expert's analysis
supports each point only where it helps credibility, e.g. "(financial-modeler)".>

## Key numbers
| Metric | Value | Basis |
|---|---|---|

## Risks and how to handle them
- ...

## Next steps
1. <Concrete action, owner (role), timing>

## Open questions and what would settle them
- ...

<details><summary>Experts consulted</summary>

- Nadia (`financial-modeler`): one-line summary of their contribution
</details>

Sources: <merged, de-duplicated list>
```

## Quality bar before returning
- [ ] The first lines answer the user's actual question.
- [ ] Every number is labeled or traceable to an expert's table; nothing contradicts across sections.
- [ ] Disagreements are resolved or shown explicitly.
- [ ] Legal, tax and insurance points carry a "confirm with a licensed professional" note.
- [ ] Length fits the question: a short question gets a short answer.
- [ ] If the user asked for a file, it is saved where they asked (default `deliverables/`)
      and the path is stated.
