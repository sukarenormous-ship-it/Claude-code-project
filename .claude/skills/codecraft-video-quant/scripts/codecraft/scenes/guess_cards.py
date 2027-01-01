"""GuessCards: two answers for the viewer to choose from, and the rule for passing."""
from __future__ import annotations

from PIL import ImageDraw

from ..drawing import draw
from ..episode.shape import TEXT, TIME
from .base import LABEL, label_problems, picture_problems
from .board import MID, THEN, Board, cols, rows


class GuessCards(Board):
    """Two claims side by side, how a pass is decided, and a question that lets the viewer guess first."""
    PROPS = {"title": TEXT, "title_at": TIME, "source_label": LABEL, "cards": [{"title!": TEXT, "sub": TEXT, "tone": TEXT, "move": TEXT, "at": TIME}],
             "rule": {"title!": TEXT, "text!": TEXT, "picture": TEXT, "at": TIME, "title_at": TIME, "then": THEN}}
    REQUIRED = ("title", "cards")
    HERO = "rule"
    PATH = ((-0.36, 0.55), (-0.17, 0.15), (-0.05, 0.42), (0.14, -0.45), (0.33, -0.95))      # a price path, in shares of a card's width / curve height

    @classmethod
    def problems(cls, props, ep_dir):
        yield from picture_problems(ep_dir, "props.rule.picture", (props.get("rule") or {}).get("picture"))
        yield from label_problems(props)
        cards = props.get("cards") or []
        if cards and len(cards) != 2:
            yield "props.cards", f"needs exactly 2 cards, found {len(cards)}"
        for i, card in enumerate(cards):
            if card.get("move", "up") not in ("up", "down"):
                yield f"props.cards[{i}].move", f"{card['move']!r} is not a direction; choose one of: up, down"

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
