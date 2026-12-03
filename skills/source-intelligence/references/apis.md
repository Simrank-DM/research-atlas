# Scholarly APIs (check official docs before relying on limits; they change)

| Service | Good for | Auth | Notes |
|---|---|---|---|
| Crossref REST (`api.crossref.org/works/{doi}`) | DOI metadata, references, update/retraction relations | None; add `mailto` for polite pool | Metadata quality depends on publisher deposits |
| OpenAlex (`api.openalex.org`) | Works, authors, citations, concepts; forward citation chasing | Free; API key/email per current docs | Open; good for bibliometrics |
| Semantic Scholar Graph API | Citations, references, abstracts, TLDRs | Optional key, rate-limited without | Coverage strongest in CS/biomed |
| PubMed E-utilities | Biomedical records, MeSH | Optional NCBI key | Rate limits per key |
| arXiv API | Preprints | None | Check for published version |
| Unpaywall | Legal open-access copies by DOI | Email param | Only legal OA |
| CORE | OA full text aggregation | Free key | Repository coverage varies |
| SSRN | Working papers (business, econ, law) | Web | Not peer reviewed |
| Retraction Watch database (via Crossref) | Retractions | Via Crossref | Check `update-to` and Crossref's retraction data |

Environment variables used by `scripts/`: `RA_CONTACT_EMAIL`, `OPENALEX_API_KEY`, `S2_API_KEY`, `NCBI_API_KEY`.
