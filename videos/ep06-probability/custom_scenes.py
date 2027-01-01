"""Custom scenes of ep06: Coins, tossed coins that show หัว or ก้อย; and Trades (at the end), a few trades one by one, gains up and losses down.

No toolkit template draws a series of separate tries (heads, heads, tails, not yet known): HundredPeople lights a number of
people, FlowDiagram joins steps. This topic is about single tosses and long runs of them, so the coin is the picture.

    "template": "custom:Coins"
    "props": {
      "title": "...",
      "count": {"text": "...", "at": "#game"},                            small line under the title
      "pair": [{"face": "หัว", "text": "+120 บาท", "at": "#win"},          two large coins side by side, each with its words under it
               {"face": "ก้อย", "text": "-100 บาท", "at": "#lose"}],
      "flip": {"at": "#toss"},                                            the pair turns over once
      "turns": {"at": "#play", "until": "#heads"},                        a frame moves between the two: it can be either. After `until`
                                                                          (optional) it stays on the first
      "rows": [{"text": "...", "at": "#tail", "tone": "risk",             the words above a row of coins
                "faces": "หัว หัว ก้อย ?", "wrap": 10, "from": 0.3, "to": "#tail"},
               {"data": {"file": "data/tosses.csv", "y": "heads", "n": 100}, "wrap": 10, "from": 0.3, "to": "#half"}],
      "say": {...}, "verdict": {...},                                     as in HundredPeople
      "source_label": {...}
    }

A face is หัว (the `do` colour: in this game heads wins), ก้อย (`risk`), `?` (not known yet: grey, it keeps turning over) or `-` (a toss
that never comes: an empty ring). `data` takes the first `n` rows of a column of 1 (heads) and 0 (tails). The coins of a row land one by one
between `from` and `to`.
"""
import csv
from math import cos, pi

from PIL import Image, ImageDraw

from codecraft.drawing import chart_kit, draw, text
from codecraft.drawing.core import Box
from codecraft.drawing.theme import ease_out, ramp
from codecraft.scenes import SceneError
from codecraft.scenes.board import BIG, MID, SMALL, Board, cols, rows

HEADS, TAILS, UNKNOWN, NEVER = "หัว", "ก้อย", "?", "-"
LARGEST = 176           # px: a coin in a row is never larger than this
LAND, FLIP = 0.3, 0.8   # seconds a coin takes to land, and to turn over
REST = 0.8              # seconds an unknown coin lies still between two turns


