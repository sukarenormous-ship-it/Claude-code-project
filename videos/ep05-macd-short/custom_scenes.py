"""Custom scene of ep05: PanelChart, a price chart with indicator panes under it, all on one time axis.

No toolkit template stacks panes with their own scales (ChartReveal draws one series and its lines on one axis), and
MACD lives under the price: the price above, the two lines below, the bars under those. Everything comes from one CSV
of real data (data/gen_chart.py writes it); nothing here is drawn by hand.

    "template": "custom:PanelChart"
    "props": {
      "title": "...",
      "kicker": {"text": "...", "at": "#who"},                       small line under the title
      "data": {"file": "data/macd_window.csv", "x": "date",           x: a column of YYYY-MM-DD days
               "days": ["2026-04-28", "2026-07-17"]},                  optional: only this stretch of the file
      "panels": [{"name": "ราคา", "weight": 3, "zero": false,
                  "lines": [{"y": "close", "text": "ราคา", "tone": "accent", "at": "#a", "text_at": "#b"}],
                  "gap": {"of": ["macd", "signal"], "at": "#gap"},
                  "bars": {"y": "hist", "text": "histogram", "at": "#bars"}}],
      "spans":  [{"x": ["2026-04-06", "2026-05-19"], "text": "...", "tone": "do", "at": "#win", "panel": 0, "row": 0}],
      "marks":  [{"x": "2026-04-02", "text": "...", "tone": "do", "at": "#up", "panel": 1, "row": 0, "through": true}],
      "points": [{"x": "2026-04-14", "on": "ema12", "text": "...", "tone": "accent", "at": "#lead", "panel": 0, "shift": [0, -60]}],
      "note":   {"text": "...", "tone": "accent", "at": "#same", "then": {"text": "...", "at": "#x"}},
      "source_label": {"source": "...", "range": "..."}
    }

A line draws on from left to right when its `at` comes (at 0 it is there from the first frame); its name joins the legend at
`text_at`, or with the line. Bars above zero take the `do` colour and bars below it `risk`; `gap` fills the space between two lines
in the same two colours, so the picture shows that a bar is that space. A span is a band over the days it names, a mark a vertical
line on one day, a point a dot on one line; each has a badge, in the badge row above its pane (span, mark) or `shift` px (right,
down) from its dot (point). `row` moves a badge to a second row when two would collide.
"""
import csv

import numpy as np
from PIL import Image, ImageDraw

from codecraft.drawing import chart_kit, draw, text
from codecraft.scenes import SceneError
from codecraft.scenes.board import MID, SMALL, Board, rows

MONTHS = "ม.ค. ก.พ. มี.ค. เม.ย. พ.ค. มิ.ย. ก.ค. ส.ค. ก.ย. ต.ค. พ.ย. ธ.ค.".split()
DRAW = 1.2              # seconds a line or a row of bars takes to draw on
BADGE = 34              # px of the words in a badge
LEGEND = (30, 28, 26, 24)
FILL = 30               # 0-255: the soft area between a pane's first line and its baseline
ZONE = 26               # 0-255: the tint of the plus side and the minus side behind bars


def _nice_ticks(lo: float, hi: float, about: int = 3) -> list[float]:
    """Round values inside lo..hi, about `about` of them."""
    raw = (hi - lo) / max(1, about)
    power = 10 ** np.floor(np.log10(raw))
    step = next(s * power for s in (1, 2, 2.5, 5, 10) if s * power >= raw)
    first = np.ceil(lo / step) * step
    return [float(v) for v in np.arange(first, hi + step * 1e-9, step)]


