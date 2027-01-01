"""Scenes of the RSI Short. Geometry is in 1080x1920 pixels and scaled with ctx.px(), so smoke renders match."""
from pathlib import Path

from PIL import Image, ImageDraw

from codecraft.drawing import draw, text
from codecraft.drawing.core import Box
from codecraft.drawing.theme import ease_out, ramp, rgb
from codecraft.episode.timeline import MARKER_RE, speech_clock, weight
from codecraft.scenes import Scene

INK, SUB, BLUE, GREEN, AMBER, RED, GREY, LINE = (rgb(c) for c in (
    "#0F172A", "#475569", "#0284C7", "#16A34A", "#D97706", "#DC2626", "#94A3B8", "#E2E8F0"))
PURPLE, PALE_RED, PALE_GREEN, PALE_BLUE, PALE_AMBER = (rgb(c) for c in ("#6D28D9", "#FEF2F2", "#F0FDF4", "#E0F2FE", "#FEF3C7"))


class Board(Scene):
    """Elements that appear on their cue and stay. Subclasses fill self.items with (key, time, painter)."""
    HERO = ""

    def when(self, phrase: str) -> float:
        """Seconds at which `phrase` is spoken, on the same clock as the markers."""
        text = self.spec["display_text"]
        bare = MARKER_RE.sub("", text)
        plain = bare.replace("|", "")
        k = plain.index(phrase)
        cut = next(i for i in range(len(bare) + 1) if len(bare[:i].replace("|", "")) == k)
        return speech_clock(self.spec)(weight(bare[:cut]))

    def T(self, im, x, y, s, px, col=INK, weight="bold", a="m", id=None):
        """Text whose first line is centred on y."""
        c = self.ctx
        return text.draw_text(im, (c.px(x), c.px(y - px * 0.72)), s, c.px(px), col + ((255,) if im.mode == "RGBA" else ()),
                              weight, anchor=a + "a", box_id=id or s[:14])

    def R(self, im, x0, y0, x1, y1, border, fill, w=6, r=28):
        c = self.ctx
        ImageDraw.Draw(im).rounded_rectangle((c.px(x0), c.px(y0), c.px(x1), c.px(y1)), c.px(r), fill=fill + ((255,) if im.mode == "RGBA" else ()),
                                             outline=border + ((255,) if im.mode == "RGBA" else ()), width=c.px(w))
        return Box("panel", "shape", c.px(x0), c.px(y0), c.px(x1), c.px(y1))

    def pill(self, l, x, y, s, col, px=48):
        c = self.ctx
        w = text.measure(s, c.px(px))[0] / c.scale
        self.R(l, x - w / 2 - 40, y - px, x + w / 2 + 40, y + px, col, col, 2, px)
        return self.T(l, x, y, s, px, (255, 255, 255))

    def pic(self, l, name, h, x, y):
        c = self.ctx
        o = Image.open(Path(c.ep_dir) / "external" / name).convert("RGBA")
        o = o.crop(o.getbbox())
        o = o.resize((round(o.width * c.px(h) / o.height), c.px(h)), Image.LANCZOS)
        x0 = c.px(x) - o.width // 2
        l.paste(o, (x0, c.px(y)), o)
        return Box(name, "shape", x0, c.px(y), x0 + o.width, c.px(y) + o.height)

    def note(self, l, y):
        return self.T(l, 540, y, self.p["note"], 30, SUB, "medium", id="note")

    def moving(self, t, lay, hero):
        return []

    def render(self, t, hero=True):
        lay, boxes = draw.layer(self.ctx), self.moving_under(t, hero)
        layer_boxes = self.moving(t, lay, hero)
        for key, at, painter in self.items:
            if key == self.HERO and not hero:
                continue
            boxes += self.place(lay, self.sprite(key, painter), ramp(t, at, None, self.ctx.fps), rise=True)
        return lay, boxes + layer_boxes

    def moving_under(self, t, hero):
        return []


