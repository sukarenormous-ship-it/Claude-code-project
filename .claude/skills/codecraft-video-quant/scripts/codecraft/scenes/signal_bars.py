"""SignalBars: what happened after a signal beside an ordinary day, and how often luck does as well."""
from __future__ import annotations

from PIL import ImageDraw

from ..drawing import draw, text
from ..drawing.theme import ease_out, ramp
from ..episode.shape import FLAG, NUMBER, TEXT, TIME
from .base import LABEL, label_problems
from .board import CALLOUT, LINE, MID, SMALL, Board, cols, rows

ROW = 20                # upright, the lively look shows the 100 people themselves, in rows of 20
LIGHTING = 1.4          # seconds from the first one lit to the last
TRACK_MAX = 25          # the "out of 100 other periods" track shows at least this much


class SignalBars(Board):
    """After the signal against ordinary days, on one scale; then how often luck does as well, and the verdict."""
    PROPS = {"title": TEXT, "count": TEXT, "unit": TEXT, "signed": FLAG, "level_at": TIME, "source_label": LABEL,
             "bars": [{"label!": TEXT, "value!": NUMBER, "tone": TEXT, "at": TIME}],
             "luck": {"text!": TEXT, "value!": NUMBER, "limit!": NUMBER, "unit!": TEXT, "at": TIME, "value_at": TIME, "limit_at": TIME}, "verdict": LINE, "extra": CALLOUT}
    REQUIRED = ("title", "bars", "source_label")

    @classmethod
    def problems(cls, props, ep_dir):
        yield from label_problems(props)
        bars, luck = props.get("bars"), props.get("luck")
        if bars and len(bars) != 2:
            yield "props.bars", f"needs exactly 2 bars (after the signal, ordinary days), found {len(bars)}"
        for key in ("value", "limit") if bars and luck else ():
            if not 0 <= luck[key] <= 100:
                yield f"props.luck.{key}", f"is {luck[key]}; it counts how many of 100 other periods did as well"

    def plan(self):
        c, p, P = self.ctx, self.p, self.portrait
        luck, verdict, extra = p.get("luck"), p.get("verdict"), p.get("extra")
        self.luck, self.people = None, []
        extra_h = c.px((170 if P else 126) if extra.get("then") else 110) if extra else 0
        head, main, note = rows(self.area, [c.px(200 if P else 150), None, c.px(80 if P else 50)], c.px(22))
        title, count = rows(head, [None, c.px(56 if P else 46)], c.px(6))
        self.fixed(self.words("title", p["title"], title, MID, weight="extrabold"),
                   self.words("count", p.get("count", ""), count, SMALL, self.col("text2"), "medium"), self.note(note))
        gap = c.px(28)
        if P:
            sizes = [c.px(450 if self.lively else 290) if luck else 0, c.px(120) if verdict else 0, extra_h]
            chart, a, b, e = rows(main, [None, *sizes], gap)
        else:
            chart, side = (cols(main, 0.52, c.px(70)) if luck or verdict or extra else (main, main))
            a, b, e = rows(side, [None, c.px(112) if verdict else 0, extra_h], gap)
        self.plan_bars(chart)
        if luck:
            self.plan_luck(luck, a)
        if verdict:
            self.later("verdict", self.at(verdict.get("at"), self.dur * 0.7), self.pill("verdict.text", verdict["text"], b, self.tone(verdict.get("tone"), "warn"), "verdict"), how="stamp")
        if extra:
            inner = (e[0] + c.px(24), e[1] + c.px(8), e[2] - c.px(24), e[3] - c.px(8))
            self.said("extra", extra, inner, SMALL, self.at(extra.get("at"), self.dur * 0.8), self.panel(e, self.tone(extra.get("tone"), "warn"), id="extra"))

    def plan_bars(self, chart):
        """The two bars on one scale: a value above each (below it when negative), its name under the chart."""
        c, p = self.ctx, self.p
        vals = [float(b["value"]) for b in p["bars"]]
        plot, names = rows(chart, [None, c.px(70)], c.px(10))
        lo, hi, room = min(0.0, *vals), max(0.0, *vals), c.px(112)
        self.top, bottom = plot[1] + room, plot[3] - (room if lo < 0 else 0)
        self.unit_px = (bottom - self.top) / ((hi - lo) or 1.0)
        self.zero = round(self.top + hi * self.unit_px)
        self.spots = []
        for i, (bar, half) in enumerate(zip(p["bars"], cols(plot, 0.5, 0))):
            cx, w = (half[0] + half[2]) // 2, min(c.px(300), round((half[2] - half[0]) * 0.7))
            col = self.tone(bar["tone"]) if bar.get("tone") else self.col("text2")
            decimals = len(str(bar["value"]).split(".")[1]) if "." in str(bar["value"]) else 0
            self.spots.append((cx, w, col, vals[i], decimals, self.at(bar.get("at"), 0.4 + 1.2 * i)))
            self.fixed(self.words(f"bars[{i}].label", bar["label"], (half[0], names[1], half[2], names[3]), SMALL, self.col("text2"), "medium"))
        self.value_px = self.ctx.px(82)
        self.ends = ends = plot[0], plot[2]
        self.fixed(lambda lay: ImageDraw.Draw(lay).line((ends[0], self.zero, ends[1], self.zero), fill=self.col("text") + (255,), width=c.px(6)) or [])
        self.level_at = self.at(p["level_at"]) if "level_at" in p else None

    def plan_luck(self, luck, area):
        """How often luck does as well: the 100 people, or a track of 100, with the pass mark and the count under it."""
        c = self.ctx
        people = self.lively and self.portrait          # lying down there is no room for five rows of them
        words, track, marks = rows(area, [None, 5 * ((area[2] - area[0]) // ROW) if people else c.px(46), c.px(62)], c.px(26))
        if not self.portrait:                           # beside the bars there is height to spare: keep the three together
            spare = max(0, (words[3] - words[1]) - c.px(170))
            words = (words[0], words[1] + spare, words[2], words[3])
        self.track, self.span = track, max(TRACK_MAX, min(100, luck["value"] * 1.25))
        self.luck = (float(luck["value"]), float(luck["limit"]), self.at(luck.get("at"), self.dur * 0.45))
        at, unit = self.luck[2], luck["unit"]
        self.counting, self.marked = self.at(luck.get("value_at"), at + 0.4), self.at(luck.get("limit_at"), at)
        self.luck_col = self.tone("do" if self.luck[0] < self.luck[1] else "warn")
        under = self.crowd(track) if people else \
            lambda lay: ImageDraw.Draw(lay).rounded_rectangle(track, c.px(22), fill=self.col("grid") + (255,)) or []
        self.later("luck", at, self.words("luck.text", luck["text"], words, MID), under)
        if people:
            self.later("mark", self.marked, self.pass_mark(track))
        limit, value, side = self.luck_marks(marks)
        self.later("limit", self.marked if "limit_at" in luck else at + 0.4, self.words("luck.limit", f"เกณฑ์: ไม่ถึง {luck['limit']:g} {unit}", limit, SMALL, self.tone("risk"), align="l"))
        self.later("value", self.counting + LIGHTING, self.words("luck.value", f"{luck['value']:g} {unit}", value, SMALL, self.luck_col, "extrabold", side))

    def luck_marks(self, marks):
        """Where the pass mark and the count are named under the track, and which side the count starts from."""
        c, (value, limit, _) = self.ctx, self.luck
        if abs(self.tx(value) - self.tx(limit)) < c.px(300):            # close together on the track: each named on its own side
            if value < limit:
                left, right = cols(marks, 0.36, c.px(20))
                return right, left, "l"
            return (*cols(marks, 0.5, c.px(20)), "r")
        x_of = lambda v: int(max(self.track[0], min(self.track[2] - c.px(300), self.tx(v) - c.px(150))))
        return (self.track[0], marks[1], x_of(limit) + c.px(300), marks[3]), (x_of(value), marks[1], self.track[2], marks[3]), "l"

    def crowd(self, rect):
        """The 100 people standing in `rect`, grey."""
        cell = (rect[2] - rect[0]) // ROW
        self.people = [(rect[0] + i % ROW * cell, rect[1] + i // ROW * cell) for i in range(100)]
        self.lit_person, grey = draw.person(cell, self.tone("do" if self.luck[0] < self.luck[1] else "warn")), draw.person(cell, self.col("text2"))

        def paint(lay):
            for xy in self.people:
                lay.alpha_composite(grey, xy)
            return []
        return paint

    def pass_mark(self, rect):
        """A frame around the first of them, as many as the pass mark says."""
        c, cell = self.ctx, (rect[2] - rect[0]) // ROW

        def paint(lay):
            for y in range(rect[1], rect[3], cell):                     # the mark may run over several rows
                n = min(ROW, int(self.luck[1]) - (y - rect[1]) // cell * ROW)
                if n > 0:
                    ImageDraw.Draw(lay).rounded_rectangle((rect[0], y, rect[0] + n * cell, y + cell), c.px(10), outline=self.tone("risk") + (255,), width=c.px(5))
            return []
        return paint

    def lit(self, t: float) -> int:
        """How many of the people are lit at time t; never more than did as well (4.9 of them is not yet 5)."""
        value = self.luck[0]
        return min(int(value), int(value * max(0.0, t - self.counting) / LIGHTING))

    def tx(self, v: float) -> float:
        """Where v out of 100 sits on the luck track."""
        return self.track[0] + (self.track[2] - self.track[0]) * v / self.span

    def bar_rect(self, i: int, t: float):
        """The bar at time t, or None before its cue."""
        cx, w, _, v, _, at = self.spots[i]
        g = ease_out((t - at) / 1.1) if t > at else 0
        if g <= 0:
            return None
        edge = round(self.zero - v * self.unit_px * g)
        return (cx - w // 2, min(edge, self.zero), cx + w // 2, max(edge, self.zero))

    def moving(self, lay, t, hero):
        c, d, boxes = self.ctx, ImageDraw.Draw(lay), []
        sign = "+" if self.p.get("signed", True) else ""            # a change has a direction, a count has none
        for i, (cx, _, col, v, decimals, at) in enumerate(self.spots):
            r = self.bar_rect(i, t) if hero else None
            if r is None:
                continue
            d.rectangle(r, fill=col + (255,))
            g = ease_out((t - at) / 1.1)
            y = r[1] - round(self.value_px * 1.42) if v >= 0 else r[3] + c.px(4)
            boxes.append(text.draw_text(lay, (cx, y), f"{v * g:{sign},.{decimals}f}{self.p.get('unit', '%')}", self.value_px,
                                        self.col("text") + (255,), "extrabold", anchor="ma", box_id=f"value{i}"))
        if self.level_at is not None and (a := ramp(t, self.level_at, None, c.fps)) > 0:
            y = round(self.zero - self.spots[1][3] * self.unit_px)          # the level of ordinary days, across both bars
            d.rectangle((self.ends[0], y - c.px(4), self.ends[0] + (self.ends[1] - self.ends[0]) * a, y + c.px(4)), fill=self.tone("risk") + (255,))
        return boxes

    def render(self, t, hero=True):
        lay, boxes = super().render(t, hero)
        if self.people:
            for xy in self.people[:self.lit(t)]:
                lay.alpha_composite(self.lit_person, xy)
        elif self.luck and t > self.luck[2]:
            c, d, (value, limit, _) = self.ctx, ImageDraw.Draw(lay), self.luck
            x0, y0, x1, y1 = self.track
            fill = self.tx(value * ease_out((t - self.counting) / LIGHTING)) if t > self.counting else x0
            if fill - x0 > c.px(44):
                d.rounded_rectangle((x0, y0, fill, y1), c.px(22), fill=self.luck_col + (255,))
            if alpha := round(255 * ramp(t, self.marked, None, c.fps)):
                d.line((self.tx(limit), y0 - c.px(22), self.tx(limit), y1 + c.px(16)), fill=self.tone("risk") + (alpha,), width=c.px(8))
        return lay, boxes
