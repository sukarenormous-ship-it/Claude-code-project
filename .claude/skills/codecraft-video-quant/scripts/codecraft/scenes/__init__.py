"""Scene templates. A scene turns one timeline entry into frames.

Contract (also what a custom scene must honour):

* A frame is a pure function of scene time ``t``: same ``t``, same pixels, in
  any order, in any process. No state is carried between frames.
* ``draw_static`` paints everything that never moves, once. ``render`` returns
  only what changes, as an RGBA layer, plus the boxes it drew.
* Colours come from the theme by role. Text goes through ``codecraft.drawing.text``.
* Nothing is drawn inside the reserved subtitle band (``self.area`` excludes it).
"""
from __future__ import annotations

import importlib.util
import inspect
import re
from pathlib import Path

from ..drawing.core import Ctx
from .base import Scene, SceneError
from .ask_hook import AskHook
from .board import Board
from .can_say import CanSay
from .chart_reveal import ChartReveal
from .end_card import EndCard
from .external import External
from .flow_diagram import FlowDiagram
from .guess_cards import GuessCards
from .hundred_people import HundredPeople
from .level_gauge import LevelGauge
from .metric_callout import MetricCallout
from .result_grid import ResultGrid
from .signal_bars import SignalBars
from .split_compare import SplitCompare
from .title_hook import TitleHook

TEMPLATES: dict[str, type[Scene]] = {c.__name__: c for c in (
    TitleHook, FlowDiagram, ChartReveal, SplitCompare, MetricCallout, EndCard, External,
    AskHook, LevelGauge, GuessCards, SignalBars, HundredPeople, ResultGrid, CanSay)}


def build_scene(spec: dict, ctx: Ctx, marker_times: dict | None = None) -> Scene:
    name = spec.get("template", "")
    if name.startswith("custom:"):
        cls_name, path = name.split(":", 1)[1], Path(ctx.ep_dir) / "custom_scenes.py"
        if not path.is_file():
            raise SceneError(f"[{spec.get('id')}] template: {path} not found")
        mod_spec = importlib.util.spec_from_file_location(f"custom_scenes_{abs(hash(str(path)))}", path)
        mod = importlib.util.module_from_spec(mod_spec)
        mod_spec.loader.exec_module(mod)
        cls = getattr(mod, cls_name, None)
        if not (isinstance(cls, type) and issubclass(cls, Scene)):
            raise SceneError(f"[{spec.get('id')}] template: custom_scenes.py has no Scene subclass named {cls_name}")
        return cls(spec, ctx, marker_times)
    if name not in TEMPLATES:
        raise SceneError(f"[{spec.get('id')}] template: {name!r} is not a template; "
                         f"choose one of: {', '.join(TEMPLATES)}, or custom:ClassName")
    return TEMPLATES[name](spec, ctx, marker_times)


EXAMPLE = '''\
# <episode_dir>/custom_scenes.py  -- referenced from timeline.json as "template": "custom:Pulse"
from PIL import ImageDraw
from codecraft.drawing import draw, text
from codecraft.drawing.theme import ramp
from codecraft.scenes import Scene


class Pulse(Scene):
    def draw_static(self, img):                 # never moves: drawn once, onto the RGB background
        x0, y0, x1, y1 = self.area              # content rectangle above the subtitle band
        return [text.draw_text(img, (x0, y0), self.p["title"], self.ctx.px(64), self.col("text"))]

    def render(self, t, hero=True):             # everything that changes at scene time t
        lay = draw.layer(self.ctx)              # transparent RGBA layer: draw translucent things here
        boxes = []
        a = ramp(t, self.at(self.p.get("at", 0.5)), None, self.ctx.fps)
        if hero and a > 0:                      # hero=False must hide the element the scene is about
            sp = self.sprite("badge", lambda l: [draw.badge(l, (self.area[0], self.area[1] + self.ctx.px(200)),
                                                           self.p["label"], self.ctx, "accent")])
            boxes += self.place(lay, sp, a, rise=True)
        return lay, boxes                       # report every box you draw, so layout lint can see it

    def roi(self):                              # where the motion happens; probe measures here
        return self.area
'''


BOARD_EXAMPLE = '''\
# <episode_dir>/custom_scenes.py  -- "template": "custom:Answer"; `at` takes seconds or a "#marker"
from codecraft.scenes.board import BIG, Board, MID, rows


class Answer(Board):
    HERO = "answer"                             # the block probe hides to see whether it carries the scene

    def plan(self):
        top, bottom = rows(self.area, [self.ctx.px(420), None], self.ctx.px(40))      # heights; one None takes what is left
        self.fixed(self.words("title", self.p["title"], top, BIG))
        self.later("answer", self.at(self.p.get("at"), 1.0), self.label("answer", self.p["answer"], bottom, MID, "accent"))
'''


def scene_api_main(argv: list[str]) -> int:
    """cc scene-api: print the contract a custom scene must follow, with an example."""
    print(__doc__)
    print("Start from Board: blocks that arrive on their word and stay, in the look of the episode, with no movement to write.")
    print("Paint what keeps changing (a line being drawn) in moving(). Its helpers, all in codecraft/scenes/board.py:\n")
    for name, f in vars(Board).items():
        if inspect.isfunction(f) and name not in ("layout", "draw_static", "render"):
            print(f"    self.{name}" + re.sub(r"(: |-> )'([^']*)'", r"\1\2", str(inspect.signature(f))).replace("(self, ", "(").replace("(self)", "()"))
            if f.__doc__:
                print(f"        {' '.join(f.__doc__.split())}")
    print(f"\n{BOARD_EXAMPLE}\n\nWhen Board does not suit it, stand on Scene:\n")
    print(Scene.__doc__)
    print("Size every pixel value with self.ctx.px(v) so smoke renders (half size) match full renders.\n")
    print(EXAMPLE)
    return 0
