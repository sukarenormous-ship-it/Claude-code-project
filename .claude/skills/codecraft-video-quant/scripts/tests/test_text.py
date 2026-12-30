import pytest
from PIL import Image

from codecraft.drawing import text
from codecraft.drawing.text import draw_text, measure, split_runs, TextOverflow, wrap


def test_split_runs_sends_only_uncovered_chars_to_fallback():
    assert split_runs("Backtest กำไร ≠ 5% ✓ ผ่าน") == [
        ("main", "Backtest กำไร ≠ 5% "), ("fallback", "✓"), ("main", " ผ่าน")]


def test_no_tofu_for_symbols():
    # every symbol the channel uses must have a real glyph in the font its run picks
    for ch in "≠→·•✓✗σ":
        (kind, _), = split_runs(ch)
        assert text.has_glyph(kind, ch), ch


def test_char_in_no_font_raises_naming_it():
    with pytest.raises(ValueError) as e:
        split_runs("ok 漢")
    assert "U+6F22" in str(e.value)


def test_wrap_breaks_only_at_space_newline_pipe():
    assert wrap("ระบบเทรด|เริ่มจาก Data", 60, 420) == ["ระบบเทรด", "เริ่มจาก Data"]
    assert wrap("บรรทัดแรก\nบรรทัดสอง", 60, 2000) == ["บรรทัดแรก", "บรรทัดสอง"]
    assert wrap("สั้น|มาก", 60, 2000) == ["สั้นมาก"]          # pipe is not shown when unused
    assert wrap("one two", 60, 2000) == ["one two"]


def test_wrap_overflow_raises_not_clips():
    with pytest.raises(TextOverflow) as e:
        wrap("ก" * 80, 60, 300)
    assert e.value.max_w == 300 and e.value.width > 300


def test_draw_text_overflow_raises_not_clips():
    img = Image.new("RGB", (400, 200), "white")
    with pytest.raises(TextOverflow):
        draw_text(img, (0, 0), "ก" * 80, 60, "#000000", max_w=300)


def test_tone_mark_stacks_above_vowel():
    assert measure("ที่", 120)[1] > measure("ที", 120)[1]
    # an upper vowel is a combining mark: it must not add advance width
    assert measure("ที", 120)[0] == measure("ท", 120)[0]


def test_draw_text_returns_ink_box_and_draws_inside_it():
    img = Image.new("RGB", (800, 300), "white")
    box = draw_text(img, (50, 40), "น้ำ ผู้ ปู่", 80, "#000000")
    assert box.kind == "text" and box.font_px == 80
    ink = img.convert("L").point(lambda v: 255 if v < 128 else 0).getbbox()
    assert ink is not None
    assert box.x0 <= ink[0] and box.y0 <= ink[1] and ink[2] <= box.x1 and ink[3] <= box.y1


def test_draw_text_centre_anchor():
    img = Image.new("RGB", (800, 300), "white")
    box = draw_text(img, (400, 40), "กลาง", 80, "#000000", anchor="ma")
    assert abs((box.x0 + box.x1) / 2 - 400) <= 2


def test_shaping_command_writes_png(tmp_path):
    assert text.shaping_main([str(tmp_path)]) == 0
    out = tmp_path / "build" / "shaping.png"
    assert out.is_file() and Image.open(out).size[0] >= 1000


def test_require_raqm_fails_fast(monkeypatch):
    monkeypatch.setattr(text.features, "check", lambda name: False)
    with pytest.raises(SystemExit) as e:
        text.require_raqm()
    assert e.value.code == 2


def test_text_too_tall_says_so():
    with pytest.raises(text.TextOverflow, match=r"tall.*only 20px"):
        text.fit("สั้น", 900, 20, (40, 34))
