"""Layout lint: checks the boxes a scene says it drew (`check`), and that the words in them can be told from what is behind them (`unreadable`)."""
from __future__ import annotations

import numpy as np
from PIL import Image

from ..drawing.core import Box, Ctx, Problem

MIN_TEXT_RATIO = 0.022      # text must be at least 2.2% of the frame's short side
INK_TOLERANCE = 3           # px two text boxes may share before it counts as overlap
RULES = ("off_frame", "overlap", "in_subtitle_band", "text_too_small", "text_unreadable")
SEEN_CONTRAST, SEEN_SHARE = 1.5, 0.05       # letters fill 16% of their box or more in every clip so far, and 0% when they are lost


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


def _light(frame: Image.Image, b: Box) -> np.ndarray:
    """How bright each pixel in the box looks (WCAG relative luminance)."""
    part = np.asarray(frame.convert("RGB").crop((b.x0, b.y0, b.x1, b.y1))) / 255
    return np.where(part <= 0.04045, part / 12.92, ((part + 0.055) / 1.055) ** 2.4) @ [0.2126, 0.7152, 0.0722]


def unreadable(frame: Image.Image, boxes: list[Box], scene_id: str = "") -> list[Problem]:
    """Text boxes in which next to nothing stands out from the rest of the box. Ask at the end of a scene, when everything has arrived.
    A box that leaves the frame is left to `check`."""
    out = []
    for b in boxes:
        if b.kind != "text" or not (0 <= b.x0 < b.x1 <= frame.width and 0 <= b.y0 < b.y1 <= frame.height):
            continue
        light = _light(frame, b) + 0.05
        if (np.maximum(light / np.median(light), np.median(light) / light) > SEEN_CONTRAST).mean() < SEEN_SHARE:
            out.append(Problem(scene_id, "text_unreadable", f"the words of {_where(b)} cannot be told from what is behind them; "
                                                            "change the colour of one of the two, or what is drawn on top"))
    return out
