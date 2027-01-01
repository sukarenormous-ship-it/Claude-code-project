"""Custom scenes of ep12: how a moving average is worked out (the drinks stall), and the same line on the real price of the S&P 500.

Every number that is drawn is read from data/ma_summary.json, data/look_later.json and data/windows.json / windows.csv; the props hold only words and times.

    The stall, 6 days side by side in the same place in every scene, a board under them:
      FirstAverage   5 days added up and divided       Compare   today beside the line
      NextDay        the oldest day out, the new in    TooSlow   60 cups, and the average only at 46
    The price, with the 200-day line:
      Hook, TheRule, TwoMarkets, Faster
    Results:
      Falls, CountSales, Weights, Insurance, NotAlike

Colours: ink = what really happened, and holding · accent = the average, and following it · do = own it, a good point · risk = sold, a cost ·
warn = the Exponential line. `Smooth` is the one of ep09.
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
MONTHS = "ม.ค. ก.พ. มี.ค. เม.ย. พ.ค. มิ.ย. ก.ค. ส.ค. ก.ย. ต.ค. พ.ย. ธ.ค.".split()


def eased(t: float, at: float, length: float) -> float:
    return ease_out((t - at) / length) if t > at else 0.0


def between(a: float, b: float, k: float) -> float:
    return a + (b - a) * k


def whole(pct: float) -> str:
    """A fall in whole percent, halves up, as the script rounds it: -50.5 is 51%."""
    return f"{int(abs(pct) + 0.5)}%"


def month(day: str) -> str:
    return f"{MONTHS[int(day[5:7]) - 1]} {day[:4]}"


class Smooth(Board):
    """Shapes drawn at twice their size and shrunk, so slanted lines have no steps."""

    def load(self, name: str):
        path = self.ctx.ep_dir / "data" / name
        if not path.is_file():
            raise SceneError(f"[{self.id}] data/{name} is missing: run the scripts in data/")
        return json.loads(path.read_text(encoding="utf-8")) if name.endswith(".json") else list(csv.DictReader(path.open(encoding="utf-8")))

    def smooth(self, lay, rect, paint):
        big = Image.new("RGBA", (2 * (rect[2] - rect[0]), 2 * (rect[3] - rect[1])), self.col("card") + (0,))
        paint(ImageDraw.Draw(big, "RGBA"), lambda x, y: (2 * (x - rect[0]), 2 * (y - rect[1])))
        lay.alpha_composite(big.reduce(2), (rect[0], rect[1]))

    def stroke(self, d, a, b, colour, width: float, dash: float = 0, alpha: int = 255):
        """A line from a to b (already in the drawing's own pixels); `dash` px on, as many off."""
        w, fill = max(1, round(2 * self.ctx.px(width))), tuple(colour) + (alpha,)
        if not dash:
            return d.line((*a, *b), fill=fill, width=w)
        a, b = np.array(a, float), np.array(b, float)
        long, step = float(np.hypot(*(b - a))), 2 * self.ctx.px(dash)
        for s in np.arange(0, long, 2 * step):
            p, q = a + (b - a) * s / long, a + (b - a) * min(long, s + step) / long
            d.line((*p, *q), fill=fill, width=w)

    def dot(self, d, xy, colour, r=16, alpha=255):
        r, w = 2 * self.ctx.px(r), 2 * self.ctx.px(5)
        d.ellipse((xy[0] - r - w, xy[1] - r - w, xy[0] + r + w, xy[1] + r + w), fill=self.col("card") + (alpha,))
        d.ellipse((xy[0] - r, xy[1] - r, xy[0] + r, xy[1] + r), fill=tuple(colour) + (alpha,))

    def say(self, lay, xy, s, size, colour, weight="bold", anchor="la", id="say"):
        return text.draw_text(lay, (round(xy[0]), round(xy[1])), s, self.ctx.px(size), tuple(colour) + (255,), weight, anchor=anchor, box_id=id)

    def badge(self, xy, s, tone: str, anchor="l", px=40, id="badge"):
        return lambda lay: [draw.badge(lay, (round(xy[0]), round(xy[1])), s, self.ctx, tone, px, anchor, id)]

    def head(self, rect):
        """The title: on its word when it has one."""
        t = self.p.get("title")
        if t:
            paint = self.label("title.text", t["text"], rect, TITLE, t.get("tone"))
            self.later("title", self.at(t["at"]), paint) if "at" in t else self.fixed(paint)

    def two(self, rect, cards, sizes=MID, gap=24):
        """Boxes side by side: (key, small line, big line, tone, at)."""
        c, n = self.ctx, len(cards)
        w = (rect[2] - rect[0] - c.px(gap) * (n - 1)) / n
        for k, (key, small, big, tone, at) in enumerate(cards):
            r = (round(rect[0] + k * (w + c.px(gap))), rect[1], round(rect[0] + k * (w + c.px(gap)) + w), rect[3])
            colour, p = self.col("text") if tone == "ink" else self.tone(tone), c.px(16)
            top, low = rows((r[0] + p, r[1] + p, r[2] - p, r[3] - p), [round((r[3] - r[1] - 2 * p) * 0.38), None], 0)
            self.later(key, self.at(at), self.panel(r, colour, 0.1, 5, key), self.words(f"{key}.small", small, top, SMALL, self.col("text2"), "medium"),
                       self.words(f"{key}.big", big, low, sizes, colour, "extrabold"))


# ---- the stall ----
class Stall(Smooth):
    """Six days of cups sold, as bars from zero. The frame holds the 5 days that count, the line is their average."""
    TOP = 66                    # cups at the top of the plot
    FIRST = 0                   # the first day that is still on the picture

    def plan(self):
        c = self.ctx
        w = self.load("ma_summary.json")["worked"]
        self.cups, self.first, self.next = w["minutes"], w["first_average"], w["next_average"]
        self.sums = w["first_sum"], w["next_sum"]
        top, self.card, self.board = rows(self.area, [c.px(140), None, c.px(330)], c.px(22))
        x0, y0, x1, y1 = self.card
        self.plot = (x0 + c.px(24), y0 + c.px(64), x1 - c.px(24), y1 - c.px(66))
        self.slot = (self.plot[2] - self.plot[0]) / 6
        self.fixed(self.panel(self.card, self.col("grid"), 0, 3, "plot"), self.names)
        self.head(top)
        self.scene()

    def X(self, i):             # the middle of day i, from 0
        return self.plot[0] + (i + 0.5) * self.slot

    def Y(self, cups):
        return self.plot[3] - cups / self.TOP * (self.plot[3] - self.plot[1])

    def names(self, lay):
        boxes = [self.say(lay, (self.X(i), self.plot[3] + self.ctx.px(10)), f"วันที่ {i + 1}", 32, self.col("text2"), "medium", "ma", f"day{i}") for i in range(self.FIRST, 6)]
        ImageDraw.Draw(lay).line((self.plot[0], self.plot[3], self.plot[2], self.plot[3]), fill=self.col("text2") + (255,), width=self.ctx.px(3))
        return boxes

    def bar(self, lay, i, grow, colour, alpha=255):
        if grow > 0:
            w, x = self.slot * 0.33, self.X(i)
            ImageDraw.Draw(lay).rounded_rectangle((round(x - w), round(self.Y(self.cups[i] * grow)), round(x + w), self.plot[3]), self.ctx.px(8), fill=tuple(colour) + (alpha,))
            if grow > 0.98:
                self.say(lay, (x, self.plot[3] - self.ctx.px(78)), str(self.cups[i]), 50, self.col("card"), "extrabold", "ma", f"cups{i}")     # at the foot: no line crosses it

    def grey(self):
        return draw.tint(self.col("card"), self.col("text2"), 0.55)

    def five(self, lay, start):
        """The 5 days that count, `start` the first of them (a fraction while it slides)."""
        c = self.ctx
        x = self.plot[0] + start * self.slot
        ImageDraw.Draw(lay).rounded_rectangle((round(x + c.px(4)), self.card[1] + c.px(8), round(x + 5 * self.slot - c.px(4)), self.plot[3] + c.px(4)), c.px(20), outline=self.tone("accent") + (255,), width=c.px(5))

    def average(self, lay, value, start, long=1.0):
        """The average across its 5 days, drawn to `long` of its length."""
        x = self.plot[0] + start * self.slot
        self.smooth(lay, self.card, lambda d, f: self.stroke(d, f(x + self.ctx.px(10), self.Y(value)), f(x + self.ctx.px(10) + (5 * self.slot - self.ctx.px(20)) * long, self.Y(value)), self.tone("accent"), 11) if long > 0 else None)

    def sum_lines(self, days, total, average, sum_at, div_at, rect=None):
        """30 + 40 + … = 200, then 200 / 5 = 40."""
        a, b = rows(rect or self.board, [self.ctx.px(120), None], self.ctx.px(10))
        self.later("sum", self.at(sum_at), self.words("sum", " + ".join(str(v) for v in days) + f" = {total}", a, MID, self.col("text"), "bold"))
        self.later("divide", self.at(div_at), self.label("divide", f"{total} ÷ 5 = {average:g} แก้ว", b, MID, "accent"))


class FirstAverage(Stall):
    """`stall_at`: the stall comes · `days_at`: five days · `sum_at`, `div_at`, `avg_at`: how the average is worked out."""
    HERO = "divide"

    def scene(self):
        c, p = self.ctx, self.p
        self.days, self.avg = self.at(p["days_at"]), self.at(p["avg_at"])
        self.stop = self.at(p["sum_at"])
        side, right = cols(self.board, 0.23, c.px(20))
        self.later("cup", self.at(p["stall_at"]), self.picture(p["picture"], (side[0], side[1], side[2], side[3] - c.px(62)), "bottom"),
                   self.words("stall", p["stall"], (side[0] - c.px(10), side[3] - c.px(56), side[2] + c.px(10), side[3]), (34, 32, 30, 28), self.col("text2"), "medium"))
        self.sum_lines(self.cups[:5], self.sums[0], self.first, p["sum_at"], p["div_at"], right)
        self.later("avg", self.avg + 0.3, self.badge((self.plot[2] - c.px(6), self.Y(self.first) - c.px(96)), f"เฉลี่ย {self.first:g}", "accent", "r", 42, "avg"))

    def moving(self, lay, t, hero):
        gap = (self.stop - self.days) / 5
        for i in range(5):
            self.bar(lay, i, eased(t, self.days + i * gap, 0.45), self.col("text2"))
        self.average(lay, self.first, 0, eased(t, self.avg, 0.7))
        return []


class NextDay(Stall):
    """`new_at`: a new day · `drop_at`: the oldest goes · `in_at`: the frame moves on · `avg_at`: the average moves · `line_at`: the two averages are joined."""
    HERO = "divide"

    def scene(self):
        c, p = self.ctx, self.p
        self.t = {k: self.at(p[f"{k}_at"]) for k in ("new", "drop", "in", "avg", "line")}
        self.sum_lines(self.cups[1:], self.sums[1], self.next, p["in_at"], p["avg_at"])
        self.later("was", 0.0, self.badge((self.X(0) - self.slot * 0.46, self.card[1] + c.px(20)), f"เดิม {self.first:g}", "accent", "l", 38, "was"))
        self.later("now", self.t["avg"] + 0.5, self.badge((self.X(1) - self.slot * 0.3, self.Y(self.next) - c.px(100)), f"เฉลี่ย {self.next:g}", "accent", "l", 46, "now"))

    def moving(self, lay, t, hero):
        T = self.t
        start = eased(t, T["in"], 0.6)
        for i in range(5):
            gone = i == 0 and t > T["drop"]
            self.bar(lay, i, 1.0, self.grey() if gone else self.col("text2"), 110 if gone else 255)
        if gone_cross := eased(t, T["drop"], 0.3):
            x, y, r = self.X(0), self.Y(self.cups[0] / 2), self.slot * 0.26 * gone_cross
            self.smooth(lay, self.card, lambda d, f: [self.stroke(d, f(x - r, y - r * s), f(x + r, y + r * s), self.tone("risk"), 9) for s in (1, -1)])
        self.bar(lay, 5, eased(t, T["new"], 0.5), self.tone("do"))
        self.five(lay, start)
        value = between(self.first, self.next, eased(t, T["avg"], 0.6))
        self.average(lay, value, start)
        if t > T["line"]:                       # the two averages, one a day: that is the line
            a, b = (self.X(4), self.Y(self.first)), (self.X(5), self.Y(self.next))
            k = eased(t, T["line"], 0.6)
            def joined(d, f):
                self.stroke(d, f(*a), f(between(a[0], b[0], k), between(a[1], b[1], k)), self.tone("accent"), 12)
                self.dot(d, f(*a), self.tone("accent"), 17)
                if k > 0.95:
                    self.dot(d, f(*b), self.tone("accent"), 17)
            self.smooth(lay, self.card, joined)
        return []


class Compare(Stall):
    """`today_at`: today · `avg_at`: the line · `above`, `below`: what each side means."""
    HERO, FIRST = "above", 1

    def scene(self):
        c, p = self.ctx, self.p
        self.t = {k: self.at(p[f"{k}_at"]) for k in ("today", "avg", "gap")}
        self.later("avg", self.t["avg"] + 0.4, self.badge((self.X(1) - self.slot * 0.4, self.Y(self.next) - c.px(150)), f"ค่าเฉลี่ย {self.next:g}", "accent", "l", 42, "avg"))
        self.two((self.board[0], self.board[1], self.board[2], self.board[3] - c.px(10)),
                 [("above", p["above"]["small"], p["above"]["text"], "do", p["above"]["at"]), ("below", p["below"]["small"], p["below"]["text"], "risk", p["below"]["at"])])

    def moving(self, lay, t, hero):
        T = self.t
        for i in range(1, 6):
            self.bar(lay, i, 1.0, self.tone("do") if i == 5 and t > T["today"] else self.grey() if t > T["today"] else self.col("text2"), 255)
        if t > T["gap"]:                        # the part of today that is above the line stays green, the rest steps back
            x, w, k = self.X(5), self.slot * 0.33, eased(t, T["gap"], 0.5)
            ImageDraw.Draw(lay).rectangle((round(x - w), round(self.Y(self.next)), round(x + w), self.plot[3]), fill=draw.tint(self.tone("do"), self.col("card"), 0.55 * k) + (255,))
            self.say(lay, (x, self.plot[3] - self.ctx.px(78)), str(self.cups[5]), 50, self.col("text"), "extrabold", "ma", "cups5")
        self.average(lay, self.next, 1, eased(t, T["avg"], 0.6))
        return []


class TooSlow(Stall):
    """`sixty_at`: today's 60 · `only_at`: the average is only at 46 · `gap`: what the distance means."""
    HERO, FIRST = "gap", 1

    def scene(self):
        c, p = self.ctx, self.p
        self.t = {k: self.at(p[f"{k}_at"]) for k in ("sixty", "only")}
        self.two((self.board[0], self.board[1], self.board[2], self.board[1] + c.px(190)),
                 [("sold", "ขายวันนี้", f"{self.cups[5]} แก้ว", "do", p["sixty_at"]), ("mean", "ค่าเฉลี่ยเพิ่งขยับมาที่", f"{self.next:g} แก้ว", "accent", p["only_at"])])
        self.later("gap", self.at(p["gap"]["at"]), self.label("gap.text", p["gap"]["text"], (self.board[0], self.board[1] + c.px(206), self.board[2], self.board[3]), MID, "risk"), how="stamp")

    def moving(self, lay, t, hero):
        T = self.t
        for i in range(1, 6):
            self.bar(lay, i, 1.0 if i < 5 else eased(t, T["sixty"], 0.5), self.tone("do") if i == 5 else self.grey())
        self.average(lay, between(self.first, self.next, eased(t, T["only"], 0.8)), eased(t, T["only"], 0.8))
        return []


# ---- the price ----
class Price(Smooth):
    """A piece of the S&P 500 with its 200-day line, as an index (100 on the first day)."""

    def piece(self, name, rect, legend=True):
        """What a piece needs to be drawn in `rect`: its days, its values, and where they go."""
        c = self.ctx
        found = [r for r in self.load("windows.csv") if r["piece"] == name]
        n, close, simple, fast = (np.array([float(r[k]) for r in found]) for k in ("n", "close", "simple200", "exponential200"))
        lo, hi = min(close.min(), simple.min()), max(close.max(), simple.max())
        pad = (hi - lo) * 0.08
        plot = (rect[0] + c.px(24), rect[1] + c.px(20), rect[2] - c.px(24), rect[3] - c.px(54))
        about = self.load("windows.json")[name]
        X = lambda v: plot[0] + v / n[-1] * (plot[2] - plot[0])
        Y = lambda v: plot[3] - (v - lo + pad) / (hi - lo + 2 * pad) * (plot[3] - plot[1])
        def axis(lay):
            quiet = self.col("text2")
            ImageDraw.Draw(lay).line((plot[0], plot[3], plot[2], plot[3]), fill=quiet + (255,), width=c.px(3))
            boxes = [self.say(lay, (plot[0], plot[3] + c.px(8)), month(about["from"]), 28, quiet, "medium", "la", f"{name}.from"),
                     self.say(lay, (plot[2], plot[3] + c.px(8)), month(about["to"]), 28, quiet, "medium", "ra", f"{name}.to")]
            return boxes
        self.fixed(self.panel(rect, self.col("grid"), 0, 3, name), axis)
        return {"rect": rect, "plot": plot, "n": n, "close": close, "simple": simple, "fast": fast, "X": X, "Y": Y, "about": about}

    def curve(self, d, f, k, which, colour, width=9, upto=1.0, alpha=255):
        """The price or a line, to `upto` of the days."""
        last = k["n"][-1] * upto
        m = k["n"] <= last
        pts = [f(k["X"](a), k["Y"](b)) for a, b in zip(k["n"][m], k[which][m])]
        if len(pts) > 1:
            d.line(pts, fill=tuple(colour) + (alpha,), width=2 * self.ctx.px(width), joint="curve")

    def sides(self, d, f, k, upto=1.0, alpha=60):
        """Green between price and line where the price is above it, red where it is below."""
        n, a, b = k["n"], k["close"], k["simple"]
        for i in range(len(n) - 1):
            if n[i] <= n[-1] * upto:
                colour = self.tone("do" if a[i] + a[i + 1] >= b[i] + b[i + 1] else "risk")
                d.polygon([f(k["X"](n[i]), k["Y"](a[i])), f(k["X"](n[i + 1]), k["Y"](a[i + 1])), f(k["X"](n[i + 1]), k["Y"](b[i + 1])), f(k["X"](n[i]), k["Y"](b[i]))], fill=colour + (alpha,))

    def band(self, d, f, k, a, b, tone, alpha=30):
        """The days from a to b, in the colour of what is done in them."""
        if b > a:
            d.rectangle((*f(k["X"](a), k["plot"][1]), *f(k["X"](b), k["plot"][3])), fill=self.tone(tone) + (alpha,))

    def traded(self, d, f, k, upto=1.0, r=12):
        for v in k["about"]["trades"]:
            if v["n"] <= k["n"][-1] * upto:
                self.dot(d, f(k["X"](v["n"]), k["Y"](v["at"])), self.tone("risk" if v["do"] == "sell" else "do"), r)


class Hook(Price):
    """`line_at`: the line · `up`, `down`: what people call its two sides · `name` · `how`, `question`: the two things this clip answers."""
    HERO = "question"

    def plan(self):
        c, p = self.ctx, self.p
        chart, low, note = rows(self.area, [c.px(600), None, c.px(56)], c.px(22))
        self.k = self.piece("hook", chart)
        self.line_at, self.call_at = self.at(p["line_at"]), self.at(p["up"]["at"])
        owl, side = cols(low, 0.47, c.px(20))
        self.figure(p["picture"], (owl[0], owl[3] - min(c.px(640), owl[3] - owl[1]), *owl[2:]))
        name, how, ask = rows((side[0], side[1] + c.px(10), side[2], side[3]), [c.px(150), c.px(170), None], c.px(10))
        self.later("up", self.call_at, self.badge((chart[0] + c.px(30), chart[1] + c.px(90)), p["up"]["text"], "do", "l", 46, "up"))
        self.later("down", self.at(p["down"]["at"]), self.badge((chart[0] + c.px(200), chart[3] - c.px(190)), p["down"]["text"], "risk", "l", 46, "down"))
        self.later("name", self.at(p["name"]["at"]), self.label("name.text", p["name"]["text"], name, MID, "accent"))
        self.later("how", self.at(p["how"]["at"]), self.words("how.text", p["how"]["text"], how, MID))
        self.later("question", self.at(p["question"]["at"]), self.words("question.text", p["question"]["text"], ask, BIG, None, "extrabold"))
        self.fixed(self.note(note))

    def moving(self, lay, t, hero):
        k = self.k
        def paint(d, f):
            if t > self.call_at:
                self.sides(d, f, k, eased(t, self.call_at, 1.0))
            self.curve(d, f, k, "close", self.col("text"), 6, 0.3 + 0.7 * min(1.0, t / 1.3))
            if t > self.line_at:
                self.curve(d, f, k, "simple", self.tone("accent"), 11, eased(t, self.line_at, 1.0))
        self.smooth(lay, k["rect"], paint)
        return [Box("chart", "shape", *k["plot"])]


class TheRule(Price):
    """`line_at`: the 200-day line · `hold`, `sell`, `back`: {small, text, at}: the three steps, each told where it happens."""
    HERO = "sell"

    def plan(self):
        c, p = self.ctx, self.p
        top, chart, steps, daily, note = rows(self.area, [c.px(140), None, c.px(230), c.px(54), c.px(56)], c.px(20))
        self.head(top)
        self.k = self.piece("rule", chart)
        self.t = {"line": self.at(p["line_at"]), **{k: self.at(p[k]["at"]) for k in ("hold", "sell", "back")}}
        self.two(steps, [(k, p[k]["small"], p[k]["text"], tone, p[k]["at"]) for k, tone in (("hold", "do"), ("sell", "risk"), ("back", "do"))], gap=18)
        self.later("daily", self.t["hold"], self.words("daily", p["daily"], daily, (36, 34, 32), self.col("text2"), "medium"))
        k = self.k
        for v, key, word in zip(k["about"]["trades"], ("sell", "back"), ("ขาย", "ซื้อคืน")):
            x, y = k["X"](v["n"]), k["Y"](v["at"])
            self.later(f"at.{key}", self.t[key] + 0.35, self.badge((x + c.px(22), y + c.px(-170 if key == "sell" else 50)), word, "risk" if key == "sell" else "do", "l", 46, f"at.{key}"))
        self.fixed(self.note(note))

    def moving(self, lay, t, hero):
        k, T = self.k, self.t
        sold, back = (v["n"] for v in k["about"]["trades"])
        last = k["n"][-1]
        # the price walks on with the voice: to the sale, to the day it is bought back, to the end
        shown = between(between(between(0.12 * last, sold * 0.96, eased(t, 0.3, 1.2)), sold, eased(t, T["sell"], 0.3)), back * 0.97, eased(t, T["sell"] + 0.5, 1.1))
        shown = between(between(shown, back, eased(t, T["back"], 0.3)), last, eased(t, T["back"] + 0.5, 0.9))
        def paint(d, f):
            if t > T["hold"]:
                self.band(d, f, k, 0, min(shown, sold), "do", 34)
            self.band(d, f, k, sold, min(shown, back), "risk", 34)
            self.band(d, f, k, back, shown, "do", 34)
            self.curve(d, f, k, "close", self.col("text2"), 3, 1.0, 70)
            if t > T["line"]:
                self.curve(d, f, k, "simple", self.tone("accent"), 11, eased(t, T["line"], 0.9))
            self.curve(d, f, k, "close", self.col("text"), 7, shown / last)
            self.traded(d, f, k, shown / last, 17)
        self.smooth(lay, k["rect"], paint)
        return [Box("chart", "shape", *k["plot"])]


class TwoMarkets(Price):
    """`long`, `swing`: {text, at, text_at}: a fall that lasts, and a price that only goes up and down. Red days: sold, in cash."""
    HERO = "swing"

    def plan(self):
        c, p = self.ctx, self.p
        h1, a, h2, b, key, note = rows(self.area, [c.px(120), None, c.px(120), c.px(500), c.px(52), c.px(56)], c.px(16))
        self.a, self.b = self.piece("escape", a), self.piece("swing", b)
        self.t = self.at(p["long"]["at"]), self.at(p["swing"]["at"])
        self.later("long", self.at(p["long"]["text_at"]), self.label("long.text", p["long"]["text"], h1, MID, "do"))
        self.later("swing", self.at(p["swing"]["text_at"]), self.label("swing.text", p["swing"]["text"], h2, MID, "risk"))
        self.fixed(self.words("key", p["key"], key, (34, 32, 30, 28), self.col("text2"), "medium"), self.note(note))

    def moving(self, lay, t, hero):
        for k, at, long in ((self.a, self.t[0], 2.4), (self.b, self.t[1], 2.4)):
            go = min(1.0, max(0.0, (t - at) / long))
            shown, trades = k["n"][-1] * go, k["about"]["trades"]
            def paint(d, f):
                for v, w in zip(trades, [*trades[1:], None]):
                    if v["do"] == "sell":
                        self.band(d, f, k, v["n"], min(shown, w["n"] if w else k["n"][-1]), "risk", 52)
                self.curve(d, f, k, "close", self.col("text2"), 3, 1.0, 80)
                self.curve(d, f, k, "simple", self.tone("accent"), 9)
                if go:
                    self.curve(d, f, k, "close", self.col("text"), 6, go)
                    self.traded(d, f, k, go, 10)
            self.smooth(lay, k["rect"], paint)
        return []


class Faster(Price):
    """Both kinds on one price: `fast_at` · `good`, `bad`: {small, text, at} · `others`: the other kinds there are."""
    HERO = "good"

    def plan(self):
        c, p = self.ctx, self.p
        top, chart, two, tried, others, note = rows(self.area, [c.px(140), None, c.px(290), c.px(60), c.px(54), c.px(56)], c.px(18))
        self.head(top)
        self.k = self.piece("escape", chart)
        self.fast = self.at(p["fast_at"])
        self.later("simple", 0.1, self.badge((chart[2] - c.px(30), chart[1] + c.px(24)), "Simple", "accent", "r", 40, "simple"))
        self.later("fast", self.fast, self.badge((chart[2] - c.px(30), chart[1] + c.px(108)), "Exponential", "warn", "r", 40, "fast"))
        self.two(two, [("good", p["good"]["small"], p["good"]["text"], "do", p["good"]["at"]), ("bad", p["bad"]["small"], p["bad"]["text"], "risk", p["bad"]["at"])])
        self.later("tried", self.at(p["bad"]["at"]) + 0.6, self.words("tried", p["tried"], tried, (38, 36, 34, 32, 30), None, "bold"))
        self.fixed(self.words("others", p["others"], others, (32, 30, 28), self.col("text2"), "medium"), self.note(note))

    def moving(self, lay, t, hero):
        k = self.k
        def paint(d, f):
            self.curve(d, f, k, "close", self.col("text"), 4, 1.0, 170)
            self.curve(d, f, k, "simple", self.tone("accent"), 10)
            if t > self.fast:
                self.curve(d, f, k, "fast", self.tone("warn"), 10, eased(t, self.fast, 1.2))
        self.smooth(lay, k["rect"], paint)
        return [Box("chart", "shape", *k["plot"])]


# ---- results ----
class Falls(Smooth):
    """Every fall of 20% or more, as two bars that hang from the top: `grow`, `follow`: {from, to}: when the bars of holding, and of following, come · `hold`, `rule`: {small, at}: the worst of all."""
    HERO = "rule"

    def plan(self):
        c, p = self.ctx, self.p
        top, count, self.card, worst, note = rows(self.area, [c.px(140), c.px(56), None, c.px(250), c.px(84)], c.px(18))
        self.head(top)
        self.falls = self.load("look_later.json")["falls_of_20_pct"]
        money = self.load("ma_summary.json")["money"]["S&P 500"]
        (t0, t1), (f0, f1) = ((self.at(p[k]["from"]), self.at(p[k]["to"])) for k in ("grow", "follow"))
        self.later("count", t0, self.words("count", p["count"], count, SMALL, self.col("text2"), "medium"))
        self.fixed(self.panel(self.card, self.col("grid"), 0, 3, "falls"), self.note(note))
        self.zero, self.deep = self.card[1] + c.px(74), self.card[3] - c.px(66)
        self.w = (self.card[2] - self.card[0] - c.px(30)) / len(self.falls)
        self.when = [(t0 + (t1 - t0) * i / len(self.falls), f0 + (f1 - f0) * i / len(self.falls)) for i in range(len(self.falls))]
        for i, v in enumerate(self.falls):
            self.later(f"year{i}", self.when[i][0], self.words(f"year{i}", v["high"][:4], (round(self.x(i)), self.card[1] + c.px(14), round(self.x(i) + self.w), self.zero - c.px(6)), (36, 34, 32), self.col("text2"), "bold"))
        self.two(worst, [("hold", p["hold"]["small"], "−" + whole(money["hold_deepest_fall_pct"]), "ink", p["hold"]["at"]), ("rule", p["rule"]["small"], "−" + whole(money["rule_deepest_fall_pct"]), "accent", p["rule"]["at"])], BIG[4:])

    def x(self, i):
        return self.card[0] + self.ctx.px(15) + i * self.w

    def moving(self, lay, t, hero):
        c, d = self.ctx, ImageDraw.Draw(lay)
        most = max(abs(v["holding_pct"]) for v in self.falls)
        d.line((self.card[0] + c.px(15), self.zero, self.card[2] - c.px(15), self.zero), fill=self.col("text2") + (255,), width=c.px(3))
        for i, v in enumerate(self.falls):
            for k, (key, colour) in enumerate((("holding_pct", self.col("text2")), ("rule_pct", self.tone("accent")))):
                grow = eased(t, self.when[i][k], 0.5)
                if grow > 0:
                    x0 = self.x(i) + self.w * (0.1 + 0.41 * k)
                    y = self.zero + (self.deep - self.zero) * abs(v[key]) / most * grow
                    d.rectangle((round(x0), self.zero, round(x0 + self.w * 0.38), round(y)), fill=colour + (255,))
                    if grow > 0.98:
                        self.say(lay, (x0 + self.w * 0.19, y + c.px(4)), f"{abs(v[key]):.0f}", 32, colour, "bold", "ma", f"fall{i}{k}")
        return []


class CountSales(Smooth):
    """Every sale as a square; the ones bought back dearer turn red: `all_at`, `dear`: {from, to}, `verdict`."""
    HERO, WIDE = "verdict", 16

    def plan(self):
        c, p = self.ctx, self.p
        top, self.card, under, verdict, note = rows(self.area, [c.px(150), None, c.px(70), c.px(170), c.px(84)], c.px(22))
        self.head(top)
        found = self.load("look_later.json")["S&P 500"]
        self.all, self.dear = found["times_out"], found["came_back_dearer"]
        self.t = self.at(p["all_at"]), self.at(p["dear"]["from"]), self.at(p["dear"]["to"])
        down = -(-self.all // self.WIDE)
        self.cell = min((self.card[2] - self.card[0]) / self.WIDE, (self.card[3] - self.card[1]) / down)
        self.x0 = (self.card[0] + self.card[2] - self.cell * self.WIDE) / 2
        self.later("key", self.t[1], self.words("key", p["key"], under, SMALL, self.tone("risk")))
        self.later("verdict", self.at(p["verdict_at"]), self.label("verdict", f"{self.dear} จาก {self.all} ครั้ง", verdict, BIG[4:], "risk"), how="stamp")
        self.fixed(self.note(note))

    def moving(self, lay, t, hero):
        d, g = ImageDraw.Draw(lay), self.cell * 0.1
        here = round(self.all * eased(t, self.t[0], 1.2))
        red = round(self.dear * min(1.0, max(0.0, (t - self.t[1]) / (self.t[2] - self.t[1]))))
        for i in range(here):
            x, y = self.x0 + i % self.WIDE * self.cell, self.card[1] + i // self.WIDE * self.cell
            d.rounded_rectangle((round(x + g), round(y + g), round(x + self.cell - g), round(y + self.cell - g)), self.ctx.px(8), fill=(self.tone("risk") if i < red else self.grey()) + (255,))
        return []

    def grey(self):
        return draw.tint(self.col("card"), self.col("text2"), 0.4)


class Weights(Smooth):
    """How much each of the last 5 days counts: `simple`, `exponential`: {name, text, at, text_at}."""
    HERO = "exponential"

    def plan(self):
        c, p = self.ctx, self.p
        top, a, b, note = rows(self.area, [c.px(140), None, c.px(540), c.px(56)], c.px(22))
        self.head(top)
        self.w = self.load("windows.json")["weights_of_5_days_pct"]
        self.groups = []
        for key, r, tone in (("simple", a, "accent"), ("exponential", b, "warn")):
            part, pad = p[key], c.px(26)
            head, plot, names = rows((r[0] + pad, r[1] + c.px(16), r[2] - pad, r[3] - c.px(12)), [c.px(118), None, c.px(48)], c.px(6))
            name, says = cols(head, 0.44, c.px(10))
            at = self.at(part["at"])
            self.fixed(self.panel(r, self.tone(tone), 0.06, 5, key))        # the bars are drawn over it
            self.later(key, at, self.words(f"{key}.name", part["name"], name, (66, 60, 54, 48), self.tone(tone), "extrabold", "l"),
                       self.words(f"{key}.old", "วันเก่าสุด", (names[0], names[1], names[0] + c.px(260), names[3]), (32, 30), self.col("text2"), "medium", "l"),
                       self.words(f"{key}.new", "วันล่าสุด", (names[2] - c.px(260), names[1], names[2], names[3]), (32, 30), self.col("text2"), "medium", "r"))
            self.later(f"{key}.says", self.at(part["text_at"]), self.words(f"{key}.text", part["text"], says, (46, 42, 38, 34), None, "bold", "r"))
            self.groups.append((self.w[key], plot, tone, at))
        self.fixed(self.note(note))

    def moving(self, lay, t, hero):
        d, most = ImageDraw.Draw(lay), max(max(v) for v in self.w.values())
        for values, (x0, y0, x1, y1), tone, at in self.groups:
            w = (x1 - x0) / 5
            for i, v in enumerate(values):
                grow = eased(t, at + 0.2 + 0.12 * i, 0.5)
                if grow > 0 and (hero or tone != "warn"):
                    d.rounded_rectangle((round(x0 + (i + 0.16) * w), round(y1 - (y1 - y0) * v / most * grow), round(x0 + (i + 0.84) * w), y1), self.ctx.px(8), fill=self.tone(tone) + (255,))
        return []


class Insurance(Smooth):
    """`title`, `picture`, `coins`: [{picture, at}]: paid a little at a time · two boxes: `usual`, `crash`: {small, text, at}."""
    HERO = "crash"

    def plan(self):
        c, p = self.ctx, self.p
        top, pic, two = rows(self.area, [c.px(190), None, c.px(380)], c.px(40))
        self.head(top)
        pay, shield = cols(pic, 0.3, c.px(10))
        self.later("shield", self.at(p["picture_at"]), self.picture(p["picture"], shield, "middle"))
        n = len(p["coins"])
        side = min(pay[2] - pay[0], (pic[3] - pic[1]) // n)
        for i, coin in enumerate(p["coins"]):
            y = (pic[1] + pic[3] - n * side) // 2 + (n - 1 - i) * side
            self.later(f"coin{i}", self.at(coin["at"]), self.picture(coin["picture"], (pay[0], y, pay[0] + side, y + side - c.px(12)), "middle"), how="drop")
        self.two(two, [(k, p[k]["small"], p[k]["text"], tone, p[k]["at"]) for k, tone in (("usual", "warn"), ("crash", "do"))])


class NotAlike(Smooth):
    """The worst fall, holding and following the line, for three cases one under the other: `cases`: {name, at} · `check`: what to do before using it."""
    HERO = "check"

    def plan(self):
        c, p = self.ctx, self.p
        top, key, table, check, note = rows(self.area, [c.px(140), c.px(60), None, c.px(220), c.px(84)], c.px(20))
        self.head(top)
        m, later = self.load("ma_summary.json")["money"], self.load("look_later.json")["other_lengths_fall"]["S&P 500"]["100"]
        pairs = [(m["S&P 500"]["hold_deepest_fall_pct"], m["S&P 500"]["rule_deepest_fall_pct"]), (m["PTT"]["hold_deepest_fall_pct"], m["PTT"]["rule_deepest_fall_pct"]),
                 (later["hold_deepest_fall_pct"], later["rule_deepest_fall_pct"])]
        left, right = cols(key, 0.5, c.px(20))
        self.fixed(self.words("key.hold", p["key"][0], left, SMALL, self.col("text2"), "bold"), self.words("key.rule", p["key"][1], right, SMALL, self.tone("accent"), "bold"), self.note(note))
        h, self.bars = (table[3] - table[1]) / 3, []
        for i, (case, pair) in enumerate(zip(p["cases"], pairs)):
            y, at = table[1] + i * h, self.at(case["at"])
            name = (table[0], round(y), table[2], round(y + c.px(66)))
            self.later(f"case{i}", at, self.words(f"cases[{i}].name", case["name"], name, (48, 44, 40, 36), None, "bold", "l"))
            each = (h - c.px(66 + 30)) / 2
            for k, v in enumerate(pair):
                y0 = y + c.px(70) + k * each
                self.bars.append((y0, y0 + each - c.px(8), abs(v), self.tone("accent") if k else self.col("text2"), at + 0.25 + 0.35 * k))
        self.x0, self.long = table[0], table[2] - table[0] - c.px(150)
        box = (check[0] + c.px(24), check[1] + c.px(10), check[2] - c.px(24), check[3] - c.px(10))
        self.said("check", p["check"], box, MID, self.at(p["check"]["at"]), self.panel(check, self.tone("accent"), id="check"))

    def moving(self, lay, t, hero):
        d = ImageDraw.Draw(lay)
        for i, (y0, y1, v, colour, at) in enumerate(self.bars):
            grow = eased(t, at, 0.6)
            if grow > 0:
                w = self.long * v / 70 * grow
                d.rounded_rectangle((self.x0, round(y0), round(self.x0 + w), round(y1)), self.ctx.px(8), fill=tuple(colour) + (255,))
                if grow > 0.98:
                    self.say(lay, (self.x0 + w + self.ctx.px(14), (y0 + y1) / 2 - self.ctx.px(34)), whole(v), 46, colour, "extrabold", "la", f"fall{i}")
        return []
