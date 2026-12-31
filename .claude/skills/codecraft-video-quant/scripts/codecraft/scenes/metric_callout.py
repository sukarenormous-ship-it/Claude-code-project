"""MetricCallout: one number, large, with what it means."""
from __future__ import annotations

from ..drawing import draw, text
from ..drawing.theme import ease_out, ramp, tone
from ..episode.shape import FLAG, NUMBER, TEXT, TIME
from .base import LABEL, label_problems, Scene, source_label_text


class MetricCallout(Scene):
    """One number that matters, counted up, then explained by its caption."""
    PROPS = {"metric": TEXT, "value": NUMBER, "prefix": TEXT, "unit": TEXT, "caption": TEXT, "tone": TEXT, "count_up": FLAG, "at": TIME,
             "source_label": LABEL}
    REQUIRED = ("metric", "value", "source_label")

    @classmethod
    def problems(cls, props, ep_dir):
        yield from label_problems(props)

    def layout(self):
        ctx, p = self.ctx, self.p
        x0, y0, x1, y1 = self.area
        self.value = p.get("value", 0)
        self.decimals = len(str(self.value).split(".")[1]) if isinstance(self.value, float) else 0
        self.unit = str(p.get("unit") or "")
        self.colour = tone(ctx.theme, p.get("tone", "accent"))
        w = x1 - x0
        final = self._fmt(self.value)
        self.t0 = self.at(p.get("at"), 0.3)
        self.count_end = max(self.t0 + 0.2, min(self.t0 + min(1.4, self.dur * 0.35), self.dur - 0.5)) \
            if p.get("count_up") else self.t0
        # in a long scene the caption comes later, so the picture never stands still for long
        self.caption_t = max(0.0, min(max(self.count_end + 0.25, self.dur - 3.2), self.count_end + 2.5, self.dur - 0.5))
        h = y1 - y0
        # the number must leave room for the metric name above it and the caption below it
        portrait = ctx.H > ctx.W
        mid = 0.42 if portrait else 0.47
        max_px = min((mid * h - ctx.px(110 if portrait else 90)) / 0.95,
                     ((1 - mid) * h - ctx.px(250 if portrait else 190)) / 0.75)
        # while counting, "0.0" can be wider than the final "1.1": it is right-aligned, so it must fit to the left too
        seen = {final} | ({self._fmt(self._counted(u / 60)) for u in range(61)} if p.get("count_up") else set())
        def fits(px):
            nw, uw = text.measure(final, px, "extrabold")[0], text.measure(self.unit, round(px * 0.45), "bold")[0]
            widest = max(text.measure(s, px, "extrabold")[0] for s in seen)
            return px <= max_px and nw + uw + 2 * (widest - nw) <= w * 0.9
        self.px = next((ctx.px(s) for s in (420, 360, 320, 280, 260, 240, 220, 200, 170, 140, 110) if fits(ctx.px(s))), ctx.px(110))
        self.unit_px = round(self.px * 0.45)
        nw, uw = text.measure(final, self.px, "extrabold")[0], text.measure(self.unit, self.unit_px, "bold")[0]
        gap = ctx.px(14) if self.unit else 0
        self.cy = y0 + int((y1 - y0) * mid)
        self.num_right = (x0 + x1) // 2 + (nw + gap + uw) // 2 - uw - gap
        self.num_w, self.gap = nw, gap

    def _fmt(self, v) -> str:
        return f"{self.p.get('prefix') or ''}{v:,.{self.decimals}f}"

    def _counted(self, u: float):
        v = self.value * ease_out(min(1.0, max(0.0, u)))
        return round(v, self.decimals) if self.decimals else int(round(v))

    def shown_value(self, t: float):
        if not self.p.get("count_up"):
            return self.value
        return self._counted((t - self.t0) / (self.count_end - self.t0))

    def draw_static(self, img):
        ctx, p = self.ctx, self.p
        x0, y0, x1, y1 = self.area
        cx, boxes = (x0 + x1) // 2, []
        px, lines = self.fit("metric", str(p.get("metric", "")), x1 - x0, ctx.px(170), (58, 50, 44, 38), "medium")
        boxes.append(text.draw_text(img, (cx, self.cy - round(self.px * 0.95) - text.text_block_height(len(lines), px)),
                                    "\n".join(lines), px, self.col("text2"), "medium", anchor="ma", box_id="metric"))
        px, lines = self.fit("source_label", source_label_text(p.get("source_label")), x1 - x0, ctx.px(100),
                             (30, 27, 24), "medium")
        boxes.append(text.draw_text(img, (x0, y1 - text.text_block_height(len(lines), px)), "\n".join(lines), px,
                                    self.col("text2"), "medium", box_id="source_label"))
        return boxes

    def render(self, t, hero=True):
        ctx = self.ctx
        lay, boxes = draw.layer(ctx), []
        top = self.cy - round(self.px * 0.75)
        if hero:
            # a counter starts on screen at 0, unless it waits for its word
            a = 1.0 if self.p.get("count_up") and "at" not in self.p else ramp(t, self.t0, None, ctx.fps)
            num = draw.layer(ctx)
            b = text.draw_text(num, (self.num_right, top), self._fmt(self.shown_value(t)), self.px,
                               self.colour + (255,), "extrabold", anchor="ra", box_id="value")
            if self.unit:
                text.draw_text(num, (self.num_right + self.gap, top + round(self.px * 0.52)), self.unit,
                               self.unit_px, self.colour + (255,), "bold", box_id="unit")
            if self.lively and not self.p.get("count_up"):                          # a counter never jumps: for a moment it would look like another number
                boxes += self.arrive(lay, self.sprite("value", lambda l: l.alpha_composite(num) or [b]), t, self.t0)
            elif a > 0.02:
                lay.alpha_composite(draw.fade(num, a))
                boxes.append(b)
        if self.p.get("caption"):
            x0, _, x1, _ = self.area
            def paint(l):
                px, lines = self.fit("caption", str(self.p["caption"]), x1 - x0, ctx.px(220), (60, 52, 46, 40))
                return [text.draw_text(l, ((x0 + x1) // 2, self.cy + round(self.px * 0.75)), "\n".join(lines), px,
                                       self.col("text") + (255,), "bold", anchor="ma", box_id="caption")]
            boxes += self.arrive(lay, self.sprite("caption", paint), t, self.caption_t)
        return lay, boxes

    def roi(self):
        # the number and its caption, not the empty page beside them
        half = max(self.num_w + self.gap + self.ctx.px(200), (self.area[2] - self.area[0]) // 2 if self.ctx.H > self.ctx.W
                   else self.ctx.px(420))
        cx = (self.area[0] + self.area[2]) // 2
        return self._pad((cx - half, self.cy - round(self.px * 0.9), cx + half,
                          self.cy + round(self.px * 0.75) + self.ctx.px(260)), self.ctx.px(20))
