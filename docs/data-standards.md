# Data standards

Everything the organizer stores is plain text: CSV registers, YAML passports, Markdown notes with YAML frontmatter, and BibTeX. Plain text survives tool changes, diffs cleanly in Git and opens in Excel, Zotero, Obsidian or R without converters. The machine-readable schema is [`scripts/register_schema.json`](../scripts/register_schema.json); `scripts/registers.py` enforces it.

## Why these formats

| Format | Used for | Why | Trade-off |
|---|---|---|---|
| CSV | Registers | Opens anywhere, easy to diff, R/Python-native | No types; enforced by `registers.py` |
| YAML | Passport, note frontmatter, workflow index | Human-editable structure | Indentation errors; validated on load |
| Markdown | Notes, decisions narrative, skills | Readable, Obsidian-compatible | Unstructured body; key fields go in frontmatter |
| BibTeX | Bibliography | Quarto/Pandoc/Zotero support | Loose syntax; `bib_tools.py` normalizes |
| CSL JSON | Optional export | Richer metadata for citeproc | Less human-friendly |
| SQLite | Optional later | Fast joins at scale (>5k sources) | Not diff-friendly; roadmap item |
| Vector / graph DB | Not in v0.1 | Semantic retrieval across projects | Extra infra, privacy, drift; roadmap item |

Plain files first. Move to SQLite or embeddings only when a measured need appears (search too slow, cross-project retrieval failing).

## Identifiers

| ID | Pattern | Example |
|---|---|---|
| project_id | `PRJ-<short-slug>` | `PRJ-cep-tbfi` |
| assignment_id | `ASG-<course>-<nn>` | `ASG-gba6210-03` |
| source_id | `SRC-<firstauthor><year><letter>` | `SRC-keller1993a` |
| claim_id | `CLM-<project>-<nnn>` | `CLM-cep-tbfi-014` |
| run_id | `RUN-<yyyymmdd>-<nn>` | `RUN-20261202-01` |
| decision_id | `DEC-<nnn>` | `DEC-007` |
| task_id | `TSK-<nnn>` | `TSK-031` |

IDs never change once assigned. Rename titles, not IDs.

## Registers

Columns, required fields and allowed values for each register are in the schema file. Summary:

- `projects.csv` — one row per project; `passport_path` points at its passport.
- `assignments.csv` — due dates must have `due_date_confirmed=yes` before they appear on a dashboard as firm. Unconfirmed dates show as "confirm".
- `sources.csv` — one row per work, reused across projects. DOI unique.
- `assignment_sources.csv` — many-to-many link; role is free text (`core`, `background`, `method`, `counter-evidence`).
- `claims.csv` — the claim ledger. Every substantive claim in a deliverable has a row, a `source_id` and a `location` (page, table, figure or section) unless `claim_type` is `ai-inference`.
- `matrix.csv` — the literature matrix. `label` states whether the row's content is reported or interpreted.
- `runs.csv` — every number in a results section maps to a run.
- `decisions.csv` — scope, method, exclusion and override decisions with an approver.
- `tasks.csv` — next actions; `blocked_by` names another task or a missing input.
- `screening.csv` — systematic-review decisions; one row per reviewer per record per stage.

Dates are ISO `YYYY-MM-DD` (or full ISO timestamp for `executed_at`).

## Passport

`knowledge-base/04-projects/<project_id>/passport.yaml`:

```yaml
project_id: PRJ-example
title: ""
stage: scoping            # scoping|search|screening|analysis|synthesis|drafting|review|revision|final|archived
last_verified_checkpoint: null   # e.g. "scope-approved 2026-12-02"
approved_scope:
  question: ""
  inclusion: []
  exclusion: []
  timeframe: ""
  approved_by: ""
  approved_on: null
research_questions: []
hypotheses: []
source_ids: []
run_ids: []
decision_ids: []
open_items: []            # things that are pending, with who/what unblocks them
deliverables: []          # paths
ai_use_notes: ""          # what AI did, for disclosure
```

## Paper note frontmatter

See `templates/paper-note.md`. Every extracted field carries a label. Example:

```yaml
source_id: SRC-keller1993a
reading_status: full_text
fields:
  research_question: {value: "...", label: reported, anchor: "p. 1"}
  sample: {value: null, label: missing, anchor: null}
```

`scripts/lit_matrix.py` builds `matrix.csv` from these notes.
