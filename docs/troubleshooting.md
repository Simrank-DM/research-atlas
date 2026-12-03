# Troubleshooting

| Symptom | Cause | Fix |
|---|---|---|
| `verify_doi.py` returns `pending` with "Tunnel connection failed" or timeout | Network/proxy blocks api.crossref.org | Run from a machine with internet access; this is the correct fail-closed result, not a bug |
| `title_mismatch` on a real paper | Subtitle or punctuation differs a lot, or wrong DOI | Compare `registered_title`; fix the title or the DOI; never force `metadata_verified` |
| `registers.py` says duplicate doi | Same work entered twice (often with `https://doi.org/` prefix) | Merge rows (keep the older `source_id`), update links |
| `claim_check.py` warns "untraced number" | Number in prose without `[CLM-…]` or `[RUN-…]` | Add the ledger/run entry and tag, or remove the number |
| `build_docs.py --check` fails | You edited `workflows/*.md` directly | Edit `workflows/index.yaml`, then `python scripts/build_docs.py` |
| Skill not triggering | Description lacks the user's words | Add trigger phrases to the `description` (keep under 1024 chars) |
| lavaan/semTools missing | R packages not installed | `install.packages(c("lavaan","semTools"))`, then `renv::snapshot()` |
