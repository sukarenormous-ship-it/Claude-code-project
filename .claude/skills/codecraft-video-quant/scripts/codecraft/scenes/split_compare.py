"""SplitCompare: two columns side by side, revealed item by item."""
from __future__ import annotations

from dataclasses import replace

from ..drawing import diagram_kit, draw, text
from ..drawing.theme import ramp, tone
from ..episode.shape import TEXT, TIME
from .base import Scene, SceneError


class SplitCompare(Scene):
    """Two cards, DO and DON'T. Each side appears when the narration reaches it."""
    COLUMN = {"title": TEXT, "tone": TEXT, "items": [TEXT]}
    PROPS = {"left": COLUMN, "right": COLUMN, "reveal": [{"at!": TIME, "side!": TEXT, "items_at": [TIME]}]}
    REQUIRED = ("left", "right")

    ITEM_SIZES = (92, 84, 76, 70, 64, 58, 52, 46, 42, 38, 34, 30)
    HEAD = 150          # px reserved at the top of each card for its title
    LIT_TINT = 0.12     # share of the column's tone mixed into its card once it is lit

    @classmethod
    def problems(cls, props, ep_dir):
        for side in ("left", "right"):
            col = props.get(side) or {}
            for key in ("title", "tone", "items") if col else ():
                if not col.get(key):
                    yield f"props.{side}.{key}", "required"
        for i, r in enumerate(props.get("reveal") or []):
            if r["side"] not in ("left", "right"):
                yield f"props.reveal[{i}].side", f"{r['side']!r} is not a side; choose one of: left, right"
                continue
            items = (props.get(r["side"]) or {}).get("items") or []
            if r.get("items_at") and len(r["items_at"]) != len(items):
                yield f"props.reveal[{i}].items_at", f"has {len(r['items_at'])} times for {len(items)} items; give one time per item"

    def layout(self):
        ctx, p = self.ctx, self.p
        x0, y0, x1, y1 = self.area
        gap = ctx.px(44)
        if ctx.H > ctx.W:
            h = ((y1 - y0) - gap) // 2
            self.rects = {"left": (x0, y0, x1, y0 + h), "right": (x0, y0 + h + gap, x1, y1)}
        else:
            w = ((x1 - x0) - gap) // 2
            self.rects = {"left": (x0, y0, x0 + w, y1), "right": (x0 + w + gap, y0, x1, y1)}
        times = {r.get("side"): self.at(r.get("at"), 0.0) for r in (p.get("reveal") or [])}
        self.side_t = {"left": times.get("left", 0.3), "right": times.get("right", self.dur * 0.45)}
        own = {r.get("side"): r["items_at"] for r in (p.get("reveal") or []) if r.get("items_at")}
        self.item_t = {s: [self.at(a, 0.0) for a in own[s]] if s in own else
                       [self.side_t[s] + 0.35 + 0.3 * i for i in range(len((p.get(s) or {}).get("items") or []))]
                       for s in ("left", "right")}
        title_w = min(r[2] - r[0] for r in self.rects.values()) - 2 * ctx.px(40)
        self.title_px = min(self.fit(f"{s}.title", str((p.get(s) or {}).get("title", "")), title_w,
                                     text.text_block_height(1, ctx.px(76)), (76, 68, 60, 54, 48, 42))[0]
                            for s in ("left", "right"))
        for s in ("left", "right"):
            name = str((p.get(s) or {}).get("title", ""))
            if "\n" in name or text.measure(name, self.title_px, "extrabold")[0] > title_w:
                raise SceneError(f"[{self.id}] props.{s}.title: {name!r} must fit on one line; shorten it")
        for size in self.ITEM_SIZES:            # one size for both cards, so neither side shouts
            px, self.plan = ctx.px(size), {}
            try:
                for side in ("left", "right"):
                    self.plan[side] = (px, self._wrap_items(side, px))
                break
            except text.TextOverflow as e:
                err = e
        else:
            raise SceneError(f"[{self.id}] props.{side}.items: the list does not fit its card; "
                             f"use fewer or shorter items ({err})")

    def _wrap_items(self, side, px) -> list[list[str]]:
        ctx, (x0, y0, x1, y1) = self.ctx, self.rects[side]
        pad, items = ctx.px(40), [str(i) for i in (self.p.get(side) or {}).get("items", [])]
        wrapped = [text.wrap(i, px, (x1 - x0) - 2 * pad - ctx.px(50), "medium") for i in items]
        need = sum(text.text_block_height(len(w), px) for w in wrapped) + ctx.px(18) * max(0, len(items) - 1)
        room = (y1 - y0) - ctx.px(self.HEAD) - 2 * pad
        if need > room:
            raise text.TextOverflow(" / ".join(items), need, room)
        return wrapped

    def _card(self, side, lit: bool = False):
        ctx, col, r = self.ctx, self.p.get(side) or {}, self.rects[side]
        colour = tone(ctx.theme, col.get("tone", "accent"))
        def paint(lay):
            b = draw.card(lay, r, ctx, border=colour, border_w=6 if lit else 4,
                          fill=draw.tint(self.col("card"), colour, self.LIT_TINT) if lit else None)
            px = self.title_px
            tb = text.draw_text(lay, (r[0] + ctx.px(40), r[1] + ctx.px(24) + round((ctx.px(76) - px) * 0.75)), str(col.get("title", "")), px,
                                colour + (255,), "extrabold", box_id=f"{side}.title")
            return [replace(b, id=side), tb]
        return self.sprite(("card", side, lit), paint)

    def _item(self, side, i):
        ctx, col, r = self.ctx, self.p.get(side) or {}, self.rects[side]
        px, wrapped = self.plan[side]
        y = r[1] + ctx.px(self.HEAD) + ctx.px(20)
        for k in range(i):
            y += text.text_block_height(len(wrapped[k]), px) + ctx.px(18)
        colour = tone(ctx.theme, col.get("tone", "accent"))
        def paint(lay):
            draw.dot(lay, (r[0] + ctx.px(56), y + round(px * 0.78)), ctx.px(9), colour)
            return [text.draw_text(lay, (r[0] + ctx.px(90), y), "\n".join(wrapped[i]), px,
                                   self.col("text") + (255,), "medium", box_id=f"{side}.item{i}")]
        return self.sprite(("item", side, i), paint)

    def draw_static(self, img):
        # both cards are on screen from frame 0, dimmed; each lights up when the narration reaches it
        lay, boxes = draw.layer(self.ctx), []
        for side in ("left", "right"):
            boxes += self.place(lay, self._card(side), diagram_kit.INACTIVE_ALPHA)
        img.paste(draw.composite(img, lay))
        return boxes

    def roi(self):
        return self._pad(self.area, self.ctx.px(8))

    def render(self, t, hero=True):
        lay, boxes = draw.layer(self.ctx), []
        for side in ("left", "right"):
            st = self.side_t[side]
            if hero:                                # the column lights up when the narration reaches it
                self.place(lay, self._card(side, lit=True), ramp(t, st, None, self.ctx.fps))
                for i in range(len(self.plan[side][1])):
                    boxes += self.place(lay, self._item(side, i),
                                        ramp(t, self.item_t[side][i], None, self.ctx.fps), rise=True)
        return lay, boxes
