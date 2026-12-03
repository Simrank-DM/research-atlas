---
name: real-world-examples
description: Connects theory to real companies, campaigns and markets with verified evidence - documented context, theoretical link, academic and industry evidence, managerial implications, limitations and alternative explanations, with correlation kept separate from causation. Use for "real-world example of", "case study", "apply this theory to a brand", "industry example", "how does Netflix/Spotify/Sephora/Nike/Zara/Patagonia do this", "theory to practice", "business case".
license: MIT
metadata:
  author: research-atlas
  version: "0.1.0"
  category: cases
---

# Real-world examples

A case is evidence about one company at one time. It illustrates a theory; it rarely proves one. Every factual claim in a case is verified at a primary or reputable source with a date.

## Procedure

1. **Start from the question**, not the brand: which theory or mechanism needs illustrating? Pick the theory from a specialization library.
2. **Choose candidate cases** from `resources/case-hypotheses.md` or the user. Treat any popular story ("Spotify Wrapped drives retention") as a hypothesis.
3. **Collect evidence in tiers:** primary disclosures (annual reports, 10-K/20-F, investor presentations, official blogs) → academic studies of the company → reputable journalism with dates → industry analysis. Run `source-intelligence verify-claim` on every number.
4. **Map theory to evidence.** What would we expect to see if the theory explains the case? What do we see? What else could explain it (market growth, pricing, distribution, a competitor's stumble)?
5. **Write the case** with `templates/case-study.md`: context, theory, question, evidence (each with date and source ID), findings, interpretation, managerial implications, alternative explanations, limitations.
6. **Label causal language.** "Coincided with", "is consistent with", "the company attributes" unless the evidence supports more.
7. **Register** the case in the project and link sources.

## Quality bar

- Every number has a source, date and location.
- At least one alternative explanation, seriously considered.
- Company self-reports labelled as such.
- Dates on everything; old cases are flagged as historical.

## Never

Present a widely repeated anecdote as fact without a source; quote a statistic from a listicle; claim insider knowledge.
