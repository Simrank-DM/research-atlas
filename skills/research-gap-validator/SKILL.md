---
name: research-gap-validator
description: Tests whether a claimed research gap is real before it goes into a proposal or paper - targeted searches for studies that already answer it, near-misses that partly do, and reasons the gap may exist (infeasible, unimportant, already settled elsewhere). Classifies gaps as population, context, method, theory, evidence-conflict or practice gaps and returns a defensible gap statement with evidence. Use for "is this a gap", "has anyone studied", "validate my research gap", "novelty check", "what's missing in the literature".
license: MIT
metadata:
  author: research-atlas
  version: "0.1.0"
  category: discovery-and-planning
---

# Research gap validator

"No one has studied X" is a strong empirical claim. Treat it like one.

## Procedure

1. Write the gap as a testable statement: *No published study has examined [relationship] among [population] in [context] using [method].*
2. **Search to disprove it** (`literature-review` search tactics): exact construct names + synonyms, the population, the context; forward citations of the 3 closest studies; recent reviews; preprints and dissertations (ProQuest) for work in progress.
3. Sort what you find: **answers it** (gap closed), **near-miss** (different population/context/method), **adjacent**.
4. **Classify** the gap: population · context · method · theory (mechanism untested) · evidence conflict (mixed findings) · practice (industry question academia hasn't addressed) · temporal (old evidence, changed conditions).
5. **Ask why it exists.** Data hard to get? Construct hard to measure? Not interesting? Recently opened by a market change? An honest "why now" makes the gap credible.
6. **Verdict:** `confirmed (as of <date>, searches logged)`, `narrowed` (with new wording), or `not a gap` (with the studies that fill it).
7. Log the search and verdict in the passport (`open_items` tag `gap:`).

## Output

Gap statement (≤60 words) + 3–6 closest studies with how each differs + search log + verdict + date. A gap is never "confirmed" in absolute terms; it is confirmed relative to the searches run.
