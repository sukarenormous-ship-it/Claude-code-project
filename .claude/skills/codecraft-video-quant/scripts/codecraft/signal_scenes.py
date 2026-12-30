"""Scenes every "does this chart signal work?" episode uses, in portrait and landscape.

Each is built from blocks that fade in on their cue and stay. Words are sized to their box, so new copy needs no new code.
"""
from __future__ import annotations

from PIL import ImageDraw

from . import draw, text
from .core import Box
from .scenes import TEMPLATES, Scene, art_image, source_label_text
from .theme import ease_out, ramp, tone

BIG, MID, SMALL = (210, 190, 170, 150, 132, 116, 100, 88, 76, 66, 58, 50, 44), (92, 84, 76, 68, 60, 54, 48, 42, 38, 34), (52, 48, 44, 40, 36, 32, 28)
NOTE = (30, 27, 24)
TRACK_MAX = 25          # the "out of 100 random tries" track shows at least this much


def rows(rect, sizes, gap):
    """Cut a rectangle into rows of the given heights; one None takes what is left."""
    x0, y, x1, y1 = rect
    free = (y1 - y) - gap * (len(sizes) - 1) - sum(s for s in sizes if s)
    out = []
    for s in sizes:
        h = free if s is None else s
        out.append((x0, y, x1, y + h))
        y += h + gap
    return out


