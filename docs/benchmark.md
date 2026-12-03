# Benchmark: what exists, what was adapted, what is original

Method: no repositories were cloned for this release (owner's instruction). Evidence comes from (a) the ARS source audit of an uploaded main-branch snapshot, 26 Nov 2026, 2,885 files, SHA-256 `64083d4e21c6a35aac97fce8ff4ab86f0741817bd8be0e4af80db49dd6925b3a`, which indexed every file but did not execute code; and (b) the *Academic Research Skills & Research Management* handbook of 26 Nov 2026, a documentation-level review. Evidence labels below: **audit** (structural inventory of real files), **docs** (project documentation), **not verified**.

## Academic Research Skills (ARS)

| Module | Modes | Agents | Evidence |
|---|---|---|---|
| deep-research | 8 (full, quick, review, lit-review, three-way-scan, fact-check, socratic, systematic-review) | 13 | audit |
| academic-paper | 11 (full, plan, outline-only, revision, revision-coach, abstract-only, lit-review, format-convert, citation-check, disclosure, rebuttal-audit) | 12 | audit |
| academic-paper-reviewer | 6 (full, re-review, quick, methodology-focus, guided, calibration) | 7 | audit/docs |
| academic-pipeline | orchestrator + resume_from_passport | — | audit |
| sr-screener | 8 (protocol, quick, pilot, ta-screen, ft-screen, adjudicate, audit, report) | 4 | audit |

Of 35 modes, 25 are fidelity-oriented, 7 balanced, 3 originality-oriented (audit). License CC-BY-NC-4.0 (audit, `package.json`).

### ARS patterns worth learning from (ideas only)

| Pattern | ARS evidence | Research Atlas treatment |
|---|---|---|
| Discovery, verification, synthesis as separate agents | deep-research agent table (audit) | Separate skills: `source-intelligence`, `citation-management`, `literature-review`. |
| Devil's advocate checkpoints that block progress | deep-research phases 1/3/5 (audit) | `critical-review` runs at three fixed gates in workflows 1, 2, 14. |
| "Uncertain = FAIL" for references | deep-research anti-pattern #4 (audit) | Hard-coded: `verify_doi.py` never returns `verified` on a lookup failure; status stays `pending`. |
| Generator/evaluator separation | academic-paper v3.6.6 contract (audit) | Drafting and checking are different agents (`academic-editor` vs `fact-checker`). |
| Material passport for resume | academic-pipeline (audit) | Original `passport.yaml` schema, extended with assignment, source and run IDs. |
| Screening separate from synthesis | sr-screener (audit) | Workflow 11 keeps screening decisions in `screening.csv`; synthesis cannot read excluded records. |
| Crossref/arXiv verification protocols | deep-research references (audit) | Independent `verify_doi.py` with title cross-check and retraction flag. |
| Bilingual abstract (zh-TW + EN) default | academic-paper (audit) | Not adopted; English default, language is a config option. |

### Gaps in ARS for this repository's goals

- No persistent cross-project organizer (registers, deadlines, assignment links). → `research-organizer`.
- No real-world case linkage or industry-source grading. → `source-intelligence`, `real-world-examples`.
- No marketing, consumer behavior, fashion or retail modules. → `specializations/`.
- Statistical execution is review-oriented, not an R/Python/SQL run protocol with run IDs. → `statistical-analysis`, `research-reproducibility`.
- Writing guidance aims at journal manuscripts; no business or reflective registers, no personal voice profile. → `human-tone-academic-writing`, `personal-writing-voice`, `academic-to-business`.

## Other candidates (documentation level only)

| Project | Category | Useful idea | Reuse decision |
|---|---|---|---|
| K-Dense scientific skills | Science skill catalog | Narrow, task-specific skills (stats methodology, EDA) | Inspiration only; license not re-verified |
| gpt-researcher, open_deep_research, STORM | Deep-research agents | Planner → parallel researchers → writer; outline-first synthesis | Pattern only |
| paper-qa | Retrieval over PDFs | Answers grounded in retrieved passages with citations | Pattern for `paper-analysis` evidence anchors |
| AI-Scientist (v1/v2) | Automated experimentation | Shows the risk of end-to-end automation without human gates | Negative lesson: human gates mandatory |
| GraphRAG, LightRAG | Graph retrieval | Entity/relation graphs over a corpus | Deferred to roadmap (`research-knowledge-graph`) |
| khoj | Personal knowledge | Cross-note retrieval | Deferred; organizer uses plain files first |
| Zotero, Zotero MCP, Obsidian-Zotero | Reference management | Zotero as canonical bibliography | Integration target (`integrations/`) |
| LangGraph | Orchestration | Stateful graphs with checkpoints | Concept mirrored in passport checkpoints; no dependency |

Popularity figures are deliberately omitted: they were snapshots in the handbook and are not quality evidence.

## Capability comparison (0–5 rubric, evidence-cited)

0 no evidence · 1 experimental · 2 basic · 3 functional · 4 advanced · 5 comprehensive/validated · n/e not evaluated. Research Atlas scores are **design targets** for v0.1, not measured results; they become measured once the evals in `tests/evals/` are run.

| Capability | ARS (audit/docs) | Research Atlas v0.1 (target) |
|---|---|---|
| Literature review workflow | 4 | 3 |
| Systematic screening | 4 | 2 (workflow 11, no dual-screen tooling yet) |
| Citation verification | 4 | 3 (script + tests) |
| Persistent organizer | 1 | 3 |
| Statistics execution protocol | 2 | 3 |
| Industry / case evidence | 0 | 3 |
| Marketing specialization | 0 | 3 |
| Human-tone writing | 3 | 3 |
| Tests of the tooling itself | 4 (346 test files, audit) | 2 (pytest suite) |
