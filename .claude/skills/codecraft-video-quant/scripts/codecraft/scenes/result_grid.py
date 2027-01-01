"""ResultGrid: every market against every rule, passed or not."""
from __future__ import annotations

from PIL import ImageDraw

from ..drawing import draw, lively, text
from ..drawing.theme import ramp
from ..episode.shape import FLAG, TEXT, TIME
from .base import FALL, LABEL, label_problems
from .board import CALLOUT, MID, SMALL, Board, cols, rows


class ResultGrid(Board):
    """Every test that was run, one cell each: most stay grey, the few that passed light up, then what luck alone gives."""
    PROPS = {"title": TEXT, "columns": [{"title!": TEXT, "tone": TEXT}], "pass_word": TEXT, "pass_at": TIME, "recount_at": TIME,
             "rows": [{"name!": TEXT, "sub": TEXT, "results!": [FLAG]}], "fill": {"from": TIME, "to": TIME}, "luck": CALLOUT, "source_label": LABEL}
    REQUIRED = ("title", "columns", "rows", "source_label")

    @classmethod
    def problems(cls, props, ep_dir):
        yield from label_problems(props)
        columns = len(props.get("columns") or [])
        for i, row in enumerate(props.get("rows") or []):
            if len(row["results"]) != columns:
                yield f"props.rows[{i}].results", f"has {len(row['results'])} results for {columns} columns"

    def plan(self):
        c, p, P = self.ctx, self.p, self.portrait
        luck = p.get("luck")
        title, main, note = rows(self.area, [c.px(140 if P else 110), None, c.px(80 if P else 50)], c.px(20))
        self.fixed(self.words("title", p["title"], title, MID, weight="extrabold"), self.note(note))
        self.HERO, self.recount = "luck" if luck else "pass", None
        grid = main
        if luck:
            grid, box = rows(main, [None, c.px(150)], c.px(26)) if P else cols(main, 0.62, c.px(60))
            if not P:
                box = (box[0], box[1] + c.px(110), box[2], box[3] - c.px(110))
            pad, told = c.px(26), self.at(luck.get("at"), self.dur * 0.7)
            self.recount = self.at(p["recount_at"]) if "recount_at" in p else told
            self.said("luck", luck, (box[0] + pad, box[1] + pad // 2, box[2] - pad, box[3] - pad // 2), MID, told if "recount_at" in p else told + 0.6,
                      self.panel(box, self.tone(luck.get("tone"), "warn"), id="luck"))
        passed = self.plan_table(grid)
        fill = p.get("fill") or {}
        self.t0, self.t1 = self.at(fill.get("from"), 0.4), self.at(fill.get("to"), self.dur * 0.45)
        if passed:
            self.later("pass", self.at(p.get("pass_at"), self.t1 + 0.4), *passed, how="stamp")

    def plan_table(self, grid):
        """The names of the columns and the rows, and a place for every result. Returns the cells that passed."""
        c, p, P = self.ctx, self.p, self.portrait
        head, body = rows(grid, [c.px(66 if P else 54), None], c.px(8))
        n, wide = len(p["columns"]), 0.38 if P else 0.34
        x_of = lambda k: grid[0] + round((grid[2] - grid[0]) * (wide + (1 - wide) * k / n))
        for k, column in enumerate(p["columns"]):
            self.fixed(self.words(f"columns[{k}].title", column["title"], (x_of(k) + c.px(6), head[1], x_of(k + 1) - c.px(6), head[3]), SMALL,
                                  self.tone(column.get("tone"))))
        h, self.cells, passed = (body[3] - body[1]) / len(p["rows"]), [], []
        name_w = (x_of(0) - c.px(14) - grid[0]) * (1 if P or not any(r.get("sub") for r in p["rows"]) else 0.56) - c.px(16)
        one_size = [s for s in SMALL if all(text.measure(r["name"], c.px(s))[0] <= name_w for r in p["rows"])] or SMALL
        for i, row in enumerate(p["rows"]):
            y0, y1 = round(body[1] + i * h), round(body[1] + (i + 1) * h)
            name = (grid[0], y0, x_of(0) - c.px(14), y1)
            if row.get("sub"):                          # under the name where rows are tall, beside it where they are not
                name, sub = rows(name, [round(h * 0.58), None], 0) if P else cols(name, 0.56, c.px(16))
                self.fixed(self.words(f"rows[{i}].sub", row["sub"], sub, (30, 28, 26, 24), self.col("text2"), "medium", "l"))
            self.fixed(self.words(f"rows[{i}].name", row["name"], name, one_size, align="l"))
            for k, result in enumerate(row["results"]):
                if result is not None:
                    r = (x_of(k) + c.px(14), y0 + round(h * 0.1), x_of(k + 1) - c.px(14), y1 - round(h * 0.1))
                    self.cells.append(r)
                    if result:
                        passed.append(self.pass_cell(r, f"rows[{i}].results[{k}]"))
        return passed

    def pass_cell(self, r, prop):
        words = self.words(prop, self.p.get("pass_word", "ผ่าน"), r, SMALL, self.col("bg"), id=prop)
        green = self.tone("do")
        return lambda lay: ImageDraw.Draw(lay).rounded_rectangle(r, self.ctx.px(18), fill=green + (255,)) or words(lay)

    def moving(self, lay, t, hero):
        c, d, n = self.ctx, ImageDraw.Draw(lay), len(self.cells)
        base, dash = draw.tint(self.col("grid"), self.col("text2"), 0.18), self.col("text2")
        for i, r in enumerate(self.cells):
            at = self.t0 + (self.t1 - self.t0) * i / n
            a = ramp(t, at, None, c.fps)
            if a <= 0:
                continue
            if self.lively:                             # it falls into its place in the table
                fall, a = lively.drop(t, at, c.fps)
                r = (r[0], r[1] - round(fall * c.px(FALL)), r[2], r[3] - round(fall * c.px(FALL)))
            k, cx, cy = round(255 * a), (r[0] + r[2]) // 2, (r[1] + r[3]) // 2
            d.rounded_rectangle(r, c.px(18), fill=base + (k,))
            d.line((cx - c.px(20), cy, cx + c.px(20), cy), fill=dash + (k,), width=c.px(6))
            if self.recount is not None and t >= self.recount + 1.8 * i / n:      # count the tries again, one by one
                m = c.px(4)
                d.rounded_rectangle((r[0] - m, r[1] - m, r[2] + m, r[3] + m), c.px(20), outline=self.tone("warn") + (255,), width=c.px(8))
        return []
