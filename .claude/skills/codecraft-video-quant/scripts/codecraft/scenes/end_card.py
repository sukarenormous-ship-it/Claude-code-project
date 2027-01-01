"""EndCard: the rule to take home, and the question for the comments."""
from __future__ import annotations

from dataclasses import replace

from ..drawing import draw, text
from ..drawing.core import Box
from ..episode.shape import TEXT, TIME
from .base import art_image, Scene


class EndCard(Scene):
    """Title on frame 0, then the rule, the CTA, and the comment question, each on its word or in its turn."""
    PROPS = {"title_lines": [TEXT], "rule": TEXT, "cta": TEXT, "question": TEXT, "picture": TEXT, "rule_title": TEXT,
             "rule_at": TIME, "cta_at": TIME, "question_at": TIME}
    ADDS = {"rule_title": "Decision Rule"}
    REQUIRED = ("title_lines", "rule", "cta", "question")

    @classmethod
    def problems(cls, props, ep_dir):
        lines = props.get("title_lines")
        if lines and (not isinstance(lines, list) or len(lines) != 2):
            yield "props.title_lines", "must be exactly 2 lines"

    def layout(self):
        ctx, p = self.ctx, self.p
        x0, y0, x1, y1 = self.area
        w, h = x1 - x0, y1 - y0
        self.picture, (top, bottom), cta_at = None, (0.31, 0.70), 0.735
        if p.get("picture"):                     # portrait: between the CTA and the question; landscape: right third
            if ctx.H > ctx.W:
                (top, bottom), cta_at, room = (0.255, 0.465), 0.49, (x0, y0 + int(h * 0.565), x1, y0 + int(h * 0.915))
            else:
                room = (x1 - int(w * 0.28), y0 + int(h * 0.08), x1, y1)
                w = int(w * 0.68)
                x1 = x0 + w
            pic = art_image(self, "picture", p["picture"], room[2] - room[0], room[3] - room[1])
            x, y = (room[0] + room[2] - pic.width) // 2, room[3] - pic.height
            if self.lively:
                self.sticker(p["picture"], pic, x, y)
            else:
                self.picture = (pic, x, y)
        self.cx = (x0 + x1) // 2
        self.title = self.fit("title_lines", "\n".join(p.get("title_lines", [])), w, int(h * (0.23 if top < 0.3 else 0.28)),
                              (112, 98, 86, 74, 62), "extrabold")
        self.rule_rect = (x0, y0 + int(h * top), x1, y0 + int(h * bottom))
        pad = ctx.px(44)
        self.rule = self.fit("rule", str(p.get("rule", "")), w - 2 * pad,
                             (self.rule_rect[3] - self.rule_rect[1]) - ctx.px(100) - pad // 2, (96, 86, 76, 68, 62, 56, 50, 44, 38))
        self.rule_title = self.fit("rule_title", p.get("rule_title") or self.ADDS["rule_title"], w - 2 * pad, ctx.px(66), (40, 34, 30))
        self.cta = self.fit("cta", str(p.get("cta", "")), w, int(h * 0.12), (52, 46, 40, 34))
        self.question = self.fit("question", str(p.get("question", "")), w, int(h * 0.12), (46, 40, 36, 32), "medium")
        self.cta_y = y0 + int(h * cta_at)
        self.q_y = y1 - text.text_block_height(len(self.question[1]), self.question[0])
        # a long card spreads its parts out, and leaves the whole card up for the last 3 seconds
        first = self.at(p.get("rule_at"), self.dur * 0.15)
        last = self.at(p.get("question_at"), max(self.dur * 0.5, self.dur - 3.2))
        self.times = (first, self.at(p.get("cta_at"), max(self.dur * 0.35, (first + last) / 2)), last)

    def draw_static(self, img):
        px, lines = self.title
        boxes = [text.draw_text(img, (self.cx, self.area[1]), "\n".join(lines), px, self.col("text"), "extrabold",
                                anchor="ma", box_id="title")]
        if self.picture:
            pic, x, y = self.picture
            img.paste(pic, (x, y), pic)
            boxes.append(Box("picture", "shape", x, y, x + pic.width, y + pic.height))
        return boxes

    def render(self, t, hero=True):
        ctx = self.ctx
        lay = draw.layer(ctx)
        boxes, accent = self.draw_figures(lay, t), self.col("accent")
        def rule(l):
            r = self.rule_rect
            b = draw.card(l, r, ctx, border=accent, border_w=6, fill=draw.tint(self.col("card"), accent, 0.12))
            text.draw_text(l, (r[0] + ctx.px(44), r[1] + ctx.px(26)), "\n".join(self.rule_title[1]), self.rule_title[0],
                           accent + (255,), "bold", box_id="rule.label")
            px, lines = self.rule
            room = (r[3] - r[1]) - ctx.px(100) - ctx.px(22) - text.text_block_height(len(lines), px)
            tb = text.draw_text(l, (r[0] + ctx.px(44), r[1] + ctx.px(100) + max(0, room // 2)), "\n".join(lines), px,
                                self.col("text") + (255,), "bold", box_id="rule.text")
            return [replace(b, id="rule"), tb]
        def cta(l):
            px, lines = self.cta
            return [text.draw_text(l, (self.cx, self.cta_y), "\n".join(lines), px, accent + (255,), "bold",
                                   anchor="ma", box_id="cta")]
        def question(l):
            px, lines = self.question
            return [text.draw_text(l, (self.cx, self.q_y), "\n".join(lines), px, self.col("text2") + (255,),
                                   "medium", anchor="ma", box_id="question")]
        if hero:
            boxes += self.arrive(lay, self.sprite("rule", rule), t, self.times[0])
        boxes += self.arrive(lay, self.sprite("cta", cta), t, self.times[1])
        boxes += self.arrive(lay, self.sprite("question", question), t, self.times[2])
        return lay, boxes

    def roi(self):
        return self._pad((self.area[0], self.rule_rect[1], self.area[2], self.area[3]), self.ctx.px(24))
