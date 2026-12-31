"""Drawing primitives. Anything translucent is drawn on an RGBA layer and merged
with alpha_composite -- never drawn with alpha < 255 straight onto the background.
"""
from __future__ import annotations

import math

from PIL import Image, ImageDraw, ImageFilter

from . import text
from .core import Box, Ctx
from .theme import rgb, tone

GLOW_BLUR = 12      # px at full size; spec allows 10-14
GLOW_ALPHA = 80     # 0-255; spec allows 60-90
BADGE_FILL_ALPHA = 46   # translucent pill behind badge text


def tint(base, colour, amount: float) -> tuple[int, int, int]:
    """`base` mixed with `amount` (0..1) of `colour`: the fill of a highlighted card."""
    return tuple(round(b + (c - b) * amount) for b, c in zip(base, colour))


def layer(ctx: Ctx) -> Image.Image:
    return Image.new("RGBA", (ctx.W, ctx.H), (0, 0, 0, 0))


def composite(base: Image.Image, lay: Image.Image | None) -> Image.Image:
    if lay is None:
        return base
    return Image.alpha_composite(base.convert("RGBA"), lay).convert("RGB")


def fade(lay: Image.Image, alpha: float) -> Image.Image:
    """The same layer with its opacity multiplied by alpha (0..1)."""
    if alpha >= 1.0:
        return lay
    a = lay.getchannel("A").point(lambda v: round(v * max(0.0, alpha)))
    out = lay.copy()
    out.putalpha(a)
    return out


def grid(img: Image.Image, ctx: Ctx) -> None:
    """Static background texture: dot grid (light theme) or line grid (dark theme)."""
    d = ImageDraw.Draw(img)
    colour, step = rgb(ctx.theme["grid"]), ctx.px(54)
    if ctx.theme["grid_style"] == "dot":
        r = max(1, ctx.px(3))
        for y in range(step, ctx.H, step):
            for x in range(step, ctx.W, step):
                d.ellipse((x - r, y - r, x + r, y + r), fill=colour)
    else:
        for x in range(step, ctx.W, step):
            d.line((x, 0, x, ctx.H), fill=colour, width=1)
        for y in range(step, ctx.H, step):
            d.line((0, y, ctx.W, y), fill=colour, width=1)


def card(lay: Image.Image, box, ctx: Ctx, border=None, border_w: int = 3, fill=None) -> Box:
    """Rounded card. `border` is an RGB colour; default is the theme's grid colour."""
    d = ImageDraw.Draw(lay)
    d.rounded_rectangle(tuple(box), radius=ctx.px(28),
                        fill=(fill or rgb(ctx.theme["card"])) + (255,),
                        outline=(border or rgb(ctx.theme["grid"])) + (255,), width=ctx.px(border_w))
    return Box("card", "shape", *[int(v) for v in box])


def glow(lay: Image.Image, xy, r: int, colour, ctx: Ctx, alpha: int = GLOW_ALPHA) -> None:
    """Soft accent glow. Use only on the active node or the curve tip."""
    blur = ctx.px(GLOW_BLUR)
    pad = r + blur * 3
    patch = Image.new("RGBA", (pad * 2, pad * 2), (0, 0, 0, 0))
    ImageDraw.Draw(patch).ellipse((pad - r, pad - r, pad + r, pad + r), fill=tuple(colour) + (alpha,))
    patch = patch.filter(ImageFilter.GaussianBlur(blur))
    lay.alpha_composite(patch, (max(0, int(xy[0]) - pad), max(0, int(xy[1]) - pad)),
                        (max(0, pad - int(xy[0])), max(0, pad - int(xy[1]))))


def arrow(lay: Image.Image, p0, p1, colour, ctx: Ctx, width: int = 5) -> None:
    d = ImageDraw.Draw(lay)
    w, head = ctx.px(width), ctx.px(20)
    ang = math.atan2(p1[1] - p0[1], p1[0] - p0[0])
    tip = (p1[0], p1[1])
    base = (p1[0] - head * math.cos(ang), p1[1] - head * math.sin(ang))
    d.line((p0[0], p0[1], base[0], base[1]), fill=tuple(colour) + (255,), width=w)
    left = (base[0] + head * 0.55 * math.sin(ang), base[1] - head * 0.55 * math.cos(ang))
    right = (base[0] - head * 0.55 * math.sin(ang), base[1] + head * 0.55 * math.cos(ang))
    d.polygon([tip, left, right], fill=tuple(colour) + (255,))


def person(size: int, colour) -> Image.Image:
    """Head and shoulders in a square of `size`; drawn large and shrunk so the round edges are smooth."""
    n = size * 4
    big = Image.new("RGBA", (n, n), colour + (0,))
    d = ImageDraw.Draw(big)
    d.ellipse((n * 0.34, n * 0.10, n * 0.66, n * 0.42), fill=colour + (255,))
    d.rounded_rectangle((n * 0.20, n * 0.48, n * 0.80, n * 0.90), n * 0.17, fill=colour + (255,))
    return big.resize((size, size), Image.LANCZOS)


def dot(lay: Image.Image, xy, r: int, colour) -> None:
    ImageDraw.Draw(lay).ellipse((xy[0] - r, xy[1] - r, xy[0] + r, xy[1] + r), fill=tuple(colour) + (255,))


def badge(lay: Image.Image, xy, label: str, ctx: Ctx, tone_name: str, px: int = 40,
          anchor: str = "l", box_id: str = "badge") -> Box:
    """Pill with a translucent tone fill and tone-coloured text. xy is its top-left
    (anchor "l"), top-centre ("m") or top-right ("r")."""
    colour = tone(ctx.theme, tone_name)
    size = ctx.px(px)
    w, _ = text.measure(label, size, "bold")
    pad_x, h = ctx.px(22), round(size * 1.7)
    total = w + 2 * pad_x
    x0 = int(xy[0] - {"l": 0, "m": total // 2, "r": total}[anchor])
    y0 = int(xy[1])
    # an opaque base in the page colour first, so a border or curve behind never runs through the words
    ImageDraw.Draw(lay).rounded_rectangle((x0, y0, x0 + total, y0 + h), radius=h // 2,
                                          fill=rgb(ctx.theme["bg"]) + (255,))
    pill = Image.new("RGBA", lay.size, (0, 0, 0, 0))
    ImageDraw.Draw(pill).rounded_rectangle((x0, y0, x0 + total, y0 + h), radius=h // 2,
                                           fill=colour + (BADGE_FILL_ALPHA,), outline=colour + (255,),
                                           width=ctx.px(2))
    lay.alpha_composite(pill)
    text.draw_text(lay, (x0 + pad_x, y0 + round(h * 0.5 - size * 0.75)), label, size, colour + (255,), "bold")
    return Box(box_id, "text", x0, y0, x0 + total, y0 + h, size)     # "text": lint must see what it covers
