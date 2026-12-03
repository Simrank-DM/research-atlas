---
name: research-reproducibility
description: Makes analyses rerunnable and checks that reported numbers match executed output - project structure, environment capture (renv, requirements, lockfiles), seeds, run IDs, data versioning, rerun-and-compare checks, and a reproducibility checklist before submission. Use for "make this reproducible", "reproducibility check", "rerun my analysis", "do my numbers match", "renv", "requirements file", "replication package".
license: MIT
metadata:
  author: research-atlas
  version: "0.1.0"
  category: methods
---

# Research reproducibility

## Checklist (run before any results go into a final deliverable)

1. Raw data unchanged (hash recorded in passport or `data/raw/CHECKSUMS.txt`; `sha256sum`).
2. Every script runs top to bottom from a clean session, relative paths only.
3. Environment captured: `renv::snapshot()` or `pip freeze > requirements.lock`; R/Python versions noted.
4. Seeds set for anything random (bootstrap, CV splits, clustering).
5. Each reported number maps to a `run_id` in `runs.csv` and an output file.
6. **Rerun and compare:** rerun scripts; compare key outputs to the logged ones (identical, or within stated numerical tolerance). Differences are reported, not smoothed over.
7. Quarto documents render without manual steps (`quarto render`).
8. Restricted data excluded from any public package; a data access statement explains how to obtain it.

## Output

Reproducibility report: pass/fail per item, mismatches with run IDs, what to fix.
