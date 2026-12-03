#!/usr/bin/env python3
"""Advisory linter for stock phrasing and monotony in prose. It prompts judgment; it does not rewrite,
and it is not a tool for evading AI detectors.

Usage: python scripts/writing_lint.py draft.md [--json] [--fail-on N]
"""
from __future__ import annotations

import argparse
import json
import re
import statistics
import sys
from pathlib import Path

STOCK = [
    r"in today'?s (rapidly )?(evolving|changing|digital|fast-paced)", r"\bdelve[sd]? into\b", r"\bdelving into\b",
    r"plays? an? (pivotal|crucial|vital|key) role", r"\bgame[- ]changer\b", r"underscores? the (significance|importance)",
    r"it is (important|worth|crucial) to note that", r"navigat(e|ing) the complexit", r"\bin the realm of\b",
    r"\ba testament to\b", r"\brich tapestry\b", r"\bseamless(ly)?\b", r"\bunlock(s|ing)? (the )?(full )?potential\b",
    r"\bever-evolving\b", r"\bmultifaceted\b", r"\bin conclusion, this (paper|study|essay) has\b", r"\bharness(ing)? the power\b",
    r"\bat the end of the day\b", r"\bparadigm shift\b", r"\brevolutioniz(e|es|ing)\b",
]
CONNECTORS = r"^(Furthermore|Moreover|Additionally|In addition|Notably|Importantly|Overall|Ultimately)\b"
HEDGE_STACK = r"\b(may|might|could) (potentially|possibly|perhaps|arguably)\b|\bsomewhat arguably\b|\bpossibly suggest"
CAUSAL = r"\b(drives?|caus(e|es|ed)|leads? to|results? in|boosts?|fuels?|triggers?)\b"
TRIAD = r"\b\w+, \w+,? and \w+\b"


def lint(text: str) -> dict:
    body = re.sub(r"```.*?```", "", text, flags=re.S)
    words = re.findall(r"\b\w+\b", body)
    n_words = max(len(words), 1)
    findings = []
    for ln, line in enumerate(body.splitlines(), start=1):
        for pat in STOCK:
            for m in re.finditer(pat, line, re.I):
                findings.append({"line": ln, "type": "stock_phrase", "text": m.group(0)})
        for m in re.finditer(HEDGE_STACK, line, re.I):
            findings.append({"line": ln, "type": "stacked_hedge", "text": m.group(0)})
        for m in re.finditer(CAUSAL, line, re.I):
            findings.append({"line": ln, "type": "causal_verb_check_design", "text": m.group(0)})
    paras = [p.strip() for p in re.split(r"\n\s*\n", body) if p.strip() and not p.strip().startswith("#")]
    sents = [s for p in paras for s in re.split(r"(?<=[.!?])\s+", p.replace("\n", " ")) if len(s.split()) > 2]
    lengths = [len(s.split()) for s in sents]
    conn = sum(1 for p in paras if re.match(CONNECTORS, p))
    em = body.count("—") + len(re.findall(r"\s--\s", body))
    triads = len(re.findall(TRIAD, body))
    metrics = {
        "words": len(words),
        "sentences": len(sents),
        "mean_sentence_words": round(statistics.mean(lengths), 1) if lengths else 0,
        "sentence_length_sd": round(statistics.pstdev(lengths), 1) if len(lengths) > 1 else 0,
        "em_dashes_per_1000_words": round(em * 1000 / n_words, 1),
        "paragraphs_opening_with_connector": f"{conn}/{len(paras)}",
        "triplet_lists_per_1000_words": round(triads * 1000 / n_words, 1),
    }
    notes = []
    if metrics["sentence_length_sd"] and metrics["sentence_length_sd"] < 4 and len(lengths) >= 6:
        notes.append("sentence lengths are very uniform; vary them")
    if metrics["em_dashes_per_1000_words"] > 8:
        notes.append("heavy em-dash use; prefer commas, colons or new sentences")
    if paras and conn / len(paras) > 0.3:
        notes.append("many paragraphs open with stock connectors; use the actual logical relation")
    if metrics["triplet_lists_per_1000_words"] > 6:
        notes.append("frequent three-item lists; use as many items as there are")
    return {"metrics": metrics, "findings": findings, "notes": notes}


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("file", type=Path)
    ap.add_argument("--json", action="store_true")
    ap.add_argument("--fail-on", type=int, default=None, help="exit 1 if stock_phrase findings exceed N")
    a = ap.parse_args()
    res = lint(a.file.read_text(encoding="utf-8"))
    if a.json:
        print(json.dumps(res, indent=2))
    else:
        for k, v in res["metrics"].items():
            print(f"{k}: {v}")
        for f in res["findings"]:
            print(f"line {f['line']}: {f['type']}: {f['text']}")
        for n in res["notes"]:
            print("NOTE", n)
    stock = sum(1 for f in res["findings"] if f["type"] == "stock_phrase")
    return 1 if a.fail_on is not None and stock > a.fail_on else 0


if __name__ == "__main__":
    sys.exit(main())
