# Dashboard metrics

All metrics are computed from registers by `scripts/registers.py --summary`; none are estimated.

| Metric | Computation |
|---|---|
| Papers collected | rows in `sources.csv` linked to the project |
| Reviewed | linked sources with `reading_status` in {full_text, noted} |
| Pending | linked sources with `reading_status` in {to_read, abstract_only, skimmed} |
| Evidence strength | counts by `verification_status` |
| Themes | distinct `theory` / `constructs` values in `matrix.csv` |
| Contradictions | claims or matrix rows with status `conflicting` |
| Gaps | open items tagged `gap:` in the passport |
| Missing citations | claims of type `reported` with empty `source_id` or `location` |
| Deadlines | assignments by due date; unconfirmed dates flagged |
