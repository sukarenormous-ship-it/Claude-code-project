"""Layout lint: checks the boxes a scene says it drew. No pixels are inspected."""
from __future__ import annotations

from ..drawing.core import Box, Ctx, Problem

MIN_TEXT_RATIO = 0.022      # text must be at least 2.2% of the frame's short side
INK_TOLERANCE = 3           # px two text boxes may share before it counts as overlap
RULES = ("off_frame", "overlap", "in_subtitle_band", "text_too_small")


def _where(b: Box) -> str:
    return f"'{b.id}' at ({b.x0},{b.y0})-({b.x1},{b.y1})"


def check(boxes: list[Box], ctx: Ctx, scene_id: str = "") -> list[Problem]:
    """Problems in one frame's layout. Problem.field is the rule name."""
    out: list[Problem] = []
    band_top = ctx.H - ctx.band
    min_px = MIN_TEXT_RATIO * min(ctx.W, ctx.H)
    for b in boxes:
        if b.x0 < 0 or b.y0 < 0 or b.x1 > ctx.W or b.y1 > ctx.H:
            out.append(Problem(scene_id, "off_frame", f"{_where(b)} leaves the {ctx.W}x{ctx.H} frame; "
                                                      "shorten the text or use fewer items"))
        elif b.y1 > band_top:
            out.append(Problem(scene_id, "in_subtitle_band", f"{_where(b)} enters the subtitle band "
                                                             f"(nothing may be drawn below y={band_top})"))
        if b.kind == "text" and b.font_px is not None and b.font_px < min_px:
            out.append(Problem(scene_id, "text_too_small", f"{_where(b)} is {b.font_px}px; the minimum is "
                                                           f"{min_px:.0f}px (2.2% of the short side)"))
    texts = [b for b in boxes if b.kind == "text"]
    for i, a in enumerate(texts):
        for b in texts[i + 1:]:
            w = min(a.x1, b.x1) - max(a.x0, b.x0)
            h = min(a.y1, b.y1) - max(a.y0, b.y0)
            if w > INK_TOLERANCE and h > INK_TOLERANCE:
                out.append(Problem(scene_id, "overlap", f"text {_where(a)} overlaps text {_where(b)}"))
    return out