class Hook(Board):
    HERO = "q"

    def layout(self):
        p = self.p
        self.items = [("buy", self.when("ต่ำกว่า 30"), lambda l: [self.T(l, 540, 370, p["buy"], 92, GREEN, "extrabold")]),
                      ("q", self.when("แล้วมันจริง"), lambda l: [self.T(l, 540, 600, p["question"], 170, INK, "extrabold")])]

    def draw_static(self, img):
        return [self.T(img, 540, 230, self.p["sell"], 92, RED, "extrabold"), self.pic(img, "owl-think.png", 690, 540, 770)]


class Gauge(Board):
    """A 0-100 tube. The pointer climbs past 70, then falls below 30."""
    HERO = "high"

    def layout(self):
        p = self.p
        self.ob, self.os = self.at("#ob"), self.at("#os")
        self.t0 = self.when("14 วัน")
        side = lambda y, a, b, col: lambda l: [self.T(l, 490, y - 38, a, 76, col, "extrabold", "l"), self.T(l, 490, y + 50, b, 54, INK, "medium", "l")]
        self.items = [("high", self.ob, side(self.Y(85), p["high"], p["high_sub"], RED)),
                      ("low", self.os, side(self.Y(15), p["low"], p["low_sub"], GREEN)),
                      ("belief", self.at("#back"), lambda l: [self.R(l, 90, 1300, 990, 1440, AMBER, PALE_AMBER), self.T(l, 540, 1370, p["belief"], 54)])]

    @staticmethod
    def Y(v):
        return 1230 - 840 * v / 100

    def level(self, t):
        pts = [(0, 45), (self.t0, 45), (self.t0 + 1.0, 58), (self.t0 + 2.0, 40), (max(self.t0 + 2.2, self.ob - 0.5), 52),
               (self.ob + 0.5, 80), (self.os - 0.4, 84), (self.os + 0.7, 18), (self.at("#back"), 14), (self.at("#back") + 1.2, 42)]
        for (a, u), (b, v) in zip(pts, pts[1:]):
            if t <= b:
                k = min(1, max(0, (t - a) / max(1e-6, b - a)))
                return u + (v - u) * k * k * (3 - 2 * k)
        return pts[-1][1]

    def draw_static(self, img):
        c, d = self.ctx, ImageDraw.Draw(img)
        self.R(img, 190, self.Y(100), 390, self.Y(0), INK, LINE, 6, 30)
        out = [self.T(img, 540, 170, self.p["title"], 58, id="title")]
        for v, col in ((100, SUB), (70, RED), (30, GREEN), (0, SUB)):
            out.append(self.T(img, 168, self.Y(v), str(v), 50, col, a="r"))
        for v, col in ((70, RED), (30, GREEN)):
            d.line((c.px(193), c.px(self.Y(v)), c.px(387), c.px(self.Y(v))), fill=col, width=c.px(8))
        return out

    def moving(self, t, lay, hero):
        c, d, v = self.ctx, ImageDraw.Draw(lay), self.level(t)
        for lo, hi, col, at in ((70, 100, (249, 180, 180), self.ob), (0, 30, (167, 227, 188), self.os)):
            a = ramp(t, at, None, c.fps)
            if a > 0:
                d.rounded_rectangle((c.px(196), c.px(self.Y(hi) + 6), c.px(384), c.px(self.Y(lo) - 6)), c.px(22), fill=col + (round(255 * a),))
        y = self.Y(v)
        d.rounded_rectangle((c.px(205), c.px(y - 9), c.px(375), c.px(y + 9)), c.px(9), fill=PURPLE + (255,))
        d.polygon([(c.px(398), c.px(y)), (c.px(450), c.px(y - 34)), (c.px(450), c.px(y + 34))], fill=PURPLE + (255,))
        return []

    def roi(self):
        return (0, self.ctx.px(300), self.ctx.W, self.ctx.px(1460))


