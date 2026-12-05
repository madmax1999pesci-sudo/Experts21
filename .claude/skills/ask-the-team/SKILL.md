---
name: ask-the-team
description: Ask the full Experts21 coffee-shop expert team a question. Runs the orchestrator, which picks the right experts, has them collaborate and returns one combined answer. Use for any multi-domain question about the Miami specialty coffee shop.
argument-hint: "[question]"
context: fork
agent: orchestrator
background: false
---

Answer this question for the Experts21 team (independent specialty coffee shop in Miami, Florida):

$ARGUMENTS

Follow your orchestration process: route with `expert-routing`, run the experts, coordinate and
synthesize with `team-synthesis`, and return one combined answer.
