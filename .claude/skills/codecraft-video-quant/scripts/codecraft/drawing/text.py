"""Thai-safe text: every string in a frame is measured and drawn here.

Shaping uses Pillow's RAQM layout engine (HarfBuzz), which is what stacks Thai
upper vowels and tone marks correctly. Kanit covers Thai, Latin, digits and
most maths symbols; characters it lacks go to DejaVu Sans as a separate run.
"""
from __future__ import annotations

import struct
import sys
from functools import lru_cache
from pathlib import Path

from PIL import features, Image, ImageDraw, ImageFont

from ..paths import FONTS_DIR
from .core import Box

MAIN = {"regular": "Kanit-Regular.ttf", "medium": "Kanit-Medium.ttf",
        "bold": "Kanit-Bold.ttf", "extrabold": "Kanit-ExtraBold.ttf"}
FALLBACK = {"regular": "DejaVuSans.ttf", "medium": "DejaVuSans.ttf",
            "bold": "DejaVuSans-Bold.ttf", "extrabold": "DejaVuSans-Bold.ttf"}
# Line box height as a multiple of font size: room for two stacked Thai marks
# above the consonant and a vowel below it.
LINE_HEIGHT = 1.5
SHAPING_SAMPLE = "ที่ ทั้ง น้ำ ผู้ ปู่ ใต้ ชั่ว ต้อง"


class TextOverflow(Exception):
    """Text cannot fit its box, even after wrapping at every allowed break."""

    def __init__(self, text: str, width: int, max_w: int, side: str = "wide"):
        self.text, self.width, self.max_w = text, width, max_w
        super().__init__(
            f"text is {width}px {side} but only {max_w}px fit: {text!r}. "
            "Shorten it, or add a space, '|' or '\\n' where it may break.")


def require_raqm() -> None:
    if not features.check("raqm"):
        print("Pillow has no RAQM layout engine, so Thai vowels and tone marks would be "
              "misplaced. Install libraqm and a Pillow build that links it, then re-run "
              "`cc preflight`.", file=sys.stderr)
        raise SystemExit(2)


@lru_cache(maxsize=None)
def _codepoints(path: str) -> frozenset[int]:
    """Characters a font file can draw, read from its cmap table."""
    d = Path(path).read_bytes()
    cps: set[int] = set()
    for i in range(struct.unpack(">H", d[4:6])[0]):
        tag, _, off, _ = struct.unpack(">4sIII", d[12 + 16 * i:28 + 16 * i])
        if tag != b"cmap":
            continue
        for j in range(struct.unpack(">H", d[off + 2:off + 4])[0]):
            _, _, sub = struct.unpack(">HHI", d[off + 4 + 8 * j:off + 12 + 8 * j])
            s = off + sub
            fmt = struct.unpack(">H", d[s:s + 2])[0]
            if fmt == 4:
                n2 = struct.unpack(">H", d[s + 6:s + 8])[0]
                ends = struct.unpack(f">{n2 // 2}H", d[s + 14:s + 14 + n2])
                starts = struct.unpack(f">{n2 // 2}H", d[s + 16 + n2:s + 16 + 2 * n2])
                for a, b in zip(starts, ends):
                    cps.update(range(a, b + 1))
            elif fmt == 12:
                for g in range(struct.unpack(">I", d[s + 12:s + 16])[0]):
                    a, b, _ = struct.unpack(">III", d[s + 16 + 12 * g:s + 28 + 12 * g])
                    cps.update(range(a, b + 1))
    return frozenset(cps)


def has_glyph(kind: str, ch: str, weight: str = "bold") -> bool:
    table = MAIN if kind == "main" else FALLBACK
    return ord(ch) in _codepoints(str(FONTS_DIR / table[weight]))


def split_runs(s: str, weight: str = "bold") -> list[tuple[str, str]]:
    """Split into ("main" | "fallback", text) runs by which font has each glyph."""
    runs: list[tuple[str, str]] = []
    for ch in s:
        if ch.isspace() or has_glyph("main", ch, weight):
            kind = "main"   # spaces always come from the main font, so word gaps stay even
        elif has_glyph("fallback", ch, weight):
            kind = "fallback"
        else:
            raise ValueError(f"no bundled font has a glyph for {ch!r} (U+{ord(ch):04X}); "
                             "replace the character")
        if runs and runs[-1][0] == kind:
            runs[-1] = (kind, runs[-1][1] + ch)
        else:
            runs.append((kind, ch))
    return runs


@lru_cache(maxsize=256)
def _font(kind: str, weight: str, px: int) -> ImageFont.FreeTypeFont:
    require_raqm()
    table = MAIN if kind == "main" else FALLBACK
    return ImageFont.truetype(str(FONTS_DIR / table[weight]), px,
                              layout_engine=ImageFont.Layout.RAQM)


