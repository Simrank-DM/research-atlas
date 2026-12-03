import re
import zipfile

import build_bundle
import validate_skills


def test_combined_skill_builds_valid_and_self_contained():
    pkg = build_bundle.build()
    root = build_bundle.DIST / "research-atlas"
    assert validate_skills.validate_skill(root) == []
    assert len(list(root.glob("modules/*/MODULE.md"))) == 23
    assert len(list(root.glob("workflows/[0-9][0-9]-*.md"))) == 18
    assert not list(root.glob("modules/*/SKILL.md"))          # only one SKILL.md in the package
    bad = []
    for md in root.rglob("*.md"):
        for t in re.findall(r"\]\(((?!https?://|#|mailto:)[^)\s]+)\)", md.read_text()):
            t = t.split("#")[0]
            if t and not (md.parent / t).exists() and not (root / t).exists():
                bad.append((md.name, t))
    assert bad == []
    with zipfile.ZipFile(pkg) as z:
        assert "research-atlas/SKILL.md" in z.namelist()
