---
name: research-discovery
description: Turns a topic or hunch into a researchable project - topic exploration, research questions (FINER-checked), problem statement, objectives, hypotheses, conceptual and theoretical framework, feasibility check, proposal outline and project plan. Use when someone says "help me find a topic", "what should I research", "turn this into a research question", "write a problem statement", "build a conceptual framework", "draft hypotheses", "proposal", or starts a thesis, capstone or paper from scratch.
license: MIT
metadata:
  author: research-atlas
  version: "0.1.0"
  category: discovery-and-planning
---

# Research discovery

The researcher owns the question. This skill asks, structures and stress-tests; it does not hand over a finished question the user has not reasoned through.

## Procedure

1. **Open with three questions** (one message): what made you curious, who would use the answer, what constraints do you have (deadline, data access, methods you know, course rules).
2. **Map the territory.** Run a quick scoping search (`source-intelligence` quick mode, 8–15 sources, recent reviews first). Record sources with `verification_status=unverified`. Summarize 3–5 established findings and 2–4 open debates, each tied to a source ID.
3. **Draft 3–5 candidate questions** at different scopes (descriptive, relational, causal; narrow vs broad). For each, score FINER ([references/finer.md](references/finer.md)) and say plainly what would make it infeasible.
4. **CHECKPOINT 1 — question.** User picks or rewrites. Record the decision (`decisions.csv`, approver = user). Do not proceed without it.
5. **Problem statement** (gap → consequence → what this study does), 120–200 words. Every factual sentence carries a source ID; claims about the gap go to `research-gap-validator` before they are stated as fact.
6. **Objectives and questions** (1 general, 2–4 specific; each answerable by a named method).
7. **Framework.** Pick theory from [references/framework-building.md](references/framework-building.md) or the specialization libraries. Draw constructs and paths as Mermaid; each path cites theory or prior evidence, or is labelled `proposed`.
8. **Hypotheses** (only for confirmatory designs): directional, testable, each mapped to a path and a planned test.
9. **Feasibility**: data, sample, time, ethics/IRB need, skills, cost. Red flags are listed, not softened.
10. **CHECKPOINT 2 — plan.** User approves scope; write it into the passport (`approved_scope`, `last_verified_checkpoint`).
11. Hand off to `methodology-selector` and `literature-review`.

## Outputs

`brief.md` (question, problem, objectives, framework diagram, hypotheses, feasibility), passport updated, decisions logged, sources registered.

## When not to use

The question is already approved (go to `literature-review`); the user only needs a quick topic brainstorm with no project (answer directly).

## Failure paths

- Question won't converge after two rounds → narrow the population or the outcome; offer a descriptive version.
- Literature too thin (<5 relevant scholarly sources) → say so; propose an adjacent literature or an exploratory design.
- Data not obtainable → change the design, not the facts.
