import shutil

import registers
from conftest import ROOT

EXAMPLE = ROOT / "examples/fictional-study/knowledge-base"


def copy_example(tmp_path):
    dst = tmp_path / "kb"
    shutil.copytree(EXAMPLE, dst)
    return dst


def append(path, line):
    with path.open("a") as f:
        f.write(line + "\n")


def test_example_is_valid():
    errors, data = registers.validate(EXAMPLE)
    assert errors == []
    assert "claims.csv" in data


def test_bad_enum_duplicate_doi_and_fk(tmp_path):
    kb = copy_example(tmp_path)
    src = kb / "01-registers/sources.csv"
    append(src, "SRC-a,10.1000/xyz,Title A,,2020,,peer_reviewed,,,open,verified,to_read,not_checked,2026-01-01")
    append(src, "SRC-b,https://doi.org/10.1000/XYZ,Title B,,2021,,peer_reviewed,,,open,unverified,to_read,not_checked,2026-01-01")
    append(kb / "01-registers/claims.csv", "CLM-x,PRJ-missing,Some claim,reported,SRC-nope,p. 1,supported,,")
    errors, _ = registers.validate(kb)
    text = "\n".join(errors)
    assert "verification_status='verified'" in text      # a single generic 'verified' is not allowed
    assert "duplicate doi" in text                         # DOI normalisation catches resolver-prefixed duplicates
    assert "project_id='PRJ-missing'" in text
    assert "source_id='SRC-nope'" in text


def test_reported_claim_needs_anchor_and_exclusion_needs_reason(tmp_path):
    kb = copy_example(tmp_path)
    append(kb / "01-registers/claims.csv", "CLM-y,PRJ-demo,Unanchored claim,reported,SRC-leeortiz2024a,,pending,,")
    (kb / "01-registers/screening.csv").write_text(
        "record_id,source_id,stage,reviewer,decision,reason,location,date\nR1,SRC-leeortiz2024a,ta,human1,exclude,,,2026-12-01\n")
    errors, _ = registers.validate(kb)
    assert any("needs source_id and location" in e for e in errors)
    assert any("exclusion needs a reason" in e for e in errors)


def test_summary_flags_unconfirmed_due_date():
    _, data = registers.validate(EXAMPLE)
    assert "(confirm)" in registers.summary(data)


def test_init_creates_all_registers(tmp_path):
    made = registers.init(tmp_path)
    assert len(made) == 10
    errors, _ = registers.validate(tmp_path)
    assert errors == []
