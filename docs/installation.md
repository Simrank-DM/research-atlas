# Installation

Requirements: Python 3.10+, PyYAML, pytest (dev). Optional: R (lavaan, semTools, renv), Quarto CLI, a LaTeX distribution for PDF, Zotero with Better BibTeX.

## Claude Code

Option A, plugin (skills + agents together): add this repository as a plugin source in Claude Code (it contains `.claude-plugin/plugin.json`; skills are read from `skills/` and agents from `agents/`). Specializations live in `specializations/`; copy the ones you want into `skills/` of your installed copy, or install them by option B.

Option B, copy skills:

```bash
mkdir -p ~/.claude/skills ~/.claude/agents
cp -r skills/* ~/.claude/skills/
cp -r specializations/*/ ~/.claude/skills/     # or copy only the specializations you want
cp agents/*.md ~/.claude/agents/
```

Shared scripts are referenced as `scripts/...` from the repository root, so run Claude Code from a clone of this repository (or copy `scripts/` into your project).

Check current Claude Code documentation for plugin installation commands; they change between versions.

## Claude apps

Zip one skill folder at a time (the zip must contain the folder with `SKILL.md` at its root) and upload it as a skill. Scripts that a skill references from the repo root are not included in a single-skill zip; the procedures still work, but the automatic checks need the repo.

## Codex

Codex reads `AGENTS.md` at the repo root. Skills use the open Agent Skills format; place skill folders where your Codex version loads skills from (see Codex docs).

## Verify the install

```bash
python scripts/validate_skills.py && python -m pytest -q
```
