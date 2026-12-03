#!/usr/bin/env python3
"""Check a draft against the claim ledger and run log.

Convention: tag claims in the draft with [CLM-...] and numbers from analysis with [RUN-...].
Example: "Trust mediated the effect (indirect = 0.12, 95% CI [0.05, 0.20]) [RUN-20261202-01]."

Usage: python scripts/claim_check.py draft.qmd knowledge-base [--strict] [--stale-years 5]
Blocking (exit 1): unknown CLM/RUN tags, unsupported or conflicting claims, claims resting on retracted
sources, reported claims without anchors. With --strict, untraced numbers also block.
"""
from __future__ import annotations

import argparse
import datetime as dt
import re
import sys
from pathlib import Path

from _common import read_csv

TAG_RE = re.compile(r"\[(CLM-[A-Za-z0-9\-]+|RUN-[A-Za-z0-9\-]+)\]")
NUM_RE = re.compile(
    r"\d+(?:\.\d+)?\s*%"            # percentages
    r"|\b[pnNrtFdβb]\s*[=<>≤≥]\s*-?\d*\.?\d"  # p = .03, n = 212, r = .4, t = 2.1
    r"|[=<>]\s*-?\d*\.\d+"           # = .32
    r"|[$€£]\s?\d"                   # money
    r"|\b\d{1,3}(?:,\d{3})+\b"       # 1,000
    r"|\b\d+\.\d+\b"                 # decimals
)


def strip_non_prose(text: str) -> str:
    text = re.sub(r"\A---\n.*?\n---\n", "", text, flags=re.S)       # YAML header
    text = re.sub(r"```.*?```", "", text, flags=re.S)                 # code blocks
    text = re.sub(r"^\s*#.*$", "", text, flags=re.M)                 # headings
    text = re.sub(r"\]\([^)]*\)", "]", text)                          # link targets
    return text


def sentences(text: str) -> list[str]:
    paras = [p.strip() for p in re.split(r"\n\s*\n", text) if p.strip()]
    out = []
    for p in paras:
        out.extend(s.strip() for s in re.split(r"(?<=[.!?])\s+(?=[A-Z\[(\"'])", p.replace("\n", " ")) if s.strip())
    return out


def check(draft: Path, root: Path, strict: bool = False, stale_years: int = 5, today: dt.date | None = None) -> dict:
    reg = root / "01-registers" if (root / "01-registers").is_dir() else root
    claims = {r["claim_id"]: r for r in read_csv(reg / "claims.csv")[1]} if (reg / "claims.csv").exists() else {}
    runs = {r["run_id"]: r for r in read_csv(reg / "runs.csv")[1]} if (reg / "runs.csv").exists() else {}
    sources = {r["source_id"]: r for r in read_csv(reg / "sources.csv")[1]} if (reg / "sources.csv").exists() else {}
    today = today or dt.date.today()
    blocking, warnings = [], []

    for s in sentences(strip_non_prose(draft.read_text(encoding="utf-8"))):
        tags = TAG_RE.findall(s)
        short = (s[:110] + "…") if len(s) > 110 else s
        for t in tags:
            if t.startswith("RUN-"):
                if t not in runs:
                    blocking.append(f"unknown run {t}: {short}")
                elif not runs[t].get("output_path"):
                    blocking.append(f"run {t} has no output_path: {short}")
                continue
            c = claims.get(t)
            if not c:
                blocking.append(f"unknown claim {t}: {short}")
                continue
            st = c.get("support_status")
            if st in ("unsupported", "conflicting"):
                blocking.append(f"{t} is {st}: {short}")
            elif st in ("pending", ""):
                warnings.append(f"{t} not yet checked (pending): {short}")
            if c.get("claim_type") in ("reported", "author-interpretation") and (not c.get("source_id") or not c.get("location")):
                blocking.append(f"{t} lacks source_id/location in ledger")
            src = sources.get(c.get("source_id", ""))
            if src:
                if src.get("verification_status") == "retracted" or src.get("retraction_status") == "retracted":
                    blocking.append(f"{t} rests on retracted source {src['source_id']}")
                yr = src.get("year", "")
                if NUM_RE.search(s) and yr.isdigit() and today.year - int(yr) > stale_years:
                    warnings.append(f"{t} cites a {yr} source for a number; check it is still current: {short}")
        if NUM_RE.search(s) and not tags:
            msg = f"untraced number (no CLM/RUN tag): {short}"
            (blocking if strict else warnings).append(msg)
    return {"blocking": blocking, "warnings": warnings}


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("draft", type=Path)
    ap.add_argument("root", type=Path)
    ap.add_argument("--strict", action="store_true")
    ap.add_argument("--stale-years", type=int, default=5)
    a = ap.parse_args()
    res = check(a.draft, a.root, a.strict, a.stale_years)
    for b in res["blocking"]:
        print("BLOCKING", b)
    for w in res["warnings"]:
        print("WARN    ", w)
    print(f"{len(res['blocking'])} blocking, {len(res['warnings'])} warnings")
    return 1 if res["blocking"] else 0


if __name__ == "__main__":
    sys.exit(main())
