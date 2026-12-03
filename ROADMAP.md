# Roadmap

Phases follow the build prompt. ✔ = in v0.1.0.

1. ✔ Benchmark (audit + docs level; no cloning) — `docs/benchmark.md`
2. ✔ Architecture, taxonomy, data standards — `docs/architecture.md`, `docs/data-standards.md`
3. ✔ Foundational skills: discovery, literature, paper analysis, sources, citations, organizer, human-tone writing, critical review
4. ✔ Methods: statistical-analysis, methodology-selector, reproducibility (protocols + templates)
5. ✔ Specializations: marketing analytics, consumer behavior, fashion & retail, business strategy, econometrics, AI
6. ✔ Orchestration: 6 agents, 18 workflows with gates and recovery
7. ◐ Tests: deterministic tooling and adversarial fixtures ✔; model-in-the-loop evals defined but **not yet run**
8. ✔ Documentation and v0.1.0 release

## Next (v0.2)

- Run `tests/evals/` on a fixed 5-paper corpus; publish scores with evidence.
- Verify every theory-library reference with `verify_doi.py` from a networked machine; record results.
- OpenAlex search + forward-citation script; RIS import; CSL JSON export.
- Dual-screening helper for workflow 11 (blind assignment, conflict report, PRISMA counts from `screening.csv`).
- Effect-size conversion script (d, g, r, log OR) with tests.

## Later

`research-memory` (cross-project retrieval), `evidence-mapper` (visual evidence maps), `research-trend-radar`, `visual-research-communicator`, `industry-academic-bridge`, `research-knowledge-graph` (SQLite first, graph later), `research-devils-advocate` as a standalone gate. Build each only when a real project needs it.
