# Knowledge base

Your organizer workspace. Registers start empty. Layout and rules: `skills/research-organizer/references/workspace.md`.

```bash
python scripts/registers.py knowledge-base --summary   # validate + dashboard
python scripts/lit_matrix.py knowledge-base            # rebuild matrix from notes
```

Keep this folder private if it holds licensed PDFs, raw participant data or unpublished work. `.gitignore` excludes `**/raw/` and PDFs by default.
