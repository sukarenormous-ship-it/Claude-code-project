"""Many frames on one picture: the storyboard for the user, and the start / mid / end sheet for checking motion."""
from __future__ import annotations

import re

from PIL import Image

from ..drawing import text
from ..episode import timeline as T

PAPER, INK, QUIET = "#FFFFFF", (17, 24, 39), (107, 114, 128)
WORD_SIZES = range(22, 11, -1)


def board_layout(ctx) -> dict:
    portrait = ctx.H > ctx.W
    return {"tile": (360, 640) if portrait else (560, 315), "gap": 24, "label": 36, "per_row": 4 if portrait else 3, "per_sheet": 8 if portrait else 12}


def tile(frame: Image.Image, layout: dict) -> Image.Image:
    """A frame at the size a sheet shows it."""
    return frame.resize(layout["tile"], Image.LANCZOS)


def words(display_text: str, width: int) -> tuple[int, list[str]]:
    """(text size, lines) of a scene's narration, turned only where a subtitle may be."""
    said = re.sub(r" +\|", " ", T.strip_markers(display_text or ""))
    return text.fit(said, width, 10_000, WORD_SIZES, "medium") if said else (WORD_SIZES[0], [])


def storyboard(rows: list[tuple[str, float, str, Image.Image]], ctx) -> list[Image.Image]:
    """One tile a scene, at its last moment, with its number and length above and its narration below.
    rows = [(scene id, seconds, display_text, frame)]."""
    lay = board_layout(ctx)
    (tw, th), gap, label, per_row = lay["tile"], lay["gap"], lay["label"], lay["per_row"]
    out = []
    for start in range(0, len(rows), lay["per_sheet"]):
        chunk = rows[start:start + lay["per_sheet"]]
        said = [words(r[2], tw) for r in chunk]
        lines = [chunk[i:i + per_row] for i in range(0, len(chunk), per_row)]
        below = [max(text.text_block_height(len(w), px) for px, w in said[i * per_row:(i + 1) * per_row]) for i in range(len(lines))]
        sheet = Image.new("RGB", (per_row * (tw + gap) + gap, sum(label + th + 12 + b + gap for b in below) + gap), PAPER)
        y = gap
        for i, line in enumerate(lines):
            for k, (sid, seconds, _, frame) in enumerate(line):
                x, (px, turned) = gap + k * (tw + gap), said[i * per_row + k]
                text.draw_text(sheet, (x, y), f"{sid}  {seconds:.1f}s", 22, QUIET, "medium")
                sheet.paste(frame.resize((tw, th), Image.LANCZOS), (x, y + label))
                text.draw_text(sheet, (x, y + label + th + 12), "\n".join(turned), px, INK, "medium")
            y += label + th + 12 + below[i] + gap
        out.append(sheet)
    return out


def sheet_layout(ctx) -> dict:
    portrait = ctx.H > ctx.W
    return {"columns_per_scene": 3, "tile": (180, 320) if portrait else (320, 180), "gap": 16, "label": 34,
            "scenes_per_row": 3 if portrait else 2, "scenes_per_sheet": 9 if portrait else 10}


def contact_sheets(rows: list[tuple[str, str, list[Image.Image]]], ctx) -> list[Image.Image]:
    """Sheets of start / mid / end tiles. rows = [(scene id, caption, [three frames])]."""
    lay = sheet_layout(ctx)
    (tw, th), gap, label, per_row = lay["tile"], lay["gap"], lay["label"], lay["scenes_per_row"]
    group_w = 3 * tw + gap
    sheets = []
    for start in range(0, len(rows), lay["scenes_per_sheet"]):
        chunk = rows[start:start + lay["scenes_per_sheet"]]
        n_rows = -(-len(chunk) // per_row)
        sheet = Image.new("RGB", (per_row * group_w + gap, n_rows * (th + label + gap) + gap), "#6B7280")
        for i, (sid, caption, frames) in enumerate(chunk):
            x, y = gap + (i % per_row) * group_w, gap + (i // per_row) * (th + label + gap)
            text.draw_text(sheet, (x, y), f"{sid}  {caption}", 22, (255, 255, 255), "medium")
            for k, frame in enumerate(frames[:3]):
                sheet.paste(frame.resize((tw, th), Image.LANCZOS), (x + k * tw, y + label))
        sheets.append(sheet)
    return sheets
