"""HundredPeople: a hundred people who went by luck, and how many of them did as well as the thing being tested."""
from __future__ import annotations

import random

from PIL import Image, ImageDraw

from ..drawing.theme import ramp
from ..episode.shape import NUMBER, TEXT, TIME
from .base import LABEL, label_problems
from .board import CALLOUT, MID, SMALL, Board, cols, rows

SIDE = 10                       # the crowd stands 10 by 10
ORDER = random.Random(7).sample(range(SIDE * SIDE), SIDE * SIDE)        # who lights up first: scattered, and the same in every frame
LIGHTING = 1.4                  # seconds from the first one lit to the last


class HundredPeople(Board):
    """A hundred people walk in; as many as the result says light up; then the pass mark and the verdict."""
    PROPS = {"title": TEXT, "count": TEXT, "fill": {"from": TIME, "to": TIME}, "say": CALLOUT, "verdict": CALLOUT, "source_label": LABEL,
             "lit": {"value!": NUMBER, "text!": TEXT, "tone": TEXT, "at": TIME}}
    REQUIRED = ("title",)
    HERO = "people"

    @classmethod
    def problems(cls, props, ep_dir):
        yield from label_problems(props)
        lit = props.get("lit")
        if not lit:
            return
        if lit["value"] not in range(SIDE * SIDE + 1):
            yield "props.lit.value", f"is {lit['value']}; it counts people out of 100, so a whole number from 0 to 100"
        if not props.get("source_label"):
            yield "props.source_label", "required with `lit`: say what the number comes from"

    def plan(self):
        c, p, P = self.ctx, self.p, self.portrait
        say, verdict, lit, note = p.get("say"), p.get("verdict"), p.get("lit"), p.get("source_label")
        head, main, foot = rows(self.area, [c.px(200 if P else 150), None, c.px(80 if P else 50) if note else 0], c.px(22))
        title, count = rows(head, [None, c.px(56 if P else 46)], c.px(6))
        self.fixed(self.words("title", p["title"], title, MID, weight="extrabold"),
                   self.words("count", p.get("count", ""), count, SMALL, self.col("text2"), "medium"))
        if note:
            self.fixed(self.note(foot))
        tall = [c.px(110) if lit else 0, c.px((190 if P else 170) if say and say.get("then") else 110) if say else 0, c.px(120) if verdict else 0]
        if P:
            crowd, a, b, e = rows(main, [None, *tall], c.px(24))
        else:
            crowd, side = cols(main, 0.5, c.px(70))
            free = max(0, (side[3] - side[1] - sum(tall)) // 2 - c.px(24))
            a, b, e = rows((side[0], side[1] + free, side[2], side[3]), tall, c.px(24))
        self.cell = min(crowd[2] - crowd[0], crowd[3] - crowd[1]) // SIDE
        x0, y0 = ((lo + hi - self.cell * SIDE) // 2 for lo, hi in ((crowd[0], crowd[2]), (crowd[1], crowd[3])))
        self.people = [(x0 + i % SIDE * self.cell, y0 + i // SIDE * self.cell) for i in range(SIDE * SIDE)]
        fill = p.get("fill") or {}
        self.t0, self.t1 = self.at(fill.get("from"), 0.2), self.at(fill.get("to"), 1.6)
        self.grey, self.lit_at = self.person(self.col("text2")), None
        if lit:
            colour = self.tone(lit.get("tone"), "warn")
            self.lit_at, self.coloured = self.at(lit.get("at"), self.dur * 0.4), self.person(colour)
            self.later("lit", self.lit_at + 0.3, self.words("lit.text", lit["text"], a, MID, colour, "extrabold"))
        if say:
            self.said("say", say, (b[0] + c.px(24), b[1] + c.px(8), b[2] - c.px(24), b[3] - c.px(8)), MID, self.at(say.get("at"), self.dur * 0.6),
                      self.panel(b, self.tone(say.get("tone")), id="say"))
        if verdict:
            self.later("verdict", self.at(verdict.get("at"), self.dur * 0.75),
                       self.pill("verdict.text", verdict["text"], e, self.tone(verdict.get("tone"), "warn"), "verdict"))

    def person(self, colour) -> Image.Image:
        """Head and shoulders, one cell big; drawn large and shrunk so the round edges are smooth."""
        n = self.cell * 4
        big = Image.new("RGBA", (n, n), colour + (0,))
        d = ImageDraw.Draw(big)
        d.ellipse((n * 0.34, n * 0.10, n * 0.66, n * 0.42), fill=colour + (255,))
        d.rounded_rectangle((n * 0.20, n * 0.48, n * 0.80, n * 0.90), n * 0.17, fill=colour + (255,))
        return big.resize((self.cell, self.cell), Image.LANCZOS)

    def lit(self, t: float) -> set[int]:
        """The people lit at time t."""
        if self.lit_at is None or t <= self.lit_at:
            return set()
        value = self.p["lit"]["value"]
        return set(ORDER[:min(value, int(value * (t - self.lit_at) / LIGHTING) + 1)])

    def moving(self, lay, t, hero):
        if not hero:
            return []
        lit, step = self.lit(t), (self.t1 - self.t0) / (SIDE * SIDE)
        for i, xy in enumerate(self.people):
            if ramp(t, self.t0 + i * step, None, self.ctx.fps) > 0.02:
                lay.alpha_composite(self.coloured if i in lit else self.grey, xy)
        return []
