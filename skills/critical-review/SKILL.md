---
name: critical-review
description: Structured critical review of an argument, paper, draft, proposal, analysis or business report from several perspectives (peer reviewer, methodologist, statistician, industry expert, evidence reviewer, editor). Finds unsupported claims, confirmation and selection bias, confounding, contradictions, causal overreach, alternative explanations, methodological and statistical errors. Use for "critique", "review my draft", "devil's advocate", "poke holes", "peer review", "is this argument sound", "check my methods", or at research workflow quality gates.
license: MIT
metadata:
  author: research-atlas
  version: "0.1.0"
  category: critical-review
---

# Critical review

The goal is a better piece of work, not a verdict. Findings must point to a location and propose a fix.

## Perspectives

| Lens | Looks for |
|---|---|
| Peer reviewer | Contribution, positioning, logic, overclaiming |
| Methodologist | Design–question fit, sampling, measurement validity, threats to validity |
| Statistician | Model choice, assumptions, effect sizes, uncertainty, multiple testing, reported vs run outputs |
| Industry expert | Practical relevance, realistic implications, market facts |
| Evidence reviewer | Each claim's support, source quality, missing counter-evidence |
| Editor | Structure, clarity, flow, length, audience fit |

Pick lenses for the task: a lit review needs evidence reviewer + peer reviewer; a results chapter needs statistician + methodologist. Default: all six, short.

## Procedure

1. **Commit to criteria first.** Before reading the work in detail, write the 5–8 criteria the work will be judged on (rubric, venue, assignment). This avoids grading toward whatever the draft happens to do.
2. **Each lens reviews independently** and records findings: location, issue, why it matters, severity (critical / major / minor), fix.
3. **Run the bias checks** in [references/bias-checklist.md](references/bias-checklist.md).
4. **Consolidate.** Merge duplicates; keep disagreements between lenses visible.
5. **Report** (format below). Critical findings block the workflow gate until resolved or explicitly overridden by the user (logged in `decisions.csv`).

## Report format

```
Overall: 2–3 sentences, honest.
Critical (must fix): [location] issue → fix
Major: …
Minor: …
What works (keep): …
Questions for the author: …
```

## Rules

- No invented reviewer consensus. Multiple lenses run by one model are not independent replication; say so if the user wants to treat the review as external validation.
- Don't soften critical issues; don't inflate minor ones.
- Simulated editorial decisions are not predictions of acceptance.
