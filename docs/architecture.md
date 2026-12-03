# Architecture

## Design goals

1. **Evidence before prose.** Collecting, verifying, analysing and writing are separate steps with separate artifacts. A well-written draft never substitutes for missing research.
2. **One hub, many spokes.** `research-organizer` owns the registers. Every other skill reads project state from it and hands results back to it. Nothing keeps private state.
3. **Platform-independent core, thin adapters.** Skills are plain Agent Skills folders. Claude Code and Codex specifics live in `integrations/`.
4. **Progressive disclosure.** `SKILL.md` stays short (procedure, decisions, gates). Detail lives in `references/`, loaded only when a step needs it.
5. **Deterministic checks in code.** Anything that can be checked by a script (IDs, duplicates, DOIs, ledger links, banned patterns, injection markers) is checked by a script, not left to model judgment.

## Layers

```mermaid
flowchart TD
  U[Researcher] --> O[Orchestration: workflows/]
  O --> AG[Agents: researcher, librarian, methodologist, statistician, academic-editor, fact-checker]
  AG --> S[Core skills]
  AG --> SP[Specializations]
  S --> ORG[(research-organizer\nregisters + notes + passport)]
  SP --> ORG
  S --> SC[scripts/: validators and integrity checks]
  ORG --> SC
  ORG --> D[Deliverables: QMD, PDF, HTML, decks]
  SRC[External sources: Crossref, OpenAlex, PubMed, arXiv, industry, news] -->|untrusted data| S
```

## The project passport

Every project has `knowledge-base/04-projects/<project-id>/passport.yaml`. It is the hand-off record between stages and sessions (the idea is inspired by ARS's "material passport"; the schema is original). It holds: project ID, approved scope, research questions, current stage, approved decisions, linked source IDs, linked run IDs, open items, and the last verified checkpoint. A workflow resumes from the last verified checkpoint, never from an unverified draft. Schema: [data-standards.md](data-standards.md#passport).

## Data flow for a typical request

```mermaid
sequenceDiagram
  participant R as Researcher
  participant W as Workflow
  participant L as librarian (source-intelligence, citation-management)
  participant O as research-organizer
  participant A as methodologist / statistician
  participant E as academic-editor
  participant F as fact-checker
  R->>W: question + scope
  W->>O: create/read passport
  W->>R: CHECKPOINT scope approval
  W->>L: search plan, retrieve, verify metadata
  L->>O: sources.csv, notes, evidence ledger
  W->>A: analysis plan / run
  A->>O: analysis register (run IDs)
  W->>E: draft from approved evidence only
  E->>F: claims to check
  F->>O: claim ledger statuses
  F-->>W: unsupported claims block release
  W->>R: CHECKPOINT final approval
```

## Taxonomy

| Term | Meaning here |
|---|---|
| Skill | A reusable capability in Agent Skills format (`skills/`, `specializations/`). |
| Tool | An executable action: a script in `scripts/` or a host tool (search, fetch, R, Python). |
| Agent | A role that combines skills under a stated responsibility and permission set (`agents/`). |
| Pipeline | A technical sequence inside one skill (for example DOI lookup → title cross-check → status). |
| Workflow | A complete research process across skills and agents, with human gates (`workflows/`). |

## Evidence statuses

Used everywhere (sources, claims, matrix rows). Never collapse them into a single "verified" flag.

`unverified` → `metadata_verified` → `full_text_checked` → `claim_verified`, plus side states `conflicting`, `unavailable`, `retracted`, `pending`.

## Statement labels

`reported` · `author-interpretation` · `ai-inference` · `missing`. Paper notes, matrices and summaries carry these labels per field.

## Dependency map

```mermaid
flowchart LR
  ORG[research-organizer]
  DISC[research-discovery] --> ORG
  GAP[research-gap-validator] --> LIT
  DISC --> GAP
  LIT[literature-review] --> SI[source-intelligence]
  LIT --> CIT[citation-management]
  LIT --> PA[paper-analysis]
  LIT --> CON[contradiction-finder]
  PA --> ORG
  MS[methodology-selector] --> STAT[statistical-analysis]
  STAT --> REP[research-reproducibility]
  CR[critical-review] --> PA
  CR --> STAT
  RWE[real-world-examples] --> SI
  HTW[human-tone-academic-writing] --> PWV[personal-writing-voice]
  HTW --> CIT
  A2B[academic-to-business] --> HTW
  QP[quarto-publisher] --> CIT
  QP --> REP
  SI --> ORG
  CIT --> ORG
  STAT --> ORG
  SPEC[specializations/*] --> RWE
  SPEC --> STAT
```

## Security model

- Retrieved content is passed to skills inside clearly delimited blocks and scanned with `scripts/inject_scan.py` when it comes from the web or PDFs.
- Credentials (API keys for OpenAlex, Semantic Scholar, NCBI, Zotero) come from environment variables only. See [configuration.md](configuration.md).
- Licensed PDFs and raw participant data never go into a public repo. `.gitignore` excludes `knowledge-base/**/raw/` and `*.pdf` by default.
- Any delete, external transfer, publication or submission requires explicit approval and is logged in `decisions.csv`.
