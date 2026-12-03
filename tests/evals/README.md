# Evaluations that need a model and a human judge

`pytest` covers the deterministic tooling. Skill *behavior* (does the agent follow the procedure, does the output hold up) needs runs with a model and human scoring. Use `templates/test-task.md` per task; record model, version, date and settings; keep inputs fixed across runs; store outputs under `tests/evals/runs/<date>/`. Never report an eval result that wasn't run.

Scoring per output, 0–5 each with written evidence: accuracy · completeness · citation validity · relevance · depth · methods · critical thinking · writing · organization · reproducibility. Also record time, tokens/cost and errors.

Automated checks to run on every eval output: `claim_check.py --strict`, `verify_doi.py --sources`, `writing_lint.py`, `registers.py`.