class Coins(Board):
    """Two large coins to choose between, or rows of tossed coins."""
    HERO = "coins"

    def plan(self):
        c, p = self.ctx, self.p
        count, say, verdict, label = p.get("count"), p.get("say"), p.get("verdict"), p.get("source_label")
        if bool(p.get("pair")) == bool(p.get("rows")):
            raise SceneError(f"[{self.id}] props: give either `pair` or `rows`")
        head, main, foot = rows(self.area, [c.px(210), None, c.px(80) if label else 0], c.px(22))
        title, small = rows(head, [None, c.px(60)], c.px(6))
        self.fixed(self.words("title", p["title"], title, MID, weight="extrabold"))
        if count:
            paint = self.words("count.text", count["text"], small, SMALL, self.col("text2"), "medium")
            self.later("count", self.at(count["at"]), paint) if "at" in count else self.fixed(paint)
        if label:
            self.fixed(self.note(foot))
        body, a, b = rows(main, [None, c.px(190 if say and say.get("then") else 120) if say else 0, c.px(130) if verdict else 0], c.px(24))
        if say:
            self.said("say", say, (a[0] + c.px(24), a[1] + c.px(8), a[2] - c.px(24), a[3] - c.px(8)), MID, self.at(say.get("at"), self.dur * 0.6),
                      self.panel(a, self.tone(say.get("tone")), id="say"))
        if verdict:
            self.later("verdict", self.at(verdict.get("at"), self.dur * 0.75),
                       self.pill("verdict.text", verdict["text"], b, self.tone(verdict.get("tone"), "warn"), "verdict"), how="stamp")
        self.body, self.coins, self.pair = body, [], []          # a coin: (face, x, y, size, when it lands)
        self.plan_pair(p["pair"]) if p.get("pair") else self.plan_rows(p["rows"])

    def plan_pair(self, pair):
        c = self.ctx
        if len(pair) != 2:
            raise SceneError(f"[{self.id}] props.pair: needs exactly 2 coins, found {len(pair)}")
        self.flip = self.at(self.p["flip"]["at"]) if self.p.get("flip") else None
        turns = self.p.get("turns")
        self.turns = (self.at(turns["at"]), self.at(turns.get("until"), "end")) if turns else None
        for i, (one, side) in enumerate(zip(pair, cols(self.body, 0.5, c.px(40)))):
            size = min(round((side[2] - side[0]) * 0.86), round((side[3] - side[1]) * 0.55))
            top = side[1] + ((side[3] - side[1]) - size - c.px(200)) // 2
            self.coins.append((self.known(one["face"], f"pair[{i}].face"), (side[0] + side[2] - size) // 2, top, size, None))
            under = (side[0] + c.px(28), top + size + c.px(20), side[2] - c.px(28), top + size + c.px(180))
            self.later(f"pair{i}", self.at(one.get("at"), 0.3), self.words(f"pair[{i}].text", one["text"], under, BIG, self.face_colour(one["face"]), "extrabold"))
            self.pair.append((side[0], top - c.px(36), side[2], under[3] + c.px(16)))

    def plan_rows(self, specs):
        c, (x0, y0, x1, y1) = self.ctx, self.body
        head, gap, plans = c.px(84), c.px(30), []
        for i, spec in enumerate(specs):
            faces = self.from_data(i, spec["data"]) if spec.get("data") else [self.known(f, f"rows[{i}].faces") for f in str(spec.get("faces", "")).split()]
            if not faces:
                raise SceneError(f"[{self.id}] props.rows[{i}]: needs `faces` or `data`")
            wide = min(len(faces), int(spec.get("wrap", len(faces))))
            plans.append((spec, faces, wide, -(-len(faces) // wide), min((x1 - x0) // wide, c.px(LARGEST))))
        room = (y1 - y0) - gap * (len(plans) - 1) - sum(head for spec, *_ in plans if spec.get("text"))
        shrink = min(1.0, room / sum(lines * cell for *_, lines, cell in plans))
        y = y0 + max(0, round(room - shrink * sum(lines * cell for *_, lines, cell in plans))) // 2
        for i, (spec, faces, wide, lines, cell) in enumerate(plans):
            cell = int(cell * shrink)
            start, stop = self.at(spec.get("from"), 0.3), self.at(spec.get("to"), 0.3 + 0.3 * len(faces))
            if spec.get("text"):
                self.later(f"row{i}", self.at(spec.get("at"), start), self.words(f"rows[{i}].text", spec["text"], (x0, y, x1, y + head - c.px(12)), MID[2:],
                                                                                self.tone(spec["tone"]) if spec.get("tone") else None))
                y += head
            left = (x0 + x1 - wide * cell) // 2
            for k, face in enumerate(faces):
                at = start + max(0.0, stop - start - LAND) * k / max(1, len(faces) - 1)
                self.coins.append((face, left + k % wide * cell, y + k // wide * cell, cell, at))
            y += lines * cell + gap

    def known(self, face: str, prop: str) -> str:
        if face not in (HEADS, TAILS, UNKNOWN, NEVER):
            raise SceneError(f"[{self.id}] props.{prop}: {face!r} is not a face; choose one of: {HEADS}, {TAILS}, {UNKNOWN}, {NEVER}")
        return face

    def from_data(self, i: int, spec: dict) -> list[str]:
        path = self.ctx.ep_dir / str(spec.get("file", ""))
        if not path.is_file():
            raise SceneError(f"[{self.id}] props.rows[{i}].data.file: {spec.get('file')} not found in the episode folder")
        with path.open(newline="", encoding="utf-8-sig") as f:
            found = [row.get(spec.get("y")) for row in csv.DictReader(f)][:int(spec.get("n", 100))]
        if not found or set(found) - {"0", "1"}:
            raise SceneError(f"[{self.id}] props.rows[{i}].data: column {spec.get('y')!r} must hold 1 (heads) and 0 (tails)")
        return [HEADS if v == "1" else TAILS for v in found]

    # ---- one coin ----
    def face_colour(self, face: str):
        return {HEADS: self.tone("do"), TAILS: self.tone("risk")}.get(face, self.col("text2"))

    def coin(self, face: str, size: int) -> tuple[Image.Image, Box | None]:
        """The coin seen from the front, in a square of `size`, and the box of the word on it."""
        def paint():
            n, colour, light = size * 3, self.face_colour(face), self.col("card")
            big = Image.new("RGBA", (n, n), colour + (0,))
            d, m = ImageDraw.Draw(big), n * 0.05
            if face == NEVER:
                d.ellipse((m * 2, m * 2, n - m * 2, n - m * 2), outline=colour + (110,), width=round(n * 0.03))
                return big.resize((size, size), Image.LANCZOS), None
            d.ellipse((m, m, n - m, n - m), fill=colour + (255,))
            d.ellipse((m * 2.4, m * 2.4, n - m * 2.4, n - m * 2.4), outline=draw.tint(colour, light, 0.55) + (255,), width=max(1, round(n * 0.018)))
            img = big.resize((size, size), Image.LANCZOS)
            px = next((v for v in range(round(size * 0.6), 5, -1) if text.measure(face, v, "extrabold")[0] <= size * (0.62 if size > self.ctx.px(200) else 0.72)
                       and v <= size * 0.42), 6)
            box = text.draw_text(img, (size // 2, round(size / 2 - px * 0.82)), face, px, light + (255,), "extrabold", anchor="ma", box_id=face)
            return img, box
        if (face, size) not in self._sprites:
            self._sprites[face, size] = paint()
        return self._sprites[face, size]

    def put(self, lay, face, x, y, size, alpha: float = 1.0, turn: float = 0.0) -> list[Box]:
        """A coin at (x, y); `turn` half turns away from facing the viewer."""
        img, word = self.coin(face, size)
        wide = max(0.06, abs(cos(pi * turn)))
        if wide < 0.995:
            img = img.resize((max(1, round(size * wide)), size), Image.BILINEAR)
        lay.alpha_composite(draw.fade(img, alpha), (x + (size - img.width) // 2, y))
        return [Box(f"coin {word.id}", "text", x + word.x0, y + word.y0, x + word.x1, y + word.y1, word.font_px)] if word and wide > 0.9 else []

    def moving(self, lay, t, hero):
        c, boxes = self.ctx, []
        if self.pair and self.turns and t > self.turns[0]:
            i = int((t - self.turns[0]) / 0.8) % 2 if t < self.turns[1] else 0
            colour = self.face_colour(self.coins[i][0])
            ImageDraw.Draw(lay).rounded_rectangle(self.pair[i], c.px(28), fill=draw.tint(self.col("bg"), colour, 0.10) + (255,), outline=colour + (255,), width=c.px(10))
        if not hero:
            return boxes
        for face, x, y, size, at in self.coins:
            if at is None:                                          # one of the pair: there from the first frame
                u = (t - self.flip) / FLIP if self.flip is not None else 0
                boxes += self.put(lay, face, x, y, size, turn=2 * u if 0 < u < 1 else 0)
            elif (seen := ramp(t, at, None, c.fps)) > 0.02:
                turn = max(0.0, 1 - (t - at) / LAND)
                if face == UNKNOWN and turn == 0:                   # counted from the scene's end, so that it ends lying still
                    left = (self.dur - t) % (REST + FLIP)
                    turn = (left - REST) / FLIP if left > REST else 0
                boxes += self.put(lay, face, x, y, size, seen, turn)
        return boxes

    def roi(self):
        return self._pad(self.body, self.ctx.px(20))


class Trades(Board):
    """A few trades, one after another: a gain goes up from the zero line in the `do` colour, a loss down in `risk`, all on one scale.

    ChartReveal's `bars` draws every bar in one colour and no zero line, so a loss is not told from a gain.

        "template": "custom:Trades"
        "props": {
          "title": "...", "count": "...",
          "data": {"file": "data/often.csv", "x": "trade", "y": "baht"},      one row a trade
          "fill": {"from": 0.3, "to": "#win"},                                they come one by one in this window
          "win": {"text": "ชนะทีได้ 2 บาท", "at": "#win"}, "lose": {"text": "แพ้ทีเสีย 20 บาท", "at": "#lose"},
          "source_label": {...}
        }
    """
    HERO = "trades"
    GROW = 0.35         # seconds a bar takes to reach its length

    def plan(self):
        c, p = self.ctx, self.p
        try:
            _, self.values = chart_kit.load_series(p.get("data") or {}, c.ep_dir)
        except (chart_kit.ChartDataError, KeyError, OSError) as e:
            raise SceneError(f"[{self.id}] props.data: {e}")
        head, chart, told, note = rows(self.area, [c.px(210), None, c.px(130), c.px(80)], c.px(22))
        title, count = rows(head, [None, c.px(60)], c.px(6))
        self.fixed(self.words("title", p["title"], title, MID, weight="extrabold"), self.words("count", p.get("count", ""), count, SMALL, self.col("text2"), "medium"),
                   self.note(note))
        for key, tone_name, r in zip(("win", "lose"), ("do", "risk"), cols(told, 0.5, c.px(24))):
            if p.get(key):
                inner = (r[0] + c.px(20), r[1] + c.px(8), r[2] - c.px(20), r[3] - c.px(8))
                self.later(key, self.at(p[key].get("at"), self.dur * 0.6), self.panel(r, self.tone(tone_name), id=key),
                           self.words(f"{key}.text", p[key]["text"], inner, MID[2:], self.tone(tone_name)))
        room = c.px(64)                                             # for the number beyond each bar
        lo, hi = min(0.0, self.values.min()), max(0.0, self.values.max())
        top, bottom = chart[1] + room, chart[3] - room
        self.unit_px = (bottom - top) / ((hi - lo) or 1.0)
        self.zero, self.chart, self.slot = round(top + hi * self.unit_px), chart, (chart[2] - chart[0]) / len(self.values)
        fill = p.get("fill") or {}
        self.t0, self.t1 = self.at(fill.get("from"), 0.3), self.at(fill.get("to"), self.dur * 0.5)
        self.fixed(lambda lay: ImageDraw.Draw(lay).line((chart[0], self.zero, chart[2], self.zero), fill=self.col("text") + (255,), width=c.px(6)) or [])

    def moving(self, lay, t, hero):
        c, d, boxes = self.ctx, ImageDraw.Draw(lay), []
        for i, v in enumerate(self.values if hero else ()):
            at = self.t0 + max(0.0, self.t1 - self.t0 - self.GROW) * i / max(1, len(self.values) - 1)
            grown = ease_out((t - at) / self.GROW) if t > at else 0
            if grown <= 0:
                continue
            left, edge = self.chart[0] + i * self.slot, round(self.zero - v * self.unit_px * grown)
            colour = self.tone("do" if v >= 0 else "risk")
            d.rectangle((left + self.slot * 0.12, min(edge, self.zero), left + self.slot * 0.88, max(edge, self.zero)), fill=colour + (255,))
            boxes.append(text.draw_text(lay, (round(left + self.slot / 2), edge - c.px(56) if v >= 0 else edge + c.px(4)), f"{v:+g}", c.px(38), colour + (255,), "extrabold",
                                        anchor="ma", box_id=f"trade{i}"))
        return boxes

    def roi(self):
        return self._pad(self.chart, self.ctx.px(20))
