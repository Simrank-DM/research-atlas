---
name: personal-writing-voice
description: Builds and applies an editable writing-voice profile from the user's own samples - vocabulary, sentence length, formality, paragraphing, transitions, analytical depth, use of first person, formatting habits and reflection style - so edits and drafts sound like the user. Use for "learn my writing style", "make it sound like me", "use my voice", "update my style profile". Requires the user's own writing; never imitates other people.
license: MIT
metadata:
  author: research-atlas
  version: "0.1.0"
  category: writing
---

# Personal writing voice

## Build a profile

1. Ask for 3–5 samples the user wrote themselves (ideally 2,000+ words total, mixed registers). Do not use AI-edited text as a sample unless the user says it reflects their voice.
2. Describe, with short quoted evidence from the samples: typical sentence length and variation, vocabulary level and favourite constructions, formality, paragraph length, how they open and close, transitions they actually use, first-person use, hedging habits, formatting habits (bullets, headings), how they reflect.
3. Write `knowledge-base/05-templates/writing-profile.yaml` from `assets/writing-profile.yaml`. Show it to the user to correct. The profile is theirs to edit.

## Apply

`human-tone-academic-writing` loads the profile and edits toward it, within the register's requirements. Evidence rules still win over style.

## Update

When the user edits a draft, compare their edit to the profile and propose profile changes; apply only with approval.

## Never

Invent experiences "in their voice"; imitate a named third party's style for submission as the user's own.
