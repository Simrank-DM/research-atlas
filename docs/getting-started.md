# Getting started

## 1. Set up (5 minutes)

```bash
python -m pip install -r requirements.txt
python scripts/validate_skills.py
python -m pytest -q
export RA_CONTACT_EMAIL="you@university.edu"   # polite-pool email for Crossref/OpenAlex
```

## 2. Try the worked example

`examples/fictional-study/` walks a (fictional) paper from note → matrix → claim ledger → draft → claim check.

## 3. Your first real project

Ask your agent, with the skills installed:

> Use research-organizer intake. Here is my assignment brief: <paste or attach>. Create the project and assignment, extract deliverables and the rubric, and give me a task plan. Don't guess the due date if it isn't in the brief.

Then:

> Run workflow 02 (question → literature review) for project PRJ-… . Stop at each checkpoint for my approval.

## 4. Daily commands

| Want to | Run / ask |
|---|---|
| See what's due and blocked | `python scripts/registers.py knowledge-base --summary` |
| Import a Zotero export | `python scripts/bib_tools.py to-sources knowledge-base/02-library/bibliography.bib new.csv` then ask the organizer to merge |
| Check for duplicates | `python scripts/bib_tools.py dedupe knowledge-base/02-library/bibliography.bib` |
| Verify DOIs | `python scripts/verify_doi.py --sources knowledge-base/01-registers/sources.csv` |
| Rebuild the literature matrix | `python scripts/lit_matrix.py knowledge-base` |
| Log an analysis run | `python scripts/new_run.py --script code/x.R --output results/x.txt --project PRJ-…` |
| Check a draft before submitting | `python scripts/claim_check.py report.qmd knowledge-base --strict` |
| Check prose for stock phrasing | `python scripts/writing_lint.py report.qmd` |
| Scan a downloaded page/PDF text | `python scripts/inject_scan.py page.txt` |

## 5. Small tasks stay small

A weekly article summary needs `paper-analysis` and one verification pass, not workflow 18. Use full workflows for capstones, theses and manuscripts.
