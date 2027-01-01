"""Custom scene of ep08: CanSay with every line on its own word, and one small line under it for what was tried afterwards."""
from codecraft.scenes.board import MID, SMALL, Board, rows


class CanSayMore(Board):
    """`cannot`, `can`: {title, at, lines: [{text, at, small?}]} · `more`: {text, at}, the small line under the two boxes."""
    HERO = "can"

    def plan(self):
        c, p = self.ctx, self.p
        a, b, line = rows(self.area, [c.px(430), None, c.px(170)], c.px(36))
        for key, r, colour, tint, border in (("cannot", a, self.col("text2"), 0.06, 6), ("can", b, self.tone("accent"), 0.12, 10)):
            part, pad = p[key], c.px(40)
            head, (x0, y0, x1, y1) = rows((r[0] + pad, r[1] + c.px(26), r[2] - pad, r[3] - c.px(26)), [c.px(96), None], c.px(10))
            n = len(part["lines"])
            self.later(key, self.at(part["at"]), self.panel(r, colour, tint, border, id=key), self.words(f"{key}.title", part["title"], head, (60, 54, 48), self.col("text2"), "medium"))
            for i, one in enumerate(part["lines"]):
                rect = (x0, y0 + (y1 - y0) * i // n, x1, y0 + (y1 - y0) * (i + 1) // n)
                self.later(f"{key}{i}", self.at(one["at"]), self.words(f"{key}.lines[{i}].text", one["text"], rect, SMALL if one.get("small") else MID[2:],
                                                                                      self.col("text2") if key == "cannot" else None, "medium" if one.get("small") else "extrabold"))
        self.later("more", self.at(p["more"]["at"]), self.words("more.text", p["more"]["text"], line, (34, 32, 30, 28), self.col("text2"), "medium"))