def cols(rect, share, gap):
    """Cut a rectangle into a left part (`share` of the width) and a right part."""
    x0, y0, x1, y1 = rect
    m = x0 + round((x1 - x0) * share)
    return (x0, y0, m - gap // 2, y1), (m + gap - gap // 2, y0, x1, y1)


class Board(Scene):
    """Fixed parts, plus blocks that appear on their cue and stay. Subclasses call `fixed` and `later` from layout()."""
    HERO = ""

    def layout(self):
        self.portrait = self.ctx.H > self.ctx.W
        self.parts, self.blocks = [], []
        self.plan()

    def plan(self):
        raise NotImplementedError

    def fixed(self, *painters):
        self.parts += painters

    def later(self, key: str, at: float, *painters):
        self.blocks.append((key, at, painters))

    def tone(self, name: str | None, default: str = "accent"):
        return tone(self.ctx.theme, name or default)

    def words(self, prop: str, s, rect, sizes=MID, colour=None, weight: str = "bold", align: str = "m", id: str | None = None):
        """A painter for text centred top to bottom in `rect`; the largest size that fits is used."""
        x0, y0, x1, y1 = rect
        px, lines = self.fit(prop, str(s), x1 - x0, y1 - y0, sizes, weight)
        x = {"l": x0, "m": (x0 + x1) // 2, "r": x1}[align]
        y = y0 + ((y1 - y0) - text.text_block_height(len(lines), px)) // 2
        colour = colour or self.col("text")
        return lambda lay: [text.draw_text(lay, (x, y), "\n".join(lines), px, colour + (255,), weight, anchor=align + "a", box_id=id or prop)]

    def panel(self, rect, colour, tint: float = 0.12, border: int = 6, id: str = "panel"):
        fill = draw.tint(self.col("card"), colour, tint)
        def paint(lay):
            b = draw.card(lay, rect, self.ctx, border=colour, border_w=border, fill=fill)
            return [Box(id, "shape", b.x0, b.y0, b.x1, b.y1)]
        return paint

    def picture(self, name: str, rect, valign: str = "bottom", prop: str = "picture"):
        pic = art_image(self, prop, name, rect[2] - rect[0], rect[3] - rect[1])
        x = (rect[0] + rect[2] - pic.width) // 2
        y = rect[3] - pic.height if valign == "bottom" else (rect[1] + rect[3] - pic.height) // 2
        def paint(lay):
            lay.alpha_composite(pic, (x, y))
            return [Box("picture", "shape", x, y, x + pic.width, y + pic.height)]
        return paint

    def pill(self, prop: str, s, rect, colour, id: str):
        """Words on a solid rounded bar as wide as they need."""
        px, lines = self.fit(prop, str(s), rect[2] - rect[0] - self.ctx.px(80), rect[3] - rect[1], MID + (30, 28))
        w = max(text.measure(l, px)[0] for l in lines) + self.ctx.px(80)
        cx, h = (rect[0] + rect[2]) // 2, rect[3] - rect[1]
        y = rect[1] + (h - text.text_block_height(len(lines), px)) // 2
        def paint(lay):
            ImageDraw.Draw(lay).rounded_rectangle((cx - w // 2, rect[1], cx + w // 2, rect[3]), h // 2, fill=colour + (255,))
            return [text.draw_text(lay, (cx, y), "\n".join(lines), px, self.col("bg") + (255,), "bold", anchor="ma", box_id=id)]
        return paint

    def note(self, rect):
        return self.words("source_label", source_label_text(self.p.get("source_label")), rect, NOTE, self.col("text2"), "medium")

    def said(self, key: str, spec: dict, rect, sizes, at: float, *behind):
        """A box's words at `at`, and its second line (`then`), when it has one, when the voice gets there."""
        then = spec.get("then")
        first, second = rows(rect, [round((rect[3] - rect[1]) / 2), None], 0) if then else (rect, None)
        self.later(key, at, *behind, self.words(f"{key}.text", spec["text"], first, sizes))
        if then:
            self.later(f"{key}.then", self.at(then["at"]), self.words(f"{key}.then.text", then["text"], second, sizes, weight="extrabold"))

    def moving(self, lay, t: float, hero: bool) -> list[Box]:
        """Paint what keeps changing, under the blocks."""
        return []

    def draw_static(self, img):
        lay, boxes = draw.layer(self.ctx), []
        for paint in self.parts:
            boxes += paint(lay)
        img.paste(draw.composite(img, lay))
        return boxes

    def render(self, t, hero=True):
        lay = draw.layer(self.ctx)
        boxes = self.moving(lay, t, hero)
        for key, at, painters in self.blocks:
            if hero or key != self.HERO:
                paint = lambda l, ps=painters: [b for p in ps for b in p(l)]
                boxes += self.place(lay, self.sprite(key, paint), ramp(t, at, None, self.ctx.fps), rise=True)
        return lay, boxes


class AskHook(Board):
    """What everyone says, then "is it true?", beside the mascot."""
    HERO = "question"

    def plan(self):
        c, p = self.ctx, self.p
        says, pic, gap = p.get("lines") or [], p.get("picture"), c.px(20)
        body = self.area
        if pic and not self.portrait:
            body, side = cols(self.area, 0.62, c.px(60))
        elif pic:
            body, side = rows(self.area, [round((self.area[3] - self.area[1]) * 0.47), None], c.px(40))
        heights = [None, *[c.px(130)] * (len(says) - 1), c.px(300)] if says else [None]
        *lines, ask = rows(body, heights, gap)
        for i, (line, r) in enumerate(zip(says, lines)):
            paint = self.words(f"lines[{i}].text", line["text"], (r[0], r[3] - min(r[3] - r[1], c.px(130)), *r[2:]), MID,
                               self.tone(line.get("tone")), "extrabold")
            if i == 0 and "at" not in line:
                self.fixed(paint)
            else:
                self.later(f"line{i}", self.at(line.get("at"), 0.8 * i), paint)
        self.later("question", self.at(p.get("question_at"), self.dur * 0.6), self.words("question", p["question"], ask, BIG, weight="extrabold"))
        if pic:
            self.fixed(self.picture(pic, side))


class LevelGauge(Board):
    """A 0-100 indicator (RSI, Stochastic, MFI): the pointer climbs past the high level, falls below the low one, turns back."""
    HERO = "high"

    def plan(self):
        c, p, P = self.ctx, self.p, self.portrait
        belief = p.get("belief")
        title, main, box = rows(self.area, [c.px(190 if P else 130), None, c.px(140 if P else 100) if belief else 0], c.px(34 if P else 24))
        self.fixed(self.words("title", p["title"], title, MID))
        w, pad = main[2] - main[0], c.px(24)
        self.tube = (main[0] + round(w * (0.13 if P else 0.24)), main[1] + pad, main[0] + round(w * (0.33 if P else 0.34)), main[3] - pad)
        self.zones, tube = [], self.tube
        card, grid, ink = self.col("card"), self.col("grid"), self.col("text")
        self.fixed(lambda lay: ImageDraw.Draw(lay).rounded_rectangle(tube, c.px(30), fill=grid + (255,), outline=ink + (255,), width=c.px(6)) or [])
        marks = [("100", 100, self.col("text2")), ("0", 0, self.col("text2"))]
        for key, top, bottom, name in (("high", 100, None, "risk"), ("low", None, 0, "do")):
            side = p[key]
            col, lv = self.tone(side.get("tone"), name), side["level"]
            marks.append((f"{lv:g}", lv, col))
            zone = (tube[0] + c.px(6), self.y(top if top is not None else lv) + c.px(6), tube[2] - c.px(6), self.y(lv if top is not None else bottom) - c.px(6))
            at = self.at(side.get("at"), self.dur * (0.35 if key == "high" else 0.6))
            self.zones.append((zone, draw.tint(card, col, 0.4), at))
            mid, half, x = (zone[1] + zone[3]) // 2, c.px(105 if P else 84), tube[2] + c.px(110)
            self.later(key, at, self.words(f"{key}.name", side["name"], (x, mid - half, main[2], mid + round(half * 0.25)), MID, col, "extrabold", "l"),
                       self.words(f"{key}.sub", side.get("sub", ""), (x, mid + round(half * 0.25), main[2], mid + half), MID[3:], weight="medium", align="l"))
        for s, v, col in marks:
            self.fixed(self.words(f"level.{s}", s, (main[0], self.y(v) - c.px(36), tube[0] - c.px(20), self.y(v) + c.px(36)), SMALL, col, align="r"))
        hi, lo = self.zones[0][2], self.zones[1][2]
        back = self.at(belief.get("at"), self.dur * 0.8) if belief else self.dur
        H, L, m = p["high"]["level"], p["low"]["level"], (p["high"]["level"] + p["low"]["level"]) / 2
        up, down = H + (100 - H) * 0.4, L * 0.55
        early = max(0.3, hi - 0.5)                      # small moves in the middle until the high level is named
        self.route = [(0, m - 5), (early * 0.35, m + 8), (early * 0.7, m - 10), (early, m + 2), (hi + 0.5, up), (max(hi + 0.6, lo - 0.4), up + 3),
                      (lo + 0.7, down), (max(lo + 0.8, back), down - 2), (max(lo + 0.9, back + 1.2), m - 8)]
        if belief:
            inner = (box[0] + c.px(28), box[1] + c.px(8), box[2] - c.px(28), box[3] - c.px(8))
            self.later("belief", back, self.panel(box, self.tone(belief.get("tone"), "warn"), id="belief"), self.words("belief.text", belief["text"], inner, MID))

    def y(self, v: float) -> int:
        return round(self.tube[3] - (self.tube[3] - self.tube[1]) * v / 100)

    def level(self, t: float) -> float:
        for (a, u), (b, v) in zip(self.route, self.route[1:]):
            if t <= b:
                k = min(1.0, max(0.0, (t - a) / max(1e-6, b - a)))
                return u + (v - u) * k * k * (3 - 2 * k)
        return self.route[-1][1]

    def moving(self, lay, t, hero):
        if not hero:                                    # the zones and the pointer are what this scene is about
            return []
        c, d, (x0, _, x1, _) = self.ctx, ImageDraw.Draw(lay), self.tube
        for zone, fill, at in self.zones:
            if (a := ramp(t, at, None, c.fps)) > 0:
                d.rounded_rectangle(zone, c.px(22), fill=fill + (round(255 * a),))
        y, col = self.y(self.level(t)), self.col("accent") + (255,)
        d.rounded_rectangle((x0 + c.px(14), y - c.px(9), x1 - c.px(14), y + c.px(9)), c.px(9), fill=col)
        d.polygon([(x1 + c.px(10), y), (x1 + c.px(62), y - c.px(34)), (x1 + c.px(62), y + c.px(34))], fill=col)
        return []


class GuessCards(Board):
    """Two claims side by side, how a pass is decided, and a question that lets the viewer guess first."""
    HERO = "rule"
    PATH = ((-0.36, 0.55), (-0.17, 0.15), (-0.05, 0.42), (0.14, -0.45), (0.33, -0.95))      # a price path, in shares of a card's width / curve height

    def plan(self):
        c, p, P = self.ctx, self.p, self.portrait
        has_rule = bool(p.get("rule"))
        title, main, rule, note = rows(self.area, [c.px(150 if P else 110), None, c.px(350 if P else 236) if has_rule else 0,
                                                   c.px(90 if P else 60) if p.get("source_label") else 0], c.px(34 if P else 22))
        self.ask = self.at(p.get("title_at"), self.dur * 0.7)
        self.later("title", self.ask, self.words("title", p["title"], title, MID, weight="extrabold"))
        self.cards = []
        for i, (card, r) in enumerate(zip(p["cards"], cols(main, 0.5, c.px(50)))):
            col, h, pad = self.tone(card.get("tone")), r[3] - r[1], c.px(20 if P else 8)
            curve = (r[0], r[1] + pad, r[2], r[1] + round(h * (0.56 if P else 0.48)))
            self.fixed(self.panel(r, col, 0.06, id=f"card{i}"),
                       self.words(f"cards[{i}].title", card["title"], (r[0] + pad, curve[3], r[2] - pad, r[1] + round(h * 0.76)), MID, col, "extrabold"),
                       self.words(f"cards[{i}].sub", card.get("sub", ""), (r[0] + pad, r[1] + round(h * 0.76), r[2] - pad, r[3] - pad), MID, weight="medium"))
            self.cards.append((r, curve, col, {"up": 1, "down": -1}.get(card.get("move"), 0), self.at(card.get("at"), 0.3 + 1.5 * i)))
        if has_rule:
            q = p["rule"]
            inner = (rule[0] + c.px(30), rule[1] + c.px(20), rule[2] - c.px(30), rule[3] - c.px(20))
            paints = [self.panel(rule, self.col("accent"))]
            if q.get("picture"):
                left, inner = cols(inner, 0.27 if P else 0.16, c.px(30))
                paints.append(self.picture(q["picture"], left, "middle", "rule.picture"))
            head, body = rows(inner, [c.px(84 if P else 60), None], c.px(8))
            begin = self.at(q.get("at"), self.dur * 0.4)
            self.said("rule", q, body, MID, begin, *paints)
            self.later("rule.title", self.at(q.get("title_at"), begin), self.pill("rule.title", q["title"], head, self.col("accent"), "rule.title"))
        if p.get("source_label"):
            self.fixed(self.note(note))

    def path_points(self, curve, up: int) -> list[tuple[float, float]]:
        x0, y0, x1, y1 = curve
        h = (y1 - y0) / 2 - self.ctx.px(26)             # room for the dot at the end of the path
        return [((x0 + x1) / 2 + a * (x1 - x0), (y0 + y1) / 2 + up * b * h) for a, b in self.PATH]

    def moving(self, lay, t, hero):
        c, d = self.ctx, ImageDraw.Draw(lay)
        ink = self.col("text") + (255,)
        for i, (r, (x0, y0, x1, y1), col, up, start) in enumerate(self.cards):
            if up:
                w, mid, pts = x1 - x0, (y0 + y1) / 2, self.path_points((x0, y0, x1, y1), up)
                d.line((x0 + w * 0.14, mid, x1 - w * 0.14, mid), fill=col + (255,), width=c.px(6))
                k = min(1.0, max(0.0, (t - start) / 1.8)) * (len(pts) - 1)
                shown = pts[:int(k) + 1]
                if int(k) < len(pts) - 1:
                    (ax, ay), (bx, by) = pts[int(k)], pts[int(k) + 1]
                    shown = shown + [(ax + (bx - ax) * (k % 1), ay + (by - ay) * (k % 1))]
                if len(shown) > 1:
                    d.line(shown, fill=ink, width=c.px(11), joint="curve")
                draw.dot(lay, shown[-1], c.px(16), self.col("text"))
            if t > self.ask and int((t - self.ask) / 0.8) % 2 == i:         # the cards take turns while the viewer guesses
                d.rounded_rectangle(r, c.px(28), outline=col + (255,), width=c.px(16))
        return []


class SignalBars(Board):
    """After the signal against ordinary days, on one scale; then how often luck does as well, and the verdict."""

    def plan(self):
        c, p, P = self.ctx, self.p, self.portrait
        luck, verdict, extra = p.get("luck"), p.get("verdict"), p.get("extra")
        extra_h = c.px((170 if P else 126) if extra.get("then") else 110) if extra else 0
        head, main, note = rows(self.area, [c.px(200 if P else 150), None, c.px(80 if P else 50)], c.px(22))
        title, count = rows(head, [None, c.px(56 if P else 46)], c.px(6))
        self.fixed(self.words("title", p["title"], title, MID, weight="extrabold"),
                   self.words("count", p.get("count", ""), count, SMALL, self.col("text2"), "medium"), self.note(note))
        gap = c.px(28)
        if P:
            sizes = [c.px(290) if luck else 0, c.px(120) if verdict else 0, extra_h]
            chart, a, b, e = rows(main, [None, *sizes], gap)
        else:
            chart, side = (cols(main, 0.52, c.px(70)) if luck or verdict or extra else (main, main))
            a, b, e = rows(side, [None, c.px(112) if verdict else 0, extra_h], gap)
        # the two bars: a value above each (below it when negative), its name under the chart
        vals = [float(b_["value"]) for b_ in p["bars"]]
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
        ends = plot[0], plot[2]
        self.fixed(lambda lay: ImageDraw.Draw(lay).line((ends[0], self.zero, ends[1], self.zero), fill=self.col("text") + (255,), width=c.px(6)) or [])
        self.level_at = self.at(p["level_at"]) if "level_at" in p else None
        self.ends = ends
        self.luck = None
        if luck:
            words, track, marks = rows(a, [None, c.px(46), c.px(62)], c.px(26))
            if not P:                                   # beside the bars there is height to spare: keep the three together
                spare = max(0, (words[3] - words[1]) - c.px(170))
                words = (words[0], words[1] + spare, words[2], words[3])
            self.track, self.span = track, max(TRACK_MAX, min(100, luck["value"] * 1.25))
            self.luck = (float(luck["value"]), float(luck["limit"]), self.at(luck.get("at"), self.dur * 0.45))
            unit = luck.get("unit", "รอบ")
            tag = lambda v: (int(max(track[0], min(track[2] - c.px(300), self.tx(v) - c.px(150)))), marks[1])
            col = self.tone("do" if self.luck[0] < self.luck[1] else "warn")
            near = abs(self.tx(self.luck[0]) - self.tx(self.luck[1])) < c.px(300)
            self.later("luck", self.luck[2], self.words("luck.text", luck["text"], words, MID),
                       lambda lay: ImageDraw.Draw(lay).rounded_rectangle(track, c.px(22), fill=self.col("grid") + (255,)) or [])
            limit = (track[0], marks[1], tag(self.luck[1])[0] + c.px(300), marks[3])
            value = (tag(self.luck[0])[0], marks[1], track[2], marks[3])
            if near:                                    # close together on the track: limit on the left, value on the right
                limit, value = cols(marks, 0.5, c.px(20))
            self.later("limit", self.luck[2] + 0.4, self.words("luck.limit", f"เกณฑ์: ไม่ถึง {luck['limit']:g} {unit}", limit, SMALL, self.tone("risk"), align="l"))
            self.later("value", self.luck[2] + 1.8, self.words("luck.value", f"{luck['value']:g} {unit}", value, SMALL, col, "extrabold", "l" if not near else "r"))
            self.luck_col = col
        if verdict:
            self.later("verdict", self.at(verdict.get("at"), self.dur * 0.7), self.pill("verdict.text", verdict["text"], b, self.tone(verdict.get("tone"), "warn"), "verdict"))
        if extra:
            inner = (e[0] + c.px(24), e[1] + c.px(8), e[2] - c.px(24), e[3] - c.px(8))
            self.said("extra", extra, inner, SMALL, self.at(extra.get("at"), self.dur * 0.8), self.panel(e, self.tone(extra.get("tone"), "warn"), id="extra"))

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
        for i, (cx, _, col, v, decimals, at) in enumerate(self.spots):
            r = self.bar_rect(i, t) if hero else None
            if r is None:
                continue
            d.rectangle(r, fill=col + (255,))
            g = ease_out((t - at) / 1.1)
            y = r[1] - round(self.value_px * 1.42) if v >= 0 else r[3] + c.px(4)
            boxes.append(text.draw_text(lay, (cx, y), f"{v * g:+.{decimals}f}{self.p.get('unit', '%')}", self.value_px,
                                        self.col("text") + (255,), "extrabold", anchor="ma", box_id=f"value{i}"))
        if self.level_at is not None and (a := ramp(t, self.level_at, None, c.fps)) > 0:
            y = round(self.zero - self.spots[1][3] * self.unit_px)          # the level of ordinary days, across both bars
            d.rectangle((self.ends[0], y - c.px(4), self.ends[0] + (self.ends[1] - self.ends[0]) * a, y + c.px(4)), fill=self.tone("risk") + (255,))
        return boxes

    def render(self, t, hero=True):
        lay, boxes = super().render(t, hero)
        if self.luck and t > self.luck[2]:
            c, d, (value, limit, at) = self.ctx, ImageDraw.Draw(lay), self.luck
            x0, y0, x1, y1 = self.track
            fill = self.tx(value * ease_out((t - at - 0.4) / 1.4)) if t > at + 0.4 else x0
            if fill - x0 > c.px(44):
                d.rounded_rectangle((x0, y0, fill, y1), c.px(22), fill=self.luck_col + (255,))
            alpha = round(255 * ramp(t, at, None, c.fps))
            d.line((self.tx(limit), y0 - c.px(22), self.tx(limit), y1 + c.px(16)), fill=self.tone("risk") + (alpha,), width=c.px(8))
        return lay, boxes


class ResultGrid(Board):
    """Every test that was run, one cell each: most stay grey, the few that passed light up, then what luck alone gives."""

    def plan(self):
        c, p, P = self.ctx, self.p, self.portrait
        luck = p.get("luck")
        title, main, note = rows(self.area, [c.px(140 if P else 110), None, c.px(80 if P else 50)], c.px(20))
        self.fixed(self.words("title", p["title"], title, MID, weight="extrabold"), self.note(note))
        self.HERO, self.recount = "luck" if luck else "pass", None
        grid = main
        if luck:
            grid, box = rows(main, [None, c.px(150)], c.px(26)) if P else cols(main, 0.62, c.px(60))
            if not P:
                box = (box[0], box[1] + c.px(110), box[2], box[3] - c.px(110))
            pad, told = c.px(26), self.at(luck.get("at"), self.dur * 0.7)
            self.recount = self.at(p["recount_at"]) if "recount_at" in p else told
            self.said("luck", luck, (box[0] + pad, box[1] + pad // 2, box[2] - pad, box[3] - pad // 2), MID, told if "recount_at" in p else told + 0.6,
                      self.panel(box, self.tone(luck.get("tone"), "warn"), id="luck"))
        head, body = rows(grid, [c.px(66 if P else 54), None], c.px(8))
        n, wide = len(p["columns"]), 0.38 if P else 0.34
        x_of = lambda k: grid[0] + round((grid[2] - grid[0]) * (wide + (1 - wide) * k / n))
        for k, column in enumerate(p["columns"]):
            self.fixed(self.words(f"columns[{k}].title", column["title"], (x_of(k) + c.px(6), head[1], x_of(k + 1) - c.px(6), head[3]), SMALL,
                                  self.tone(column.get("tone"))))
        h, self.cells, passed = (body[3] - body[1]) / len(p["rows"]), [], []
        name_w = (x_of(0) - c.px(14) - grid[0]) * (1 if P or not any(r.get("sub") for r in p["rows"]) else 0.56) - c.px(16)
        one_size = [s for s in SMALL if all(text.measure(r["name"], c.px(s))[0] <= name_w for r in p["rows"])] or SMALL
        for i, row in enumerate(p["rows"]):
            y0, y1 = round(body[1] + i * h), round(body[1] + (i + 1) * h)
            name = (grid[0], y0, x_of(0) - c.px(14), y1)
            if row.get("sub"):                          # under the name where rows are tall, beside it where they are not
                name, sub = rows(name, [round(h * 0.58), None], 0) if P else cols(name, 0.56, c.px(16))
                self.fixed(self.words(f"rows[{i}].sub", row["sub"], sub, (30, 28, 26, 24), self.col("text2"), "medium", "l"))
            self.fixed(self.words(f"rows[{i}].name", row["name"], name, one_size, align="l"))
            for k, result in enumerate(row["results"]):
                if result is not None:
                    r = (x_of(k) + c.px(14), y0 + round(h * 0.1), x_of(k + 1) - c.px(14), y1 - round(h * 0.1))
                    self.cells.append(r)
                    if result:
                        passed.append(self.pass_cell(r, f"rows[{i}].results[{k}]"))
        fill = p.get("fill") or {}
        self.t0, self.t1 = self.at(fill.get("from"), 0.4), self.at(fill.get("to"), self.dur * 0.45)
        if passed:
            self.later("pass", self.at(p.get("pass_at"), self.t1 + 0.4), *passed)

    def pass_cell(self, r, prop):
        words = self.words(prop, self.p.get("pass_word", "ผ่าน"), r, SMALL, self.col("bg"), id=prop)
        green = self.tone("do")
        return lambda lay: ImageDraw.Draw(lay).rounded_rectangle(r, self.ctx.px(18), fill=green + (255,)) or words(lay)

    def moving(self, lay, t, hero):
        c, d, n = self.ctx, ImageDraw.Draw(lay), len(self.cells)
        base, dash = draw.tint(self.col("grid"), self.col("text2"), 0.18), self.col("text2")
        for i, r in enumerate(self.cells):
            a = ramp(t, self.t0 + (self.t1 - self.t0) * i / n, None, c.fps)
            if a <= 0:
                continue
            k, cx, cy = round(255 * a), (r[0] + r[2]) // 2, (r[1] + r[3]) // 2
            d.rounded_rectangle(r, c.px(18), fill=base + (k,))
            d.line((cx - c.px(20), cy, cx + c.px(20), cy), fill=dash + (k,), width=c.px(6))
            if self.recount is not None and t >= self.recount + 1.8 * i / n:      # count the tries again, one by one
                m = c.px(4)
                d.rounded_rectangle((r[0] - m, r[1] - m, r[2] + m, r[3] + m), c.px(20), outline=self.tone("warn") + (255,), width=c.px(8))
        return []


class CanSay(Board):
    """What the result does not mean (grey), then what it does (lit)."""
    HERO = "can"

    def plan(self):
        c, no, yes = self.ctx, self.p["cannot"], self.p["can"]
        a, b = rows(self.area, [round((self.area[3] - self.area[1]) * 0.4), None], c.px(60)) if self.portrait else cols(self.area, 0.44, c.px(60))
        for key, part, r, col, at, sizes in (("cannot", no, a, self.col("text2"), self.at(no.get("at"), 0.2), MID),
                                             ("can", yes, b, self.tone(yes.get("tone")), self.at(yes.get("at"), self.dur * 0.45), BIG)):
            pad = c.px(44)
            head, body = rows((r[0] + pad, r[1] + pad, r[2] - pad, r[3] - pad), [round((r[3] - r[1]) * 0.24), None], c.px(16))
            self.later(key, at, self.panel(r, col, 0.06 if key == "cannot" else 0.12, 6 if key == "cannot" else 10, id=key),
                       self.words(f"{key}.title", part["title"], head, MID, col if key == "cannot" else None, "medium" if key == "cannot" else "bold"))
            self.later(f"{key}.text", self.at(part.get("text_at"), at + 0.5), self.words(f"{key}.text", part["text"], body, sizes, col, "extrabold"))


TEMPLATES.update({c.__name__: c for c in (AskHook, LevelGauge, GuessCards, SignalBars, ResultGrid, CanSay)})