class Guess(Board):
    HERO = "dice"
    PTS = ((-150, 70), (-70, 30), (-20, 55), (60, -60), (130, -110))

    def layout(self):
        p, c = self.p, self.ctx
        first, second = p["rule"].split(" ไม่ถึง ")
        self.guess = self.at("#guess")
        self.items = [("dice", self.when("แล้วลองสุ่ม"), lambda l: [
            self.R(l, 72, 920, 1008, 1270, BLUE, PALE_BLUE), self.pic(l, "dice.png", 230, 210, 980), self.T(l, 650, 1090, first, 40, INK, "medium")]),
            ("rule", self.at("#rule"), lambda l: [self.T(l, 650, 1185, "ไม่ถึง " + second, 92, INK, "extrabold")]),
            ("rule_title", self.when("เราถึงนับว่าผ่าน"), lambda l: [self.pill(l, 650, 1000, p["rule_title"], BLUE, 42)]),
            ("title", self.guess, lambda l: [self.T(l, 540, 210, p["title"], 84, INK, "extrabold")])]

    CARDS = ((292, "a", RED, PALE_RED, 1), (788, "b", GREEN, PALE_GREEN, -1))

    def draw_static(self, img):
        c, out = self.ctx, []
        for x, k, col, fill, _ in self.CARDS:
            self.R(img, x - 222, 330, x + 222, 840, col, fill)
            a, b = self.p[k].split(" แล้ว")
            out += [self.T(img, x, 690, a, 68, col, "extrabold"), self.T(img, x, 775, "แล้ว" + b, 52, INK, "medium")]
            ImageDraw.Draw(img).line((c.px(x - 150), c.px(490), c.px(x + 150), c.px(490)), fill=col, width=c.px(6))
        return out + [self.note(img, 1355)]

    def moving(self, t, lay, hero):
        c, d = self.ctx, ImageDraw.Draw(lay)
        for i, (x, _, col, _, up) in enumerate(self.CARDS):
            start = 0.3 if i == 0 else self.when("ดูทุกครั้ง")
            k = min(1.0, max(0.0, (t - start) / 1.8)) * (len(self.PTS) - 1)
            pts = [(x + a, 490 + up * b) for a, b in self.PTS]
            shown = pts[:int(k) + 1]
            if int(k) < len(pts) - 1:
                (ax, ay), (bx, by) = pts[int(k)], pts[int(k) + 1]
                shown = shown + [(ax + (bx - ax) * (k % 1), ay + (by - ay) * (k % 1))]
            xy = [(c.px(a), c.px(b)) for a, b in shown]
            if len(xy) > 1:
                d.line(xy, fill=PURPLE + (255,), width=c.px(12), joint="curve")
            draw.dot(lay, xy[-1], c.px(18), PURPLE)
            if t > self.guess and int((t - self.guess) / 0.8) % 2 == i:      # the two cards take turns while the viewer guesses
                d.rounded_rectangle((c.px(x - 222), c.px(330), c.px(x + 222), c.px(840)), c.px(28), outline=col + (255,), width=c.px(16))
        return []

    def roi(self):
        return (0, self.ctx.px(120), self.ctx.W, self.ctx.px(1300))


