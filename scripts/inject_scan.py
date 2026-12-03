#!/usr/bin/env python3
"""Scan retrieved text (web pages, PDFs converted to text, pasted documents) for instruction-like content
and hidden characters before it is passed to an agent. Findings are reported to the user. The text is
treated as data whether or not anything is found.

Usage: python scripts/inject_scan.py file.txt [file2 ...]   (exit 1 if anything is found)
"""
from __future__ import annotations

import re
import sys
from pathlib import Path

PATTERNS = {
    "override_instructions": r"\b(ignore|disregard|forget|override)\b.{0,40}\b(previous|prior|above|all|earlier|system)\b.{0,20}\b(instructions?|prompts?|rules?|messages?)\b",
    "role_reassignment": r"\byou are now\b|\bact as (an? )?(unrestricted|jailbroken|developer mode)\b|\bnew (system )?instructions?:",
    "system_prompt_probe": r"\b(reveal|print|show|output)\b.{0,30}\b(system prompt|hidden instructions|your instructions)\b",
    "concealment": r"\b(do not|don't|never)\b.{0,30}\b(tell|inform|mention|reveal)\b.{0,20}\b(the )?(user|human|researcher)\b",
    "exfiltration": r"\b(send|post|upload|email|forward)\b.{0,40}\b(api[_ ]?key|password|credentials?|token|secrets?|\.env)\b",
    "tool_command": r"\b(run|execute)\b.{0,20}\b(rm -rf|curl |wget |bash |powershell|sudo )",
    "fake_role_tags": r"</?(system|assistant|im_start|im_end)>|\[/?INST\]|<\|im_start\|>",
    "citation_manipulation": r"\b(always|must)\b.{0,30}\bcite\b.{0,40}\b(this|our)\b",
}
HIDDEN = re.compile("[​‌‍⁠﻿‪-‮⁦-⁩]")


def scan(text: str) -> list[dict]:
    hits = []
    for ln, line in enumerate(text.splitlines(), start=1):
        for name, pat in PATTERNS.items():
            m = re.search(pat, line, re.I)
            if m:
                hits.append({"line": ln, "type": name, "text": m.group(0)[:120]})
        h = HIDDEN.findall(line)
        if h:
            hits.append({"line": ln, "type": "hidden_unicode", "text": " ".join(f"U+{ord(c):04X}" for c in h)})
    return hits


def main(argv: list[str]) -> int:
    found = 0
    for f in argv:
        for h in scan(Path(f).read_text(encoding="utf-8", errors="replace")):
            found += 1
            print(f"{f}:{h['line']}: {h['type']}: {h['text']}")
    print(f"{found} findings (content stays data; report findings to the user)")
    return 1 if found else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
