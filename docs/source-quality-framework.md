# Source quality framework

Prestige alone is not quality. A top-journal paper can be wrong for your question; a government dataset can be the best evidence you have. Grade each source on what it is, how it knows what it claims, and whether you can trace it.

## 1. Classify the source

| Type | Typical use | Main risk |
|---|---|---|
| Peer-reviewed study | Theory, causal and measurement claims | Publication bias; overgeneralized samples |
| Preprint | Recent findings | Not yet reviewed; may change |
| Book / chapter | Theory, definitions | Dated; less scrutiny than journals |
| Government / statistical agency | Market size, demographics, prices | Definitions and revisions |
| Industry report (McKinsey, BoF, Deloitte, NielsenIQ…) | Trends, practitioner framing | Undisclosed methods, sales motive, small/opaque samples |
| Corporate disclosure (10-K, annual report, press release) | What a company says it did | Self-presentation; PR framing |
| Journalism | Events, dates, quotes | Secondary reporting; headline overreach |
| Opinion / blog / social | Sentiment, practitioner voice | Not evidence for factual claims |
| Anecdote | Illustration only | Never generalize |

## 2. Score eight questions (0 = no / unknown, 1 = partly, 2 = yes)

1. **Author and venue** identifiable and appropriate?
2. **Method** described (design, sample, measures, analysis)?
3. **Sample** adequate and relevant to your population?
4. **Original vs secondary**: is this the primary source of the claim?
5. **Date**: current enough for this claim? (statistics older than 3 years on fast-moving topics → flag)
6. **Conflicts**: funding or commercial interest disclosed and manageable?
7. **Traceability**: DOI/URL works, quotes and numbers can be found at a stated location?
8. **Corrections**: checked for retraction, correction or expression of concern?

Score 13–16 strong · 8–12 usable with caveats · <8 context only. Record the score and rationale in `sources.csv` notes or the evidence ledger. The score informs judgment; it does not replace reading.

## 3. Rules that are not negotiable

- Cite the primary source when one exists. If you only have the secondary report, cite it as secondary ("as reported by…").
- A statistic needs: number, unit, population, date, source, location. Missing any → it cannot appear as fact.
- Industry claims of causation ("personalization drives 40% more revenue") are treated as `author-interpretation` until the method supports causation.
- Paywalled sources: record `access_status=paywalled`. Do not bypass. Use the abstract only if labelled `abstract_only`.
- Retracted work can be cited only to discuss the retraction.

## 4. Verification ladder

`unverified` → `metadata_verified` (DOI/title/authors/year match a registry) → `full_text_checked` (you read it) → `claim_verified` (the specific claim is at the stated location). A DOI match alone is never enough for `claim_verified`.

See `resources/source-directory.csv` for graded starting points.
