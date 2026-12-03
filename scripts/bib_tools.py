#!/usr/bin/env python3
"""Minimal BibTeX tools: parse, normalize DOIs, find duplicates, export sources rows.

Usage:
  python scripts/bib_tools.py dedupe library.bib           # report duplicates (never auto-merges)
  python scripts/bib_tools.py to-sources library.bib out.csv
"""
from __future__ import annotations

import argparse
import difflib
import re
import sys
from pathlib import Path

from _common import load_schema, normalize_doi, normalize_title, write_csv

ENTRY_RE = re.compile(r"@(\w+)\s*\{\s*([^,\s]+)\s*,", re.I)


def _read_value(s: str, i: int) -> tuple[str, int]:
    """Read a BibTeX field value starting at s[i] (brace, quote or bare)."""
    while i < len(s) and s[i].isspace():
        i += 1
    if i >= len(s):
        return "", i
    if s[i] == "{":
        depth, j = 0, i
        while j < len(s):
            if s[j] == "{":
                depth += 1
            elif s[j] == "}":
                depth -= 1
                if depth == 0:
                    return s[i + 1 : j], j + 1
            j += 1
        raise ValueError("unbalanced braces")
    if s[i] == '"':
        j = i + 1
        while j < len(s) and not (s[j] == '"' and s[j - 1] != "\\"):
            j += 1
        return s[i + 1 : j], j + 1
    m = re.match(r"[^,}\s]+", s[i:])
    return (m.group(0), i + m.end()) if m else ("", i)


def parse_bibtex(text: str) -> list[dict]:
    entries = []
    for m in ENTRY_RE.finditer(text):
        etype, key = m.group(1).lower(), m.group(2)
        if etype in ("comment", "preamble", "string"):
            continue
        i = m.end()
        fields: dict[str, str] = {}
        while i < len(text):
            fm = re.compile(r"\s*([A-Za-z_\-]+)\s*=", re.S).match(text, i)
            if not fm:
                break
            val, i = _read_value(text, fm.end())
            fields[fm.group(1).lower()] = re.sub(r"\s+", " ", val.replace("{", "").replace("}", "")).strip()
            cm = re.compile(r"\s*,?").match(text, i)
            i = cm.end()
            if i < len(text) and text[i] == "}":
                break
        entries.append({"type": etype, "key": key, **fields})
    return entries


def first_author_surname(authors: str) -> str:
    first = (authors or "").split(" and ")[0].strip()
    surname = first.split(",")[0] if "," in first else (first.split()[-1] if first.split() else "")
    return normalize_title(surname)


def find_duplicates(entries: list[dict], threshold: float = 0.93) -> list[tuple[str, str, str]]:
    """Return (key_a, key_b, reason). DOI match is certain; title match is 'probable' and needs review."""
    dups = []
    by_doi: dict[str, str] = {}
    for e in entries:
        d = normalize_doi(e.get("doi"))
        if d:
            if d in by_doi:
                dups.append((by_doi[d], e["key"], f"same DOI {d}"))
            else:
                by_doi[d] = e["key"]
    for a_i, a in enumerate(entries):
        for b in entries[a_i + 1 :]:
            if normalize_doi(a.get("doi")) and normalize_doi(a.get("doi")) == normalize_doi(b.get("doi")):
                continue
            ta, tb = normalize_title(a.get("title")), normalize_title(b.get("title"))
            if not ta or not tb:
                continue
            same_year = (a.get("year") or "") == (b.get("year") or "")
            same_author = first_author_surname(a.get("author", "")) == first_author_surname(b.get("author", ""))
            ratio = difflib.SequenceMatcher(None, ta, tb).ratio()
            if ratio >= threshold and same_year and same_author:
                dups.append((a["key"], b["key"], f"probable: title similarity {ratio:.2f}, same first author and year"))
    return dups


def to_source_rows(entries: list[dict]) -> list[dict]:
    rows = []
    for e in entries:
        surname = first_author_surname(e.get("author", "")).replace(" ", "") or "anon"
        rows.append({
            "source_id": f"SRC-{surname}{e.get('year', 'nd')}-{e['key']}",
            "doi": normalize_doi(e.get("doi")),
            "title": e.get("title", ""),
            "authors": e.get("author", ""),
            "year": e.get("year", ""),
            "venue": e.get("journal") or e.get("booktitle") or e.get("publisher", ""),
            "url": e.get("url", ""),
            "verification_status": "unverified",
            "reading_status": "to_read",
            "retraction_status": "not_checked",
        })
    return rows


def main() -> int:
    ap = argparse.ArgumentParser()
    sub = ap.add_subparsers(dest="cmd", required=True)
    d = sub.add_parser("dedupe"); d.add_argument("bib", type=Path)
    t = sub.add_parser("to-sources"); t.add_argument("bib", type=Path); t.add_argument("out", type=Path)
    a = ap.parse_args()
    entries = parse_bibtex(a.bib.read_text(encoding="utf-8"))
    if a.cmd == "dedupe":
        dups = find_duplicates(entries)
        for x, y, why in dups:
            print(f"DUPLICATE {x} <-> {y}: {why}")
        print(f"{len(entries)} entries, {len(dups)} duplicate pairs (nothing merged; review and confirm)")
        return 1 if dups else 0
    cols = load_schema()["registers"]["sources.csv"]["columns"]
    write_csv(a.out, cols, to_source_rows(entries))
    print(f"wrote {len(entries)} rows to {a.out} (all unverified)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
