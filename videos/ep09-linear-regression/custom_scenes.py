"""Custom scenes of ep09: how the line of linear regression is worked out (a drinks stall), and the same line on a real price.

No toolkit template draws points with a line that turns, or a miss that opens into a square. Every number that is drawn is read from
data/line_summary.json and data/tdex_window.csv (data/gen_line.py writes both); the props hold only words and times.

    The stall, one plot in the same place in every scene, a board under it:
      Dots      the notes of 5 days, and a dot flying up for each      Squares   every miss opens into a square of its own size
      FirstLine a line is a guess: guessed, sold, missed               Turn      the line turns, the squares and their total follow
      PlainSum  over and under cancel out                              Best      the line that is left, the same for everybody
      Use       the slope, and what to prepare for tomorrow            OddDay    one day out of line pulls the whole line over
    The price:
      Hook, Race, Versus, Gap, InRange

Colours: ink = what really happened · accent = a plain guess · do = the line of linear regression · risk = a miss and what it costs ·
warn = guessed too high (PlainSum only).
"""
import csv
import json

import numpy as np
from PIL import Image, ImageDraw

from codecraft.drawing import draw, text
from codecraft.drawing.core import Box
from codecraft.drawing.theme import ease_out
from codecraft.scenes import SceneError
from codecraft.scenes.board import BIG, MID, SMALL, Board, cols, rows

TITLE = (76, 70, 64, 58, 52, 46, 40)
TURN = 0.9                      # seconds a line takes to turn


def eased(t: float, at: float, length: float) -> float:
    return ease_out((t - at) / length)


def between(a: float, b: float, k: float) -> float:
    return a + (b - a) * k


def num(v: float) -> str:
    return f"{v:g}"


