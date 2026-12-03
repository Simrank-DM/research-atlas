# PRISMA 2020 flow counts (fill from screening.csv; numbers must reconcile)

| Stage | n | Source of number |
|---|---|---|
| Records identified from databases (by database) | | search-log.md |
| Records identified from registers/other sources | | search-log.md |
| Duplicates removed | | bib_tools dedupe report |
| Records screened (title/abstract) | | screening.csv stage=ta |
| Records excluded (title/abstract) | | screening.csv |
| Reports sought for retrieval | | |
| Reports not retrieved | | access log |
| Reports assessed for eligibility (full text) | | screening.csv stage=ft |
| Reports excluded, with reasons (one row per reason) | | screening.csv |
| Studies included in review | | |
| Reports of included studies | | |

Check: screened − excluded(ta) = sought; sought − not retrieved = assessed; assessed − excluded(ft) = included reports.
