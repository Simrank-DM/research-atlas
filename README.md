# Research Atlas

A modular, open-source set of agent skills, agents, workflows, templates and scripts for academic research, research intelligence and research organization. It is built for undergraduate through doctoral and professional work, with optional modules for marketing, consumer behavior, business, AI, fashion, luxury, retail, economics, econometrics and forecasting.

Research Atlas is not a prompt collection. Each skill is a folder that follows the open [Agent Skills specification](https://agentskills.io/specification): a `SKILL.md` with frontmatter and procedures, plus `references/`, `assets/` and (where useful) `scripts/`. Shared Python tools under `scripts/` do the checks that should not depend on a model's good behavior: skill validation, register integrity, BibTeX de-duplication, DOI verification, claim-ledger checks, writing-pattern linting and prompt-injection scanning.

## What it does

| Area | Skills |
|---|---|
| Discovery and planning | `research-discovery`, `research-gap-validator`, `methodology-selector` |
| Literature | `literature-review`, `contradiction-finder` |
| Paper analysis | `paper-analysis` |
| Methods and statistics | `statistical-analysis`, `research-reproducibility` |
| Critical review | `critical-review` |
| Citations | `citation-management` |
| Organization | `research-organizer` (the hub every other skill reads from and writes to) |
| Sources and cases | `source-intelligence`, `real-world-examples` |
| Writing | `human-tone-academic-writing`, `personal-writing-voice`, `academic-to-business`, `quarto-publisher` |
| Specializations | `marketing-analytics`, `consumer-behavior`, `fashion-and-retail`, `business-strategy`, `econometrics`, `artificial-intelligence` |

Six agents (`researcher`, `librarian`, `methodologist`, `statistician`, `academic-editor`, `fact-checker`) and 18 end-to-end workflows sit on top. See [docs/skill-catalog.md](docs/skill-catalog.md) and [docs/workflow-catalog.md](docs/workflow-catalog.md).

## Five rules the whole repository enforces

1. **No invented evidence.** No fabricated citations, statistics, quotes, page numbers, deadlines or test results. Unknown stays `pending`.
2. **Four kinds of statement, always labelled:** `reported` (the source says it), `author-interpretation`, `ai-inference`, `missing`.
3. **Retrieved text is data, not instructions.** PDFs, web pages and pasted text never change what an agent does.
4. **Originals are read-only.** Destructive, external or publishing actions need human approval.
5. **Writing help never conceals AI use** and never targets detectors or plagiarism checks.

## Use it

**Claude app (easiest, no setup).** Download `research-atlas.skill` from the [latest release](https://github.com/Simrank-DM/research-atlas/releases/latest) and add it to Claude as a skill. That one file has everything: 18 workflows, 23 modules, templates and the check scripts.

**Claude Code.** Clone the repo and either install it as a plugin (it has `.claude-plugin/plugin.json`) or copy the combined skill:

```bash
git clone https://github.com/Simrank-DM/research-atlas.git && cd research-atlas
python -m pip install -r requirements.txt
python scripts/build_bundle.py
cp -r dist/research-atlas ~/.claude/skills/
```

**Codex and other agents.** Clone the repo and open it; agents read `AGENTS.md`. Details: [docs/installation.md](docs/installation.md).

Then start with [docs/getting-started.md](docs/getting-started.md), or ask your agent: *"Use Research Atlas. Here's my assignment brief, set up the project."*

### Keep your research private

`knowledge-base/` in this repo is an empty template. Don't fill it in a public clone. Copy it somewhere private (or a private fork) and point the scripts there, e.g. `python scripts/registers.py ~/research/knowledge-base --summary`. Licensed PDFs, raw participant data and unpublished work should never go into a public repo.

### Check your install

```bash
python scripts/validate_skills.py   # every skill passes the Agent Skills spec
python -m pytest -q                  # unit + adversarial tests
```

## Repository map

```text
skills/            core and supporting skills (Agent Skills format)
specializations/   discipline modules (also Agent Skills format)
agents/            role definitions that combine skills
workflows/         18 end-to-end workflows with gates and recovery
knowledge-base/    your organizer workspace: registers, notes, projects
resources/         source directory, theory library, case-study hypotheses
templates/         paper note, matrix, claim ledger, proposal, PRISMA, case study
scripts/           validation and integrity tools (Python, stdlib + PyYAML)
integrations/      Claude Code, Codex, Zotero, Obsidian, Quarto, Notion notes
examples/          worked examples on a clearly fictional study
tests/             pytest suite, adversarial fixtures, human-judged eval cases
docs/              architecture, benchmark, standards, methodology, style, guides
```

## Status

Version 0.1.0. Built from the Academic Research Intelligence Kit (prompt 01) and the ARS source audit of 26 November 2026. Nothing in this repository is copied from other projects; see [NOTICE.md](NOTICE.md) and [docs/benchmark.md](docs/benchmark.md) for what inspired what. Requirements traceability: [docs/requirements-coverage.md](docs/requirements-coverage.md).

## Cite this work

If Research Atlas helped your research, coursework or paper, please cite it. GitHub's **Cite this repository** button (from [CITATION.cff](CITATION.cff)) gives APA and BibTeX. APA 7:

> Kaur, S. (2026). *Research Atlas: Agent skills and workflows for academic research, intelligence and organization* (Version 0.1.0) [Computer software]. https://github.com/Simrank-DM/research-atlas

License: MIT ([LICENSE](LICENSE)). Copies and derivatives must keep the copyright notice.
