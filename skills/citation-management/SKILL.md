---
name: citation-management
description: Builds and checks bibliographies and in-text citations - APA 7 (default), MLA 9, Chicago 17, Harvard, IEEE, BibTeX and CSL; DOI resolution and metadata verification; de-duplication; citation-to-reference matching; quotation and page checks; correction and retraction checks; citation key standards for Quarto/Pandoc and Zotero. Use for "format my references", "check my citations", "APA", "BibTeX", "reference list", "is this citation real", "missing references", "convert citation style".
license: MIT
metadata:
  author: research-atlas
  version: "0.1.0"
  category: citations
---

# Citation management

A citation is correct only when (1) the work exists, (2) its metadata is right, and (3) it supports the sentence it is attached to. Formatting is the easy part.

## Procedure: check a manuscript

1. **Inventory** in-text citations and reference-list entries. Flag: cited but not listed, listed but not cited, author/year mismatches.
2. **Existence and metadata.** For every entry with a DOI: `python scripts/verify_doi.py`. Without a DOI: search Crossref/OpenAlex by title; if nothing matches, status `pending` and flag "could not confirm this work exists". **An entry that cannot be confirmed is not kept in a final draft** unless the user supplies the source.
3. **Duplicates.** `python scripts/bib_tools.py dedupe library.bib` (DOI, then normalized title+year).
4. **Support.** For each claim with a citation, check `claims.csv`: is there a `location`, and is `support_status` supported? Unchecked claims are listed for `fact-checker`.
5. **Quotes.** Every direct quote needs a page (or paragraph number for unpaginated sources) and must match the source exactly.
6. **Retractions/corrections.** From `verify_doi.py` output; a retracted work cited as support is a blocking error.
7. **Format** with CSL via Quarto/Pandoc (`csl:` in YAML) rather than by hand. Hand-formatting rules for quick fixes: [references/styles.md](references/styles.md).
8. **Report**: table of entry, problem, severity (blocking / fix / style), suggested fix.

## Citation keys

`firstauthorYEARfirstword` lowercase ASCII, e.g. `keller1993conceptualizing`; suffix `a/b` for clashes. Keys never change once used in a draft.

## Never

- Invent a DOI, page number, volume, issue or author.
- "Fix" a reference by swapping in a different real paper with a similar title.
- Cite something the user has not read as if it were read (mark `abstract_only` where true).
