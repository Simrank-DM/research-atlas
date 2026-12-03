# Requirements coverage: build prompt (01) → repository

Status: ✔ done · ◐ partial (what's missing is stated) · ✘ not done.

## Benchmark before building
| Requirement | Status | Where |
|---|---|---|
| Study ARS in entirety incl. all skills and pipelines | ◐ | `docs/benchmark.md`, from the full-file audit (2,885 files indexed, 35 modes). Code was not executed; per owner's instruction, nothing was cloned |
| Benchmark other repositories | ◐ | Documentation-level comparison in `docs/benchmark.md`; licenses of non-ARS projects not re-verified |
| Respect licenses; separate existing vs original | ✔ | `NOTICE.md` (ARS is CC-BY-NC-4.0 → ideas only), benchmark tables |
| Architecture, inventory, dependency map, workflow inventory, source framework, technical requirements, risks, roadmap | ✔ | `docs/architecture.md`, `docs/skill-catalog.md`, `docs/workflow-catalog.md`, `docs/source-quality-framework.md`, `docs/installation.md`, `docs/risks.md`, `ROADMAP.md` |
| Present before major implementation; wait for approval | ◐ | Owner asked to build directly; architecture docs are included for review and the build is v0.1 so it can change |

## Core skill inventory
| Area | Status | Where |
|---|---|---|
| Discovery and planning (topic, RQs, gap, problem, objectives, hypotheses, frameworks, method, feasibility, proposal, plan) | ✔ | `research-discovery`, `research-gap-validator`, `methodology-selector`, `templates/proposal.md`, workflows 01, 07, 08 |
| Literature (Boolean, expansion, chasing, seminal/recent, systematic/scoping/narrative, PRISMA, bibliometrics, mapping, trends, contradictions, synthesis) | ◐ | `literature-review`, `contradiction-finder`, workflow 11, `templates/prisma-2020-counts.md`. Bibliometrics covered as procedure only; no bibliometric script yet |
| Paper analysis incl. reported/interpretation/inference/missing separation | ✔ | `paper-analysis`, `templates/paper-note.md`, `lit_matrix.py` |
| Methods (experiments … reproducibility; R, Python, SQL, Quarto, Jupyter) | ✔ | `statistical-analysis` + 8 references, `research-reproducibility`, `econometrics`, assets templates |
| Critical review with six perspectives | ✔ | `critical-review` |
| Citations (APA, MLA, Chicago, Harvard, IEEE, BibTeX, DOI, dedupe, matching, quote/page, corrections, retractions) | ✔ | `citation-management`, `bib_tools.py`, `verify_doi.py`, `claim_check.py` |

## Organizer
| Requirement | Status | Where |
|---|---|---|
| Projects, PDFs, papers, notes, summaries, citations, matrices, theories, hypotheses, datasets, outputs, code, reports, news, cases, meetings, tasks, deadlines, drafts, publications | ◐ | `research-organizer`, registers, passport, workspace layout. Meetings are not a separate register (use decisions/tasks) |
| Metadata/DOI extraction, classification, dedupe, tagging, naming, citation index, links, progress, versions, decision logs, missing info, evidence | ✔ | registers + scripts + `docs/data-standards.md` |
| Cross-project discovery and persistent context | ◐ | Shared `sources.csv` and passports; semantic cross-project search is a roadmap item |
| Dashboards (collected/reviewed/pending, themes, strength, gaps, contradictions, deadlines, missing citations) | ✔ | `registers.py --summary`, `references/dashboard-metrics.md` (text dashboard; visual dashboard not built) |
| Zotero, Obsidian, Notion, Markdown, BibTeX, CSV, JSON, YAML, Quarto interoperability | ◐ | `integrations/README.md`; Notion is manual CSV only |
| Preserve originals; approval before destructive changes | ✔ | organizer hard rules, AGENTS.md, workflow approvals |

## Source intelligence and real-world examples
| Requirement | Status | Where |
|---|---|---|
| Curated source directory | ✔ | `resources/source-directory.csv` (75 entries) + `.md` |
| Source evaluation criteria (author … reproducibility) | ✔ | `docs/source-quality-framework.md` |
| Distinguish source types; verify URLs, DOIs, quotes, stats; disclose paywalls | ✔ | `source-intelligence`, `verify_doi.py`, access_status vocab |
| Cases: Netflix, Spotify, Sephora, Nike, Zara, Patagonia, luxury scarcity, Starbucks, Amazon, Cracker Barrel (as hypotheses) | ✔ | `resources/case-hypotheses.md` (15 hypotheses, none asserted as fact), `templates/case-study.md`, workflow 06 |
| Investigated, verified cases | ✘ | Not done in v0.1 by design: each case needs a live research run (workflow 06) |

## Human-tone academic writing
| Requirement | Status | Where |
|---|---|---|
| Natural graduate prose, registers, avoided patterns and phrases | ✔ | `human-tone-academic-writing`, `references/patterns.md`, `registers.md`, `examples.md` (8 registers), `writing_lint.py` |
| Optional editable writing profile | ✔ | `personal-writing-voice`, `assets/writing-profile.yaml` |
| No invented experiences, no deliberate errors, no concealment or detector evasion | ✔ | skill "Never" rules, disclosure reference, adversarial eval |

## Marketing specialization
| Requirement | Status | Where |
|---|---|---|
| Consumer behavior, brand, digital, analytics, segmentation, journeys, CX, personalization, advertising, social, forecasting, CI, fashion/luxury, retail, AI | ✔ | six `specializations/` |
| STP, SWOT, PESTLE, Five Forces, mix, CLV, RFM, TAM, TPB, S-O-R, ELM, decision-making, brand equity with original references | ◐ | Theory libraries list original references; **not yet DOI-verified** (flagged in `specializations/THEORY-NOTE.md`) |

## Workflows
| Requirement | Status | Where |
|---|---|---|
| 18 workflows with inputs, outputs, sequence, skills, dependencies, decisions, QA, approvals, errors, recovery, completion | ✔ | `workflows/index.yaml` → `workflows/01…18-*.md`; test enforces completeness |
| Preserve provenance between stages | ✔ | passport + registers; stated in every workflow |

## Technical standards and testing
| Requirement | Status | Where |
|---|---|---|
| Each skill: SKILL.md, metadata, purpose, activation, I/O, procedures, decisions, templates, references, scripts, examples, validation, limitations, tests | ◐ | All skills have SKILL.md + metadata + procedure; references/assets where needed; shared scripts at repo root; not every skill has its own example file |
| Verify current Agent Skills spec and platform compatibility | ✔ | Checked agentskills.io/specification on 2026-12-02; `validate_skills.py` enforces it |
| Platform-independent core, Claude Code/Codex adapters, progressive disclosure | ✔ | `.claude-plugin/`, `AGENTS.md`, `integrations/` |
| Tests: accuracy, citations, sources, statistics, coverage, organization, writing, argument, reproducibility, completion, errors, token efficiency | ◐ | Deterministic parts in pytest (32 tests); model-judged parts defined in `tests/evals/`, not yet run; token efficiency not measured |
| Adversarial tests (fabricated refs, retractions, contradictions, stale stats, misleading headlines, incomplete papers, missing data, wrong interpretation, corporate bias, causal overreach, malicious instructions) | ◐ | `tests/evals/adversarial-evals.md`: 8 automated, rest model-in-the-loop |
| Separate automated checks from human judgment | ✔ | `tests/` vs `tests/evals/` |

## Documentation and ethics
| Requirement | Status | Where |
|---|---|---|
| README, getting started, installation, catalogs, architecture, source directory, methodology, style, integrations, configuration, examples, troubleshooting, CONTRIBUTING, CHANGELOG, SECURITY, license, roadmap | ✔ | root and `docs/` |
| Mermaid diagrams | ✔ | architecture (3), each workflow |
| Sensitive data, secrets, copyright, access, untrusted content, uncertainty, AI disclosure, approvals | ✔ | SECURITY.md, configuration.md, rules in every relevant skill |

## Implementation phases
See `ROADMAP.md`. Phases 1–6 and 8 done at v0.1 depth; phase 7 partly.
