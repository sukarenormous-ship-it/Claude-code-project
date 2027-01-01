"""The lively look: how things arrive, how the mascot moves with the voice, and words on a label.

The movements are pure functions of time and end exactly at rest. None is for a bar, a curve, an axis or a counted
number: past its value, for a moment, it would show a wrong one.
"""
from __future__ import annotations

import math

from PIL import Image, ImageDraw, ImageFilter

from . import text
from .core import Box, Ctx
from .theme import ease_out, rgb

LOOKS = ("calm", "lively")
SMALL, PAST = 0.88, 1.06        # a pop starts at this size, and goes this far before it settles
TILTED, OVER = -5.0, 1.5        # degrees: a label comes in this far off level, and swings this far past it
BREATH, STRETCH = 0.01, 0.04    # how much taller the mascot gets by breathing, and with the loudest word
OUTLINE, SHADOW = 9, 10         # px at full size
PAD_X, PAD_Y = 34, 8            # px between a label's words and its edge


def _frames(t: float, at: float, fps: int) -> float:
    return round((t - at) * fps, 3)


def pop(t: float, at: float, fps: int) -> tuple[float, float]:
    """(size, alpha): in from a little small, a little past, and at rest after 8 frames."""
    f = _frames(t, at, fps)
    size = SMALL + (PAST - SMALL) * ease_out(f / 4) if f < 4 else 1 + (PAST - 1) * (1 - ease_out((f - 4) / 4))
    return size, min(1.0, max(0.0, f / 3))


def stamp(t: float, at: float, fps: int) -> tuple[float, float]:
    """(size, alpha): comes down onto the page in 6 frames, never smaller than it is."""
    f = _frames(t, at, fps)
    return 1 + 0.6 * (1 - ease_out(f / 6)), min(1.0, max(0.0, f / 3))


def drop(t: float, at: float, fps: int) -> tuple[float, float]:
    """(share of the height still to fall, alpha): lands after 7 frames and stays."""
    f = min(7.0, max(0.0, _frames(t, at, fps)))
    return 1 - (f / 7) ** 2, min(1.0, f / 3)


def swing(t: float, at: float, fps: int) -> float:
    """How far from level a label is, in degrees: in tilted, a little past level, and exactly level after 9 frames."""
    f = _frames(t, at, fps)
    return TILTED + (OVER - TILTED) * max(0.0, f) / 6 if f < 6 else OVER * max(0.0, 1 - (f - 6) / 3)


def hop(t: float, at: float, fps: int) -> float:
    """How far off the ground somebody is, as a share of their height: up and down again in 8 frames."""
    f = _frames(t, at, fps)
    return 0.3 * math.sin(math.pi * f / 8) if 0 < f < 8 else 0.0


def sway(t: float, loud: float) -> tuple[float, float]:
    """(width, height) of the mascot: it breathes, and stretches with the voice (0..1). Its area stays the same."""
    h = 1 + BREATH * math.sin(2 * math.pi * t / 3.2) + STRETCH * loud
    return 1 / h, h


def put(lay: Image.Image, img: Image.Image, x: int, y: int) -> None:
    """alpha_composite that may start outside the picture."""
    if x < lay.width and y < lay.height and x + img.width > 0 and y + img.height > 0:
        lay.alpha_composite(img, (max(0, x), max(0, y)), (max(0, -x), max(0, -y)))


def sized(img: Image.Image, x: int, y: int, w: float, h: float, foot: bool = False) -> tuple[Image.Image, int, int]:
    """The picture at `w` and `h` times its size, around its centre, or standing on its foot."""
    if w == h == 1:
        return img, x, y
    new = img.resize((max(1, round(img.width * w)), max(1, round(img.height * h))), Image.BICUBIC)
    return new, x + (img.width - new.width) // 2, y + (img.height - new.height) // (1 if foot else 2)


def turned(img: Image.Image, x: int, y: int, degrees: float) -> tuple[Image.Image, int, int]:
    """The picture turned around its centre."""
    new = img.rotate(degrees, Image.BICUBIC, expand=True)
    return new, x + (img.width - new.width) // 2, y + (img.height - new.height) // 2


def sticker(pic: Image.Image, ctx: Ctx) -> tuple[Image.Image, int]:
    """The picture with a white outline and a soft shadow, and how many pixels that adds on every side."""
    edge, pad = ctx.px(OUTLINE), ctx.px(OUTLINE) * 4
    alpha = Image.new("L", (pic.width + 2 * pad, pic.height + 2 * pad))
    alpha.paste(pic.getchannel("A"), (pad, pad))
    outline = alpha.filter(ImageFilter.GaussianBlur(edge * 0.6)).point(lambda v: min(255, max(0, (v - 12) * 9)))
    out = Image.new("RGBA", alpha.size, (15, 23, 42, 0))
    out.putalpha(outline.filter(ImageFilter.GaussianBlur(edge)).point(lambda v: v * 70 // 255))
    white = Image.new("RGBA", alpha.size, (255, 255, 255, 0))
    white.putalpha(outline)
    out.alpha_composite(white, (0, 0))
    out.alpha_composite(pic, (pad, pad))
    return out, pad


def label_size(lines: list[str], px: int, ctx: Ctx) -> tuple[int, int]:
    """(width, height) of the label these words make."""
    return max(text.measure(l, px)[0] for l in lines) + 2 * ctx.px(PAD_X), text.text_block_height(len(lines), px) + 2 * ctx.px(PAD_Y)


def tag(lay: Image.Image, centre: tuple[int, int], lines: list[str], px: int, colour, ctx: Ctx, box_id: str) -> Box:
    """Words on a solid label with a hard shadow. It stands level: what moves it is `swing`, while it arrives."""
    off, (w, h) = ctx.px(SHADOW), label_size(lines, px, ctx)
    left, top = centre[0] - w // 2, centre[1] - h // 2
    patch = Image.new("RGBA", (w + 4 * off, h + 4 * off), colour + (0,))
    d, r, x, y = ImageDraw.Draw(patch), ctx.px(14), 2 * off, 2 * off
    d.rounded_rectangle((x + off * 0.7, y + off * 0.7, x + w + off * 0.7, y + h + off * 0.7), r, fill=rgb(ctx.theme["text"]) + (255,))
    d.rounded_rectangle((x, y, x + w, y + h), r, fill=tuple(colour) + (255,))
    text.draw_text(patch, (x + w // 2, y + ctx.px(PAD_Y)), "\n".join(lines), px, rgb(ctx.theme["bg"]) + (255,), "bold", anchor="ma")
    put(lay, patch, left - x, top - y)
    return Box(box_id, "text", left, top, left + w, top + h, px)
