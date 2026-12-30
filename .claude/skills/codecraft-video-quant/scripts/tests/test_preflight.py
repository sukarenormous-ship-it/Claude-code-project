from codecraft.paths import FONTS_DIR
from codecraft.workflow import preflight


def test_preflight_passes_here(capsys):
    assert preflight.main([]) == 0


def test_bundled_fonts_present():
    for name in ("Kanit-Regular.ttf", "Kanit-Medium.ttf", "Kanit-Bold.ttf", "Kanit-ExtraBold.ttf",
                 "DejaVuSans-Bold.ttf", "OFL.txt"):
        assert (FONTS_DIR / name).is_file(), name


def test_preflight_fails_when_a_font_is_missing(tmp_path, monkeypatch, capsys):
    monkeypatch.setattr(preflight, "FONTS_DIR", tmp_path)
    assert preflight.main([]) == 1
    assert "Kanit-Bold.ttf" in capsys.readouterr().out
