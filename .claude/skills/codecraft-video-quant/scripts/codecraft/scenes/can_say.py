"""CanSay: what the result does not mean, then what it does."""
from __future__ import annotations

from ..episode.shape import TEXT, TIME
from .board import BIG, MID, Board, cols, rows


class CanSay(Board):
    """What the result does not mean (grey), then what it does (lit)."""
    CLAIM = {"title!": TEXT, "text!": TEXT, "at": TIME, "text_at": TIME}
    PROPS = {"cannot": CLAIM, "can": {**CLAIM, "tone": TEXT}}
    REQUIRED = ("cannot", "can")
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
