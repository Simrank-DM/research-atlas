#!/usr/bin/env python3
"""Validate research-organizer registers and print dashboard metrics.

Usage:
  python scripts/registers.py knowledge-base            # validate
  python scripts/registers.py knowledge-base --summary  # validate + metrics
  python scripts/registers.py knowledge-base --init     # create missing empty registers
Registers live in <root>/01-registers/. Schema: scripts/register_schema.json.
"""
from __future__ import annotations

import argparse
import re
import sys
from collections import Counter
from pathlib import Path

from _common import load_schema, normalize_doi, read_csv, write_csv

DATE_RE = re.compile(r"^\d{4}-\d{2}-\d{2}([T ]\d{2}:\d{2}(:\d{2})?(Z|[+-]\d{2}:?\d{2})?)?$")


def reg_dir(root: Path) -> Path:
    return root / "01-registers" if (root / "01-registers").is_dir() else root


def validate(root: Path) -> tuple[list[str], dict[str, list[dict]]]:
    schema = load_schema()
    vocab, regs = schema["vocab"], schema["registers"]
    d = reg_dir(root)
    errors: list[str] = []
    data: dict[str, list[dict]] = {}

    for fname, spec in regs.items():
        p = d / fname
        if not p.exists():
            continue
        cols, rows = read_csv(p)
        data[fname] = rows
        missing_cols = [c for c in spec["columns"] if c not in cols]
        if missing_cols:
            errors.append(f"{fname}: missing columns {missing_cols}")
        key = spec.get("key")
        seen: set[str] = set()
        uniq = {u: {} for u in spec.get("unique", [])}
        for i, r in enumerate(rows, start=2):
            where = f"{fname}:{i}"
            for c in spec.get("required", []):
                if not r.get(c):
                    errors.append(f"{where}: '{c}' is required")
            if key and r.get(key):
                if r[key] in seen:
                    errors.append(f"{where}: duplicate {key} '{r[key]}'")
                seen.add(r[key])
            for col, vname in spec.get("enums", {}).items():
                v = r.get(col, "")
                if v and v not in vocab[vname]:
                    errors.append(f"{where}: {col}='{v}' not in {vname} {vocab[vname]}")
            for col in spec.get("dates", []):
                v = r.get(col, "")
                if v and not DATE_RE.match(v):
                    errors.append(f"{where}: {col}='{v}' is not an ISO date")
            for col in uniq:
                v = normalize_doi(r.get(col)) if col == "doi" else r.get(col, "")
                if col == "doi" and r.get(col) and not v:
                    errors.append(f"{where}: doi '{r.get(col)}' is not a valid DOI")
                if v:
                    if v in uniq[col]:
                        errors.append(f"{where}: duplicate {col} '{v}' (also row {uniq[col][v]})")
                    uniq[col][v] = i

    # foreign keys
    for fname, spec in regs.items():
        if fname not in data:
            continue
        for col, target in spec.get("fk", {}).items():
            tkey = regs[target]["key"]
            tvals = {r.get(tkey) for r in data.get(target, [])}
            for i, r in enumerate(data[fname], start=2):
                v = r.get(col, "")
                if v and v not in tvals:
                    errors.append(f"{fname}:{i}: {col}='{v}' not found in {target}")

    # house rules
    for i, r in enumerate(data.get("claims.csv", []), start=2):
        if r.get("claim_type") in ("reported", "author-interpretation"):
            if not r.get("source_id") or not r.get("location"):
                errors.append(f"claims.csv:{i}: {r.get('claim_type')} claim needs source_id and location")
    for i, r in enumerate(data.get("matrix.csv", []), start=2):
        if r.get("label") == "reported" and not r.get("page_anchor"):
            errors.append(f"matrix.csv:{i}: reported row needs page_anchor")
    for i, r in enumerate(data.get("screening.csv", []), start=2):
        if r.get("decision") == "exclude" and not r.get("reason"):
            errors.append(f"screening.csv:{i}: exclusion needs a reason")
    return errors, data


def summary(data: dict[str, list[dict]]) -> str:
    out = []
    srcs = data.get("sources.csv", [])
    out.append(f"sources: {len(srcs)}  by verification: {dict(Counter(s.get('verification_status') for s in srcs))}")
    read = Counter(s.get("reading_status") for s in srcs)
    out.append(f"reading: {dict(read)}")
    claims = data.get("claims.csv", [])
    out.append(f"claims: {len(claims)}  by support: {dict(Counter(c.get('support_status') for c in claims))}")
    missing = [c for c in claims if c.get("claim_type") == "reported" and (not c.get("source_id") or not c.get("location"))]
    out.append(f"missing citations/anchors: {len(missing)}")
    conflicts = sum(1 for r in data.get("matrix.csv", []) if r.get("verification_status") == "conflicting")
    out.append(f"contradictions (matrix rows conflicting): {conflicts}")
    for a in sorted(data.get("assignments.csv", []), key=lambda r: r.get("due_date") or "9999"):
        if a.get("status") in ("done", "submitted", "archived"):
            continue
        due = a.get("due_date") or "no date"
        if a.get("due_date_confirmed") != "yes":
            due += " (confirm)"
        out.append(f"DUE {a.get('assignment_id')}: {a.get('title')} · {due} · {a.get('status')} · next: {a.get('next_action') or '-'}")
    blocked = [t for t in data.get("tasks.csv", []) if t.get("status") == "blocked"]
    for t in blocked:
        out.append(f"BLOCKED {t.get('task_id')}: {t.get('title')} · waiting on {t.get('blocked_by') or '?'}")
    return "\n".join(out)


def init(root: Path) -> list[Path]:
    schema = load_schema()
    d = root / "01-registers"
    made = []
    for fname, spec in schema["registers"].items():
        p = d / fname
        if not p.exists():
            write_csv(p, spec["columns"], [])
            made.append(p)
    return made


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("root", type=Path)
    ap.add_argument("--summary", action="store_true")
    ap.add_argument("--init", action="store_true")
    a = ap.parse_args()
    if a.init:
        for p in init(a.root):
            print("created", p)
    errors, data = validate(a.root)
    for e in errors:
        print("ERROR", e)
    print(f"{sum(len(v) for v in data.values())} rows in {len(data)} registers, {len(errors)} errors")
    if a.summary:
        print(summary(data))
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())
