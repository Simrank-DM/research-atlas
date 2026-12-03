#!/usr/bin/env python3
"""Validate every skill folder against the Agent Skills specification (agentskills.io/specification)
plus Research Atlas house rules.

Usage: python scripts/validate_skills.py [skill_dir ...]
Exit code 1 if any error.
"""
from __future__ import annotations

import re
import sys
from pathlib import Path

from _common import REPO_ROOT, split_frontmatter

NAME_RE = re.compile(r"^[a-z0-9]+(-[a-z0-9]+)*$")
LINK_RE = re.compile(r"\]\(((?!https?://|#|mailto:)[^)\s]+)\)")
ALLOWED_FIELDS = {"name", "description", "license", "compatibility", "metadata", "allowed-tools"}
SKILL_ROOTS = ["skills", "specializations"]


def validate_skill(skill_dir: Path) -> list[str]:
    errors: list[str] = []
    md = skill_dir / "SKILL.md"
    if not md.exists():
        return [f"{skill_dir}: missing SKILL.md"]
    text = md.read_text(encoding="utf-8")
    try:
        fm, body = split_frontmatter(text)
    except Exception as e:  # yaml error
        return [f"{md}: invalid YAML frontmatter ({e})"]
    if fm is None:
        return [f"{md}: no YAML frontmatter"]

    unknown = set(fm) - ALLOWED_FIELDS
    if unknown:
        errors.append(f"{md}: unknown frontmatter fields {sorted(unknown)}")

    name = fm.get("name")
    if not isinstance(name, str) or not name:
        errors.append(f"{md}: 'name' is required")
    else:
        if len(name) > 64:
            errors.append(f"{md}: name longer than 64 chars")
        if not NAME_RE.match(name):
            errors.append(f"{md}: name '{name}' must be lowercase a-z0-9 and single hyphens, no leading/trailing hyphen")
        if name != skill_dir.name:
            errors.append(f"{md}: name '{name}' must match directory '{skill_dir.name}'")

    desc = fm.get("description")
    if not isinstance(desc, str) or not desc.strip():
        errors.append(f"{md}: 'description' is required")
    elif len(desc) > 1024:
        errors.append(f"{md}: description is {len(desc)} chars (max 1024)")
    elif not re.search(r"\b(use (for|when|to)|use it)\b", desc, re.I):
        errors.append(f"{md}: description should say when to use the skill")

    comp = fm.get("compatibility")
    if comp is not None and (not isinstance(comp, str) or not 1 <= len(comp) <= 500):
        errors.append(f"{md}: compatibility must be 1-500 chars")

    meta = fm.get("metadata")
    if meta is not None:
        if not isinstance(meta, dict) or not all(isinstance(k, str) and isinstance(v, str) for k, v in meta.items()):
            errors.append(f"{md}: metadata must map strings to strings (quote numbers like \"0.1.0\")")

    lines = body.count("\n") + 1
    if lines > 500:
        errors.append(f"{md}: body is {lines} lines (keep under 500; move detail to references/)")

    for target in LINK_RE.findall(body):
        target = target.split("#")[0]
        if target and not (skill_dir / target).exists() and not (REPO_ROOT / target).exists():
            errors.append(f"{md}: broken link '{target}'")
    return errors


def find_skills(roots: list[Path]) -> list[Path]:
    out = []
    for root in roots:
        if (root / "SKILL.md").exists():
            out.append(root)
        elif root.is_dir():
            out.extend(sorted(p.parent for p in root.glob("*/SKILL.md")))
    return out


def main(argv: list[str]) -> int:
    roots = [Path(a) for a in argv] or [REPO_ROOT / r for r in SKILL_ROOTS]
    skills = find_skills(roots)
    names: dict[str, Path] = {}
    errors: list[str] = []
    for s in skills:
        errors.extend(validate_skill(s))
        if s.name in names:
            errors.append(f"duplicate skill name '{s.name}': {names[s.name]} and {s}")
        names[s.name] = s
    for e in errors:
        print("ERROR", e)
    print(f"{len(skills)} skills checked, {len(errors)} errors")
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
