import datetime as dt
import shutil

import lit_matrix
import new_run
from conftest import ROOT


def test_missing_values_stay_missing_and_label_is_weakest():
    fm = {"source_id": "SRC-x", "fields": {
        "sample": {"value": None, "label": "missing", "anchor": None},
        "design": {"value": "survey", "label": "reported", "anchor": "p. 2"},
        "main_findings": {"value": "X relates to Y", "label": "ai-inference", "anchor": "Table 1"},
    }}
    row = lit_matrix.note_to_row(fm)
    assert row["sample"] == ""                      # incomplete paper: no invented sample
    assert row["effect_sizes"] == ""
    assert row["label"] == "ai-inference"
    assert "design: p. 2" in row["page_anchor"]


def test_build_from_example(tmp_path):
    kb = tmp_path / "kb"
    shutil.copytree(ROOT / "examples/fictional-study/knowledge-base", kb)
    rows = lit_matrix.build(kb)
    assert len(rows) == 1 and rows[0]["effect_sizes"] == ""


def test_run_ids_increment(tmp_path):
    today = dt.date.today()
    ids = [new_run.add_run(tmp_path, script="a.R", output="out.txt") for _ in range(3)]
    assert ids == [f"RUN-{today:%Y%m%d}-0{i}" for i in (1, 2, 3)]
    assert new_run.next_run_id(["RUN-20261202-09"], dt.date(2026, 12, 2)) == "RUN-20261202-10"
