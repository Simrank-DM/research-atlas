# Configuration

| Variable | Used by | Purpose |
|---|---|---|
| `RA_CONTACT_EMAIL` | verify_doi.py, OpenAlex/Crossref calls | Polite-pool identification |
| `OPENALEX_API_KEY` | source-intelligence (if your OpenAlex plan requires it) | API access |
| `S2_API_KEY` | source-intelligence | Higher Semantic Scholar rate limits |
| `NCBI_API_KEY` | source-intelligence | PubMed E-utilities limits |
| `ZOTERO_API_KEY`, `ZOTERO_USER_ID` | optional Zotero integrations | Library access (read-only recommended) |

Put them in your shell profile or an untracked `.env` (ignored by `.gitignore`). Never commit keys; never paste them into prompts.

Project-level choices (citation style, language, review type, stale-statistic threshold) go in the passport or as script flags (`--stale-years`).
