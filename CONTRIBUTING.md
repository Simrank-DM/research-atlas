# Contributing

1. One skill per folder, Agent Skills format. Name = folder name, lowercase-hyphen. Description says what and when, with real trigger phrases.
2. Keep SKILL.md under 500 lines; move detail to `references/` (one level deep).
3. Every factual or research example is verified (source IDs) or clearly marked fictional.
4. Don't copy text or code from other projects unless their license allows it; record inspirations in `NOTICE.md`.
5. New check logic goes in `scripts/` with tests in `tests/`, including at least one adversarial case.
6. Workflows: edit `workflows/index.yaml`, run `python scripts/build_docs.py`.
7. Before a PR: `python scripts/validate_skills.py && python scripts/build_docs.py --check && python -m pytest -q`.
