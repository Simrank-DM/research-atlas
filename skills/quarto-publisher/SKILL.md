---
name: quarto-publisher
description: Produces reproducible reports, papers, books and slide decks with Quarto (QMD) from organizer data and executed code - project setup, YAML, BibTeX/CSL citations, cross-references, embedded R/Python chunks, render to HTML, PDF, DOCX and Reveal.js, and a pre-render checklist. Use for "Quarto", "QMD", "render my report", "reproducible report", "make slides from my analysis", "publish to HTML/PDF".
license: MIT
metadata:
  author: research-atlas
  version: "0.1.0"
  category: writing
compatibility: Requires Quarto CLI; R or Python for executable chunks; a LaTeX distribution (e.g., TinyTeX) for PDF.
---

# Quarto publisher

## Procedure

1. Copy `assets/_quarto.yml` and `assets/report.qmd` into `04-projects/<id>/report/`.
2. Point `bibliography:` at `02-library/bibliography.bib` (or a project subset) and `csl:` at the required style.
3. Pull numbers from code chunks that read saved outputs, never from typed numbers. Inline: `` `r round(fit$coef[2], 2)` `` or `{python} f"{coef:.2f}"`.
4. Cite with `@key`; cross-reference figures/tables with `@fig-…` / `@tbl-…`.
5. Pre-render checklist: claim check passed (`scripts/claim_check.py`), citations verified, runs logged, AI-use disclosure included if required.
6. `quarto render`; open and inspect the output (tables, figures, references, links).
7. Publishing to the web requires user approval.
