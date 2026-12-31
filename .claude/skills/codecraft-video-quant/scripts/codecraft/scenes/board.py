"""The base of the scenes that test a belief: blocks that fade in on their cue and stay.

Words are sized to their box, so new copy needs no new code. Works in portrait and landscape."""
from __future__ import annotations

from PIL import ImageDraw

from ..drawing import draw, lively, text
from ..drawing.core import Box
from ..drawing.theme import tone
from ..episode import takes, timeline as T
from ..episode.shape import TEXT, TIME
from .base import art_image, Scene, source_label_text

BIG, MID, SMALL = (210, 190, 170, 150, 132, 116, 100, 88, 76, 66, 58, 50, 44), (92, 84, 76, 68, 60, 54, 48, 42, 38, 34), (52, 48, 44, 40, 36, 32, 28)
NOTE = (30, 27, 24)
MASCOT = "art:owl-"
THEN = {"text!": TEXT, "at!": TIME}                                    # a second line, when the voice gets there
CALLOUT = {"text!": TEXT, "tone": TEXT, "at": TIME, "then": THEN}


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
        self.parts, self.blocks, self.figures, self.tilts = [], [], [], {}
        self.plan()

    def plan(self):
        raise NotImplementedError

    def fixed(self, *painters):
        self.parts += painters

    def later(self, key: str, at: float, *painters, how: str = "pop"):
        """A block that appears at `at` and stays; `how` it arrives in the lively look: pop, stamp or drop."""
        self.blocks.append((key, at, painters, how))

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

    def figure(self, name: str, rect):
        """The scene's picture, there from the first frame. In the lively look it is a sticker, and the mascot moves with the voice."""
        if not self.lively:
            return self.fixed(self.picture(name, rect))
        pic = art_image(self, "picture", name, rect[2] - rect[0], rect[3] - rect[1])
        img, pad = lively.sticker(pic, self.ctx)
        loud = takes.loudness(self.ctx.ep_dir, self.id, self.ctx.fps) if name.startswith(MASCOT) else None
        self.figures.append((img, pad, (rect[0] + rect[2] - pic.width) // 2, rect[3] - pic.height, loud))

    def _figures(self, lay, t: float) -> list[Box]:
        boxes = []
        for img, pad, x, y, loud in self.figures:
            w = h = 1.0
            if loud is not None:
                i = round((t - T.LEAD_IN) * self.ctx.fps)
                w, h = lively.sway(t, loud[i] if 0 <= i < len(loud) else 0.0)
            foot = y + img.height - 2 * pad                      # the outline and the shadow go below it
            new, nx, _ = lively.sized(img, x - pad, y - pad, w, h, foot=True)
            ny = foot + round(pad * h) - new.height
            lively.put(lay, new, nx, ny)
            boxes.append(Box("picture", "shape", nx + round(pad * w), ny + round(pad * h), nx + new.width - round(pad * w), foot))
        return boxes

    def label(self, prop: str, s, rect, sizes, colour_name: str | None, wish: float = 2.0):
        """Words with a meaning: in their colour, and in the lively look on a tilted label of that colour."""
        if not (self.lively and colour_name):
            return self.words(prop, s, rect, sizes, self.tone(colour_name), "extrabold")
        return self.tagged(prop, s, rect, sizes, self.tone(colour_name), wish, prop)

    def tagged(self, prop: str, s, rect, sizes, colour, wish: float, id: str):
        """A tilted label as large as `rect` allows. Where it is too low for any tilt, the label stands straight."""
        c, (w, h) = self.ctx, (rect[2] - rect[0], rect[3] - rect[1])
        room = w - c.px(2 * lively.PAD_X + 40), h - 2 * c.px(lively.PAD_Y)
        for size in sizes:
            try:
                px, lines = text.fit(str(s), *room, [c.px(size)], "bold")
            except text.TextOverflow:
                continue
            if (tilt := lively.tilt_that_fits(*lively.label_size(lines, px, c), h, wish)) == wish:
                break
        else:
            px, lines = self.fit(prop, str(s), *room, sizes)
            tilt = lively.tilt_that_fits(*lively.label_size(lines, px, c), h, wish)
        self.tilts[id] = tilt
        return lambda lay: [lively.tag(lay, ((rect[0] + rect[2]) // 2, (rect[1] + rect[3]) // 2), lines, px, colour, c, tilt, id)]

    def pill(self, prop: str, s, rect, colour, id: str):
        """Words on a solid rounded bar as wide as they need; in the lively look, a label."""
        if self.lively:
            return self.tagged(prop, s, rect, MID + (30, 28), colour, -1.5, id)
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
        boxes = self._figures(lay, t) + self.moving(lay, t, hero)
        for n, (key, at, painters, how) in enumerate(self.blocks):
            if hero or key != self.HERO:
                paint = lambda l, ps=painters: [b for p in ps for b in p(l)]
                boxes += self.arrive(lay, self.sprite((key, n), paint), t, at, how)
        return lay, boxes
