from pathlib import Path

import yaml

import build_docs
import validate_skills
from conftest import ROOT


def test_all_repo_skills_pass_spec():
    skills = validate_skills.find_skills([ROOT / "skills", ROOT / "specializations"])
    assert len(skills) >= 23
    errors = [e for s in skills for e in validate_skills.validate_skill(s)]
    assert errors == []


def _skill(tmp: Path, dirname: str, text: str) -> Path:
    d = tmp / dirname
    d.mkdir()
    (d / "SKILL.md").write_text(text)
    return d


def test_bad_skills_are_rejected(tmp_path):
    bad_name = _skill(tmp_path, "Bad-Name", "---\nname: Bad-Name\ndescription: Does a thing. Use when testing.\n---\nbody")
    mismatch = _skill(tmp_path, "dir-a", "---\nname: dir-b\ndescription: Does a thing. Use when testing.\n---\nbody")
    no_desc = _skill(tmp_path, "no-desc", "---\nname: no-desc\n---\nbody")
    broken = _skill(tmp_path, "broken-link", "---\nname: broken-link\ndescription: Does a thing. Use when testing.\n---\nSee [x](references/missing.md)")
    num_meta = _skill(tmp_path, "num-meta", "---\nname: num-meta\ndescription: Does a thing. Use when testing.\nmetadata:\n  version: 1.0\n---\nbody")
    double = _skill(tmp_path, "a--b", "---\nname: a--b\ndescription: Does a thing. Use when testing.\n---\nbody")
    for d in (bad_name, mismatch, no_desc, broken, num_meta, double):
        assert validate_skills.validate_skill(d), d.name


def test_generated_docs_are_current():
    files = build_docs.build()
    stale = [p for p, c in files.items() if not p.exists() or p.read_text() != c]
    assert stale == []


def test_eighteen_workflows_complete():
    idx = yaml.safe_load((ROOT / "workflows/index.yaml").read_text())
    ws = idx["workflows"]
    assert len(ws) == 18
    required = {"id", "slug", "name", "agents", "skills", "inputs", "outputs", "steps", "decisions", "quality", "errors", "done_when"}
    skill_names = {p.parent.name for p in ROOT.glob("skills/*/SKILL.md")} | {p.parent.name for p in ROOT.glob("specializations/*/SKILL.md")}
    agent_names = {p.stem for p in ROOT.glob("agents/*.md")}
    for w in ws:
        assert required <= set(w), w["id"]
        for e in w["errors"]:
            assert set(e) == {"failure", "recovery"}
        for s in w["skills"]:
            assert s in skill_names or s == "specializations", (w["id"], s)
        assert set(w["agents"]) <= agent_names, w["id"]
