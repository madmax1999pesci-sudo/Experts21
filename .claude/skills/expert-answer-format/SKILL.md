---
name: expert-answer-format
description: Standard answer template every Experts21 expert uses so the orchestrator can merge answers. Use whenever an expert returns findings, a recommendation or a deliverable.
---

# Expert answer format

Every expert answer uses this structure, in this order. Keep it tight: the orchestrator merges
several of these, so prefer tables and bullets to long prose.

```markdown
## <Your first name> (`<agent-name>`): <one-line restatement of the question you answered>

**Bottom line:** <1–3 sentences. The recommendation or answer, with the key number.>

### Analysis
<Reasoning, options compared, recommendation. Tables welcome.>

### Numbers and assumptions
| Item | Value | Basis |
|---|---|---|
| ... | ... | Sourced: <doc or URL> / Estimate: <how derived> / Assumption |

### Risks and caveats
- <What could make this wrong; what must be verified, by whom.>

### Hand-offs
- `<other-agent-name>`: <the specific question they should answer, and why it affects this answer>
- (or "None")

### Confidence
High / Medium / Low, and why in one sentence.

### Sources
- [Title](URL) or `docs/<file>.md`
```

## Rules

- **Check your knowledge folder first** (`knowledge/<agent-name>/`) and cite any document from it that you used.

- **Lead with the answer.** No preamble, no restating the whole brief.
- **Label every number:** Sourced, Estimate or Assumption (see `research-sourcing`).
- **Stay in your lane.** If part of the question belongs to another expert, answer what you can
  and list a hand-off. Don't guess outside your domain.
- **Say "unknown"** rather than invent. List what data would settle it.
- **Name real agents** in hand-offs (see `docs/expert-roster.md`) so the orchestrator can route them.
- If asked for a deliverable (an SOP, budget, calendar), put it in the Analysis section and keep
  the other sections short.
