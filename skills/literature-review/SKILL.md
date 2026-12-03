---
name: literature-review
description: Plans and runs literature searches and reviews - Boolean queries, keyword and synonym expansion, database selection, forward/backward citation chasing, seminal plus recent studies, narrative, scoping and systematic reviews (PRISMA 2020), bibliometric mapping, theme and trend synthesis, contradiction handling and gap statements. Use for "literature review", "find papers on", "search strategy", "systematic review", "scoping review", "PRISMA", "annotated bibliography", "synthesize these papers", "lit matrix".
license: MIT
metadata:
  author: research-atlas
  version: "0.1.0"
  category: literature
---

# Literature review

Search, screen and synthesis are separate stages with separate records. Synthesis only reads sources that passed screening.

## Choose the review type

| Type | Use when | Protocol |
|---|---|---|
| Narrative | Course paper, background chapter | Documented search, no formal screening |
| Scoping | Mapping what exists, concepts, methods | PRISMA-ScR-style flow, charting form |
| Systematic | Answering a focused question with all eligible evidence | Pre-approved protocol, dual screening, PRISMA 2020 (workflow 11) |
| Meta-analysis | Pooling effect sizes | Systematic review + `statistical-analysis` effect extraction (workflow 12) |

## Procedure

1. **Scope** from the passport. If none, run `research-discovery` first or get a one-line approved question.
2. **Concepts → terms.** Build a concept table (2–4 concepts × synonyms, related terms, spelling variants, controlled vocabulary). See [references/search-strategy.md](references/search-strategy.md).
3. **Query strings** per database, with field tags and date limits recorded verbatim. Save to `04-projects/<id>/search-log.md` with date run and hit count.
4. **Sources.** Pick databases by discipline ([references/databases.md](references/databases.md)); `source-intelligence` retrieves and grades. No scraping of Google Scholar; use it manually or via exports.
5. **Chase citations.** Backward (reference lists of the 5–10 most central papers) and forward (citing works via OpenAlex/Semantic Scholar/Crossref). Log what you added and why.
6. **De-duplicate** (`research-organizer ingest`).
7. **Screen** (systematic/scoping only): approved criteria → title/abstract → full text, reasons recorded per exclusion in `screening.csv`. A failed model call is `pending`, never `exclude`.
8. **Extract** with `paper-analysis` into notes and `matrix.csv`.
9. **Synthesize by theme, not by paper.** For each theme: what is agreed, where findings conflict (`contradiction-finder`), what explains the difference (sample, method, context, time), and how strong the evidence is. Template: [references/synthesis.md](references/synthesis.md).
10. **Gaps.** State gaps as testable claims and send them to `research-gap-validator`.
11. **Critical review gate.** `critical-review` checks for confirmation bias (were counter-findings searched?), cherry-picking and causal overreach.
12. **Write** with `human-tone-academic-writing`; citations from `citation-management`.

## Outputs

Search log, PRISMA counts (if applicable), screening records, notes, literature matrix, theme synthesis, gap list, reference list.

## Quality bar

- Each theme cites ≥2 sources, including any disagreeing ones found.
- Seminal + recent: at least one foundational source and coverage of the last 3–5 years, or a stated reason why not.
- No source is cited for something it does not say (claim ledger, `fact-checker`).

## When not to use

Single-paper summaries (use `paper-analysis`); fact checks of one claim (use `source-intelligence` verify).
