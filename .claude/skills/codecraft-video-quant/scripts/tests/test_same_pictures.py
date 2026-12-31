"""The tool that says whether a change to the toolkit changed any picture."""
import shutil
import subprocess
import sys

import pytest
from PIL import Image

from codecraft.paths import SKILL_DIR


@pytest.fixture
def repo(tmp_path):
    """The skill alone in a repository of its own, so its only scenes are the demo episode's."""
    skill = tmp_path / "repo" / "skills" / "video"
    shutil.copytree(SKILL_DIR, skill, ignore=shutil.ignore_patterns("__pycache__", "build", "voices"))
    git = lambda *a: subprocess.run(["git", "-C", str(skill), "-c", "user.name=t", "-c", "user.email=t@example.com", *a], check=True, capture_output=True)
    git("init", "-q"), git("add", "-A"), git("commit", "-qm", "as it was")
    return skill / "scripts"


def compare(scripts, *args):
    return subprocess.run([sys.executable, str(scripts / "same_pictures.py"), *args], capture_output=True, text=True, cwd=scripts.parent)


def test_only_the_scenes_a_change_touches_are_named_and_shown(repo, tmp_path):
    out = tmp_path / "seen"
    before = compare(repo, "--out", str(out))
    assert before.returncode == 0 and "look the same as at" in before.stdout and not out.exists(), before.stderr

    hook = repo / "codecraft" / "scenes" / "title_hook.py"
    hook.write_text(hook.read_text(encoding="utf-8").replace("HIGHLIGHT_ALPHA = 52", "HIGHLIGHT_ALPHA = 200"), encoding="utf-8")
    after = compare(repo, "--out", str(out))
    named = [line.split()[1] for line in after.stdout.splitlines() if line.startswith("ep00-demo ")]
    assert after.returncode == 1 and named == ["s01"], after.stdout + after.stderr       # the lively look has a label there, not a highlight
    assert "s01 TitleHook, calm" in after.stdout and [p.name for p in out.iterdir()] == ["ep00-demo-s01-calm.png"]
    with Image.open(out / "ep00-demo-s01-calm.png") as im:
        half = im.width // 2
        assert im.crop((0, 0, half, im.height)).tobytes() != im.crop((im.width - half, 0, im.width, im.height)).tobytes()

    assert compare(repo, "no-such-commit").returncode == 2


def test_a_scene_that_no_longer_builds_is_a_difference(repo, tmp_path):
    hook = repo / "codecraft" / "scenes" / "title_hook.py"
    hook.write_text(hook.read_text(encoding="utf-8").replace("    def layout(self):\n", "    def layout(self):\n        raise KeyError('gone')\n", 1), encoding="utf-8")
    r = compare(repo, "--out", str(tmp_path / "seen"))
    assert r.returncode == 1 and "KeyError: 'gone'" in r.stdout and "s02" not in r.stdout, r.stdout + r.stderr
