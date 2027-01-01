"""TitleHook: the opening line, with the words that matter in colour."""
from __future__ import annotations

import math
import re
from dataclasses import replace

import numpy as np
from PIL import ImageDraw

from ..drawing import chart_kit, draw, lively, text
from ..drawing.core import Box
from ..drawing.theme import ILLUSTRATIVE, ease_out, tone
from ..episode.shape import TEXT
from .base import Scene, SceneError


_WORD, _SIGN = "[0-9A-Za-z๐-๙%‰°]", "[-‐-–−+±≈~<>≤≥=≠^×$€£¥฿]"
# Every place inside a number, an English word, or a Thai letter with its vowels and tone marks: nothing may be parted there.
_INSIDE = re.compile(f"(?<={_WORD})(?={_WORD}|{_SIGN}(?:{_WORD}|{_SIGN})|[.,:/][0-9๐-๙])|(?<={_SIGN})(?={_WORD}|{_SIGN})|(?<=[.,:/])(?=[0-9๐-๙])"
                     "|(?=[\u0e30-\u0e3a\u0e45\u0e47-\u0e4e])|(?<=[\u0e40-\u0e44])(?=[ก-ฮ])")


def alone(line: str, piece: str) -> int:
    """Where `piece` stands in the line as a thing of its own; -1 when it is only ever a part: the 5% of -5%, 15% or 0.05%."""
    inside = {m.start() for m in _INSIDE.finditer(line)}
    return next((m.start() for m in re.finditer(f"(?={re.escape(piece)})", line) if not {m.start(), m.start() + len(piece)} & inside), -1)


