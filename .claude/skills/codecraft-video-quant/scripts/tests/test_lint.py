from codecraft.drawing.core import Box, Ctx
from codecraft.drawing.theme import THEMES
from codecraft.video import lint

CTX = Ctx(W=1080, H=1920, fps=30, theme=THEMES["light_editorial"], band=400)
OK = Box("title", "text", 100, 100, 600, 180, font_px=64)


def rules(boxes):
    return sorted({p.field for p in lint.check(boxes, CTX, "s07")})


def test_clean_layout_has_no_problems():
    assert lint.check([OK, Box("card", "shape", 80, 300, 1000, 900)], CTX, "s07") == []


def test_lint_flags_each_rule():
    assert rules([Box("a", "text", 900, 100, 1100, 180, font_px=64)]) == ["off_frame"]
    assert rules([OK, Box("b", "text", 300, 120, 700, 200, font_px=64)]) == ["overlap"]
    assert rules([Box("c", "shape", 100, 1400, 600, 1600)]) == ["in_subtitle_band"]
    assert rules([Box("d", "text", 100, 300, 300, 320, font_px=20)]) == ["text_too_small"]


def test_text_exactly_at_the_minimum_passes():
    px = round(0.022 * 1080 + 0.5)
    assert lint.check([Box("d", "text", 100, 300, 300, 330, font_px=px)], CTX, "s07") == []


def test_text_on_a_shape_and_touching_text_are_not_overlap():
    card = Box("card", "shape", 80, 80, 1000, 400)
    below = Box("sub", "text", 100, 181, 600, 240, font_px=40)        # 1 px into OK's box: ink tolerance
    assert lint.check([card, OK, below], CTX, "s07") == []


def test_lint_names_scene_and_box():                                   # Review Focus 1
    (p,) = lint.check([Box("left.item2", "text", 900, 100, 1100, 180, font_px=64)], CTX, "s07")
    assert p.scene_id == "s07" and "left.item2" in p.message and "1100" in p.message