class Smooth(Board):
    """Shapes drawn at twice their size and shrunk, so slanted lines have no steps."""

    def smooth(self, lay, rect, paint):
        big = Image.new("RGBA", (2 * (rect[2] - rect[0]), 2 * (rect[3] - rect[1])), self.col("card") + (0,))
        paint(ImageDraw.Draw(big), lambda x, y: (2 * (x - rect[0]), 2 * (y - rect[1])))
        lay.alpha_composite(big.reduce(2), (rect[0], rect[1]))

    def stroke(self, d, a, b, colour, width: float, dash: float = 0, alpha: int = 255):
        """A line from a to b (already in the drawing's own pixels); `dash` px on, as many off."""
        w, fill = max(1, round(2 * self.ctx.px(width))), tuple(colour) + (alpha,)
        if not dash:
            d.line((*a, *b), fill=fill, width=w)
            return [d.ellipse((x - w / 2, y - w / 2, x + w / 2, y + w / 2), fill=fill) for x, y in (a, b)] if w > 6 else None
        a, b = np.array(a, float), np.array(b, float)
        long, step = float(np.hypot(*(b - a))), 2 * self.ctx.px(dash)
        for s in np.arange(0, long, 2 * step):
            p, q = a + (b - a) * s / long, a + (b - a) * min(long, s + step) / long
            d.line((*p, *q), fill=fill, width=w)

    def say(self, lay, xy, s, size, colour, weight="bold", anchor="la", id="say"):
        return text.draw_text(lay, (round(xy[0]), round(xy[1])), s, self.ctx.px(size), tuple(colour) + (255,), weight, anchor=anchor, box_id=id)

    def badge(self, xy, s, tone: str, anchor="l", px=40, id="badge"):
        """A pill at the shape it names; in `ink` for what really happened."""
        if tone != "ink":
            return lambda lay: [draw.badge(lay, xy, s, self.ctx, tone, px, anchor, id)]
        c, size = self.ctx, self.ctx.px(px)
        w, h = text.measure(s, size)[0] + 2 * c.px(22), round(size * 1.7)
        x = xy[0] - {"l": 0, "m": w // 2, "r": w}[anchor]
        def paint(lay):
            ImageDraw.Draw(lay).rounded_rectangle((x, xy[1], x + w, xy[1] + h), h // 2, fill=self.col("text") + (255,))
            return [text.draw_text(lay, (x + c.px(22), xy[1] + round(h * 0.5 - size * 0.75)), s, size, self.col("bg") + (255,), "bold", box_id=id)]
        return paint


# ---- the stall ----
class Stall(Smooth):
    """The plot of 5 days: across how hot it was, up how many cups were sold. A cup is as long across as it is up, so a square is a square."""
    CUPS = (36.6, 63.4)         # what the plot shows, bottom to top
    TICKS = (40, 45, 50, 55, 60)
    BOARD = 330
    AXES = True                 # there from the first frame

    def plan(self):
        c = self.ctx
        path = c.ep_dir / "data/line_summary.json"
        if not path.is_file():
            raise SceneError(f"[{self.id}] data/line_summary.json is missing: run data/gen_line.py")
        self.d = json.loads(path.read_text(encoding="utf-8"))["stall"]
        self.heat, self.cups = np.array(self.d["heat"]), np.array(self.d["cups"])
        self.top, self.card, self.board = rows(self.area, [c.px(140), None, c.px(self.BOARD)], c.px(20))
        x0, y0, x1, y1 = self.card
        self.plot = (x0 + c.px(100), y0 + c.px(24), x1 - c.px(14), y1 - c.px(104))
        self.unit = (self.plot[3] - self.plot[1]) / (self.CUPS[1] - self.CUPS[0])       # px of one cup
        self.fixed(self.panel(self.card, self.col("grid"), 0, 3, "plot"))
        if self.AXES:
            self.fixed(self.axes)
        title = self.p.get("title")
        if title:
            at, paint = title.get("at"), self.label("title.text", title["text"], self.top, TITLE, title.get("tone"), -1.5)
            self.later("title", self.at(at), paint) if at is not None else self.fixed(paint)
        self.scene()

    def scene(self):
        raise NotImplementedError

    def X(self, heat):
        return self.plot[0] + self.ctx.px(126 + 150 * (heat - self.heat[0]))

    def Y(self, cups):
        return self.plot[3] - (cups - self.CUPS[0]) * self.unit

    def axes(self, lay):
        c, d, (x0, y0, x1, y1), quiet, boxes = self.ctx, ImageDraw.Draw(lay), self.plot, self.col("text2"), []
        for v in self.TICKS:
            y = round(self.Y(v))
            d.line((x0, y, x1, y), fill=self.col("grid") + (255,), width=c.px(2))
            boxes.append(self.say(lay, (x0 - c.px(14), y - c.px(23)), num(v), 30, quiet, "medium", "ra", f"cups{v}"))
        d.line((x0, y1, x1, y1), fill=quiet + (255,), width=c.px(3))
        for h in self.heat:
            boxes.append(self.say(lay, (self.X(h), y1 + c.px(8)), f"{num(h)}°", 32, quiet, "medium", "ma", f"heat{num(h)}"))
        boxes.append(self.say(lay, (x1, y1 + c.px(54)), "อากาศ (องศา)", 30, quiet, "medium", "ra", "across"))
        boxes.append(self.say(lay, (self.card[0] + c.px(18), y1 + c.px(54)), "แกนตั้ง: ขายได้ (แก้ว)", 30, quiet, "medium", "la", "up"))
        return boxes

    def guess(self, slope, middle=None):
        return (self.cups.mean() if middle is None else middle) + slope * (self.heat - self.heat.mean())

    def line(self, d, f, slope, colour, middle=None, upto=1.0, width=10, dash=0, alpha=255):
        """The line at this slope through the average day, drawn to `upto` of its length."""
        middle = self.cups.mean() if middle is None else middle
        a, b = self.heat[0] - 0.6, self.heat[-1] + 0.55
        if slope:                               # only as far as the plot goes
            low, high = sorted(self.heat.mean() + (v - middle) / slope for v in self.CUPS)
            a, b = max(a, low), min(b, high)
        b = between(a, b, upto)
        y = lambda h: self.Y(middle + slope * (h - self.heat.mean()))
        if upto > 0:
            self.stroke(d, f(self.X(a), y(a)), f(self.X(b), y(b)), colour, width, dash, alpha)

    def dots(self, d, f, cups=None, alpha=255, ink=None):
        for h, v in zip(self.heat, self.cups if cups is None else cups):
            self.dot(d, f(self.X(h), self.Y(v)), alpha, ink)

    def dot(self, d, xy, alpha=255, ink=None, size=1.0):
        r, w = 2 * self.ctx.px(18) * size, 2 * self.ctx.px(5) * size
        d.ellipse((xy[0] - r - w, xy[1] - r - w, xy[0] + r + w, xy[1] + r + w), fill=self.col("card") + (alpha,))
        d.ellipse((xy[0] - r, xy[1] - r, xy[0] + r, xy[1] + r), fill=tuple(ink or self.col("text")) + (alpha,))

    def stick(self, d, f, i, guess, colour, grow=1.0, cups=None):
        v = self.cups[i] if cups is None else cups[i]
        if grow > 0 and v != guess:
            self.stroke(d, f(self.X(self.heat[i]), self.Y(guess)), f(self.X(self.heat[i]), self.Y(between(guess, v, grow))), colour, 11)

    def square(self, d, f, i, guess, open_=1.0, cells=None, cups=None):
        """The miss of a day as a square: as wide as the miss is long, in squares of one cup. It opens away from the
        line. `cells`: how many of them are filled."""
        v = self.cups[i] if cups is None else cups[i]
        side = abs(v - guess)
        if side < 0.05 or open_ <= 0:
            return
        red, u = self.tone("risk"), self.unit
        x, y, n = self.X(self.heat[i]), self.Y(max(v, guess)), max(1, round(side))
        way = self.way(v, guess)
        box = lambda a, b, p, q: [min(f(x + way * a, 0)[0], f(x + way * p, 0)[0]), f(0, y + b)[1], max(f(x + way * a, 0)[0], f(x + way * p, 0)[0]), f(0, y + q)[1]]
        full, whole = side * u, abs(side - n) < 0.02
        d.rectangle(box(0, 0, full * open_, full), fill=red + (46,))
        if whole and n <= 12:
            for k in range(n * n):
                if cells is not None and k < cells:
                    a, b = k % n * u, k // n * u
                    if a < full * open_:
                        d.rectangle(box(a, b, a + u, b + u), fill=red + (225,))
            for k in range(1, n):
                if k * u < full * open_:
                    d.line((f(x + way * k * u, y), f(x + way * k * u, y + full)), fill=red + (150,), width=2)
                d.line((f(x, y + k * u), f(x + way * full * open_, y + k * u)), fill=red + (150,), width=2)
        d.rectangle(box(0, 0, full * open_, full), outline=red + (255,), width=2 * self.ctx.px(4))

    def way(self, cups, guess):
        return -1 if cups > guess else 1

    def inside(self, i, guess):
        """The middle of a day's square."""
        side = abs(self.cups[i] - guess) * self.unit
        return self.X(self.heat[i]) + self.way(self.cups[i], guess) * side / 2, self.Y((self.cups[i] + guess) / 2)

    def moving(self, lay, t, hero):
        more = []
        self.smooth(lay, self.card, lambda d, f: more.extend(self.shapes(d, f, t, hero) or []))
        return [Box("shapes", "shape", *self.plot)] + self.words_at(lay, t, hero)

    def shapes(self, d, f, t, hero):
        raise NotImplementedError

    def words_at(self, lay, t, hero):
        return []

    def cards(self, texts, at, rect=None, tone="accent", sizes=MID, gap=22):
        """Boxes side by side on the board, each on its cue. A text is (small line, big line)."""
        rect = rect or self.board
        n, g = len(texts), self.ctx.px(gap)
        w = (rect[2] - rect[0] - g * (n - 1)) / n
        for k, ((small, big), when) in enumerate(zip(texts, at)):
            r = (round(rect[0] + k * (w + g)), rect[1], round(rect[0] + k * (w + g) + w), rect[3])
            colour = self.tone(tone[k] if isinstance(tone, (list, tuple)) else tone) if (tone[k] if isinstance(tone, (list, tuple)) else tone) != "ink" else self.col("text")
            p = self.ctx.px(16)
            head, body = rows((r[0] + p, r[1] + p, r[2] - p, r[3] - p), [round((r[3] - r[1] - 2 * p) * 0.4), None], 0)
            self.later(f"card{k}", self.at(when), self.panel(r, colour, 0.1, 5, f"card{k}"),
                       self.words(f"cards[{k}].small", small, head, SMALL, self.col("text2"), "medium"),
                       self.words(f"cards[{k}].big", big, body, sizes, colour, "extrabold"))


class Dots(Stall):
    """`idea`: the words of the principle, over a grey sketch · `stall_at`: the stall comes · `note_at`: its notes are written · `fly_at`: a dot for each day."""
    HERO, AXES = "title", False
    SKETCH = ((31.0, 44), (31.5, 40), (31.9, 47), (32.5, 45), (33.0, 52), (33.4, 48.5), (33.9, 55), (34.5, 53), (35.0, 60))

    def scene(self):
        c, p, r = self.ctx, self.p, self.board
        self.stall, self.note_at, self.fly = self.at(p["stall_at"]), self.at(p["note_at"]), self.at(p["fly_at"])
        self.sketch = self.at(p.get("sketch_at"), 0.8)
        side, table = cols(r, 0.235, c.px(20))
        self.later("cup", self.stall, self.panel(r, self.col("grid"), 0, 3, "notes"), self.picture(p["picture"], (side[0] + c.px(16), side[1] + c.px(14), side[2], side[3] - c.px(70)), "bottom"),
                   self.words("stall", p["stall"], (side[0] + c.px(10), side[3] - c.px(66), side[2] + c.px(8), side[3] - c.px(8)), (36, 32, 28), self.col("text2"), "medium"))
        name, days = cols(table, 0.21, c.px(6))
        w, mid, self.from_ = (days[2] - days[0] - c.px(14)) / 5, (r[1] + r[3]) // 2, []
        quiet = self.col("text2")
        self.later("names", self.note_at - 0.2, self.words("hot", "ร้อน", (name[0], r[1] + c.px(20), name[2], mid), (40, 36, 32), quiet, "medium"),
                   self.words("sold", "ขายได้", (name[0], mid, name[2], r[3] - c.px(20)), (40, 36, 32), quiet, "medium"))
        gap = (self.fly - self.note_at) * 0.8 / 5
        for i, (h, v) in enumerate(zip(self.heat, self.cups)):
            x = round(days[0] + i * w)
            self.later(f"day{i}", self.note_at + i * gap, self.words(f"heat{i}", f"{num(h)}°", (x, r[1] + c.px(20), round(x + w), mid), (54, 48, 42), None, "medium"),
                       self.words(f"cups{i}", num(v), (x, mid, round(x + w), r[3] - c.px(20)), (62, 56, 50), None, "extrabold"))
            self.from_.append((x + w / 2, mid + c.px(60)))
        self.gap = max(0.35, (self.dur - 1.2 - self.fly) / 5)

    def shapes(self, d, f, t, hero):
        grey, a = self.col("text2"), round(110 * min(1.0, max(0.0, (self.stall - t) / 0.3)))
        if a:
            for h, v in self.SKETCH:
                self.dot(d, f(self.X(h), self.Y(v)), a, grey)
            k = eased(t, self.sketch, 0.9)
            self.line(d, f, 4.4, self.tone("accent"), 49.3, k if t > self.sketch else 0, alpha=min(255, a * 2))

    def words_at(self, lay, t, hero):
        c, boxes = self.ctx, self.arrive(lay, self.sprite("axes", self.axes), t, self.stall)
        for i, (h, v) in enumerate(zip(self.heat, self.cups)):
            k = eased(t, self.fly + i * self.gap, 0.5)
            if t > self.fly + i * self.gap:
                x, y = between(self.from_[i][0], self.X(h), k), between(self.from_[i][1], self.Y(v), k)
                r = c.px(30)
                rect = tuple(round(q) for q in (x - r, y - r, x + r, y + r))
                self.smooth(lay, rect, lambda d, f, x=x, y=y: self.dot(d, f(x, y)))
                boxes.append(Box(f"dot{i}", "shape", *rect))
        return boxes


class FirstLine(Stall):
    """`lay_at`: a line is put down · `day_at`, `guess_at`, `sold_at`, `miss_at`: one day looked at."""
    HERO = "card2"

    def scene(self):
        c, p = self.ctx, self.p
        self.one, self.lay_at, self.day_at, self.miss_at = self.d["turned"][0], self.at(p["lay_at"]), self.at(p["day_at"]), self.at(p["miss_at"])
        g, v = self.one["guess"][1], self.cups[1]
        x = self.X(self.heat[1])
        self.later("guess", self.at(p["guess_at"]), self.badge((round(x - c.px(26)), round(self.Y(g) - c.px(82))), f"ทาย {num(g)}", "accent", "r", 44, "guess"))
        self.later("sold", self.at(p["sold_at"]), self.badge((round(x + c.px(38)), round(self.Y(v) - c.px(22))), f"ขายจริง {num(v)}", "ink", "l", 44, "sold"))
        self.cards([("เส้นทายว่า", f"{num(g)} แก้ว"), ("ขายจริง", f"{num(v)} แก้ว"), ("ทายพลาดไป", f"{num(abs(g - v))} แก้ว")], [p["guess_at"], p["sold_at"], p["miss_at"]],
                   (self.board[0], self.board[1] + c.px(20), self.board[2], self.board[3] - c.px(50)), ["accent", "ink", "risk"])

    def shapes(self, d, f, t, hero):
        if t > self.day_at:
            x, a = self.X(self.heat[1]), min(1.0, (t - self.day_at) / 0.25)
            d.rectangle((*f(x - self.ctx.px(46), self.plot[1]), *f(x + self.ctx.px(46), self.plot[3])), fill=self.tone("accent") + (round(34 * a),))
        self.line(d, f, self.one["slope"], self.tone("accent"), upto=eased(t, self.lay_at, 0.9) if t > self.lay_at else 0)
        self.stick(d, f, 1, self.one["guess"][1], self.tone("risk"), eased(t, self.miss_at, 0.4) if t > self.miss_at else 0)
        self.dots(d, f)


class PlainSum(Stall):
    """`sticks_at`: the miss of every day · `over_at`, `under_at`: the two sides · `cancel_at`: they cancel · `zero_at`: 0."""
    HERO = "zero"

    def scene(self):
        c, p, r = self.ctx, self.p, self.board
        self.one = self.d["turned"][0]
        self.times = {k: self.at(p[f"{k}_at"]) for k in ("sticks", "over", "under", "cancel", "zero")}
        miss = np.array(self.one["miss"])
        self.sum = float(-miss[miss < 0].sum()), float(miss[miss > 0].sum())
        for i, m in enumerate(miss):
            if m:
                x, over = self.X(self.heat[i]), m < 0
                y = self.Y(self.one["guess"][i]) + (-c.px(80) if over else c.px(16))
                self.later(f"miss{i}", self.times["over" if m < 0 else "under"] + 0.15 * (i % 2),
                           self.badge((round(x + (c.px(18) if over else -c.px(18))), round(y)), f"{'เกิน' if over else 'ขาด'} {num(abs(m))}", "warn" if over else "risk", "r" if over else "l", 40, f"miss{i}"))
        self.bar = (r[0], r[1] + c.px(74), r[2], r[1] + c.px(174))
        half = (r[0] + r[2]) // 2
        over, under = [num(-m) for m in miss if m < 0], [num(m) for m in miss if m > 0]
        for key, words, side, tone in (("over", f"ทายเกิน {' + '.join(over)} = {num(self.sum[0])}", (r[0], r[1], half - c.px(10), r[1] + c.px(66)), "warn"),
                                       ("under", f"ทายขาด {' + '.join(under)} = {num(self.sum[1])}", (half + c.px(10), r[1], r[2], r[1] + c.px(66)), "risk")):
            self.later(key, self.times[key], self.words(key, words, side, SMALL, self.tone(tone)))
        self.later("zero", self.times["zero"], self.label("zero.text", p["zero"], (r[0], self.bar[1] + c.px(10), r[2], r[3]), MID, "risk", -2.0), how="stamp")

    def shapes(self, d, f, t, hero):
        self.line(d, f, self.one["slope"], self.tone("accent"))
        for i, (g, m) in enumerate(zip(self.one["guess"], self.one["miss"])):
            at = self.times["sticks"] + 0.12 * i
            if t > at:
                self.stick(d, f, i, g, self.tone("warn" if m < 0 else "risk"), eased(t, at, 0.35))
        self.dots(d, f)

    def words_at(self, lay, t, hero):
        """Two bars that meet in the middle, as long as each other, and eat each other up."""
        x0, y0, x1, y1 = self.bar
        d, mid, tm = ImageDraw.Draw(lay), (x0 + x1) // 2, self.times
        left = 1 - eased(t, tm["cancel"], 1.0) if t > tm["cancel"] else 1.0
        long = (x1 - x0) // 2
        if t > tm["over"] and left > 0.02:
            d.line((mid, y0 - self.ctx.px(8), mid, y1 + self.ctx.px(8)), fill=self.col("text2") + (255,), width=self.ctx.px(4))
        for key, tone, way in (("over", "warn", -1), ("under", "risk", 1)):
            w = round(long * (eased(t, tm[key], 0.6) if t > tm[key] else 0) * left)
            if w > 2:
                d.rectangle((mid - w, y0, mid, y1) if way < 0 else (mid, y0, mid + w, y1), fill=self.tone(tone) + (255,))
        return []


class Squares(Stall):
    """`open_at`: every miss opens into a square · `small_at`, `large_at`: the two that are told · `total_at`: all of them."""
    HERO, APART = "total", 0.55         # seconds between one square and the next

    def scene(self):
        c, p, r = self.ctx, self.p, self.board
        self.one = self.d["turned"][0]
        self.open, self.total = self.at(p["open_at"]), self.at(p["total_at"])
        self.told = {0: self.at(p["small_at"]), 1: self.at(p["large_at"]), 3: self.total, 4: self.total + 0.3}
        for i, at in self.told.items():
            (x, y), size, colour = self.inside(i, self.one["guess"][i]), 60, self.col("card")
            side = abs(self.one["miss"][i]) * self.unit
            if side < c.px(90):                 # too small to hold its number: it stands beside
                x, colour = x + self.way(self.cups[i], self.one["guess"][i]) * (side / 2 + c.px(28)), self.tone("risk")
            self.later(f"n{i}", at + 0.7, lambda lay, x=x, y=y, i=i, colour=colour: [self.say(lay, (x, y - c.px(size * 0.76)), num(self.one["squares"][i]), size, colour, "extrabold", "ma", f"n{i}")])
        a, b = rows(r, [c.px(176), None], c.px(18))
        m = [abs(v) for v in self.one["miss"]]
        self.cards([(f"พลาด {num(m[i])} แก้ว", f"{num(m[i])} × {num(m[i])} = {num(self.one['squares'][i])} ช่อง") for i in (0, 1)], [p["small_at"], p["large_at"]], a, "risk", (60, 54, 48, 44))
        self.later("total", self.total, self.label("total", " + ".join(num(v) for v in self.one["squares"]) + f" = {num(self.one['total'])} ช่อง", b, MID, "risk", -1.2), how="stamp")

    def shapes(self, d, f, t, hero):
        for i, g in enumerate(self.one["guess"]):
            order = i - (i > 2)                 # the day that was guessed right has no square
            if t > self.open + self.APART * order:
                told, n = self.told.get(i), self.one["squares"][i]
                self.square(d, f, i, g, eased(t, self.open + self.APART * order, 0.6), int(n * min(1.0, max(0.0, (t - told) / 0.9))) if told is not None else 0)
        self.line(d, f, self.one["slope"], self.tone("accent"))
        for i, g in enumerate(self.one["guess"]):
            self.stick(d, f, i, g, self.tone("risk"))
        self.dots(d, f)


class Turn(Stall):
    """`turns`: a cue (`at`) for each turn. The squares, the total and its bar follow the line."""
    HERO = "total"

    def scene(self):
        c, p, r = self.ctx, self.p, self.board
        self.turns = self.d["turned"][:len(p["turns"]) + 1]
        self.cues = [self.at(v["at"]) for v in p["turns"]]
        self.left, right = cols(r, 0.4, c.px(30))
        self.fixed(self.panel(r, self.col("grid"), 0, 3, "meter"),
                   self.words("meter", p["meter"], (self.left[0] + c.px(16), r[1] + c.px(24), self.left[2], r[1] + c.px(90)), SMALL, self.col("text2"), "medium"))
        w, base, self.bars = (right[2] - right[0] - c.px(20)) / 4, r[3] - c.px(22), []
        most = max(o["total"] for o in self.turns)
        for k, o in enumerate(self.turns):
            x, h = right[0] + k * w, (r[3] - r[1] - c.px(110)) * o["total"] / most
            self.bars.append((round(x + c.px(12)), base, round(x + w - c.px(12)), h, 0.0 if k == 0 else self.cues[k - 1] + TURN * 0.75, o["total"]))

    def slope_at(self, t):
        s = self.turns[0]["slope"]
        for cue, o in zip(self.cues, self.turns[1:]):
            if t > cue:
                k = min(1.0, (t - cue) / TURN)
                s = between(s, o["slope"], k * k * (3 - 2 * k))
        return s

    def shapes(self, d, f, t, hero):
        s = self.slope_at(t)
        for i, g in enumerate(self.guess(s)):
            self.square(d, f, i, g)
        self.line(d, f, s, self.tone("accent"))
        self.dots(d, f)

    def words_at(self, lay, t, hero):
        c, red, boxes = self.ctx, self.tone("risk"), []
        if not hero:
            return boxes
        total = float(np.sum((self.cups - self.guess(self.slope_at(t))) ** 2))
        boxes.append(self.say(lay, ((self.left[0] + self.left[2]) / 2 + c.px(8), self.board[1] + c.px(88)), f"{total:.0f}", 132, red, "extrabold", "ma", "total"))
        d = ImageDraw.Draw(lay)
        for k, (x0, base, x1, h, at, n) in enumerate(self.bars):
            grow = 1.0 if at == 0 else eased(t, at, 0.35) if t > at else 0
            if grow > 0:
                d.rectangle((x0, round(base - h * grow), x1, base), fill=red + (255 if k == len(self.bars) - 1 or t < self.bars[k + 1][4] else 120,))
                boxes.append(self.say(lay, ((x0 + x1) / 2, base - h * grow - c.px(62)), num(n), 44, self.col("text"), "extrabold", "ma", f"bar{k}"))
        return boxes


class Best(Stall):
    """`lines_at`: every other line, in grey · `least`: what it is · `same`: three people who work it out alike."""
    HERO = "title"

    def scene(self):
        c, p, r = self.ctx, self.p, self.board
        self.others = self.at(p["lines_at"])
        self.best = next(o for o in self.d["turned"] if o["slope"] == self.d["slope"])
        a, b, note = rows(r, [c.px(92), None, c.px(58)], c.px(8))
        self.later("least", self.at(p["least"]["at"]), self.words("least.text", p["least"]["text"], a, MID, self.tone("do"), "extrabold"))
        at = self.at(p["same"]["at"])
        who, words = cols(b, 0.56, c.px(24))
        w = (who[2] - who[0]) / 3
        for k in range(3):
            self.later(f"who{k}", at + 0.35 * k, self.mini(tuple(round(v) for v in (who[0] + k * w + c.px(5), who[1], who[0] + (k + 1) * w - c.px(5), who[3])), f"who{k}"))
        self.later("same", at + 0.5, self.words("same.text", p["same"]["text"], words, MID, None, "bold"))
        self.later("note", self.at(p["note"]["at"]), self.words("note.text", p["note"]["text"], note, (38, 36, 34), self.col("text2"), "medium"))

    def mini(self, r, id):
        """Somebody, and the line they got: always the same one."""
        c = self.ctx
        def paint(lay):
            size = c.px(92)
            box = draw.card(lay, r, c, border=self.col("grid"))
            lay.alpha_composite(draw.person(size, self.col("text2")), (r[0] + c.px(2), (r[1] + r[3] - size) // 2))
            x0, x1, y0, y1 = r[0] + c.px(88), r[2] - c.px(16), r[1] + c.px(18), r[3] - c.px(18)
            def lines(d, f):
                fx = lambda h: between(x0, x1, (h - 30.6) / 4.9)
                fy = lambda v: between(y1, y0, (v - 37) / 26)
                for h, v in zip(self.heat, self.cups):
                    x, y = f(fx(h), fy(v))
                    q = 2 * c.px(5)
                    d.ellipse((x - q, y - q, x + q, y + q), fill=self.col("text") + (255,))
                self.stroke(d, f(x0, fy(self.d["start"] + self.d["slope"] * 30.6)), f(x1, fy(self.d["start"] + self.d["slope"] * 35.5)), self.tone("do"), 5)
            self.smooth(lay, r, lines)
            return [Box(id, "shape", box.x0, box.y0, box.x1, box.y1)]
        return paint

    def shapes(self, d, f, t, hero):
        for k, (slope, up) in enumerate(((3, 0), (4, 0), (6, 0), (5, 2), (5, -2))):
            at = self.others + 0.1 * k
            if t > at:
                self.line(d, f, slope, self.col("text2"), self.cups.mean() + up, width=4, alpha=round(95 * min(1.0, (t - at) / 0.3)))
        for i, g in enumerate(self.best["guess"]):
            self.square(d, f, i, g)
        self.line(d, f, self.best["slope"], self.tone("do"), width=13)
        self.dots(d, f)

    def words_at(self, lay, t, hero):
        return [draw.badge(lay, (self.plot[0] + self.ctx.px(20), self.plot[1] + self.ctx.px(8)), f"โดนไป {num(self.best['total'])} ช่อง น้อยที่สุดแล้ว", self.ctx, "do", 40, "l", "total")]


class Use(Stall):
    """`one_at`, `more_at`: a degree across, so many cups up · `day_at`, `cups_at`: read a day off the line."""
    HERO = "card1"

    def scene(self):
        c, p = self.ctx, self.p
        self.t = {k: self.at(p[f"{k}_at"]) for k in ("one", "more", "day", "cups")}
        s, want = self.d["slope"], self.d["at_34"]
        self.a, self.b = 31.0, 32.0
        ya, yb = self.d["start"] + s * self.a, self.d["start"] + s * self.b
        self.step = ya, yb
        self.later("one", self.t["one"], self.badge((round((self.X(self.a) + self.X(self.b)) / 2), round(self.Y(ya) + c.px(14))), "+1 องศา", "accent", "m", 36, "one"))
        self.later("more", self.t["more"], self.badge((round(self.X(self.b) + c.px(18)), round(self.Y((ya + yb) / 2) - c.px(32))), f"+{num(s)} แก้ว", "do", "l", 38, "more"))
        self.later("cups", self.t["cups"], self.badge((round(self.plot[0] + c.px(14)), round(self.Y(want) - c.px(84))), f"{num(want)} แก้ว", "do", "l", 46, "cups"))
        self.cards([("ร้อนขึ้น 1 องศา", f"+{num(s)} แก้ว"), ("พรุ่งนี้ร้อน 34 องศา", f"เตรียม {num(want)} แก้ว")], [p["more_at"], p["cups_at"]],
                   (self.board[0], self.board[1] + c.px(10), self.board[2], self.board[3] - c.px(80)), "do")
        self.later("seen", self.t["day"], self.words("seen", p["seen"], (self.board[0], self.board[3] - c.px(66), self.board[2], self.board[3]), (36, 34, 32, 30), self.col("text2"), "medium"))

    def shapes(self, d, f, t, hero):
        T, (ya, yb), X, Y = self.t, self.step, self.X, self.Y
        if t > T["day"]:                                    # the days that were written down
            d.rectangle((*f(X(self.heat[0]) - self.ctx.px(20), self.plot[1]), *f(X(self.heat[-1]) + self.ctx.px(20), self.plot[3])), fill=self.tone("do") + (round(24 * min(1, (t - T["day"]) / 0.3)),))
        self.dots(d, f, alpha=255, ink=draw.tint(self.col("card"), self.col("text2"), 0.55))
        self.line(d, f, self.d["slope"], self.tone("do"), width=13)
        if t > T["one"]:
            self.stroke(d, f(X(self.a), Y(ya)), f(between(X(self.a), X(self.b), eased(t, T["one"], 0.4)), Y(ya)), self.tone("accent"), 9)
        if t > T["more"]:
            self.stroke(d, f(X(self.b), Y(ya)), f(X(self.b), Y(between(ya, yb, eased(t, T["more"], 0.4)))), self.tone("do"), 9)
        if t > T["day"]:
            self.stroke(d, f(X(34), Y(self.CUPS[0])), f(X(34), Y(between(self.CUPS[0], self.d["at_34"], eased(t, T["day"], 0.7)))), self.col("text"), 6, 14)
        if t > T["cups"]:
            self.stroke(d, f(X(34), Y(self.d["at_34"])), f(between(X(34), self.plot[0], eased(t, T["cups"], 0.7)), Y(self.d["at_34"])), self.col("text"), 6, 14)
        if t > T["day"] + 0.6:
            self.dot(d, f(X(34), Y(self.d["at_34"])), ink=self.tone("do"))


class OddDay(Stall):
    """`fall_at`: the odd day drops · `tilt_at`: the line goes to it · `turned_at`: what it says now."""
    HERO, CUPS, TICKS = "square", (12, 66), (20, 30, 40, 50, 60)

    def way(self, cups, guess):                 # there is room only on the left
        return -1

    def scene(self):
        c, p = self.ctx, self.p
        self.fall, self.tilt = self.at(p["fall_at"]), self.at(p["tilt_at"])
        odd = self.d["odd_day"]
        self.now = np.append(self.cups[:-1], float(odd["cups"]))
        self.later("odd", self.fall + 0.5, self.badge((round(self.X(self.heat[-1]) - c.px(34)), round(self.Y(odd["cups"]) + c.px(4))), f"{p['odd']} ขายได้แค่ {odd['cups']}", "risk", "r", 40, "odd"))
        r = (self.board[0], self.board[1] + c.px(20), self.board[2], self.board[3] - c.px(70))
        self.cards([("เดิม · ร้อนขึ้น 1 องศา", f"ขายเพิ่ม {num(self.d['slope'])} แก้ว"), ("ตอนนี้ · ร้อนขึ้น 1 องศา", f"ขายลด {num(-odd['slope'])} แก้ว")], [p["was_at"], p["turned_at"]], r, ["do", "risk"], (60, 54, 48, 44))

    def shapes(self, d, f, t, hero):
        odd = self.d["odd_day"]
        k = min(1.0, max(0.0, (t - self.tilt) / 1.3))
        k = k * k * (3 - 2 * k)
        slope, middle = between(self.d["slope"], odd["slope"], k), between(self.cups.mean(), self.now.mean(), k)
        cups = self.now.copy()
        cups[-1] = between(self.cups[-1], self.now[-1], min(1.0, max(0.0, (t - self.fall) / 0.45)) ** 2)
        guess = self.guess(slope, middle)
        if hero and t > self.fall + 0.45:
            self.square(d, f, 4, guess[-1], eased(t, self.fall + 0.45, 0.6), cups=cups)
        if t > self.tilt:
            self.line(d, f, self.d["slope"], self.tone("do"), width=6, dash=14, alpha=120)
        self.line(d, f, slope, self.tone("do"), middle, width=12)
        self.dots(d, f, cups[:4])
        self.dot(d, f(self.X(self.heat[-1]), self.Y(cups[-1])), ink=self.tone("risk") if t > self.fall else None, size=1.15)


# ---- the price ----
class Price(Smooth):
    """100 closes of TDEX, the line through them, and the 20 days after."""
    AHEAD = True                # room for the 20 days ahead

    def load(self):
        path = self.ctx.ep_dir / "data/tdex_window.csv"
        if not path.is_file():
            raise SceneError(f"[{self.id}] data/tdex_window.csv is missing: run data/gen_line.py")
        found = list(csv.DictReader(path.open(encoding="utf-8")))
        self.close = np.array([float(r["close"]) for r in found if r["close"]])
        self.trend = np.array([float(r["line"]) for r in found])
        self.lo, self.hi = min(self.close.min(), self.trend.min()), max(self.close.max(), self.trend.max())
        pad = (self.hi - self.lo) * 0.07
        self.lo, self.hi = self.lo - pad, self.hi + pad

    def chart(self, rect, days=None):
        c = self.ctx
        self.load()
        self.card, self.plot = rect, (rect[0] + c.px(96), rect[1] + c.px(20), rect[2] - c.px(20), rect[3] - c.px(58))
        self.span = days or (len(self.trend) if self.AHEAD else len(self.close))
        self.fixed(self.panel(rect, self.col("grid"), 0, 3, "chart"), self.scale)

    def X(self, n):             # n: the day, from 1
        return self.plot[0] + (n - 1) / (self.span - 1) * (self.plot[2] - self.plot[0])

    def Y(self, v):
        return self.plot[3] - (v - self.lo) / (self.hi - self.lo) * (self.plot[3] - self.plot[1])

    def scale(self, lay):
        c, d, (x0, y0, x1, y1), quiet, boxes = self.ctx, ImageDraw.Draw(lay), self.plot, self.col("text2"), []
        for v in np.arange(np.ceil(self.lo * 2) / 2, self.hi, 0.5):
            y = round(self.Y(v))
            d.line((x0, y, x1, y), fill=self.col("grid") + (255,), width=c.px(2))
            boxes.append(self.say(lay, (x0 - c.px(12), y - c.px(21)), f"{v:.1f}", 28, quiet, "medium", "ra", f"price{v:.1f}"))
        d.line((x0, y1, x1, y1), fill=quiet + (255,), width=c.px(3))
        boxes.append(self.say(lay, (x0, y1 + c.px(8)), "4 ส.ค.", 28, quiet, "medium", "la", "first_day"))
        boxes.append(self.say(lay, (self.X(len(self.close)), y1 + c.px(8)), "29 ธ.ค. 2026", 28, quiet, "medium", "ra", "last_day"))
        if self.AHEAD:
            boxes.append(self.say(lay, (x1, y1 + c.px(8)), "+20 วัน", 28, quiet, "medium", "ra", "ahead"))
        return boxes

    def prices(self, d, f, upto=1.0, alpha=255):
        n = max(2, round(len(self.close) * min(1.0, upto)))
        pts = [f(self.X(i + 1), self.Y(v)) for i, v in enumerate(self.close[:n])]
        d.line(pts, fill=self.col("text") + (alpha,), width=2 * self.ctx.px(6), joint="curve")

    def straight(self, d, f, upto=1.0, on=0.0, width=10):
        """The line through the 100 days, then carried on (dashed)."""
        n, last, green = len(self.close), len(self.trend), self.tone("do")
        at = lambda k: f(self.X(k), self.Y(between(self.trend[0], self.trend[-1], (k - 1) / (last - 1))))
        if on > 0:
            self.stroke(d, at(n), at(between(n, last, on)), green, width, 13)
        if upto > 0:
            self.stroke(d, at(1), at(between(1, n, upto)), green, width)

    def moving(self, lay, t, hero):
        self.smooth(lay, self.card, lambda d, f: self.shapes(d, f, t, hero))
        return [Box("chart", "shape", *self.plot)] + self.words_at(lay, t, hero)

    def words_at(self, lay, t, hero):
        return []


class Hook(Price):
    """`line_at`, `on_at`: the line, and the line carried on · `says`: what people take it to say · `name`, `question`."""
    HERO = "question"

    def plan(self):
        c, p = self.ctx, self.p
        chart, low, note = rows(self.area, [c.px(560), None, c.px(56)], c.px(22))
        self.chart(chart)
        self.line_at, self.on_at = self.at(p["line_at"]), self.at(p["on_at"])
        owl, side = cols(low, 0.47, c.px(20))
        self.figure(p["picture"], (owl[0], owl[3] - min(c.px(660), owl[3] - owl[1]), *owl[2:]))
        says, name, ask = rows(side, [c.px(190), c.px(150), None], c.px(14))
        self.later("says", self.at(p["says"]["at"]), self.words("says.text", p["says"]["text"], says, MID, self.col("text2"), "bold"))
        self.later("name", self.at(p["name"]["at"]), self.label("name.text", p["name"]["text"], name, MID, "do", -2.0))
        self.later("question", self.at(p["question"]["at"]), self.words("question.text", p["question"]["text"], ask, BIG, None, "extrabold"))
        self.fixed(self.note(note))

    def shapes(self, d, f, t, hero):
        if t > self.on_at:                      # the days nobody has seen yet
            (x0, y0), (x1, y1) = f(self.X(len(self.close)), self.plot[1]), f(self.X(len(self.trend)), self.plot[3])
            d.rectangle((x0, y0, between(x0, x1, eased(t, self.on_at, 0.9)), y1), fill=self.tone("do") + (46,))
        self.prices(d, f, 0.35 + 0.65 * min(1.0, t / 1.2))
        self.straight(d, f, eased(t, self.line_at, 0.9) if t > self.line_at else 0, eased(t, self.on_at, 0.9) if t > self.on_at else 0)


class Race(Price):
    """Two guesses for 20 days ahead, drawn on the chart: `line` (carried on) and `same` (today's price). `rule`: how it is judged."""
    HERO = "line"

    def plan(self):
        c, p = self.ctx, self.p
        title, chart, two, rule, note = rows(self.area, [c.px(140), None, c.px(250), c.px(120), c.px(56)], c.px(20))
        self.chart(chart)
        self.t = {k: self.at(p[k]["at"]) for k in ("line", "same", "title")}
        self.window = self.at(p["window_at"])
        self.later("title", self.t["title"], self.label("title.text", p["title"]["text"], title, TITLE, "accent", -1.5))
        self.halves = []
        for key, tone, r in zip(("line", "same"), ("do", "accent"), cols(two, 0.5, c.px(30))):
            pad = c.px(20)
            small, big = rows((r[0] + pad, r[1] + pad, r[2] - pad, r[3] - pad), [round((r[3] - r[1]) * 0.28), None], 0)
            self.later(key, self.t[key], self.panel(r, self.tone(tone), 0.1, 6, key), self.words(f"{key}.who", p[key]["who"], small, SMALL, self.col("text2"), "medium"),
                       self.words(f"{key}.text", p[key]["text"], big, MID, self.tone(tone), "extrabold"))
            self.halves.append((r, self.tone(tone)))
        self.later("rule", self.at(p["rule"]["at"]), self.words("rule.text", p["rule"]["text"], rule, (44, 40, 36, 34), self.col("text2"), "medium"))
        self.fixed(self.note(note))

    def shapes(self, d, f, t, hero):
        n, last = len(self.close), len(self.trend)
        if t > self.window:                     # the days to be guessed
            a = min(1.0, (t - self.window) / 0.3)
            d.rectangle((*f(self.X(n), self.plot[1]), *f(self.X(last), self.plot[3])), fill=self.col("text2") + (round(26 * a),))
        self.prices(d, f)
        self.straight(d, f, 1.0, eased(t, self.t["line"], 0.9) if t > self.t["line"] else 0)
        y = self.Y(self.close[-1])
        if t > self.t["same"]:
            self.stroke(d, f(self.X(n), y), f(between(self.X(n), self.X(last), eased(t, self.t["same"], 0.9)), y), self.tone("accent"), 10, 13)
        x, r = f(self.X(n), y), 2 * self.ctx.px(13)
        d.ellipse((x[0] - r, x[1] - r, x[0] + r, x[1] + r), fill=self.col("text") + (255,))

    def words_at(self, lay, t, hero):
        if t > self.t["title"]:                 # they take turns while the viewer guesses
            r, colour = self.halves[int((t - self.t["title"]) / 0.8) % 2]
            ImageDraw.Draw(lay).rounded_rectangle(tuple(v + (-8 if k < 2 else 8) * self.ctx.scale for k, v in enumerate(r)), self.ctx.px(34), outline=colour + (255,), width=self.ctx.px(10))
        return []


class Versus(Smooth):
    """How far each guess was off, on average: `first` market large, then the others one by one, the nearer guess filled in. `verdict` is stamped."""
    HERO = "first"

    def plan(self):
        c, p = self.ctx, self.p
        found = json.loads((c.ep_dir / "data/line_summary.json").read_text(encoding="utf-8"))["ahead"]["markets"]
        pair = lambda k: found[k]["on_screen"]
        title, head, names, table, verdict, note = rows(self.area, [c.px(150), c.px(340), c.px(52), None, c.px(150), c.px(56)], c.px(14))
        self.fixed(self.note(note), self.panel(head, self.col("grid"), 0, 3, "first"))
        self.later("title", self.at(p["title"]["at"]), self.label("title.text", p["title"]["text"], title, TITLE, "accent", -1.5))
        a = pair(p["first"])
        self.fixed(self.words("first", p["first"], (head[0] + c.px(24), head[1] + c.px(10), head[2] - c.px(24), head[1] + c.px(78)), (46, 42), None, "extrabold", "l"),
                   self.words("what", p["what"], (head[0] + c.px(200), head[1] + c.px(10), head[2] - c.px(24), head[1] + c.px(78)), (38, 36, 34, 32), self.col("text2"), "medium", "r"))
        self.bars = []
        x0, long = head[0] + c.px(282), head[2] - head[0] - c.px(282 + 190)
        for k, (name, tone, v, at) in enumerate(((p["line"], "do", a[0], p["line_at"]), (p["same"], "accent", a[1], p["same_at"]))):
            y = head[1] + c.px(88 + 118 * k)
            self.fixed(self.words(f"name{k}", name, (head[0] + c.px(24), y, x0 - c.px(16), y + c.px(100)), (42, 38, 34, 30), self.tone(tone), "bold", "l"))
            self.bars.append((x0, y, y + c.px(100), long * v / max(a), self.tone(tone), self.at(at)))
            self.later(f"v{k}", self.at(at) + 0.5, self.words(f"value{k}", f"{v:.1f}%", (round(x0 + long * v / max(a) + c.px(12)), y, head[2] - c.px(6), y + c.px(100)), (66, 60, 54), self.tone(tone), "extrabold", "l"))
        others = [k for k in found if k != p["first"]]
        h = (table[3] - table[1]) / len(others)
        start, stop = self.at(p["others"]["from"]), self.at(p["others"]["to"])
        mid = table[0] + c.px(400)
        self.later("names", start - 0.1, *[self.words(f"column{n}", s, (x0, names[1], x1, names[3]), (38, 36, 34, 32), self.tone(tone), "bold") for n, (s, tone, x0, x1) in enumerate(
            ((p["line"], "do", mid, (mid + table[2]) // 2), (p["same"], "accent", (mid + table[2]) // 2, table[2])))])
        for i, k in enumerate(others):
            y0, y1, v = round(table[1] + i * h + c.px(4)), round(table[1] + (i + 1) * h - c.px(4)), pair(k)
            half = (table[2] - mid) // 2
            cell = lambda n, m=mid, g=half: (m + n * g + c.px(8), y0, m + (n + 1) * g - c.px(8), y1)
            near = min(range(2), key=lambda n: v[n])
            def paint(lay, cells=(cell(0), cell(1)), near=near):
                d = ImageDraw.Draw(lay)
                for n, r in enumerate(cells):
                    colour = self.tone(("do", "accent")[n])
                    d.rounded_rectangle(r, c.px(16), fill=(colour if n == near else draw.tint(self.col("card"), self.col("grid"), 0.9)) + (255,))
                return []
            self.later(f"row{i}", start + (stop - start) * i / len(others), paint, self.words(f"market{i}", k, (table[0] + c.px(20), y0, mid - c.px(8), y1), (42, 38, 34), None, "bold", "l"),
                       *[self.words(f"m{i}.{n}", f"{v[n]:.1f}%", cell(n), (44, 40, 36, 32), self.col("bg") if n == near else self.col("text2"), "bold") for n in range(2)])
        self.later("verdict", self.at(p["verdict"]["at"]), self.label("verdict.text", p["verdict"]["text"], verdict, MID, "risk", -2.0), how="stamp")

    def moving(self, lay, t, hero):
        d = ImageDraw.Draw(lay)
        for x, y0, y1, w, colour, at in self.bars:
            if hero and t > at:
                d.rounded_rectangle((x, y0 + self.ctx.px(12), x + max(self.ctx.px(8), round(w * eased(t, at, 0.6))), y1 - self.ctx.px(12)), self.ctx.px(12), fill=colour + (255,))
        return []


class Gap(Price):
    """The line's end and today's price are not in the same place: `through_at`, `today_at`, `gap`."""
    HERO, AHEAD = "gap", False

    def plan(self):
        c, p = self.ctx, self.p
        title, chart, low, note = rows(self.area, [c.px(150), None, c.px(200), c.px(56)], c.px(22))
        self.chart(chart, 116)
        self.today, self.gap_at = self.at(p["today"]["at"]), self.at(p["gap"]["at"])
        self.later("title", self.at(p["title"]["at"]), self.label("title.text", p["title"]["text"], title, TITLE, "do", -1.5))
        n = len(self.close)
        x = round(self.X(n) + c.px(30))
        self.later("today", self.today, self.badge((x + c.px(80), round(self.Y(self.close[-1]) - c.px(100))), p["today"]["text"], "accent", "r", 40, "today"))
        self.later("end", self.today + 0.6, self.badge((x + c.px(80), round(self.Y(self.trend[n - 1]) + c.px(36))), p["end"], "do", "r", 40, "end"))
        self.later("gap", self.gap_at, self.label("gap.text", p["gap"]["text"], low, MID, "risk", -2.0), how="stamp")
        self.fixed(self.note(note))

    def shapes(self, d, f, t, hero):
        n = len(self.close)
        self.prices(d, f)
        self.straight(d, f)
        a, b = f(self.X(n), self.Y(self.close[-1])), f(self.X(n), self.Y(self.trend[n - 1]))
        if t > self.today:
            r = 2 * self.ctx.px(16)
            d.ellipse((a[0] - r, a[1] - r, a[0] + r, a[1] + r), fill=self.tone("accent") + (255,))
        if t > self.today + 0.6:
            r = 2 * self.ctx.px(16)
            d.ellipse((b[0] - r, b[1] - r, b[0] + r, b[1] + r), fill=self.tone("do") + (255,))
        if t > self.gap_at:
            x, k = a[0] + 2 * self.ctx.px(34), eased(t, self.gap_at, 0.4)
            top, end = a[1], between(a[1], b[1], k)
            self.stroke(d, (x, top), (x, end), self.tone("risk"), 9)
            for y in (top, end):
                self.stroke(d, (x - 2 * self.ctx.px(14), y), (x + 2 * self.ctx.px(14), y), self.tone("risk"), 9)


class InRange(Price):
    """What is behind the line was written down, what is ahead was not. `past`, `ahead`: the two parts · `stall`: a day that lies inside · `verdict`."""
    HERO = "verdict"

    def plan(self):
        c, p = self.ctx, self.p
        chart, stall, verdict, note = rows(self.area, [None, c.px(270), c.px(170), c.px(56)], c.px(24))
        self.chart(chart)
        self.past, self.ahead, self.inside = self.at(p["past"]["at"]), self.at(p["ahead"]["at"]), self.at(p["stall"]["at"])
        n = len(self.close)
        self.later("past", self.past, self.badge((round(self.plot[0] + c.px(20)), round(self.plot[3] - c.px(90))), p["past"]["text"], "do", "l", 44, "past"))
        self.later("ahead", self.ahead, self.badge((round(self.plot[2] - c.px(4)), self.plot[1] + c.px(10)), p["ahead"]["text"], "risk", "r", 44, "ahead"))
        self.strip = stall
        glass = (stall[0] + c.px(20), stall[1] + c.px(24), stall[0] + c.px(190), stall[3] - c.px(24))
        inner = (glass[2] + c.px(10), stall[1] + c.px(12), stall[2] - c.px(20), stall[1] + c.px(94))
        self.later("stall", self.inside, self.panel(stall, self.col("grid"), 0, 3, "stall"), self.picture(p["picture"], glass, "middle"),
                   self.words("stall.text", p["stall"]["text"], inner, (48, 44, 40, 36), self.col("text"), "bold"), self.days)
        self.later("verdict", self.at(p["verdict"]["at"]), self.label("verdict.text", p["verdict"]["text"], verdict, MID, "risk", -2.0), how="stamp")
        self.fixed(self.note(note))

    def days(self, lay):
        """The five days that were written down, and 34 degrees among them."""
        c, r, d, boxes = self.ctx, self.strip, ImageDraw.Draw(lay), []
        x0, x1, y = r[0] + c.px(270), r[2] - c.px(90), r[1] + c.px(146)
        d.rounded_rectangle((x0 - c.px(60), y - c.px(34), x1 + c.px(60), y + c.px(34)), c.px(34), fill=draw.tint(self.col("card"), self.tone("do"), 0.22) + (255,))
        for k, h in enumerate((31, 32, 33, 34, 35)):
            x = round(between(x0, x1, k / 4))
            on = h == 34
            d.ellipse((x - c.px(20 if on else 11), y - c.px(20 if on else 11), x + c.px(20 if on else 11), y + c.px(20 if on else 11)), fill=(self.tone("do") if on else self.col("text2")) + (255,))
            boxes.append(self.say(lay, (x, y + c.px(38)), f"{h}°", 44 if on else 34, self.tone("do") if on else self.col("text2"), "extrabold" if on else "medium", "ma", f"d{h}"))
        return boxes

    def shapes(self, d, f, t, hero):
        n, last = len(self.close), len(self.trend)
        top, low = self.plot[1], self.plot[3]
        if t > self.past:
            d.rectangle((*f(self.X(1), top), *f(self.X(n), low)), fill=self.tone("do") + (round(30 * min(1.0, (t - self.past) / 0.3)),))
        if t > self.ahead:
            a, red = min(1.0, (t - self.ahead) / 0.3), self.tone("risk")
            (x0, y0), (x1, y1) = f(self.X(n), top), f(self.X(last), low)
            d.rectangle((x0, y0, x1, y1), fill=red + (round(26 * a),))
            for s in np.arange(x0 - (y1 - y0), x1, 2 * self.ctx.px(26)):        # hatched: nothing is known here
                p, q = max(s, x0), min(s + (y1 - y0), x1)
                if q > p:
                    d.line((p, y1 - (p - s), q, y1 - (q - s)), fill=red + (round(90 * a),), width=2 * self.ctx.px(2))
        self.prices(d, f)
        self.straight(d, f, 1.0, 1.0 if t > self.ahead else 0)
