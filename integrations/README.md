# Integrations

Status labels: **native** (works with files in this repo, no extra code), **via third-party** (needs another tool you install and review), **proposed** (not built yet).

| Tool | Status | How |
|---|---|---|
| Claude Code | native | Install as a plugin (`.claude-plugin/plugin.json`; skills and agents are discovered from `skills/` and `agents/`), or copy skill folders into `~/.claude/skills/` (personal) or `.claude/skills/` (project). See `docs/installation.md`. |
| Claude apps (claude.ai) | native | Zip a single skill folder and upload it as a skill. Upload only the skills you use; each zip must contain the folder with `SKILL.md` at its root. |
| Codex | native (Agent Skills format) | Codex reads `AGENTS.md`. For skills, place folders where your Codex version loads skills from; check current Codex documentation, as the location has changed between versions. |
| Zotero | native via export; MCP via third-party | Export your collection as Better BibTeX (`.bib`) to `knowledge-base/02-library/bibliography.bib`, then `bib_tools.py to-sources`. Store `zotero_key` in `sources.csv`. A Zotero MCP server can give agents read access; review its write permissions first. |
| Obsidian | native | Open `knowledge-base/` as a vault. Notes use YAML frontmatter and `[[SRC-…]]` links work as wiki links. Keep bibliographic truth in Zotero/`sources.csv`. |
| Quarto | native | `quarto-publisher` skill; reports read from registers and run outputs. |
| R / RStudio / Positron | native | Templates in `skills/statistical-analysis/assets/`; use `renv`. |
| Jupyter | native | Same rules: notebooks read processed data and save outputs with run IDs. |
| Google Drive / Notion | proposed | Export/import CSV registers manually for now. |
| GitHub | native | Version the repo and your (private) knowledge base. Keep licensed PDFs and raw data out of public repos. |
