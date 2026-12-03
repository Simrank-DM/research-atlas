#!/usr/bin/env python3
"""Append an analysis run to runs.csv with a fresh run ID.

Usage: python scripts/new_run.py --root knowledge-base --project PRJ-x --script code/cfa.R --output results/cfa.txt \
         --spec "CFA 3 factors MLR" --dataset survey_v1 --assumptions yes
"""
from __future__ import annotations

import argparse
import datetime as dt
from pathlib import Path

from _common import load_schema, read_csv, write_csv


def next_run_id(existing: list[str], today: dt.date) -> str:
    prefix = f"RUN-{today:%Y%m%d}-"
    n = [int(r.rsplit("-", 1)[1]) for r in existing if r.startswith(prefix) and r.rsplit("-", 1)[1].isdigit()]
    return f"{prefix}{(max(n) + 1) if n else 1:02d}"


def add_run(root: Path, **kw) -> str:
    reg = root / "01-registers"
    path = reg / "runs.csv"
    cols = load_schema()["registers"]["runs.csv"]["columns"]
    rows = read_csv(path)[1] if path.exists() else []
    now = dt.datetime.now().replace(microsecond=0)
    run_id = next_run_id([r["run_id"] for r in rows], now.date())
    rows.append({"run_id": run_id, "project_id": kw.get("project", ""), "dataset_version": kw.get("dataset", ""),
                 "script_path": kw["script"], "model_spec": kw.get("spec", ""), "output_path": kw["output"],
                 "assumptions_checked": kw.get("assumptions", "no"), "executed_at": now.isoformat()})
    write_csv(path, cols, rows)
    return run_id


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--root", type=Path, default=Path("knowledge-base"))
    ap.add_argument("--project", default="")
    ap.add_argument("--script", required=True)
    ap.add_argument("--output", required=True)
    ap.add_argument("--spec", default="")
    ap.add_argument("--dataset", default="")
    ap.add_argument("--assumptions", choices=["yes", "no"], default="no")
    a = ap.parse_args()
    print(add_run(a.root, project=a.project, script=a.script, output=a.output, spec=a.spec,
                  dataset=a.dataset, assumptions=a.assumptions))
