#!/usr/bin/env python3
"""Verify a DOI against Crossref with a title cross-check and a retraction check.

Usage: python scripts/verify_doi.py 10.1177/002224299305700101 --title "Conceptualizing, measuring, and managing customer-based brand equity"
       python scripts/verify_doi.py --sources knowledge-base/01-registers/sources.csv   # checks every row with a DOI, prints proposed updates

Results (never upgraded on uncertainty):
  metadata_verified  DOI resolves and registered title matches (similarity >= 0.90)
  title_mismatch     DOI resolves to a different work            -> register: conflicting  (blocking)
  not_found          Crossref has no such DOI                     -> register: unavailable  (blocking until resolved)
  retracted          Crossref records a retraction for this work  -> register: retracted    (blocking)
  pending            network error, rate limit, timeout           -> register: pending
Set RA_CONTACT_EMAIL to join Crossref's polite pool.
"""
from __future__ import annotations

import argparse
import difflib
import json
import os
import sys
import urllib.error
import urllib.parse
import urllib.request
from pathlib import Path
from typing import Callable

from _common import normalize_doi, normalize_title, read_csv

REGISTER_STATUS = {
    "metadata_verified": "metadata_verified",
    "title_mismatch": "conflicting",
    "not_found": "unavailable",
    "retracted": "retracted",
    "pending": "pending",
    "invalid_doi": "unavailable",
}
RETRACTION_TYPES = {"retraction", "removal", "withdrawal"}


class LookupError_(Exception):
    pass


def crossref_fetch(doi: str, timeout: float = 15.0) -> dict | None:
    """Return Crossref 'message' dict, None if 404. Raise LookupError_ on other failures."""
    url = "https://api.crossref.org/works/" + urllib.parse.quote(doi, safe="/")
    email = os.environ.get("RA_CONTACT_EMAIL")
    if email:
        url += "?mailto=" + urllib.parse.quote(email)
    req = urllib.request.Request(url, headers={"User-Agent": f"research-atlas/0.1 (mailto:{email or 'unset'})"})
    try:
        with urllib.request.urlopen(req, timeout=timeout) as r:
            return json.loads(r.read().decode("utf-8"))["message"]
    except urllib.error.HTTPError as e:
        if e.code == 404:
            return None
        raise LookupError_(f"HTTP {e.code}") from e
    except Exception as e:  # network, timeout, proxy, JSON
        raise LookupError_(str(e)) from e


def _retraction_signal(msg: dict) -> str | None:
    for upd in msg.get("updated-by", []) or []:
        if str(upd.get("type", "")).lower() in RETRACTION_TYPES:
            return f"updated-by {upd.get('type')} {upd.get('DOI', '')}".strip()
    rel = msg.get("relation", {}) or {}
    for k in ("is-retracted-by", "has-retraction"):
        if rel.get(k):
            return k
    titles = " ".join(msg.get("title") or [])
    if titles.strip().lower().startswith(("retracted", "retraction:")):
        return "title marks retraction"
    return None


def verify(doi: str, title: str | None = None, fetch: Callable[[str], dict | None] = crossref_fetch,
           threshold: float = 0.90) -> dict:
    nd = normalize_doi(doi)
    if not nd:
        return {"doi": doi, "result": "invalid_doi", "register_status": "unavailable", "detail": "not a DOI"}
    try:
        msg = fetch(nd)
    except LookupError_ as e:
        return {"doi": nd, "result": "pending", "register_status": "pending", "detail": f"lookup failed: {e}"}
    if msg is None:
        return {"doi": nd, "result": "not_found", "register_status": "unavailable",
                "detail": "Crossref has no record; the work may not exist or use another agency (check doi.org)"}
    reg_title = " ".join(msg.get("title") or [])
    out = {"doi": nd, "registered_title": reg_title, "registered_year": (msg.get("issued", {}).get("date-parts") or [[None]])[0][0],
           "container": " ".join(msg.get("container-title") or [])}
    retr = _retraction_signal(msg)
    if retr:
        return {**out, "result": "retracted", "register_status": "retracted", "detail": retr}
    if title:
        ratio = difflib.SequenceMatcher(None, normalize_title(title), normalize_title(reg_title)).ratio()
        out["title_similarity"] = round(ratio, 3)
        if ratio < threshold:
            return {**out, "result": "title_mismatch", "register_status": "conflicting",
                    "detail": f"DOI points to a different title (similarity {ratio:.2f})"}
        return {**out, "result": "metadata_verified", "register_status": "metadata_verified", "detail": "DOI and title match"}
    return {**out, "result": "pending", "register_status": "pending",
            "detail": "DOI exists but no title supplied to cross-check; confirm the registered title is the intended work"}


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("doi", nargs="?")
    ap.add_argument("--title")
    ap.add_argument("--sources", type=Path, help="sources.csv to check (prints proposed updates; does not write)")
    a = ap.parse_args()
    if a.sources:
        _, rows = read_csv(a.sources)
        blocking = 0
        for r in rows:
            if not r.get("doi"):
                continue
            res = verify(r["doi"], r.get("title"))
            blocking += res["result"] in ("title_mismatch", "not_found", "retracted", "invalid_doi")
            print(json.dumps({"source_id": r.get("source_id"), **res}, ensure_ascii=False))
        return 1 if blocking else 0
    if not a.doi:
        ap.error("give a DOI or --sources")
    res = verify(a.doi, a.title)
    print(json.dumps(res, indent=2, ensure_ascii=False))
    return 0 if res["result"] in ("metadata_verified", "pending") else 1


if __name__ == "__main__":
    sys.exit(main())
