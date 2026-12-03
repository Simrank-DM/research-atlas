---
name: paper-analysis
description: Reads a single paper and produces a structured, source-anchored note - objectives, research questions, theory, hypotheses, design, sampling, constructs and scales, statistical methods, effect sizes, findings, limitations, managerial implications, future research - with every field labelled reported, author-interpretation, ai-inference or missing. Use for "summarize this paper", "analyze this article", "extract the methodology", "paper notes", "article review", "what did this study find", or when filling a literature matrix.
license: MIT
metadata:
  author: research-atlas
  version: "0.1.0"
  category: paper-analysis
---

# Paper analysis

Separate what the paper says from what you think it means. Never invent an unreported value.

## Procedure

1. **Identify** the work: title, authors, year, venue, DOI. Check against `sources.csv`; register if new (`research-organizer ingest`). Record `reading_status` honestly — `abstract_only` if that is all you have.
2. **Scan structure** (abstract, headings, tables, figures). Note page or section numbers as you go.
3. **Extract** into `templates/paper-note.md` fields. For each field give `value`, `label`, `anchor`:
   - `reported` — stated in the paper; anchor = page/table/figure/section.
   - `author-interpretation` — the authors' reading of their results (often Discussion).
   - `ai-inference` — your inference; anchor = what you inferred from.
   - `missing` — not reported. Value stays null. Do **not** fill from memory or similar papers.
4. **Numbers.** Copy statistics exactly (estimate, SE/CI, test statistic, df, p, n). If an effect size is not reported but can be computed from reported values, compute it in code (`statistical-analysis`), label `ai-inference`, and show the formula and inputs.
5. **Appraise** with [references/appraisal.md](references/appraisal.md): design fit, sampling, measurement validity, analysis, causal language vs design, generalizability, conflicts.
6. **Implications.** Managerial implications the authors state (`author-interpretation`) vs ones you derive (`ai-inference`). Keep them separate.
7. **Reflection** (optional, user's voice): what I learned, link to my project, what is unclear. Never written as if it were the user's experience unless they supply it.
8. **Write back** the note to `03-notes/<source_id>.md`, update `reading_status`, and run `python scripts/lit_matrix.py` to refresh the matrix.

## Output skeleton

See `templates/paper-note.md`. A three-paper comparison (WHY/HOW/WHAT) is in [references/compare.md](references/compare.md).

## Red flags to report, not fix

Sample size absent; scale reliability not reported; causal claims from cross-sectional data; p-values without effect sizes; results in abstract that don't appear in tables; funding by an interested party.

## When not to use

Synthesis across many papers (`literature-review`); verifying one claim (`source-intelligence`).