class TitleHook(Scene):
    """The hook: the headline is on screen from frame 0, then a highlight sweeps the key words."""
    PROPS = {"opening": TEXT, "kicker": TEXT, "headline": TEXT, "emphasis": TEXT, "emphasis_tone": TEXT}
    REQUIRED = ("headline",)
    OPENINGS = ("contrarian", "broken_chart", "split", "three_line")

    SIZES = (168, 150, 132, 116, 100, 88, 76, 64)
    HIGHLIGHT_ALPHA = 52        # 0-255: the highlighter band behind the emphasised words
    SIDE, REACH, AIR = 28, 20, 10       # px at full size: how far the label goes past its words, sideways and up; what stays free next to it

    @classmethod
    def problems(cls, props, ep_dir):
        if props.get("opening", "contrarian") not in cls.OPENINGS:
            yield "props.opening", f"choose one of: {', '.join(cls.OPENINGS)}"
        words, headline = props.get("emphasis") or "", props.get("headline") or ""
        if words not in headline:
            yield "props.emphasis", "must be an exact substring of headline"
        elif any(piece and all(alone(line, piece) < 0 for line in headline.split("\n")) for piece in words.split("\n")):
            yield "props.emphasis", f"{words!r} is only a part of a number, a word or a Thai letter there; mark the whole of it, with its sign and unit"

    def layout(self):
        ctx, p = self.ctx, self.p
        self.opening = p.get("opening", "contrarian")
        self.lines = str(p.get("headline", "")).split("\n")
        self.pieces = [s for s in str(p.get("emphasis") or "").split("\n") if s]
        self.emph = tone(ctx.theme, p.get("emphasis_tone", "risk"))
        x0, y0, x1, y1 = self.area
        w = x1 - x0 - ctx.px(40)
        self.px = next((ctx.px(s) for s in self.SIZES
                        if all(self._laid(l, ctx.px(s))[1] <= w for l in self.lines)), None)
        if self.px is None:
            raise SceneError(f"[{self.id}] props.headline: a line is too wide even at the smallest size; "
                             "shorten it or add a line break (\\n)")
        self.line_h = round(self.px * text.LINE_HEIGHT)
        block = self.line_h * len(self.lines)
        chart = self.opening == "broken_chart"
        centre = y0 + (y1 - y0) * (0.30 if chart else 0.44)
        self.top = int(centre - block / 2)
        self.cx = (x0 + x1) // 2
        self.plot = (x0 + ctx.px(30), self.top + block + ctx.px(90), x1 - ctx.px(30), y1 - ctx.px(110))
        if chart:   # a fixed, seeded curve with one sharp break: an illustration, and labelled as one
            _, y = chart_kit.load_series({"sim": "gbm", "seed": 21, "params": {"mu": 0.5, "sigma": 0.18, "n": 200}},
                                         ctx.ep_dir)
            y = y.copy()
            y[130:] *= np.linspace(0.74, 0.70, len(y) - 130)
            self.series = (np.arange(len(y), dtype=float), y)
        # lines after the first arrive one by one in these openings; otherwise all are there from frame 0
        staged = self.opening in ("three_line", "split") and len(self.lines) > 1
        self.late = list(range(1, len(self.lines))) if staged else []
        scratch = draw.layer(ctx)
        self.line_boxes, self.marks = [], []           # marks: (line index, box of its emphasised words)
        for i in range(len(self.lines)):
            whole, emph = self._draw_line(scratch, i)
            self.line_boxes.append(whole)
            if emph is not None:
                self.marks.append((i, emph))
        self.reach = {i: self._free(b, self.line_boxes[:i], self.line_boxes[i + 1:]) for i, b in self.marks}

    def _sweep_t(self, i: int) -> float:
        """When the highlighter reaches line i. In a long hook it waits, so the picture never stands still for long."""
        own = self._line_t(i) + 0.25
        return own if self.late or self.opening == "broken_chart" else max(own, min(self.dur - 3.3, 3.0))

    def _line_t(self, i: int) -> float:
        return 0.5 + 0.6 * self.late.index(i) if i in self.late else 0.0

    def _segments(self, line: str):
        for piece in self.pieces:
            k = alone(line, piece)
            if k >= 0:
                return [(line[:k], False), (piece, True), (line[k + len(piece):], False)]
        return [(line, False)]

    def _laid(self, line: str, px: int) -> tuple[list[tuple[str, bool, int]], int]:
        """([(words, are they the key words, how far in they start)], the width of the line). In the lively look the key words leave room
        for their label, also at the widest moment of its pop, wherever other words stand beside them."""
        width = lambda s: text.measure(s, px, "extrabold")[0] if s else 0
        parts = self._segments(line)
        if len(parts) == 1:
            return [(line, False, 0)], width(line)
        (before, _), (key, _), (behind, _) = parts
        side = self.ctx.px(self.SIDE)
        room = side + math.ceil((width(key) + 2 * side) * (lively.PAST - 1) / 2) + self.ctx.px(self.AIR) if self.lively else 0
        left = max(0, room - width(before) + width(before.rstrip())) if before.strip() else 0        # a space that is there already counts
        right = max(0, room - width(behind) + width(behind.lstrip())) if behind.strip() else 0
        at = width(before) + left
        return [(before, False, 0), (key, True, at), (behind, False, at + width(key) + right)], width(line) + left + right

    def _draw_line(self, target, i: int, only_emphasis: bool = False, emph=None) -> tuple[Box, Box | None]:
        """Draw headline line i centred; returns (line box, box of its emphasised words)."""
        parts, total = self._laid(self.lines[i], self.px)
        x, y = self.cx - total // 2, self.top + i * self.line_h
        rgba = target.mode == "RGBA"
        whole, emph_box = None, None
        for seg, is_emph, at in parts:
            if seg and (is_emph or not only_emphasis):
                colour = (emph or self.emph) if is_emph else self.col("text")
                b = text.draw_text(target, (x + at, y), seg, self.px, colour + ((255,) if rgba else ()), "extrabold",
                                   box_id=f"headline{i}")
                emph_box = b if is_emph else emph_box
                whole = b if whole is None else replace(whole, x0=min(whole.x0, b.x0), y0=min(whole.y0, b.y0),
                                                        x1=max(whole.x1, b.x1), y1=max(whole.y1, b.y1))
        return whole, emph_box

    def _free(self, b: Box, over: list[Box], under: list[Box]) -> tuple[int, int]:
        """How far a label may go above and below its words `b`: not onto the lines over and under it, also while they pop."""
        most, grows = self.ctx.px(self.REACH), (lively.PAST - 1) / 2
        taken = lambda o: math.ceil(grows * (b.y1 - b.y0 + 2 * most + o.y1 - o.y0)) + 2
        return (max(0, min([most, *(b.y0 - o.y1 - taken(o) for o in over[-1:])])),
                max(0, min([most, *(o.y0 - b.y1 - taken(o) for o in under[:1])])))

    def _tag(self, lay, i: int, b: Box) -> list[Box]:
        """The key words of line i, in the page's colour on a solid label of their own."""
        side, (up, down) = self.ctx.px(self.SIDE), self.reach[i]
        ImageDraw.Draw(lay).rounded_rectangle((b.x0 - side, b.y0 - up, b.x1 + side, b.y1 + down), self.ctx.px(16), fill=self.emph + (255,))
        self._draw_line(lay, i, True, self.col("bg"))
        return []

    def draw_static(self, img):
        boxes = []
        if self.p.get("kicker"):
            px = self.ctx.px(46)
            boxes.append(text.draw_text(img, (self.cx, self.top - round(px * 2.1)), self.p["kicker"], px,
                                        self.col("text2"), "medium", anchor="ma", box_id="kicker"))
        for i in range(len(self.lines)):
            if i not in self.late:
                boxes.append(self._draw_line(img, i)[0])
        if self.opening == "broken_chart":
            px = self.ctx.px(30)
            boxes.append(text.draw_text(img, (self.plot[0], self.plot[3] + self.ctx.px(24)), ILLUSTRATIVE, px,
                                        self.col("text2"), "medium", box_id="source_label"))
            ImageDraw.Draw(img).line((self.plot[0], self.plot[3], self.plot[2], self.plot[3]),
                                     fill=self.col("grid"), width=self.ctx.px(3))
        return boxes

    def render(self, t, hero=True):
        ctx = self.ctx
        lay, boxes = draw.layer(ctx), []
        if hero:
            pad = ctx.px(16)
            for i, b in self.marks if not self.lively else ():  # the highlighter sweeps in behind the key words
                u = ease_out((t - self._sweep_t(i)) / 0.5)
                if u > 0:
                    band = draw.layer(ctx)
                    right = b.x0 - pad + round((b.x1 - b.x0 + 2 * pad) * u)
                    ImageDraw.Draw(band).rounded_rectangle((b.x0 - pad, b.y0 - pad, right, b.y1 + pad),
                                                           radius=ctx.px(14), fill=self.emph + (self.HIGHLIGHT_ALPHA,))
                    lay.alpha_composite(band)
                    if i not in self.late:             # keep the words crisp on top of the band
                        self.place(lay, self.sprite(("emph", i), lambda l, i=i: [self._draw_line(l, i, True)[1]]))
            for i in self.late:
                sp = self.sprite(("line", i), lambda l, i=i: [self._draw_line(l, i)[0]])
                boxes += self.arrive(lay, sp, t, self._line_t(i))
            for i, b in self.marks if self.lively else ():      # the key words become a label, on top of a line that came late
                boxes += self.arrive(lay, self.sprite(("tag", i), lambda l, i=i, b=b: self._tag(l, i, b)), t, self._sweep_t(i))
            if self.opening == "broken_chart":
                x, y = self.series
                u = min(1.0, max(0.0, (t - 0.2) / max(0.1, self.dur * 0.6)))
                colour = self.col("risk" if u > 0.66 else "accent")
                tip = chart_kit.draw_series(lay, self.plot, x, y, u, colour, ctx, fill_y=self.plot[3])
                if u > 0:
                    draw.glow(lay, tip, ctx.px(12), colour, ctx)
                    draw.dot(lay, tip, ctx.px(11), colour)
        return lay, boxes

    def roi(self):
        bs = self.line_boxes
        box = (min(b.x0 for b in bs), min(b.y0 for b in bs), max(b.x1 for b in bs), max(b.y1 for b in bs))
        if self.opening == "broken_chart":
            box = (min(box[0], self.plot[0]), box[1], max(box[2], self.plot[2]), self.plot[3])
        return self._pad(box, self.ctx.px(40))
