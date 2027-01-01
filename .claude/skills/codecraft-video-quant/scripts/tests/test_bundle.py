"""The ZIP that is uploaded to claude.ai: what goes in, and what the site would refuse."""
import zipfile

import bundle
import pytest
from codecraft.paths import SKILL_DIR


@pytest.fixture
def skill(tmp_path):
    root = tmp_path / "my-skill"
    (root / "references").mkdir(parents=True)
    (root / "SKILL.md").write_text("---\nname: my-skill\ndescription: >-\n  Makes clips.\n  Use for clips.\nmetadata:\n  version: 7\n---\nSee [a](references/a.md#part) and [web](https://x.org).\n")
    (root / "references" / "a.md").write_text("Back to [the start](../SKILL.md), and [below](#part).\n")
    return root


def test_the_real_skill_can_be_uploaded_and_leaves_its_tests_at_home(tmp_path):
    assert bundle.main([str(tmp_path)], SKILL_DIR) == 0
    names = zipfile.ZipFile(tmp_path / f"{SKILL_DIR.name}.zip").namelist()
    assert f"{SKILL_DIR.name}/SKILL.md" in names and f"{SKILL_DIR.name}/scripts/cc.py" in names
    assert not [n for n in names if "/tests/" in n or "__pycache__" in n or n.endswith(".pyc") or "/." in n or "bundle.py" in n]
    assert len(names) < 180


def test_a_good_skill_has_nothing_against_it(skill):
    assert bundle.problems(skill, bundle.files(skill)) == []


@pytest.mark.parametrize("spoil, said", [
    (lambda s: [(s / f"{i}.txt").write_text("x") for i in range(197)], "201 files and folders"),
    (lambda s: (s / "references" / "skill.md").write_text("x"), "one SKILL.md"),
    (lambda s: (s / "more.zip").write_bytes(b"x"), "more.zip"),
    (lambda s: (s / "references" / "a.md").unlink(), "references/a.md"),
    (lambda s: (s / "SKILL.md").write_text((s / "SKILL.md").read_text().replace("name: my", "name: your")), "your-skill"),
    (lambda s: (s / "SKILL.md").write_text((s / "SKILL.md").read_text().replace("Makes clips.", "y" * 1020)), "description"),
    (lambda s: (s / "SKILL.md").write_text((s / "SKILL.md").read_text().replace("Makes clips.", "<b>")), "description"),
], ids=["too many", "two SKILL.md", "zip inside", "dead link", "other name", "long description", "tag"])
def test_what_the_site_would_refuse_is_said_and_no_file_is_written(skill, tmp_path, capsys, spoil, said):
    spoil(skill)
    assert bundle.main([str(tmp_path)], skill) == 1
    assert said in capsys.readouterr().out and not (tmp_path / "my-skill.zip").exists()


def test_too_heavy_is_refused(skill, monkeypatch):
    monkeypatch.setattr(bundle, "MOST_BYTES", 100)
    assert "MB" in bundle.problems(skill, bundle.files(skill))[0]


def test_it_asks_where_to_write():
    assert bundle.main([], SKILL_DIR) == 2
