#!/usr/bin/env python3
"""Build matrix.csv from paper notes (knowledge-base/03-notes/*.md, frontmatter format in templates/paper-note.md).

Missing fields stay empty. Each cell keeps its label; the row label is the weakest label present
(ai-inference < author-interpretation < reported).

Usage: python scripts/lit_matrix.py knowledge-base
"""
from __future__ import annotations

import sys
from pathlib import Path

from _common import load_schema, read_csv, split_frontmatter, write_csv

FIELDS = ["research_question", "theory", "constructs", "design", "sample", "method", "main_findings", "effect_sizes", "limitations"]
RANK = {"reported": 3, "author-interpretation": 2, "ai-inference": 1}


def note_to_row(fm: dict) -> dict:
    fields = fm.get("fields") or {}
    row = {"source_id": fm.get("source_id", ""), "study_id": fm.get("study_id", "") or ""}
    labels, anchors = [], []
    for f in FIELDS:
        cell = fields.get(f) or {}
        val, label, anchor = cell.get("value"), cell.get("label"), cell.get("anchor")
        if label == "missing" or val in (None, "", []):
            row[f] = ""
            continue
        if isinstance(val, list):
            val = "; ".join(map(str, val))
        tag = label or "unlabelled"
        row[f] = f"{val} [{tag}{'; ' + str(anchor) if anchor else ''}]"
        if label in RANK:
            labels.append(label)
        if anchor:
            anchors.append(f"{f}: {anchor}")
    row["label"] = min(labels, key=lambda l: RANK[l]) if labels else "missing"
    row["page_anchor"] = " | ".join(anchors)
    row["verification_status"] = fm.get("verification_status", "unverified")
    return row


def build(root: Path) -> list[dict]:
    notes_dir = root / "03-notes"
    reg = root / "01-registers"
    src_status = {}
    if (reg / "sources.csv").exists():
        src_status = {r["source_id"]: r.get("verification_status", "") for r in read_csv(reg / "sources.csv")[1]}
    rows = []
    for p in sorted(notes_dir.glob("*.md")):
        fm, _ = split_frontmatter(p.read_text(encoding="utf-8"))
        if not fm or not fm.get("source_id"):
            continue
        row = note_to_row(fm)
        if src_status.get(row["source_id"]):
            row["verification_status"] = src_status[row["source_id"]]
        rows.append(row)
    cols = load_schema()["registers"]["matrix.csv"]["columns"]
    write_csv(reg / "matrix.csv", cols, rows)
    return rows


if __name__ == "__main__":
    root = Path(sys.argv[1]) if len(sys.argv) > 1 else Path("knowledge-base")
    rows = build(root)
    print(f"matrix.csv written with {len(rows)} rows")
