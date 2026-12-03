---
name: human-tone-academic-writing
description: Edits and drafts research writing so it reads like a careful human expert - natural graduate-level prose, varied sentences, real transitions, clear argument, disciplinary terms, appropriate caution - without changing evidence, findings or citations. Covers graduate papers, journal articles, critical reviews, proposals, dissertations, business and consulting reports, executive summaries, presentations, notes and reflections. Use for "make this sound natural", "edit for flow", "too robotic", "tighten this", "academic tone", "rewrite this paragraph", "humanize", "polish my draft". Does not hide AI use or target AI detectors.
license: MIT
metadata:
  author: research-atlas
  version: "0.1.0"
  category: writing
---

# Human-tone academic writing

Good academic prose is specific, argued and calm. Most "AI-sounding" text is just vague text: claims without referents, transitions without logic, adjectives instead of evidence. Fix the thinking and the tone follows.

## Procedure

1. **Lock the evidence.** List every claim, number, citation and quote in the passage. These are frozen. Edits may reorder or reword them; they may not change meaning, strength, scope or attribution.
2. **Identify register and reader** ([references/registers.md](references/registers.md)): graduate paper, journal, critical review, proposal, business report, executive summary, reflection, notes. If a `personal-writing-voice` profile exists, load it.
3. **Lint.** Run `python scripts/writing_lint.py <file>` for stock phrases, em-dash density, triplet lists, sentence-length monotony, hedging stacks and causal verbs. Treat the output as prompts for judgment, not rules to satisfy mechanically.
4. **Edit in this order:**
   - Argument: does each paragraph make one point, stated early, supported, then connected to the next?
   - Specificity: replace abstractions with the actual thing ("several factors" → which factors).
   - Sentences: vary length; put the subject and verb early; cut throat-clearing openers.
   - Words: plain over ornate; disciplinary terms where they are the precise word.
   - Caution: match certainty to evidence (design, sample, replication). One hedge per claim, not three.
5. **Compare** before/after for meaning drift. Re-run `scripts/claim_check.py` if the draft has a claim ledger.
6. **Return** the edit plus a short list of substantive changes (not every comma) and any claim you think is under-supported.

## Patterns to avoid (when they add nothing)

Generic openers ("In today's rapidly evolving landscape…"), "delve into", "plays a pivotal role", "game changer", "underscores the significance", "it is important to note that", "furthermore/moreover" at the start of every paragraph, automatic three-item lists, summary conclusions that repeat the introduction, a heading every 80 words, em dashes as all-purpose punctuation, empty intensifiers ("crucial", "robust", "seamless"). Full list with replacements: [references/patterns.md](references/patterns.md).

## Never

- Invent personal experiences, opinions, interviews, quotes or data.
- Add deliberate errors or "human noise".
- Change findings, strength of claims or who said what.
- Help conceal AI involvement or evade detection or plagiarism systems. If asked, say so plainly and offer an honest AI-use disclosure instead ([references/disclosure.md](references/disclosure.md)).

## Examples

Side-by-side edits for eight registers: [references/examples.md](references/examples.md).
