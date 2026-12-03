# Workspace layout

```text
knowledge-base/
  00-inbox/            new briefs, PDFs, exports (read-only once filed)
  01-registers/        projects, assignments, sources, claims, matrix, runs, decisions, tasks, screening (.csv)
  02-library/          bibliography.bib, source-links.md (Zotero keys or private storage links)
  03-notes/            one note per source: <source_id>.md
  04-projects/<project_id>/
      brief.md  passport.yaml  decisions.md
      data/raw/ (read-only)  data/processed/
      code/  results/  report/
  05-templates/        copies of templates/ you customize
  06-archive/          approved submission snapshots
```

Naming: files use IDs, not titles. `03-notes/SRC-keller1993a.md`, `04-projects/PRJ-cep-tbfi/results/RUN-20261202-01_cfa.html`.

Storage: licensed PDFs stay in Zotero or private storage; `02-library/source-links.md` records where. Raw data never leaves `data/raw/`; transformations write to `data/processed/` with the run ID in the filename.
