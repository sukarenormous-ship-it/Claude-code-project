"""LevelGauge: an indicator that moves between its high and low level."""
from __future__ import annotations

from PIL import ImageDraw

from ..drawing import draw
from ..drawing.theme import ramp
from ..episode.shape import NUMBER, TEXT, TIME
from .board import CALLOUT, MID, SMALL, Board, rows


class LevelGauge(Board):
    """A 0-100 indicator (RSI, Stochastic, MFI): the pointer climbs past the high level, falls below the low one, turns back."""
    LEVEL = {"level!": NUMBER, "name!": TEXT, "sub": TEXT, "tone": TEXT, "at": TIME}
    PROPS = {"title": TEXT, "high": LEVEL, "low": LEVEL, "belief": CALLOUT}
    REQUIRED = ("title", "high", "low")
    HERO = "high"

    @classmethod
    def problems(cls, props, ep_dir):
        if props.get("high") and props.get("low") and not 0 < props["low"]["level"] < props["high"]["level"] < 100:
            yield "props.low.level", f"levels must run 0 < low < high < 100, not {props['low']['level']:g} and {props['high']['level']:g}"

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
