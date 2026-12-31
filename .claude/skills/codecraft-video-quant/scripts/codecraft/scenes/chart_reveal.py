"""ChartReveal: a chart of real data drawn from left to right, with indicator lines and notes."""
from __future__ import annotations

import numpy as np
from PIL import ImageDraw

from ..drawing import chart_kit, draw, text
from ..drawing.theme import ILLUSTRATIVE, ease_out, ramp, tone
from ..episode.shape import NUMBER, TEXT, TIME
from .base import LABEL, says_where_from, Scene, SceneError, source_label_text


class ChartReveal(Scene):
    """A chart from real arrays that draws on left to right, with timed annotations."""
    PROPS = {"chart": TEXT, "title": TEXT, "source_label": LABEL, "series_tone": TEXT,
             "data": {"file": TEXT, "x": TEXT, "y": TEXT, "sim": TEXT, "seed": NUMBER,
                      "params": {"mu": NUMBER, "sigma": NUMBER, "n": NUMBER, "s0": NUMBER}},
             "reveal": {"from": TIME, "to": TIME}, "lines": [{"y!": TEXT, "label!": TEXT, "tone": TEXT}],
             "annotations": [{"at": TIME, "x": NUMBER, "on": TEXT, "text!": TEXT, "tone": TEXT}]}
    REQUIRED = ("chart", "data", "source_label")
    CHARTS = ("equity", "drawdown", "distribution", "bars")
    SIMS = ("gbm", "returns_normal")

    @classmethod
    def problems(cls, props, ep_dir):
        if props.get("chart") and props["chart"] not in cls.CHARTS:
            yield "props.chart", f"choose one of: {', '.join(cls.CHARTS)}"
        data = props.get("data") or {}
        wrong = list(cls._data_problems(data, props.get("source_label"), ep_dir))
        yield from wrong
        if data and not any(field.startswith("props.data") for field, _ in wrong):
            try:
                _, y = chart_kit.load_series(data, ep_dir)
                if props.get("chart") == "drawdown":
                    chart_kit.drawdown(y)
            except (chart_kit.ChartDataError, ValueError, OSError) as e:
                yield "props.data", str(e)
        for i, line in enumerate(props.get("lines") or []):
            try:
                chart_kit.load_line(data, line["y"], ep_dir)
            except (chart_kit.ChartDataError, OSError) as e:
                yield f"props.lines[{i}].y", str(e)
        for i, a in enumerate(props.get("annotations") or []):
            if not 0 <= a.get("x", 0.5) <= 1:
                yield f"props.annotations[{i}].x", f"is {a['x']}; it must be between 0 (chart start) and 1 (chart end)"
            drawn = [line["y"] for line in props.get("lines") or []]
            if "on" in a and a["on"] not in drawn:
                yield f"props.annotations[{i}].on", f"{a['on']!r} is not one of the lines drawn here: {', '.join(drawn) or 'none'}"

    @classmethod
    def _data_problems(cls, data, label, ep_dir):
        """Where the numbers come from, and whether the label on screen says so."""
        if "file" in data:
            if not (ep_dir / data["file"]).is_file():
                yield "props.data.file", f"{data['file']} not found in the episode folder"
            if label and not says_where_from(label):
                yield ("props.source_label", 'real data needs {"range": ..., "assumptions": ...} for a backtest, '
                       'or {"source": ..., "range": ...} for other data. For simulated results '
                       f'kept in a file, use "{ILLUSTRATIVE}", alone or as the "source"')
        elif "sim" in data:
            if data["sim"] not in cls.SIMS:
                yield "props.data.sim", f"choose one of: {', '.join(cls.SIMS)}"
            if label and label != ILLUSTRATIVE:
                yield "props.source_label", f'simulated data must be labelled exactly "{ILLUSTRATIVE}"'
        elif data:
            yield "props.data", 'needs either "file" or "sim"'

    def layout(self):
        ctx, p = self.ctx, self.p
        x0, y0, x1, y1 = self.area
        self.kind = p.get("chart", "equity")
        try:
            x, y = chart_kit.load_series(p.get("data") or {}, ctx.ep_dir)
            self.xlabels = chart_kit.load_labels(p.get("data") or {}, ctx.ep_dir)
            self.pct = self.zero = self.kind == "drawdown"
            if self.kind == "drawdown":
                y = chart_kit.drawdown(y)
        except (chart_kit.ChartDataError, KeyError, FileNotFoundError) as e:
            raise SceneError(f"[{self.id}] props.data: {e}")
        if self.kind == "distribution":
            x, y = chart_kit.histogram(y)
            self.xlabels = [f"{v:.3g}" for v in (x[0], x[-1])]
            self.zero = True
        elif self.kind == "bars":
            self.zero = True
        self.x, self.y = x, y
        try:
            self.lines = [(chart_kit.load_line(p["data"], line["y"], ctx.ep_dir), line) for line in p.get("lines") or []]
        except (chart_kit.ChartDataError, KeyError) as e:
            raise SceneError(f"[{self.id}] props.lines: {e}")
        self.y_all = np.concatenate([y, *[v[np.isfinite(v)] for v, _ in self.lines]])       # one axis for everything drawn
        self.bars = self.kind in ("distribution", "bars")
        self.colour = tone(ctx.theme, p.get("series_tone") or ("risk" if self.kind == "drawdown" else "accent"))
        portrait = ctx.H > ctx.W
        title_h = ctx.px(150) + (ctx.px(64) if self.lines else 0)
        self.below = ctx.px(22) + (ctx.px(50) if self.xlabels else 0)      # from the baseline to the source label
        foot = ctx.px(68) + self.below
        height = (y1 - y0) - title_h - foot
        if portrait:
            height = min(height, int((x1 - x0) * 0.95))
        top = y0 + title_h + ((y1 - y0) - title_h - foot - height) // 2
        self.plot = (x0 + ctx.px(130), top, x1 - ctx.px(30), top + height)
        self.t0 = self.at((p.get("reveal") or {}).get("from"), 0.3)
        self.t1 = max(self.t0 + 0.1, self.at((p.get("reveal") or {}).get("to"), "end-1.0"))
        self.notes = self._place_annotations()

    def _place_annotations(self) -> list[tuple]:
        """(point, badge centre x, badge top) for each annotation: the closest spot to its point
        that covers neither the drawn curve nor an earlier badge."""
        ctx, out, taken = self.ctx, [], []
        cx_px, cy_px = chart_kit.curve_px(self.plot, self.x, self.y, self.zero, self.bars, self.y_all)
        gap, h = ctx.px(22), round(ctx.px(40) * 1.7)
        ceiling, floor = self.plot[1] - ctx.px(50), self.plot[3] - ctx.px(8)
        lines = {line["y"]: values for values, line in self.lines}
        for a in self.p.get("annotations") or []:
            frac, y = float(a.get("x", 0.5)), lines.get(a.get("on"), self.y)
            pt = (chart_kit.bar_point(self.plot, self.y, frac) if self.bars
                  else chart_kit.point_at(self.plot, self.x, y, frac, self.zero, self.y_all))
            half = (text.measure(a["text"], ctx.px(40), "bold")[0] + ctx.px(44)) // 2 + 1
            best = None
            for shift in (0, -0.3, 0.3, -0.6, 0.6, -0.85, 0.85):
                cx = min(max(pt[0] + round(half * shift), self.plot[0] + half), self.plot[2] - half)
                under = cy_px[(cx_px >= cx - half - gap // 2) & (cx_px <= cx + half + gap // 2)]
                tops = [min(under.min(), pt[1]) - gap - h] + ([] if self.bars else [max(under.max(), pt[1]) + gap])
                for top in map(int, tops):
                    r = (cx - half, top, cx + half, top + h)
                    if top < ceiling or top + h > floor or any(
                            r[0] < q[2] + gap and q[0] < r[2] + gap and r[1] < q[3] + gap and q[1] < r[3] + gap for q in taken):
                        continue
                    cost = min(abs(top - pt[1]), abs(top + h - pt[1])) + 0.3 * abs(cx - pt[0])
                    if best is None or cost < best[0]:
                        best = (cost, cx, top, r)
            if best is None:        # nowhere is free: keep it by its point, on its opaque base
                cx = min(max(pt[0], self.plot[0] + half), self.plot[2] - half)
                top = max(self.plot[1], pt[1] - ctx.px(150))
                best = (0, cx, top, (cx - half, top, cx + half, top + h))
            taken.append(best[3])
            out.append((pt, best[1], best[2]))
        return out

    def draw_static(self, img):
        ctx, p = self.ctx, self.p
        x0, y0, x1, _ = self.area
        boxes = []
        if p.get("title"):
            px, lines = self.fit("title", p["title"], x1 - x0, ctx.px(150), (84, 72, 64, 56, 48))
            boxes.append(text.draw_text(img, (x0, y0), "\n".join(lines), px, self.col("text"), "bold", box_id="title"))
        x = self.plot[0]
        for i, (_, line) in enumerate(self.lines):              # which line is which, just above the plot
            colour, y = tone(ctx.theme, line.get("tone", "warn")), self.plot[1] - ctx.px(62)
            ImageDraw.Draw(img).line((x, y + ctx.px(24), x + ctx.px(50), y + ctx.px(24)), fill=colour, width=ctx.px(7))
            b = text.draw_text(img, (x + ctx.px(64), y), str(line["label"]), ctx.px(32), self.col("text"), "medium", box_id=f"legend{i}")
            boxes, x = boxes + [b], b.x1 + ctx.px(50)
        boxes += chart_kit.draw_axes(img, self.plot, self.x, self.y_all, ctx, pct=self.pct, zero_based=self.zero)
        if self.xlabels:
            boxes += chart_kit.draw_x_labels(img, self.plot, self.xlabels, ctx, self.kind == "bars")
        px, lines = self.fit("source_label", source_label_text(p.get("source_label")),
                             self.plot[2] - self.plot[0], ctx.px(100), (30, 27, 24), "medium")
        boxes.append(text.draw_text(img, (self.plot[0], self.plot[3] + self.below), "\n".join(lines), px,
                                    self.col("text2"), "medium", box_id="source_label"))
        return boxes

    def progress(self, t: float) -> float:
        return min(1.0, max(0.0, (t - self.t0) / (self.t1 - self.t0)))

    def render(self, t, hero=True):
        ctx = self.ctx
        lay, boxes = draw.layer(ctx), []
        u = self.progress(t)
        if hero and u > 0:
            if self.bars:
                chart_kit.draw_bars(lay, self.plot, self.x, self.y, ease_out(u), self.colour, ctx)
            else:
                for values, line in self.lines:
                    known = np.isfinite(values)
                    chart_kit.draw_series(lay, self.plot, self.x[known], values[known], u, tone(ctx.theme, line.get("tone", "warn")), ctx,
                                          width=5, zero_based=self.zero, scale_y=self.y_all, x_range=(self.x[0], self.x[-1]))
                tip = chart_kit.draw_series(lay, self.plot, self.x, self.y, u, self.colour, ctx, zero_based=self.zero, scale_y=self.y_all,
                                            fill_y=self.plot[1] if self.kind == "drawdown" else self.plot[3])
                draw.glow(lay, tip, ctx.px(12), self.colour, ctx)
                draw.dot(lay, tip, ctx.px(11), self.colour)
        for i, a in enumerate(self.p.get("annotations") or []):
            reached = self.t0 + (self.t1 - self.t0) * float(a.get("x", 0.5))     # when the curve gets there
            when = max(self.at(a.get("at"), 0.0), 0.0 if self.bars else reached)
            pt, cx, top = self.notes[i]
            def pin(l, a=a, pt=pt, top=top):
                colour = tone(ctx.theme, a.get("tone", "accent"))
                ImageDraw.Draw(l).line((pt[0], top + ctx.px(34), pt[0], pt[1]), fill=colour + (255,), width=ctx.px(3))
                draw.dot(l, pt, ctx.px(9), colour)
                return []
            def badge(l, a=a, cx=cx, top=top, i=i):
                return [draw.badge(l, (cx, top), a["text"], ctx, a.get("tone", "accent"), anchor="m", box_id=f"annotation{i}")]
            if self.lively:                                                         # the words pop; their point is data and stays where it is
                self.place(lay, self.sprite(("pin", i), pin), ramp(t, when, None, ctx.fps))
                boxes += self.arrive(lay, self.sprite(("badge", i), badge), t, when)
            else:
                boxes += self.place(lay, self.sprite(("ann", i), lambda l: pin(l) + badge(l)), ramp(t, when, None, ctx.fps))
        return lay, boxes

    def roi(self):
        return self._pad(self.plot, self.ctx.px(64))