def _line_metrics(s: str, px: int, weight: str) -> tuple[int, int, int]:
    """(advance width, ink top, ink bottom) of one line, relative to its baseline."""
    x, top, bottom = 0.0, 0, 0
    for kind, run in split_runs(s, weight):
        f = _font(kind, weight, px)
        l, t, r, b = f.getbbox(run, anchor="ls")
        top, bottom = min(top, t), max(bottom, b)
        x += f.getlength(run)
    return round(x), top, bottom


def measure(s: str, px: int, weight: str = "bold") -> tuple[int, int]:
    """(width, ink height) of a single line."""
    w, top, bottom = _line_metrics(s, px, weight)
    return w, bottom - top


def wrap(s: str, px: int, max_w: int, weight: str = "bold") -> list[str]:
    """Break into lines no wider than max_w, only at '\\n', spaces, and '|'.

    Thai has no spaces between words, so the author marks allowed breaks with
    '|' (never shown). A piece that cannot fit raises TextOverflow.
    """
    lines: list[str] = []
    for para in s.split("\n"):
        # tokens: (text, joiner used when it continues the current line)
        tokens: list[tuple[str, str]] = []
        for wi, word in enumerate(para.split(" ")):
            for pi, piece in enumerate(word.split("|")):
                if piece:
                    tokens.append((piece, " " if (pi == 0 and wi > 0) else ""))
        cur = ""
        for piece, joiner in tokens:
            trial = cur + (joiner if cur else "") + piece
            if cur and measure(trial, px, weight)[0] > max_w:
                lines.append(cur)
                cur = piece
            else:
                cur = trial
            w = measure(cur, px, weight)[0]
            if w > max_w:
                raise TextOverflow(cur, w, max_w)
        lines.append(cur)
    return lines


def draw_text(img: Image.Image, xy: tuple[int, int], s: str, px: int, fill,
              weight: str = "bold", anchor: str = "la", max_w: int | None = None,
              box_id: str = "text") -> Box:
    """Draw text and return its ink box.

    xy is the top of the first line box; anchor "la" / "ma" / "ra" puts xy at
    the left, middle, or right of each line. With max_w the text is wrapped;
    text that still cannot fit raises TextOverflow instead of being clipped.
    """
    lines = wrap(s, px, max_w, weight) if max_w else s.replace("|", "").split("\n")
    d = ImageDraw.Draw(img)
    line_h = round(px * LINE_HEIGHT)
    ascent = round(px * 1.1)   # baseline offset inside the line box
    x0 = y0 = 10 ** 9
    x1 = y1 = -10 ** 9
    for i, line in enumerate(lines):
        w, top, bottom = _line_metrics(line, px, weight)
        left = xy[0] - {"l": 0, "m": w // 2, "r": w}[anchor[0]]
        base = xy[1] + i * line_h + ascent
        x = float(left)
        for kind, run in split_runs(line, weight):
            f = _font(kind, weight, px)
            d.text((x, base), run, font=f, fill=fill, anchor="ls")
            x += f.getlength(run)
        x0, y0 = min(x0, left), min(y0, base + top)
        x1, y1 = max(x1, left + w), max(y1, base + bottom)
    return Box(box_id, "text", int(x0), int(y0), int(x1), int(y1), font_px=px)


def text_block_height(n_lines: int, px: int) -> int:
    return n_lines * round(px * LINE_HEIGHT)


def shaping_main(argv: list[str]) -> int:
    """cc shaping [episode_dir]: render the Thai glyph test to build/shaping.png."""
    if argv and argv[0] in ("-h", "--help"):
        print(shaping_main.__doc__)
        return 0
    out_dir = Path(argv[0] if argv else ".") / "build"
    out_dir.mkdir(parents=True, exist_ok=True)
    img = Image.new("RGB", (1600, 900), "#F8FAFC")
    y = 40
    for weight, px in (("extrabold", 150), ("bold", 110), ("medium", 80)):
        draw_text(img, (60, y), SHAPING_SAMPLE, px, "#0F172A", weight=weight)
        y += round(px * LINE_HEIGHT) + 30
    draw_text(img, (60, y), "Backtest กำไรสวย ≠ เทรดจริง → Sharpe 1.8 ✓ σ = 12%", 64, "#0284C7")
    out = out_dir / "shaping.png"
    img.save(out)
    print(f"wrote {out}\nLook at it: every vowel and tone mark must sit clear of the others, "
          "and no character may show as an empty box.")
    return 0


def fit(s: str, max_w: int, max_h: int, sizes, weight: str = "bold") -> tuple[int, list[str]]:
    """Largest size from `sizes` (descending) at which the wrapped text fits the box.

    Shorter copy therefore renders larger. Raises TextOverflow when even the
    smallest size does not fit.
    """
    last: TextOverflow | None = None
    for px in sizes:
        try:
            lines = wrap(s, px, max_w, weight)
        except TextOverflow as e:
            last = e
            continue
        if text_block_height(len(lines), px) <= max_h:
            return px, lines
        last = TextOverflow(s, text_block_height(len(lines), px), max_h, "tall")
    raise last or TextOverflow(s, 0, max_w)