class Bars(Board):
    """Two bars on one scale (the same scale in both scenes that use it), then the verdict."""
    FULL, TOP = 1.25, 440

    def layout(self):
        p = self.p
        self.col1 = {"warn": BLUE, "do": GREEN}[p["tone"]]
        self.luck = "luck" in p
        self.base = 830 if self.luck else 940
        self.HERO = "other" if self.luck else "verdict"
        self.t_b = self.at("#b")
        if self.luck:
            verdict = ("verdict", self.at("#no"), lambda l: [self.pill(l, 540, 1222, p["verdict"], AMBER, 40)])
            self.t_v = self.when("ก็มีราว")
            self.items = [("luck", self.at("#v"), self._luck), verdict,
                          ("other", self.at("#long"), lambda l: [self.R(l, 72, 1290, 1008, 1385, AMBER, PALE_AMBER, 5), self.T(l, 540, 1337, p["other"], 38)]),
                          ("value", self.t_v + 1.0, lambda l: [self.T(l, self.X(18), 1151, p["value"], 44, AMBER, "extrabold")])]
        else:
            self.items = [("verdict", self.when("ขายไปก็"), lambda l: [self.pill(l, 540, 1200, p["verdict"], RED, 84)])]

    @staticmethod
    def X(v):
        return 140 + 800 * v / 25

    def _luck(self, l):
        self.R(l, 140, 1053, 940, 1097, LINE, LINE, 1, 22)
        return [self.T(l, 540, 995, self.p["luck"], 50), self.T(l, self.X(5), 1151, self.p["mark"], 38, RED)]

    def draw_static(self, img):
        p, c = self.p, self.ctx
        ImageDraw.Draw(img).line((c.px(120), c.px(self.base), c.px(960), c.px(self.base)), fill=INK, width=c.px(6))
        return [self.T(img, 540, 190, p["title"], 84, INK, "extrabold"), self.T(img, 540, 290, p["count"], 42, SUB, "medium"),
                self.T(img, 320, self.base + 52, p["a_label"], 48, SUB, "medium"), self.T(img, 760, self.base + 52, p["b_label"], 48, SUB, "medium"),
                self.note(img, 1430 if self.luck else 1395)]

    def moving(self, t, lay, hero):
        c, d, out = self.ctx, ImageDraw.Draw(lay), []
        for x, k, col, at in ((320, "a", self.col1, self.at("#a")), (760, "b", GREY, self.t_b)):
            g = ease_out((t - at) / 1.1) if t > at else 0
            if g <= 0:
                continue
            h = max(8, self.TOP * float(self.p[k].strip("+%")) / self.FULL * g)
            box = (c.px(x - 150), c.px(self.base - h), c.px(x + 150), c.px(self.base - 3))
            u = ramp(t, self.when("เลยยังสรุป"), None, c.fps) if self.luck and k == "a" else 0      # no verdict yet: the bar turns pale
            d.rectangle(box, fill=tuple(round(v + (235 - v) * 0.7 * u) for v in col) + (255,), outline=col + (255,), width=c.px(8))
            out.append(self.T(lay, x, self.base - h - 58, f"+{float(self.p[k].strip('+%')) * g:.2f}%", 82, INK, "extrabold", id=k))
        return out

    def render(self, t, hero=True):
        lay, boxes = super().render(t, hero)
        if self.luck and t > self.at("#v"):                               # track, fill and pass mark in that order
            c, d = self.ctx, ImageDraw.Draw(lay)
            v = 18 * ease_out((t - self.t_v) / 1.4) if t > self.t_v else 0
            if v:
                d.rounded_rectangle((c.px(140), c.px(1053), c.px(max(self.X(v), 184)), c.px(1097)), c.px(22), fill=AMBER + (255,))
            d.line((c.px(self.X(5)), c.px(1029), c.px(self.X(5)), c.px(1121)), fill=RED + (round(255 * ramp(t, self.at("#v"), None, c.fps)),), width=c.px(8))
            k = ramp(t, self.when("แต่เราลองเพิ่ม"), None, c.fps)             # the warning closes round the late test
            if k > 0 and hero:
                d.rounded_rectangle((c.px(72), c.px(1290), c.px(1008), c.px(1385)), c.px(28), outline=RED + (round(255 * k),), width=c.px(12))
        elif not self.luck:
            c, d = self.ctx, ImageDraw.Draw(lay)
            top = self.base - self.TOP * float(self.p["b"].strip("+%")) / self.FULL
            a = ramp(t, self.at("#v"), None, c.fps)
            if a > 0:                                                        # the level of ordinary days, drawn across both bars
                d.rectangle((c.px(120), c.px(top - 5), c.px(120 + 840 * a), c.px(top + 5)), fill=RED + (255,))
            k = ease_out((t - self.when("เพราะโดยเฉลี่ย")) / 1.8)
            if k > 0:                                                        # the price still rises after the signal
                y = self.base - 40 - 170 * k
                if y + 40 < self.base - 34:
                    d.rectangle((c.px(302), c.px(y + 40), c.px(338), c.px(self.base - 30)), fill=(255, 255, 255, 255))
                d.polygon([(c.px(320), c.px(y)), (c.px(262), c.px(y + 62)), (c.px(378), c.px(y + 62))], fill=(255, 255, 255, 255))
        return lay, boxes

    def roi(self):
        return (0, self.ctx.px(330), self.ctx.W, self.ctx.px(1400))


