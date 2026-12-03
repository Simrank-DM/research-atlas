# Methodology: how Research Atlas decides what is true enough to write

1. **Provenance chain.** Claim in draft → `CLM-…` in `claims.csv` → `source_id` + location → `sources.csv` with verification status. Numbers from analysis → `RUN-…` in `runs.csv` → script + output file.
2. **Verification ladder.** `unverified` → `metadata_verified` → `full_text_checked` → `claim_verified`. A DOI match is not claim verification.
3. **Statement labels.** reported · author-interpretation · ai-inference · missing — kept apart in notes, matrices and summaries.
4. **Separation of duties.** The agent that drafts does not verify its own claims (academic-editor vs fact-checker); screening is separate from synthesis; analysis plans precede results for confirmatory work.
5. **Human checkpoints.** Scope, method, framework, protocol, final release. Overrides are logged with rationale and approver.
6. **Fail closed.** Uncertain or failed lookups stay `pending`. Pending claims block release in strict mode.
7. **Deterministic where possible.** Scripts check IDs, links, duplicates, DOIs, anchors and tags; models do judgment; humans decide.
8. **Disclosure.** AI involvement is recorded in the passport and disclosed per course or venue policy.

Limits: scripts check structure, not truth. A ledger entry marked `supported` is only as good as the person or agent who checked it; spot-check with a fresh reader for high-stakes work.
