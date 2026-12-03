# Worked example (fictional study)

**Everything here is invented for demonstration.** "Lee & Ortiz (2024)" does not exist. It shows the end-to-end path: paper note → matrix → claim ledger → draft paragraph → claim check.

```bash
cd examples/fictional-study
python ../../scripts/registers.py knowledge-base --summary
python ../../scripts/lit_matrix.py knowledge-base
python ../../scripts/claim_check.py draft.md knowledge-base
python ../../scripts/writing_lint.py draft.md
```

Expected: registers validate; matrix has one row labelled `author-interpretation` (its weakest field); claim check reports 0 blocking and 1 warning (a pending claim), because one claim has not been checked yet.
