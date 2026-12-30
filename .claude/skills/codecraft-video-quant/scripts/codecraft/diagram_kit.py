"""Flow-diagram parts: node layout, node cards, edges, and the moving packet."""
from __future__ import annotations

from PIL import Image

from . import draw, text
from .core import Box, Ctx
from .theme import rgb

INACTIVE_ALPHA = 0.48          # spec: inactive nodes dim to 40-55%
ACTIVE_TINT = 0.14             # share of the accent colour mixed into the active node's fill
LABEL_SIZES = (84, 72, 64, 56, 48, 42, 36)
SUB_SIZES = (44, 38, 34, 30, 26)


def layout_nodes(nodes: list[dict], layout: str, area) -> dict[str, tuple[int, int, int, int]]:
    """Node rectangles inside `area` = (x0, y0, x1, y1), in node order."""
    x0, y0, x1, y1 = area
    n = len(nodes)
    out: dict[str, tuple[int, int, int, int]] = {}
    if layout == "column":
        gap = (y1 - y0) * 0.09
        h = ((y1 - y0) - gap * (n - 1)) / n
        for i, node in enumerate(nodes):
            top = y0 + i * (h + gap)
            out[node["id"]] = (int(x0), int(top), int(x1), int(top + h))
    elif layout == "grid":
        cols = 2
        rows = (n + 1) // 2
        gx, gy = (x1 - x0) * 0.08, (y1 - y0) * 0.10
        w = ((x1 - x0) - gx) / cols
        h = ((y1 - y0) - gy * (rows - 1)) / rows
        for i, node in enumerate(nodes):
            c, r = i % cols, i // cols
            left, top = x0 + c * (w + gx), y0 + r * (h + gy)
            out[node["id"]] = (int(left), int(top), int(left + w), int(top + h))
    else:  # row
        gap = (x1 - x0) * 0.06
        w = ((x1 - x0) - gap * (n - 1)) / n
        for i, node in enumerate(nodes):
            left = x0 + i * (w + gap)
            out[node["id"]] = (int(left), int(y0), int(left + w), int(y1))
    return out


def fit_node(box, label: str, sub: str | None, ctx: Ctx, max_label_px: int | None = None,
             max_sub_px: int | None = None):
    """Text sizes for a node: (label_px, label_lines, sub_px, sub_lines). Raises TextOverflow.

    Pass the smallest sizes found across a diagram as the caps so every node matches.
    """
    x0, y0, x1, y1 = box
    pad = ctx.px(24)
    inner_w, inner_h = (x1 - x0) - 2 * pad, (y1 - y0) - 2 * pad
    lsizes = [ctx.px(s) for s in LABEL_SIZES if max_label_px is None or ctx.px(s) <= max_label_px]
    lpx, llines = text.fit(label, inner_w, int(inner_h * (0.58 if sub else 1.0)), lsizes, "bold")
    if not sub:
        return lpx, llines, 0, []
    ssizes = [ctx.px(s) for s in SUB_SIZES if max_sub_px is None or ctx.px(s) <= max_sub_px]
    spx, slines = text.fit(sub, inner_w, int(inner_h - text.text_block_height(len(llines), lpx)), ssizes, "medium")
    return lpx, llines, spx, slines


def draw_node(lay: Image.Image, box, label: str, sub: str | None, ctx: Ctx,
              alpha: float, active: bool, box_id: str = "node",
              max_label_px: int | None = None, max_sub_px: int | None = None) -> list[Box]:
    """One node card with its label. Active nodes get the accent border and full opacity."""
    x0, y0, x1, y1 = box
    tmp = Image.new("RGBA", lay.size, (0, 0, 0, 0))
    accent = rgb(ctx.theme["accent"])
    draw.card(tmp, box, ctx, border=accent if active else None, border_w=6 if active else 3,
              fill=draw.tint(rgb(ctx.theme["card"]), accent, ACTIVE_TINT) if active else None)
    pad = ctx.px(24)
    inner_h = (y1 - y0) - 2 * pad
    lpx, llines, spx, slines = fit_node(box, label, sub, ctx, max_label_px, max_sub_px)
    block = text.text_block_height(len(llines), lpx)
    sub_block = text.text_block_height(len(slines), spx) if sub else 0
    top = y0 + pad + (inner_h - block - sub_block) // 2
    cx = (x0 + x1) // 2
    boxes = [Box(box_id, "shape", int(x0), int(y0), int(x1), int(y1))]
    boxes.append(text.draw_text(tmp, (cx, top), "\n".join(llines), lpx, rgb(ctx.theme["text"]) + (255,),
                                "bold", anchor="ma", box_id=f"{box_id}.label"))
    if sub:
        boxes.append(text.draw_text(tmp, (cx, top + block), "\n".join(slines), spx,
                                    rgb(ctx.theme["text2"]) + (255,), "medium", anchor="ma",
                                    box_id=f"{box_id}.sub"))
    lay.alpha_composite(draw.fade(tmp, alpha))
    return boxes


def edge_points(a, b) -> tuple[tuple[int, int], tuple[int, int]]:
    """Where an arrow leaves box a and enters box b (nearest facing sides)."""
    acx, acy, bcx, bcy = (a[0] + a[2]) // 2, (a[1] + a[3]) // 2, (b[0] + b[2]) // 2, (b[1] + b[3]) // 2
    if b[1] >= a[3]:
        return (acx, a[3]), (bcx, b[1])       # b is below a
    if b[3] <= a[1]:
        return (acx, a[1]), (bcx, b[3])       # b is above a
    if b[0] >= a[2]:
        return (a[2], acy), (b[0], bcy)       # b is right of a
    return (a[0], acy), (b[2], bcy)           # b is left of a


def packet_pos(p0, p1, u: float) -> tuple[int, int]:
    u = min(1.0, max(0.0, u))
    return round(p0[0] + (p1[0] - p0[0]) * u), round(p0[1] + (p1[1] - p0[1]) * u)


def draw_packet(lay: Image.Image, xy, ctx: Ctx, colour=None) -> None:
    """The data packet travelling along an edge: a dot with the accent glow."""
    colour = colour or rgb(ctx.theme["accent"])
    r = ctx.px(13)
    draw.glow(lay, xy, r, colour, ctx)
    draw.dot(lay, xy, r, colour)
