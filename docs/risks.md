# Risks and mitigations

| Risk | Impact | Mitigation in this repo | Residual |
|---|---|---|---|
| Fabricated or mismatched citations | Academic integrity breach | `verify_doi.py`, citation-management rules, claim ledger, fail-closed statuses | Works without DOIs need manual checks |
| Numbers not from analysis | Wrong results | Run IDs, `claim_check.py --strict`, reproducibility rerun | Depends on tagging discipline |
| Over-trusting AI screening/coding | Biased reviews/meta-analyses | Human benchmark, Krippendorff's α, human adjudication, `pending` on failure | Reviewer fatigue |
| Prompt injection from retrieved content | Agent misbehavior, data leaks | "Data not instructions" rule, `inject_scan.py`, no tool commands from content | Novel attack phrasing |
| Licensed PDFs or raw data leaked | Legal/ethical breach | `.gitignore`, storage rules, approval for external transfer | User error |
| Corporate/industry bias | Misleading conclusions | Source framework, labels, alternative explanations | Judgment-dependent |
| Over-engineering small tasks | Wasted time | "Small tasks stay small" guidance | — |
| License contamination | Can't publish under MIT | Ideas only from CC-BY-NC ARS; NOTICE.md | Re-check before borrowing anything new |
| Detector-evasion misuse of writing skill | Integrity breach | Explicit refusal + disclosure guidance | — |
| Platform drift (Claude Code/Codex install paths) | Install friction | Spec-only core; adapters documented as "check current docs" | Docs need periodic updates |