class PanelChart(Board):
    """Panes stacked on one time axis: lines that draw on, bars from zero, and bands, day marks and dots named when the voice gets there."""

    def table(self) -> tuple[list[str], dict[str, np.ndarray]]:
        spec = self.p.get("data") or {}
        path = self.ctx.ep_dir / str(spec.get("file", ""))
        if not path.is_file():
            raise SceneError(f"[{self.id}] props.data.file: {spec.get('file')} not found in the episode folder")
        with path.open(newline="", encoding="utf-8-sig") as f:
            found = list(csv.DictReader(f))
        if not found or spec.get("x") not in found[0]:
            raise SceneError(f"[{self.id}] props.data: needs the day column {spec.get('x')!r}")
        first, last = spec.get("days") or ("", "9999")
        found = [r for r in found if first <= r[spec["x"]] <= last]
        if len(found) < 2:
            raise SceneError(f"[{self.id}] props.data: needs at least 2 rows inside `days`")
        cols = {}
        for name in found[0]:
            try:
                cols[name] = np.array([float(r[name] or "nan") for r in found])
            except ValueError:
                pass                                    # the day column, or any other text
        return [r[spec["x"]] for r in found], cols

    def column(self, where: str, name: str) -> np.ndarray:
        if name not in self.cols:
            raise SceneError(f"[{self.id}] props.{where}: no column {name!r}; columns are: {', '.join(self.cols)}")
        return self.cols[name]

    def day(self, where: str, day: str) -> int:
        if day not in self.days:
            raise SceneError(f"[{self.id}] props.{where}: {day} is not a day of the data ({self.days[0]} to {self.days[-1]})")
        return self.days.index(day)

    def px_x(self, i: float) -> float:
        return self.x0 + (i + 0.5) * self.slot

    def px_y(self, pane: dict, v: float) -> float:
        lo, hi = pane["range"]
        return pane["plot"][3] - (v - lo) / ((hi - lo) or 1.0) * (pane["plot"][3] - pane["plot"][1])

    # ---- geometry ----
    def plan(self):
        c, p = self.ctx, self.p
        self.days, self.cols = self.table()
        n = len(self.days)
        kicker, note = p.get("kicker"), p.get("note")
        title_r, kicker_r, chart, note_r, source_r = rows(self.area, [c.px(150) if p.get("title") else 0, c.px(60) if kicker else 0, None,
                                                                    c.px(190 if note and note.get("then") else 130) if note else 0, c.px(84)], c.px(16))
        if p.get("title"):
            self.fixed(self.words("title", p["title"], title_r, (72, 64, 58, 52, 46, 40), weight="extrabold"))
        if kicker:
            paint = self.words("kicker.text", kicker["text"], kicker_r, SMALL, self.col("text2"), "medium")
            self.later("kicker", self.at(kicker["at"]), paint) if "at" in kicker else self.fixed(paint)
        self.fixed(self.note(source_r))
        if note:
            inner = (note_r[0] + c.px(24), note_r[1] + c.px(8), note_r[2] - c.px(24), note_r[3] - c.px(8))
            self.said("note", note, inner, MID, self.at(note.get("at"), self.dur * 0.7), self.panel(note_r, self.tone(note.get("tone")), id="note"))
        self.chart = chart
        self.x0, self.x1 = chart[0] + c.px(104), chart[2] - c.px(8)
        self.slot = (self.x1 - self.x0) / n
        overlays = [(kind, i, o) for kind in ("spans", "marks", "points") for i, o in enumerate(p.get(kind) or [])]
        specs = p.get("panels") or []
        if not specs:
            raise SceneError(f"[{self.id}] props.panels: needs at least one pane")
        badge_h, legend_h, gap = round(c.px(BADGE) * 1.7) + c.px(10), c.px(50), c.px(20)
        heads = [legend_h + badge_h * max([o.get("row", 0) + 1 for kind, _, o in overlays if kind != "points" and o.get("panel", 0) == k] or [0])
                 for k in range(len(specs))]
        body = (chart[3] - c.px(52)) - chart[1] - gap * (len(specs) - 1) - sum(heads)
        weights = [float(s.get("weight", 1)) for s in specs]
        self.panes, y = [], chart[1]
        for k, (spec, head) in enumerate(zip(specs, heads)):
            h = round(body * weights[k] / sum(weights))
            pane = {"spec": spec, "legend": (chart[0], y, chart[2], y + legend_h), "badges": y + legend_h, "plot": (self.x0, y + head, self.x1, y + head + h),
                    "lines": [], "bars": None, "gap": None}
            values = [self.column(f"panels[{k}].lines[{j}].y", line["y"]) for j, line in enumerate(spec.get("lines") or [])]
            if spec.get("bars"):
                values.append(self.column(f"panels[{k}].bars.y", spec["bars"]["y"]))
            if not values:
                raise SceneError(f"[{self.id}] props.panels[{k}]: needs lines or bars")
            if spec.get("gap"):
                a, b = (self.column(f"panels[{k}].gap.of", name) for name in spec["gap"]["of"])
                pane["gap"] = (a, b, self.at(spec["gap"].get("at"), 0.0))
            everything = np.concatenate([v[np.isfinite(v)] for v in values])
            pane["range"] = chart_kit.y_range(everything, bool(spec.get("zero")))
            self.panes.append(pane)
            self.frame_pane(k, pane)
            y += head + h + gap
        self.bottom = self.panes[-1]["plot"][3]
        self.months()
        for kind, i, o in overlays:
            if not 0 <= o.get("panel", 0) < len(self.panes):
                raise SceneError(f"[{self.id}] props.{kind}[{i}].panel: is {o['panel']}; there are {len(self.panes)} panes, counted from 0")
            getattr(self, kind[:-1])(i, o)

    def frame_pane(self, k: int, pane: dict):
        """What never moves in a pane: its name, grid and scale; and its lines, bars and legend, each on its cue."""
        c, spec, plot = self.ctx, pane["spec"], pane["plot"]
        grid, quiet = self.col("grid"), self.col("text2")
        lo, hi = pane["range"]
        ticks = [0.0] if spec.get("zero") else _nice_ticks(lo + (hi - lo) * 0.08, hi - (hi - lo) * 0.08)

        def chrome(lay):
            d, boxes = ImageDraw.Draw(lay), []
            d.rectangle(plot, fill=self.col("card") + (255,), outline=grid + (255,), width=c.px(2))
            for v in ticks:
                y = round(self.px_y(pane, v))
                d.line((plot[0], y, plot[2], y), fill=(quiet if v == 0 and spec.get("zero") else grid) + (255,), width=c.px(3 if spec.get("zero") else 2))
                boxes.append(text.draw_text(lay, (plot[0] - c.px(12), y - c.px(22)), "0" if v == 0 else chart_kit.fmt_num(v), c.px(28), quiet + (255,), "medium",
                                            anchor="ra", box_id=f"pane{k}.tick{v:g}"))
            return boxes
        self.fixed(chrome)
        # the legend: the pane's name, then each line's name beside a swatch of its colour, as wide as the row allows
        names = [(None, str(spec.get("name", "")), None, "name")] if spec.get("name") else []
        for j, line in enumerate(spec.get("lines") or []):
            colour = self.tone(line["tone"]) if line.get("tone") else self.col("text")
            t0 = self.at(line.get("at"), 0.0)
            pane["lines"].append((self.column(f"panels[{k}].lines[{j}].y", line["y"]), colour, t0, j == 0))
            if line.get("text"):
                names.append((colour, str(line["text"]), self.at(line.get("text_at"), t0), f"lines[{j}].text"))
        if spec.get("bars"):
            bars = spec["bars"]
            pane["bars"] = (self.column(f"panels[{k}].bars.y", bars["y"]), self.at(bars.get("at"), 0.0))
            if bars.get("text"):
                names.append(("bars", str(bars["text"]), self.at(bars.get("text_at"), pane["bars"][1]), "bars.text"))
        row, swatch, space = pane["legend"], c.px(58), c.px(34)
        width = lambda size: sum(text.measure(s, c.px(size), "medium")[0] + (swatch if col else 0) for col, s, _, _ in names) + space * (len(names) - 1)
        size = next((s for s in LEGEND if width(s) <= row[2] - row[0]), None)
        if size is None:
            raise SceneError(f"[{self.id}] props.panels[{k}]: the pane's name and its {len(names) - 1} line names do not fit one row; shorten them")
        x = row[0]
        for col, s, at, prop in names:
            w = text.measure(s, c.px(size), "medium")[0]
            def paint(lay, x=x, col=col, s=s, prop=prop):
                d, mid = ImageDraw.Draw(lay), (row[1] + row[3]) // 2
                if col == "bars":
                    d.rectangle((x + c.px(6), mid - c.px(16), x + c.px(22), mid + c.px(6)), fill=self.tone("do") + (255,))
                    d.rectangle((x + c.px(26), mid - c.px(2), x + c.px(42), mid + c.px(14)), fill=self.tone("risk") + (255,))
                elif col:
                    d.line((x, mid, x + c.px(44), mid), fill=col + (255,), width=c.px(7))
                return [text.draw_text(lay, (x + (swatch if col else 0), mid - round(c.px(size) * 0.75)), s, c.px(size),
                                       (self.col("text") if col else self.col("text2")) + (255,), "medium", box_id=f"panels[{k}].{prop}")]
            if at is None or at <= 0.05:
                self.fixed(paint)
            else:
                self.later(f"legend{k}.{prop}", at, paint)
            x += w + (swatch if col else 0) + space

    def months(self):
        """The first trading day of each month, named under the last pane, with a faint line through every pane."""
        c, grid, quiet = self.ctx, self.col("grid"), self.col("text2")
        starts = [i for i in range(1, len(self.days)) if self.days[i][5:7] != self.days[i - 1][5:7]]
        tops = [(pane["plot"][1], pane["plot"][3]) for pane in self.panes]

        def paint(lay):
            d, boxes = ImageDraw.Draw(lay), []
            for i in starts:
                x = round(self.px_x(i - 0.5))
                for top, bottom in tops:
                    d.line((x, top + c.px(2), x, bottom - c.px(2)), fill=grid + (255,), width=c.px(2))
                if self.x1 - x > c.px(60):
                    boxes.append(text.draw_text(lay, (x + c.px(8), self.bottom + c.px(8)), MONTHS[int(self.days[i][5:7]) - 1], c.px(28),
                                                quiet + (255,), "medium", box_id=f"month{i}"))
            return boxes
        self.fixed(paint)

    # ---- what is named when the voice gets there ----
    def badge_at(self, pane: dict, row: int, cx: float, words: str, tone: str, box_id: str):
        """A badge in a pane's badge row, centred on cx but kept inside the chart."""
        c = self.ctx
        half = (text.measure(words, c.px(BADGE), "bold")[0] + c.px(44)) // 2 + 1
        cx = min(max(round(cx), self.chart[0] + half), self.chart[2] - half)
        top = pane["badges"] + row * (round(c.px(BADGE) * 1.7) + c.px(10))
        return lambda lay: draw.badge(lay, (cx, top), words, c, tone, px=BADGE, anchor="m", box_id=box_id), top + round(c.px(BADGE) * 1.7)

    def span(self, i: int, o: dict):
        c, pane, tone = self.ctx, self.panes[o.get("panel", 0)], o.get("tone", "accent")
        a, b = (self.day(f"spans[{i}].x", d) for d in o["x"])
        left, right = round(self.px_x(a - 0.5)), round(self.px_x(b + 0.5))
        badge, under = self.badge_at(pane, o.get("row", 0), (left + right) / 2, o["text"], tone, f"spans[{i}].text")
        bottom = self.bottom if o.get("through") else pane["plot"][3]

        def paint(lay):
            band = Image.new("RGBA", lay.size, (0, 0, 0, 0))
            ImageDraw.Draw(band).rectangle((left, under + c.px(4), right, bottom), fill=self.tone(tone) + (38,), outline=self.tone(tone) + (150,), width=c.px(2))
            lay.alpha_composite(band)
            return [badge(lay)]
        self.later(f"span{i}", self.at(o.get("at"), 0.3), paint)

    def mark(self, i: int, o: dict):
        c, pane, tone = self.ctx, self.panes[o.get("panel", 0)], o.get("tone", "accent")
        x = round(self.px_x(self.day(f"marks[{i}].x", o["x"])))
        badge, under = self.badge_at(pane, o.get("row", 0), x, o["text"], tone, f"marks[{i}].text")
        below = self.panes[o.get("panel", 0) + 1:] if o.get("through", True) else []
        parts = [(under, pane["plot"][3]), *((q["plot"][1], q["plot"][3]) for q in below)]         # not across the names of a lower pane

        def paint(lay):
            for top, bottom in parts:
                ImageDraw.Draw(lay).line((x, top, x, bottom), fill=self.tone(tone) + (255,), width=c.px(4))
            return [badge(lay)]
        self.later(f"mark{i}", self.at(o.get("at"), 0.3), paint)

    def point(self, i: int, o: dict):
        c, pane, tone = self.ctx, self.panes[o.get("panel", 0)], o.get("tone", "accent")
        k = self.day(f"points[{i}].x", o["x"])
        x, y = round(self.px_x(k)), round(self.px_y(pane, float(self.column(f"points[{i}].on", o["on"])[k])))
        h, (right, down) = round(c.px(BADGE) * 1.7), o.get("shift", (0, -60))
        half = (text.measure(o["text"], c.px(BADGE), "bold")[0] + c.px(44)) // 2 + 1
        cx = min(max(x + c.px(right), self.chart[0] + half), self.chart[2] - half)
        top = y + c.px(down) - h // 2

        def paint(lay):
            ImageDraw.Draw(lay).line((x, y, cx, top + h // 2), fill=self.tone(tone) + (255,), width=c.px(3))
            draw.dot(lay, (x, y), c.px(11), self.tone(tone))
            return [draw.badge(lay, (cx, top), o["text"], c, tone, px=BADGE, anchor="m", box_id=f"points[{i}].text")]
        self.later(f"point{i}", self.at(o.get("at"), 0.3), paint)

    # ---- the data itself: this is what the scene is about ----
    def moving(self, lay, t, hero):
        if not hero:
            return []
        c, d, boxes = self.ctx, ImageDraw.Draw(lay), []
        for pane in self.panes:
            plot = pane["plot"]
            base = round(self.px_y(pane, 0.0)) if pane["spec"].get("zero") else plot[3]
            if pane["bars"]:
                values, t0 = pane["bars"]
                shown = len(values) if t0 <= 0.05 else int(len(values) * min(1.0, max(0.0, (t - t0) / DRAW)))
                if shown:                                   # which side of zero is which: the colours of the bars, faint
                    zones = Image.new("RGBA", lay.size, (0, 0, 0, 0))
                    for name, top, bottom in (("do", plot[1] + c.px(2), base), ("risk", base, plot[3] - c.px(2))):
                        ImageDraw.Draw(zones).rectangle((plot[0] + c.px(2), top, self.px_x(shown - 0.5) - c.px(2), bottom), fill=self.tone(name) + (ZONE,))
                    lay.alpha_composite(zones)
                    d = ImageDraw.Draw(lay)
                if shown == len(values):
                    for name, y, words in (("do", plot[1] + c.px(6), "บวก"), ("risk", plot[3] - c.px(48), "ลบ")):
                        boxes.append(text.draw_text(lay, (plot[2] - c.px(14), y), words, c.px(28), self.tone(name) + (255,), "bold", anchor="ra", box_id=f"side.{name}"))
                for i in range(shown):
                    if np.isfinite(values[i]):
                        y = round(self.px_y(pane, float(values[i])))
                        d.rectangle((self.px_x(i - 0.5) + self.slot * 0.14, min(y, base), self.px_x(i + 0.5) - self.slot * 0.14, max(y, base)),
                                    fill=self.tone("do" if values[i] >= 0 else "risk") + (255,))
            if pane["gap"]:
                a, b, t0 = pane["gap"]
                shown = len(a) - 1 if t0 <= 0.05 else int((len(a) - 1) * min(1.0, max(0.0, (t - t0) / DRAW)))
                between = Image.new("RGBA", lay.size, (0, 0, 0, 0))
                for i in range(shown):
                    if np.isfinite([a[i], a[i + 1], b[i], b[i + 1]]).all():
                        corners = [(self.px_x(i + di), self.px_y(pane, float(v))) for di, v in ((0, a[i]), (1, a[i + 1]), (1, b[i + 1]), (0, b[i]))]
                        ImageDraw.Draw(between).polygon(corners, fill=self.tone("do" if a[i] + a[i + 1] >= b[i] + b[i + 1] else "risk") + (110,))
                lay.alpha_composite(between)
                d = ImageDraw.Draw(lay)
            for values, colour, t0, first in pane["lines"]:
                u = 1.0 if t0 <= 0.05 else min(1.0, max(0.0, (t - t0) / DRAW))
                pts = [(self.px_x(i), self.px_y(pane, float(v))) for i, v in enumerate(values) if np.isfinite(v)]
                k = u * (len(pts) - 1)
                shown = pts[:int(k) + 1]
                if int(k) < len(pts) - 1 and u > 0:
                    (ax, ay), (bx, by) = pts[int(k)], pts[int(k) + 1]
                    shown.append((ax + (bx - ax) * (k % 1), ay + (by - ay) * (k % 1)))
                if u <= 0 or len(shown) < 2:
                    continue
                if first and not (pane["bars"] or pane["gap"]):      # the pane's first line carries a soft area down to its baseline
                    area = Image.new("RGBA", lay.size, (0, 0, 0, 0))
                    ImageDraw.Draw(area).polygon(shown + [(shown[-1][0], base), (shown[0][0], base)], fill=colour + (FILL,))
                    lay.alpha_composite(area)
                    d = ImageDraw.Draw(lay)
                d.line(shown, fill=colour + (255,), width=c.px(6), joint="curve")
                if u < 1.0:
                    draw.dot(lay, shown[-1], c.px(9), colour)
        return boxes

    def roi(self):
        return self._pad((self.chart[0], self.chart[1], self.chart[2], self.bottom), self.ctx.px(20))
