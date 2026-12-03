import datetime as dt
import shutil

import claim_check
from conftest import ROOT

EXAMPLE = ROOT / "examples/fictional-study/knowledge-base"
TODAY = dt.date(2026, 12, 2)


def kb(tmp_path):
    d = tmp_path / "kb"
    shutil.copytree(EXAMPLE, d)
    return d


def draft(tmp_path, text):
    p = tmp_path / "draft.md"
    p.write_text(text)
    return p


def test_example_passes():
    r = claim_check.check(ROOT / "examples/fictional-study/draft.md", EXAMPLE, today=TODAY)
    assert r["blocking"] == []
    assert len(r["warnings"]) == 1


def test_unknown_and_unsupported_claims_block(tmp_path):
    k = kb(tmp_path)
    with (k / "01-registers/claims.csv").open("a") as f:
        f.write("CLM-demo-003,PRJ-demo,Personalization doubles revenue,reported,SRC-leeortiz2024a,p. 9,unsupported,fact-checker,2026-12-02\n")
    r = claim_check.check(draft(tmp_path, "It doubles revenue [CLM-demo-003]. Also [CLM-ghost]."), k, today=TODAY)
    assert any("unsupported" in b for b in r["blocking"])
    assert any("unknown claim CLM-ghost" in b for b in r["blocking"])


def test_retracted_source_blocks(tmp_path):
    k = kb(tmp_path)
    p = k / "01-registers/sources.csv"
    p.write_text(p.read_text().replace("none_found", "retracted"))
    r = claim_check.check(draft(tmp_path, "Privacy concern mattered [CLM-demo-001]."), k, today=TODAY)
    assert any("retracted" in b for b in r["blocking"])


def test_untraced_numbers_warn_and_block_in_strict(tmp_path):
    d = draft(tmp_path, "About 71% of consumers expect personalization. Effects were small (β = .12).")
    r = claim_check.check(d, EXAMPLE, today=TODAY)
    assert len([w for w in r["warnings"] if "untraced number" in w]) == 2
    rs = claim_check.check(d, EXAMPLE, strict=True, today=TODAY)
    assert len(rs["blocking"]) == 2


def test_numbers_in_code_and_yaml_are_ignored(tmp_path):
    d = draft(tmp_path, "---\ntitle: x\nversion: 1.5\n---\n\n```r\nx <- 0.05\n```\n\nNo numbers here.")
    assert claim_check.check(d, EXAMPLE, strict=True, today=TODAY)["blocking"] == []


def test_stale_statistic_warns(tmp_path):
    k = kb(tmp_path)
    p = k / "01-registers/sources.csv"
    p.write_text(p.read_text().replace(",2024,", ",2015,"))
    r = claim_check.check(draft(tmp_path, "Support was 54% in that sample [CLM-demo-001]."), k, today=TODAY)
    assert any("still current" in w for w in r["warnings"])


def test_unknown_run_blocks(tmp_path):
    r = claim_check.check(draft(tmp_path, "The indirect effect was 0.12 [RUN-20990101-01]."), EXAMPLE, today=TODAY)
    assert any("unknown run" in b for b in r["blocking"])
