---
name: contradiction-finder
description: Finds and explains conflicting findings across studies, sources or sections of a draft - same relationship with different signs, sizes or significance; incompatible statistics from different reports; internal inconsistencies. Compares samples, measures, designs, contexts and dates to suggest why results differ. Use for "mixed findings", "studies disagree", "contradictory results", "why do these papers conflict", "check my draft for inconsistencies".
license: MIT
metadata:
  author: research-atlas
  version: "0.1.0"
  category: literature
---

# Contradiction finder

## Procedure

1. **Align** findings on the same relationship from `matrix.csv` or the claim ledger: X → Y, direction, size, significance, population, measure, design, year, source ID.
2. **Detect** conflicts: opposite signs; significant vs null; effect sizes differing by more than their intervals allow; incompatible statistics on the same population and date.
3. **Explain** each with moderators in this order: measurement (different scales/definitions) → sample/population → context (category, country, platform) → design (experiment vs survey) → time → analysis choices → chance (small samples) → error or misreporting.
4. **Label** explanations as `reported` (authors explain it) or `ai-inference` (your hypothesis).
5. **Mark** conflicting rows `verification_status=conflicting` and add a passport open item. Contradictions are findings; do not resolve them by dropping inconvenient studies.
6. For drafts: list internal inconsistencies (numbers that differ between abstract and results, claims contradicted by the draft's own tables).

## Output

Conflict table (relationship, sources, nature of conflict, candidate explanation + label, what evidence would settle it).
