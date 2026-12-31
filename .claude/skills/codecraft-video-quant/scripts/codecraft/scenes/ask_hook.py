"""AskHook: what everyone says, then "is it true?"."""
from __future__ import annotations

from ..episode.shape import TEXT, TIME
from .board import BIG, MID, Board, cols, rows


class AskHook(Board):
    """What everyone says, then "is it true?", beside the mascot."""
    PROPS = {"lines": [{"text!": TEXT, "tone": TEXT, "at": TIME}], "question": TEXT, "question_at": TIME, "picture": TEXT}
    REQUIRED = ("question",)
    HERO = "question"

    @classmethod
    def problems(cls, props, ep_dir):
        if len(props.get("lines") or []) > 3:
            yield "props.lines", "at most 3 lines; tell the row in two scenes, or keep the ones the voice says"

    def plan(self):
        c, p = self.ctx, self.p
        says, pic, gap = p.get("lines") or [], p.get("picture"), c.px(20)
        body = self.area
        if pic and not self.portrait:
            body, side = cols(self.area, 0.62, c.px(60))
        elif pic:
            body, side = rows(self.area, [round((self.area[3] - self.area[1]) * 0.47), None], c.px(40))
        high = c.px(150 if self.lively else 130)                # a label needs room to tilt
        heights = [None, *[high] * (len(says) - 1), c.px(300)] if says else [None]
        *lines, ask = rows(body, heights, gap)
        for i, (line, r) in enumerate(zip(says, lines)):
            paint = self.label(f"lines[{i}].text", line["text"], (r[0], r[3] - min(r[3] - r[1], high), *r[2:]), MID,
                               line.get("tone"), 2.0 if i % 2 else -2.0)
            if i == 0 and "at" not in line:
                self.fixed(paint)
            else:
                self.later(f"line{i}", self.at(line.get("at"), 0.8 * i), paint)
        self.later("question", self.at(p.get("question_at"), self.dur * 0.6), self.words("question", p["question"], ask, BIG, weight="extrabold"))
        if pic:
            self.figure(pic, side)
