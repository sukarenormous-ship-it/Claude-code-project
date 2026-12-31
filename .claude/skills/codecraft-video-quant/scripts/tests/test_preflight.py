import shutil
import subprocess
import sys

import pytest
from PIL import Image, ImageChops

from codecraft import scenes
from codecraft.paths import FONTS_DIR, SCRIPTS_DIR
from codecraft.workflow import preflight


def test_preflight_passes_here(capsys):
    assert preflight.main([]) == 0
    assert "the local voice is not installed; `cc voice setup`" in capsys.readouterr().out          # tests have no voice (conftest.py)


def test_bundled_fonts_present():
    for name in ("Kanit-Regular.ttf", "Kanit-Medium.ttf", "Kanit-Bold.ttf", "Kanit-ExtraBold.ttf",
                 "DejaVuSans-Bold.ttf", "OFL.txt"):
        assert (FONTS_DIR / name).is_file(), name


def test_preflight_fails_when_a_font_is_missing(tmp_path, monkeypatch, capsys):
    monkeypatch.setattr(preflight, "FONTS_DIR", tmp_path)
    assert preflight.main([]) == 1
    assert "Kanit-Bold.ttf" in capsys.readouterr().out


# ---- the look does not drift between machines: three kept pictures are drawn again and compared ----

NAMES = ["picture text (Thai marks) is drawn as kept", "picture chart is drawn as kept", "picture owl is drawn as kept"]


def test_the_three_reference_pictures_are_drawn_here_as_they_were_kept():
    got = preflight.pictures()
    assert [name for name, _, _ in got] == NAMES and all(ok for _, ok, _ in got)


@pytest.mark.parametrize("which", ["text", "chart", "owl"])
def test_a_picture_two_pixels_off_does_not_pass(tmp_path, monkeypatch, which):
    ref = tmp_path / "reference"
    shutil.copytree(preflight.REFERENCE, ref)
    ImageChops.offset(Image.open(ref / f"{which}.png"), 2, 0).save(ref / f"{which}.png")
    monkeypatch.setattr(preflight, "REFERENCE", ref)
    monkeypatch.setattr(preflight.tempfile, "gettempdir", lambda: str(tmp_path))
    wrong = [(name, detail) for name, ok, detail in preflight.pictures() if not ok]
    (name, detail), = wrong                                                  # the other two still pass
    assert name.startswith(f"picture {which}") and f"{which}.png" in detail and "% of it differs" in detail
    assert (tmp_path / f"codecraft-drawn-here-{which}.png").is_file() and str(tmp_path / f"codecraft-drawn-here-{which}.png") in detail


def test_preflight_fails_when_a_picture_is_drawn_differently(tmp_path, monkeypatch, capsys):
    ref = tmp_path / "reference"
    shutil.copytree(preflight.REFERENCE, ref)
    ImageChops.offset(Image.open(ref / "owl.png"), 2, 0).save(ref / "owl.png")
    monkeypatch.setattr(preflight, "REFERENCE", ref)
    monkeypatch.setattr(preflight.tempfile, "gettempdir", lambda: str(tmp_path))
    assert preflight.main([]) == 1
    out = capsys.readouterr().out
    assert "FAIL picture owl is drawn as kept" in out and "ok   picture chart is drawn as kept" in out


def test_a_machine_that_cannot_draw_says_so_instead_of_crashing(monkeypatch, capsys):
    monkeypatch.setattr(scenes, "build_scene", lambda *a, **k: (_ for _ in ()).throw(OSError("cannot open resource")))
    assert preflight.main([]) == 1
    assert "FAIL the reference pictures can be drawn -- OSError: cannot open resource" in capsys.readouterr().out


# ---- a machine that has neither Pillow nor numpy yet ----

def without_libraries(*argv):
    code = "import sys; sys.modules.update(numpy=None, PIL=None); import cc; sys.exit(cc.main(sys.argv[1:]))"
    return subprocess.run([sys.executable, "-c", code, *argv], cwd=SCRIPTS_DIR, capture_output=True, text=True)


def test_preflight_without_the_libraries_names_them_and_still_checks_the_rest():
    r = without_libraries("preflight")
    assert r.returncode == 1 and r.stderr == ""
    assert "FAIL Pillow + numpy -- " in r.stdout and "pip install pillow numpy" in r.stdout
    assert "ok   ffmpeg" in r.stdout and "ok   font Kanit-Bold.ttf" in r.stdout and "preflight: 1 check(s) failed" in r.stdout


@pytest.mark.parametrize("command", [["status"], ["prices", "videos/ep"], ["render", "videos/ep"], ["voice"], ["scene-api"]], ids=lambda c: c[0])
def test_any_other_command_without_the_libraries_says_what_to_install(command):
    r = without_libraries(*command)
    assert r.returncode == 2 and r.stderr == ""
    assert "pip install pillow numpy" in r.stdout and "preflight" in r.stdout and len(r.stdout.splitlines()) == 1
