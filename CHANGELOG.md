# Changelog

## 0.1.0 — 2026-12-02

First release.

- 17 skills, 6 specializations, 6 agents, 18 workflows (generated from `workflows/index.yaml`).
- Organizer registers with JSON schema and validator; passport for cross-session resume.
- Integrity scripts: skill validator, register validator, BibTeX dedupe, DOI/title/retraction verifier (fail-closed), claim checker, writing linter, prompt-injection scanner, matrix builder, run logger, doc builder.
- 32 pytest tests incl. adversarial fixtures; CI workflow.
- Docs: architecture, benchmark, data standards, source quality framework, methodology, installation, configuration, troubleshooting, risks, requirements coverage.

Known limits: model-in-the-loop evals not yet run; theory-library references not yet DOI-verified; live Crossref check not exercised in the build environment (network blocked; returned `pending` as designed).