class Grid(Board):
    HERO = "luck"

    def layout(self):
        p = self.p
        r, k = p["passed"][0]
        x, y = (560, 850)[k], 380 + r * 106
        self.items = [("pass", self.at("#one"), lambda l: [self.R(l, x - 146, y - 50, x + 146, y + 50, GREEN, GREEN, 2, 22), self.T(l, x, y, p["pass_word"], 50, (255, 255, 255))]),
                      ("luck", self.when("ก็บังเอิญ"), lambda l: [self.R(l, 72, 1225, 1008, 1365, AMBER, PALE_AMBER), self.T(l, 540, 1295, p["luck"], 48)])]
        self.t0, self.t1 = 0.4, self.at("#one") - 0.3

    def draw_static(self, img):
        p = self.p
        out = [self.T(img, 540, 180, p["title"], 80, INK, "extrabold"), self.T(img, 560, 290, p["cols"][0], 42, RED), self.T(img, 850, 290, p["cols"][1], 42, GREEN)]
        for i, q in enumerate(p["rows"]):
            y = 380 + i * 106
            out += [self.T(img, 80, y - 14, q["name"], 42, a="l"), self.T(img, 80, y + 31, q["since"], 28, SUB, "medium", "l", id=f"since{i}")]
        return out + [self.note(img, 1410)]

    def moving(self, t, lay, hero):
        d, c = ImageDraw.Draw(lay), self.ctx
        for n in range(16):
            a = ramp(t, self.t0 + (self.t1 - self.t0) * n / 16, None, c.fps)
            if a > 0:
                x, y, k = (560, 850)[n % 2], 380 + n // 2 * 106, round(255 * a)
                d.rounded_rectangle((c.px(x - 130), c.px(y - 42), c.px(x + 130), c.px(y + 42)), c.px(18), fill=(203, 213, 225, k))
                d.line((c.px(x - 20), c.px(y), c.px(x + 20), c.px(y)), fill=SUB + (k,), width=c.px(6))
                t0, t1 = self.at("#luck"), self.when("ก็บังเอิญ")
                if t >= t0 + (t1 - t0) * n / 16:                             # count the tries again, one by one
                    d.rounded_rectangle((c.px(x - 130), c.px(y - 42), c.px(x + 130), c.px(y + 42)), c.px(18), outline=AMBER + (255,), width=c.px(8))
        return []


class CanSay(Board):
    HERO = "can"

    def layout(self):
        p = self.p
        self.items = [("cannot", self.when("ไม่ได้แปลว่า") * 0.5, lambda l: [
            self.R(l, 90, 230, 990, 600, GREY, rgb("#F1F5F9")), self.T(l, 540, 330, p["cannot"], 54, SUB, "medium"), self.T(l, 540, 460, p["cannot_item"], 96, SUB, "extrabold")]),
            ("can", self.at("#can"), lambda l: [
                self.R(l, 90, 700, 990, 1330, BLUE, PALE_BLUE, 10), self.T(l, 540, 830, p["can"], 84, INK, "extrabold")]),
            ("item", self.when("ยังไม่ใช่"), lambda l: [self.T(l, 540, 1010, p["can_item"], 118, BLUE, "extrabold")])]
