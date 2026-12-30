"""Scene templates. A scene turns one timeline entry into frames.

Contract (also what a custom scene must honour):

* A frame is a pure function of scene time ``t``: same ``t``, same pixels, in
  any order, in any process. No state is carried between frames.
* ``draw_static`` paints everything that never moves, once. ``render`` returns
  only what changes, as an RGBA layer, plus the boxes it drew.
* Colours come from the theme by role. Text goes through ``codecraft.text``.
* Nothing is drawn inside the reserved subtitle band (``self.area`` excludes it).
"""
from __future__ import annotations

import importlib.util
import subprocess
from dataclasses import dataclass, replace
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw

from . import ART_DIR, chart_kit, diagram_kit, draw, text
from . import timeline as T
from .core import Box, Ctx
from .theme import ease_out, ramp, rgb, tone
from .validate import ILLUSTRATIVE

RISE = 18             # px an element rises while it fades in
PACKET_TRAVEL = 0.6   # seconds a packet takes to cross an edge; it arrives as the node lights


class SceneError(Exception):
    """A scene cannot be drawn as specified. The message names the scene and prop."""


@dataclass(frozen=True)
class Sprite:
    """A pre-rendered element, cropped to its ink, with the boxes it contains."""
    img: Image.Image
    x: int
    y: int
    boxes: tuple


def art_path(ep_dir, name: str) -> Path:
    """A picture by name: "art:owl-think" is the skill's own drawing, anything else is a file in the episode folder."""
    return ART_DIR / f"{name[4:]}.png" if name.startswith("art:") else Path(ep_dir) / name


def art_image(scene, prop: str, name: str, max_w: int, max_h: int) -> Image.Image:
    """The picture cropped to its ink and sized to fit the box."""
    path = art_path(scene.ctx.ep_dir, name)
    if not path.is_file():
        raise SceneError(f"[{scene.id}] props.{prop}: {name} not found; put a PNG in the episode folder, or use one of: "
                         + ", ".join(f"art:{p.stem}" for p in sorted(ART_DIR.glob("*.png"))))
    pic = Image.open(path).convert("RGBA")
    pic = pic.crop(pic.getbbox())
    k = min(max_w / pic.width, max_h / pic.height)
    return pic.resize((max(1, round(pic.width * k)), max(1, round(pic.height * k))), Image.LANCZOS)


def _shift(boxes, dy: int) -> list[Box]:
    return [replace(b, y0=b.y0 + dy, y1=b.y1 + dy) for b in boxes]


class Scene:
    """Base class. Subclass it in an episode's custom_scenes.py when no template fits.

    Override:
        layout(self)                      -- compute geometry once (optional)
        draw_static(self, img) -> [Box]   -- paint what never moves onto the RGB image
        render(self, t, hero=True) -> (RGBA layer or None, [Box])
                                          -- paint what changes at scene time t
        roi(self) -> (x0, y0, x1, y1)     -- the zone where the motion happens

    Use self.ctx (frame size, theme, scale), self.area (content rectangle above
    the subtitle band), self.p (the scene's props), self.at(value) (resolve an
    `at` value to seconds), self.dur (scene length in seconds).
    `hero=False` must hide the one element the scene is about; probe uses it.
    """

    HAS_HERO = True

    def __init__(self, spec: dict, ctx: Ctx, times: dict | None = None):
        self.spec, self.ctx, self.p = spec, ctx, spec.get("props") or {}
        self.id = spec.get("id", "?")
        if spec.get("duration") is None:
            raise SceneError(f"[{self.id}] duration: missing; run `cc tts`, or set it by hand on a silent scene")
        self.dur = float(spec["duration"])
        self.mt = times if times is not None else T.marker_times(spec)
        portrait = ctx.H > ctx.W
        m = ctx.px(72 if portrait else 110)
        self.area = (m, ctx.px(120 if portrait else 70), ctx.W - m, ctx.H - ctx.band - ctx.px(40))
        self._static: Image.Image | None = None
        self._static_boxes: list[Box] = []
        self._sprites: dict = {}
        self.layout()

    # ---- helpers for subclasses ----
    def at(self, value, default=None) -> float:
        if value is None:
            value = default
        try:
            return T.resolve_at(value, self.dur, self.mt)
        except ValueError as e:
            raise SceneError(f"[{self.id}] {e}")

    def col(self, role: str) -> tuple[int, int, int]:
        """Theme colour by role: text, text2, bg, grid, card, or a tone name."""
        return rgb(self.ctx.theme[role])

    def fit(self, prop: str, s: str, max_w: int, max_h: int, sizes, weight: str = "bold"):
        try:
            return text.fit(s, int(max_w), int(max_h), [self.ctx.px(v) for v in sizes], weight)
        except text.TextOverflow as e:
            raise SceneError(f"[{self.id}] props.{prop}: {e}")

    def sprite(self, key, painter) -> Sprite:
        """Render `painter(layer) -> [Box]` once and keep it cropped."""
        if key not in self._sprites:
            lay = draw.layer(self.ctx)
            boxes = painter(lay) or []
            bbox = lay.getchannel("A").getbbox() or (0, 0, 1, 1)
            self._sprites[key] = Sprite(lay.crop(bbox), bbox[0], bbox[1], tuple(boxes))
        return self._sprites[key]

    def place(self, lay: Image.Image, sp: Sprite, alpha: float = 1.0, rise: bool = False) -> list[Box]:
        """Composite a sprite at `alpha`; with rise=True it lifts into place as it fades in."""
        if alpha <= 0.02:
            return []
        dy = round((1 - alpha) * self.ctx.px(RISE)) if rise else 0
        y = sp.y + dy
        src_y = max(0, -y)
        lay.alpha_composite(draw.fade(sp.img, alpha), (sp.x, max(0, y)), (0, src_y))
        return _shift(sp.boxes, dy)

    def background(self) -> Image.Image:
        ctx = self.ctx
        img = Image.new("RGB", (ctx.W, ctx.H), ctx.theme["bg"])
        draw.grid(img, ctx)
        if ctx.theme["grid_style"] == "line":          # dark theme: soft radial vignette
            yy, xx = np.mgrid[0:ctx.H, 0:ctx.W]
            r = np.hypot((xx - ctx.W / 2) / (ctx.W / 2), (yy - ctx.H / 2) / (ctx.H / 2))
            k = 1.0 - 0.28 * np.clip((r - 0.55) / 0.6, 0, 1) ** 2
            img = Image.fromarray((np.asarray(img) * k[..., None]).astype(np.uint8), "RGB")
        return img

    # ---- overridables ----
    def layout(self) -> None:
        pass

    def draw_static(self, img: Image.Image) -> list[Box]:
        return []

    def render(self, t: float, hero: bool = True):
        return None, []

    def roi(self) -> tuple[int, int, int, int]:
        return self.area

    # ---- fixed API used by render / probe / lint ----
    def static_layer(self) -> Image.Image:
        if self._static is None:
            img = self.background()
            self._static_boxes = list(self.draw_static(img) or [])
            self._static = img
        return self._static

    def dynamic_layer(self, t: float, hero: bool = True):
        return self.render(t, hero)[0]

    def boxes(self, t: float) -> list[Box]:
        self.static_layer()
        return self._static_boxes + list(self.render(t, True)[1])

    def frame(self, t: float, hero: bool = True) -> Image.Image:
        return draw.composite(self.static_layer(), self.render(t, hero)[0])

    def _pad(self, box, pad: int) -> tuple[int, int, int, int]:
        return (max(0, box[0] - pad), max(0, box[1] - pad),
                min(self.ctx.W, box[2] + pad), min(self.ctx.H - self.ctx.band, box[3] + pad))


# --------------------------------------------------------------------------- TitleHook

class TitleHook(Scene):
    """The hook: the headline is on screen from frame 0, then a highlight sweeps the key words."""

    SIZES = (168, 150, 132, 116, 100, 88, 76, 64)
    HIGHLIGHT_ALPHA = 52        # 0-255: the highlighter band behind the emphasised words

    def layout(self):
        ctx, p = self.ctx, self.p
        self.opening = p.get("opening", "contrarian")
        self.lines = str(p.get("headline", "")).split("\n")
        self.pieces = [s for s in str(p.get("emphasis") or "").split("\n") if s]
        self.emph = tone(ctx.theme, p.get("emphasis_tone", "risk"))
        x0, y0, x1, y1 = self.area
        w = x1 - x0 - ctx.px(40)
        self.px = next((ctx.px(s) for s in self.SIZES
                        if all(text.measure(l, ctx.px(s), "extrabold")[0] <= w for l in self.lines)), None)
        if self.px is None:
            raise SceneError(f"[{self.id}] props.headline: a line is too wide even at the smallest size; "
                             "shorten it or add a line break (\\n)")
        self.line_h = round(self.px * text.LINE_HEIGHT)
        block = self.line_h * len(self.lines)
        chart = self.opening == "broken_chart"
        centre = y0 + (y1 - y0) * (0.30 if chart else 0.44)
        self.top = int(centre - block / 2)
        self.cx = (x0 + x1) // 2
        self.plot = (x0 + ctx.px(30), self.top + block + ctx.px(90), x1 - ctx.px(30), y1 - ctx.px(110))
        if chart:   # a fixed, seeded curve with one sharp break: an illustration, and labelled as one
            _, y = chart_kit.load_series({"sim": "gbm", "seed": 21, "params": {"mu": 0.5, "sigma": 0.18, "n": 200}},
                                         ctx.ep_dir)
            y = y.copy()
            y[130:] *= np.linspace(0.74, 0.70, len(y) - 130)
            self.series = (np.arange(len(y), dtype=float), y)
        # lines after the first arrive one by one in these openings; otherwise all are there from frame 0
        staged = self.opening in ("three_line", "split") and len(self.lines) > 1
        self.late = list(range(1, len(self.lines))) if staged else []
        scratch = draw.layer(ctx)
        self.line_boxes, self.marks = [], []           # marks: (line index, box of its emphasised words)
        for i in range(len(self.lines)):
            whole, emph = self._draw_line(scratch, i)
            self.line_boxes.append(whole)
            if emph is not None:
                self.marks.append((i, emph))

    def _sweep_t(self, i: int) -> float:
        """When the highlighter reaches line i. In a long hook it waits, so the picture never stands still for long."""
        own = self._line_t(i) + 0.25
        return own if self.late or self.opening == "broken_chart" else max(own, min(self.dur - 3.3, 3.0))

    def _line_t(self, i: int) -> float:
        return 0.5 + 0.6 * self.late.index(i) if i in self.late else 0.0

    def _segments(self, line: str):
        for piece in self.pieces:
            k = line.find(piece)
            if k >= 0:
                return [(line[:k], False), (piece, True), (line[k + len(piece):], False)]
        return [(line, False)]

    def _draw_line(self, target, i: int, only_emphasis: bool = False) -> tuple[Box, Box | None]:
        """Draw headline line i centred; returns (line box, box of its emphasised words)."""
        line = self.lines[i]
        total = text.measure(line, self.px, "extrabold")[0]
        x, y = self.cx - total // 2, self.top + i * self.line_h
        rgba = target.mode == "RGBA"
        whole, emph_box = None, None
        for seg, is_emph in self._segments(line):
            if not seg:
                continue
            if is_emph or not only_emphasis:
                colour = self.emph if is_emph else self.col("text")
                b = text.draw_text(target, (x, y), seg, self.px, colour + ((255,) if rgba else ()), "extrabold",
                                   box_id=f"headline{i}")
                emph_box = b if is_emph else emph_box
                whole = b if whole is None else replace(whole, x0=min(whole.x0, b.x0), y0=min(whole.y0, b.y0),
                                                        x1=max(whole.x1, b.x1), y1=max(whole.y1, b.y1))
            x += text.measure(seg, self.px, "extrabold")[0]
        return whole, emph_box

    def draw_static(self, img):
        boxes = []
        if self.p.get("kicker"):
            px = self.ctx.px(46)
            boxes.append(text.draw_text(img, (self.cx, self.top - round(px * 2.1)), self.p["kicker"], px,
                                        self.col("text2"), "medium", anchor="ma", box_id="kicker"))
        for i in range(len(self.lines)):
            if i not in self.late:
                boxes.append(self._draw_line(img, i)[0])
        if self.opening == "broken_chart":
            px = self.ctx.px(30)
            boxes.append(text.draw_text(img, (self.plot[0], self.plot[3] + self.ctx.px(24)), ILLUSTRATIVE, px,
                                        self.col("text2"), "medium", box_id="source_label"))
            ImageDraw.Draw(img).line((self.plot[0], self.plot[3], self.plot[2], self.plot[3]),
                                     fill=self.col("grid"), width=self.ctx.px(3))
        return boxes

    def render(self, t, hero=True):
        ctx = self.ctx
        lay, boxes = draw.layer(ctx), []
        if hero:
            pad = ctx.px(16)
            for i, b in self.marks:                    # the highlighter sweeps in behind the key words
                u = ease_out((t - self._sweep_t(i)) / 0.5)
                if u > 0:
                    band = draw.layer(ctx)
                    right = b.x0 - pad + round((b.x1 - b.x0 + 2 * pad) * u)
                    ImageDraw.Draw(band).rounded_rectangle((b.x0 - pad, b.y0 - pad, right, b.y1 + pad),
                                                           radius=ctx.px(14), fill=self.emph + (self.HIGHLIGHT_ALPHA,))
                    lay.alpha_composite(band)
                    if i not in self.late:             # keep the words crisp on top of the band
                        self.place(lay, self.sprite(("emph", i), lambda l, i=i: [self._draw_line(l, i, True)[1]]))
            for i in self.late:
                sp = self.sprite(("line", i), lambda l, i=i: [self._draw_line(l, i)[0]])
                boxes += self.place(lay, sp, ramp(t, self._line_t(i), None, ctx.fps), rise=True)
            if self.opening == "broken_chart":
                x, y = self.series
                u = min(1.0, max(0.0, (t - 0.2) / max(0.1, self.dur * 0.6)))
                colour = self.col("risk" if u > 0.66 else "accent")
                tip = chart_kit.draw_series(lay, self.plot, x, y, u, colour, ctx, fill_y=self.plot[3])
                if u > 0:
                    draw.glow(lay, tip, ctx.px(12), colour, ctx)
                    draw.dot(lay, tip, ctx.px(11), colour)
        return lay, boxes

    def roi(self):
        bs = self.line_boxes
        box = (min(b.x0 for b in bs), min(b.y0 for b in bs), max(b.x1 for b in bs), max(b.y1 for b in bs))
        if self.opening == "broken_chart":
            box = (min(box[0], self.plot[0]), box[1], max(box[2], self.plot[2]), self.plot[3])
        return self._pad(box, self.ctx.px(40))


# --------------------------------------------------------------------------- FlowDiagram

class FlowDiagram(Scene):
    """Nodes light up one at a time as a packet reaches them; the others stay dim."""

    def layout(self):
        ctx, p = self.ctx, self.p
        x0, y0, x1, y1 = self.area
        portrait = ctx.H > ctx.W
        self.kind = p.get("layout") or ("column" if portrait else "row")
        if self.kind == "column":
            inset = int((x1 - x0) * (0.10 if portrait else 0.30))
            area = (x0 + inset, y0 + ctx.px(40), x1 - inset, y1 - ctx.px(20))
        elif self.kind == "row":
            mid, h = (y0 + y1) // 2, int((y1 - y0) * (0.22 if portrait else 0.42))
            area = (x0, mid - h // 2, x1, mid + h // 2)
        else:
            area = (x0, y0 + ctx.px(60), x1, y1 - ctx.px(40))
        self.nodes = {n["id"]: n for n in p.get("nodes", [])}
        self.rects = diagram_kit.layout_nodes(p.get("nodes", []), self.kind, area)
        self.edges = [diagram_kit.edge_points(self.rects[a], self.rects[b]) for a, b in p.get("edges", [])]
        self.edge_ix = {(a, b): i for i, (a, b) in enumerate(p.get("edges", []))}
        self.steps = sorted(({**s, "_t": self.at(s.get("at"), 0.0)} for s in p.get("steps", [])),
                            key=lambda s: s["_t"])
        self.caps = (None, None)
        fits = [self._guard(n, lambda n=n: diagram_kit.fit_node(
            self.rects[n], self.nodes[n].get("label", n), self.nodes[n].get("sub"), ctx)) for n in self.nodes]
        subs = [f[2] for f in fits if f[2]]     # every node uses the smallest size any node needs
        self.caps = (min(f[0] for f in fits), min(subs) if subs else None)

    def _guard(self, nid: str, fn):
        try:
            return fn()
        except text.TextOverflow as e:
            raise SceneError(f"[{self.id}] props.nodes ({nid}): {e}")

    def _node_sprite(self, nid: str, active: bool) -> Sprite:
        node = self.nodes[nid]
        def paint(lay):
            return self._guard(nid, lambda: diagram_kit.draw_node(
                lay, self.rects[nid], node.get("label", nid), node.get("sub"), self.ctx, 1.0, active,
                box_id=f"node.{nid}", max_label_px=self.caps[0], max_sub_px=self.caps[1]))
        return self.sprite(("node", nid, active), paint)

    def _level(self, nid: str, t: float) -> float:
        """1 while this node is the active step, with the standard ramp in and out."""
        best = 0.0
        for i, s in enumerate(self.steps):
            if s.get("activate") == nid:
                nxt = self.steps[i + 1]["_t"] if i + 1 < len(self.steps) else None
                if nxt is not None and self.steps[i + 1].get("activate") == nid:
                    nxt = None
                end = None if nxt is None else nxt + 4 / self.ctx.fps
                best = max(best, ramp(t, s["_t"], end, self.ctx.fps))
        return best

    def draw_static(self, img):
        lay = draw.layer(self.ctx)
        for p0, p1 in self.edges:
            draw.arrow(lay, p0, p1, self.col("text2"), self.ctx)
        img.paste(draw.composite(img, draw.fade(lay, 0.45)))
        return []

    def render(self, t, hero=True):
        ctx = self.ctx
        lay, boxes = draw.layer(ctx), []
        for s in self.steps:                        # the path already travelled turns accent
            if s.get("packet") and t >= s["_t"] and tuple(s["packet"]) in self.edge_ix:
                draw.arrow(lay, *self.edges[self.edge_ix[tuple(s["packet"])]], self.col("accent"), ctx)
        for nid in self.nodes:
            a = self._level(nid, t) if hero else 0.0
            off = self._node_sprite(nid, False)
            if a < 1.0:
                self.place(lay, off, diagram_kit.INACTIVE_ALPHA + (1 - diagram_kit.INACTIVE_ALPHA) * a)
            if a > 0.0:
                self.place(lay, self._node_sprite(nid, True), a)
            boxes += list(off.boxes)
        if hero:
            for s in self.steps:
                pk = s.get("packet")
                if not pk or tuple(pk) not in self.edge_ix:
                    continue
                t0 = max(0.0, s["_t"] - PACKET_TRAVEL)
                if t0 <= t < s["_t"]:
                    u = (t - t0) / (s["_t"] - t0)
                    u = u * u * (3 - 2 * u)
                    p0, p1 = self.edges[self.edge_ix[tuple(pk)]]
                    diagram_kit.draw_packet(lay, diagram_kit.packet_pos(p0, p1, u), ctx)
        for i, s in enumerate(self.steps):
            b = s.get("badge")
            if not b or s.get("activate") not in self.rects:
                continue
            r = self.rects[s["activate"]]
            until = self.at(b["until"]) if b.get("until") is not None else None
            sp = self.sprite(("badge", i), lambda l, b=b, r=r, i=i: [draw.badge(
                l, (r[2] - ctx.px(16), r[1] - ctx.px(34)), b["text"], ctx, b.get("tone", "accent"),
                anchor="r", box_id=f"badge{i}")])
            boxes += self.place(lay, sp, ramp(t, s["_t"], until, ctx.fps))
        return lay, boxes

    def roi(self):
        rs = list(self.rects.values())
        return self._pad((min(r[0] for r in rs), min(r[1] for r in rs),
                          max(r[2] for r in rs), max(r[3] for r in rs)), self.ctx.px(60))


# --------------------------------------------------------------------------- ChartReveal

def source_label_text(label) -> str:
    if isinstance(label, dict):
        parts = [label.get("source"), label.get("range"), label.get("assumptions")]
        return " · ".join(str(x) for x in parts if x)
    return str(label or "")


class ChartReveal(Scene):
    """A chart from real arrays that draws on left to right, with timed annotations."""

    def layout(self):
        ctx, p = self.ctx, self.p
        x0, y0, x1, y1 = self.area
        self.kind = p.get("chart", "equity")
        try:
            x, y = chart_kit.load_series(p.get("data") or {}, ctx.ep_dir)
            self.xlabels = chart_kit.load_labels(p.get("data") or {}, ctx.ep_dir)
            self.pct = self.zero = self.kind == "drawdown"
            if self.kind == "drawdown":
                y = chart_kit.drawdown(y)
        except (chart_kit.ChartDataError, KeyError, FileNotFoundError) as e:
            raise SceneError(f"[{self.id}] props.data: {e}")
        if self.kind == "distribution":
            x, y = chart_kit.histogram(y)
            self.xlabels = [f"{v:.3g}" for v in (x[0], x[-1])]
            self.zero = True
        elif self.kind == "bars":
            self.zero = True
        self.x, self.y = x, y
        try:
            self.lines = [(chart_kit.load_line(p["data"], line["y"], ctx.ep_dir), line) for line in p.get("lines") or []]
        except (chart_kit.ChartDataError, KeyError) as e:
            raise SceneError(f"[{self.id}] props.lines: {e}")
        self.y_all = np.concatenate([y, *[v[np.isfinite(v)] for v, _ in self.lines]])       # one axis for everything drawn
        self.bars = self.kind in ("distribution", "bars")
        self.colour = tone(ctx.theme, p.get("series_tone") or ("risk" if self.kind == "drawdown" else "accent"))
        portrait = ctx.H > ctx.W
        title_h = ctx.px(150) + (ctx.px(64) if self.lines else 0)
        self.below = ctx.px(22) + (ctx.px(50) if self.xlabels else 0)      # from the baseline to the source label
        foot = ctx.px(68) + self.below
        height = (y1 - y0) - title_h - foot
        if portrait:
            height = min(height, int((x1 - x0) * 0.95))
        top = y0 + title_h + ((y1 - y0) - title_h - foot - height) // 2
        self.plot = (x0 + ctx.px(130), top, x1 - ctx.px(30), top + height)
        self.t0 = self.at((p.get("reveal") or {}).get("from"), 0.3)
        self.t1 = max(self.t0 + 0.1, self.at((p.get("reveal") or {}).get("to"), "end-1.0"))
        self.notes = self._place_annotations()

    def _place_annotations(self) -> list[tuple]:
        """(point, badge centre x, badge top) for each annotation: the closest spot to its point
        that covers neither the drawn curve nor an earlier badge."""
        ctx, out, taken = self.ctx, [], []
        cx_px, cy_px = chart_kit.curve_px(self.plot, self.x, self.y, self.zero, self.bars, self.y_all)
        gap, h = ctx.px(22), round(ctx.px(40) * 1.7)
        ceiling, floor = self.plot[1] - ctx.px(50), self.plot[3] - ctx.px(8)
        for a in self.p.get("annotations") or []:
            frac = float(a.get("x", 0.5))
            pt = (chart_kit.bar_point(self.plot, self.y, frac) if self.bars
                  else chart_kit.point_at(self.plot, self.x, self.y, frac, self.zero, self.y_all))
            half = (text.measure(a["text"], ctx.px(40), "bold")[0] + ctx.px(44)) // 2 + 1
            best = None
            for shift in (0, -0.3, 0.3, -0.6, 0.6, -0.85, 0.85):
                cx = min(max(pt[0] + round(half * shift), self.plot[0] + half), self.plot[2] - half)
                under = cy_px[(cx_px >= cx - half - gap // 2) & (cx_px <= cx + half + gap // 2)]
                tops = [min(under.min(), pt[1]) - gap - h] + ([] if self.bars else [max(under.max(), pt[1]) + gap])
                for top in map(int, tops):
                    r = (cx - half, top, cx + half, top + h)
                    if top < ceiling or top + h > floor or any(
                            r[0] < q[2] + gap and q[0] < r[2] + gap and r[1] < q[3] + gap and q[1] < r[3] + gap for q in taken):
                        continue
                    cost = min(abs(top - pt[1]), abs(top + h - pt[1])) + 0.3 * abs(cx - pt[0])
                    if best is None or cost < best[0]:
                        best = (cost, cx, top, r)
            if best is None:        # nowhere is free: keep it by its point, on its opaque base
                cx = min(max(pt[0], self.plot[0] + half), self.plot[2] - half)
                top = max(self.plot[1], pt[1] - ctx.px(150))
                best = (0, cx, top, (cx - half, top, cx + half, top + h))
            taken.append(best[3])
            out.append((pt, best[1], best[2]))
        return out

    def draw_static(self, img):
        ctx, p = self.ctx, self.p
        x0, y0, x1, _ = self.area
        boxes = []
        if p.get("title"):
            px, lines = self.fit("title", p["title"], x1 - x0, ctx.px(150), (84, 72, 64, 56, 48))
            boxes.append(text.draw_text(img, (x0, y0), "\n".join(lines), px, self.col("text"), "bold", box_id="title"))
        x = self.plot[0]
        for i, (_, line) in enumerate(self.lines):              # which line is which, just above the plot
            colour, y = tone(ctx.theme, line.get("tone", "warn")), self.plot[1] - ctx.px(62)
            ImageDraw.Draw(img).line((x, y + ctx.px(24), x + ctx.px(50), y + ctx.px(24)), fill=colour, width=ctx.px(7))
            b = text.draw_text(img, (x + ctx.px(64), y), str(line["label"]), ctx.px(32), self.col("text"), "medium", box_id=f"legend{i}")
            boxes, x = boxes + [b], b.x1 + ctx.px(50)
        boxes += chart_kit.draw_axes(img, self.plot, self.x, self.y_all, ctx, pct=self.pct, zero_based=self.zero)
        if self.xlabels:
            boxes += chart_kit.draw_x_labels(img, self.plot, self.xlabels, ctx, self.kind == "bars")
        px, lines = self.fit("source_label", source_label_text(p.get("source_label")),
                             self.plot[2] - self.plot[0], ctx.px(100), (30, 27, 24), "medium")
        boxes.append(text.draw_text(img, (self.plot[0], self.plot[3] + self.below), "\n".join(lines), px,
                                    self.col("text2"), "medium", box_id="source_label"))
        return boxes

    def progress(self, t: float) -> float:
        return min(1.0, max(0.0, (t - self.t0) / (self.t1 - self.t0)))

    def render(self, t, hero=True):
        ctx = self.ctx
        lay, boxes = draw.layer(ctx), []
        u = self.progress(t)
        if hero and u > 0:
            if self.bars:
                chart_kit.draw_bars(lay, self.plot, self.x, self.y, ease_out(u), self.colour, ctx)
            else:
                for values, line in self.lines:
                    known = np.isfinite(values)
                    chart_kit.draw_series(lay, self.plot, self.x[known], values[known], u, tone(ctx.theme, line.get("tone", "warn")), ctx,
                                          width=5, zero_based=self.zero, scale_y=self.y_all, x_range=(self.x[0], self.x[-1]))
                tip = chart_kit.draw_series(lay, self.plot, self.x, self.y, u, self.colour, ctx, zero_based=self.zero, scale_y=self.y_all,
                                            fill_y=self.plot[1] if self.kind == "drawdown" else self.plot[3])
                draw.glow(lay, tip, ctx.px(12), self.colour, ctx)
                draw.dot(lay, tip, ctx.px(11), self.colour)
        for i, a in enumerate(self.p.get("annotations") or []):
            reached = self.t0 + (self.t1 - self.t0) * float(a.get("x", 0.5))     # when the curve gets there
            vis = ramp(t, max(self.at(a.get("at"), 0.0), 0.0 if self.bars else reached), None, ctx.fps)
            pt, cx, top = self.notes[i]
            def paint(l, a=a, pt=pt, cx=cx, top=top, i=i):
                colour = tone(ctx.theme, a.get("tone", "accent"))
                ImageDraw.Draw(l).line((pt[0], top + ctx.px(34), pt[0], pt[1]), fill=colour + (255,), width=ctx.px(3))
                draw.dot(l, pt, ctx.px(9), colour)
                return [draw.badge(l, (cx, top), a["text"], ctx, a.get("tone", "accent"), anchor="m",
                                   box_id=f"annotation{i}")]
            boxes += self.place(lay, self.sprite(("ann", i), paint), vis)
        return lay, boxes

    def roi(self):
        return self._pad(self.plot, self.ctx.px(64))


# --------------------------------------------------------------------------- SplitCompare

class SplitCompare(Scene):
    """Two cards, DO and DON'T. Each side appears when the narration reaches it."""

    ITEM_SIZES = (92, 84, 76, 70, 64, 58, 52, 46, 42, 38, 34, 30)
    HEAD = 150          # px reserved at the top of each card for its title
    LIT_TINT = 0.12     # share of the column's tone mixed into its card once it is lit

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


# --------------------------------------------------------------------------- MetricCallout

class MetricCallout(Scene):
    """One number that matters, counted up, then explained by its caption."""

    def layout(self):
        ctx, p = self.ctx, self.p
        x0, y0, x1, y1 = self.area
        self.value = p.get("value", 0)
        self.decimals = len(str(self.value).split(".")[1]) if isinstance(self.value, float) else 0
        self.unit = str(p.get("unit") or "")
        self.colour = tone(ctx.theme, p.get("tone", "accent"))
        w = x1 - x0
        final = self._fmt(self.value)
        self.t0 = self.at(p.get("at"), 0.3)
        self.count_end = max(self.t0 + 0.2, min(self.t0 + min(1.4, self.dur * 0.35), self.dur - 0.5)) \
            if p.get("count_up") else self.t0
        # in a long scene the caption comes later, so the picture never stands still for long
        self.caption_t = max(0.0, min(max(self.count_end + 0.25, self.dur - 3.2), self.count_end + 2.5, self.dur - 0.5))
        h = y1 - y0
        # the number must leave room for the metric name above it and the caption below it
        portrait = ctx.H > ctx.W
        mid = 0.42 if portrait else 0.47
        max_px = min((mid * h - ctx.px(110 if portrait else 90)) / 0.95,
                     ((1 - mid) * h - ctx.px(250 if portrait else 190)) / 0.75)
        # while counting, "0.0" can be wider than the final "1.1": it is right-aligned, so it must fit to the left too
        seen = {final} | ({self._fmt(self._counted(u / 60)) for u in range(61)} if p.get("count_up") else set())
        def fits(px):
            nw, uw = text.measure(final, px, "extrabold")[0], text.measure(self.unit, round(px * 0.45), "bold")[0]
            widest = max(text.measure(s, px, "extrabold")[0] for s in seen)
            return px <= max_px and nw + uw + 2 * (widest - nw) <= w * 0.9
        self.px = next((ctx.px(s) for s in (420, 360, 320, 280, 260, 240, 220, 200, 170, 140, 110) if fits(ctx.px(s))), ctx.px(110))
        self.unit_px = round(self.px * 0.45)
        nw, uw = text.measure(final, self.px, "extrabold")[0], text.measure(self.unit, self.unit_px, "bold")[0]
        gap = ctx.px(14) if self.unit else 0
        self.cy = y0 + int((y1 - y0) * mid)
        self.num_right = (x0 + x1) // 2 + (nw + gap + uw) // 2 - uw - gap
        self.num_w, self.gap = nw, gap

    def _fmt(self, v) -> str:
        return f"{self.p.get('prefix') or ''}{v:,.{self.decimals}f}"

    def _counted(self, u: float):
        v = self.value * ease_out(min(1.0, max(0.0, u)))
        return round(v, self.decimals) if self.decimals else int(round(v))

    def shown_value(self, t: float):
        if not self.p.get("count_up"):
            return self.value
        return self._counted((t - self.t0) / (self.count_end - self.t0))

    def draw_static(self, img):
        ctx, p = self.ctx, self.p
        x0, y0, x1, y1 = self.area
        cx, boxes = (x0 + x1) // 2, []
        px, lines = self.fit("metric", str(p.get("metric", "")), x1 - x0, ctx.px(170), (58, 50, 44, 38), "medium")
        boxes.append(text.draw_text(img, (cx, self.cy - round(self.px * 0.95) - text.text_block_height(len(lines), px)),
                                    "\n".join(lines), px, self.col("text2"), "medium", anchor="ma", box_id="metric"))
        px, lines = self.fit("source_label", source_label_text(p.get("source_label")), x1 - x0, ctx.px(100),
                             (30, 27, 24), "medium")
        boxes.append(text.draw_text(img, (x0, y1 - text.text_block_height(len(lines), px)), "\n".join(lines), px,
                                    self.col("text2"), "medium", box_id="source_label"))
        return boxes

    def render(self, t, hero=True):
        ctx = self.ctx
        lay, boxes = draw.layer(ctx), []
        top = self.cy - round(self.px * 0.75)
        if hero:
            # a counter starts on screen at 0, unless it waits for its word
            a = 1.0 if self.p.get("count_up") and "at" not in self.p else ramp(t, self.t0, None, ctx.fps)
            num = draw.layer(ctx)
            b = text.draw_text(num, (self.num_right, top), self._fmt(self.shown_value(t)), self.px,
                               self.colour + (255,), "extrabold", anchor="ra", box_id="value")
            if self.unit:
                text.draw_text(num, (self.num_right + self.gap, top + round(self.px * 0.52)), self.unit,
                               self.unit_px, self.colour + (255,), "bold", box_id="unit")
            if a > 0.02:
                lay.alpha_composite(draw.fade(num, a))
                boxes.append(b)
        if self.p.get("caption"):
            x0, _, x1, _ = self.area
            def paint(l):
                px, lines = self.fit("caption", str(self.p["caption"]), x1 - x0, ctx.px(220), (60, 52, 46, 40))
                return [text.draw_text(l, ((x0 + x1) // 2, self.cy + round(self.px * 0.75)), "\n".join(lines), px,
                                       self.col("text") + (255,), "bold", anchor="ma", box_id="caption")]
            boxes += self.place(lay, self.sprite("caption", paint), ramp(t, self.caption_t, None, ctx.fps), rise=True)
        return lay, boxes

    def roi(self):
        # the number and its caption, not the empty page beside them
        half = max(self.num_w + self.gap + self.ctx.px(200), (self.area[2] - self.area[0]) // 2 if self.ctx.H > self.ctx.W
                   else self.ctx.px(420))
        cx = (self.area[0] + self.area[2]) // 2
        return self._pad((cx - half, self.cy - round(self.px * 0.9), cx + half,
                          self.cy + round(self.px * 0.75) + self.ctx.px(260)), self.ctx.px(20))


# --------------------------------------------------------------------------- EndCard

class EndCard(Scene):
    """Title on frame 0, then the Decision Rule, the CTA, and the comment question."""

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
            self.picture = (pic, (room[0] + room[2] - pic.width) // 2, room[3] - pic.height)
        self.cx = (x0 + x1) // 2
        self.title = self.fit("title_lines", "\n".join(p.get("title_lines", [])), w, int(h * (0.23 if top < 0.3 else 0.28)),
                              (112, 98, 86, 74, 62), "extrabold")
        self.rule_rect = (x0, y0 + int(h * top), x1, y0 + int(h * bottom))
        pad = ctx.px(44)
        self.rule = self.fit("rule", str(p.get("rule", "")), w - 2 * pad,
                             (self.rule_rect[3] - self.rule_rect[1]) - ctx.px(100) - pad // 2, (96, 86, 76, 68, 62, 56, 50, 44, 38))
        self.cta = self.fit("cta", str(p.get("cta", "")), w, int(h * 0.12), (52, 46, 40, 34))
        self.question = self.fit("question", str(p.get("question", "")), w, int(h * 0.12), (46, 40, 36, 32), "medium")
        self.cta_y = y0 + int(h * cta_at)
        self.q_y = y1 - text.text_block_height(len(self.question[1]), self.question[0])
        # a long card spreads its parts out, and leaves the whole card up for the last 3 seconds
        first, last = self.dur * 0.15, max(self.dur * 0.5, self.dur - 3.2)
        self.times = (first, max(self.dur * 0.35, (first + last) / 2), last)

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
        lay, boxes = draw.layer(ctx), []
        accent = self.col("accent")
        def rule(l):
            r = self.rule_rect
            b = draw.card(l, r, ctx, border=accent, border_w=6, fill=draw.tint(self.col("card"), accent, 0.12))
            text.draw_text(l, (r[0] + ctx.px(44), r[1] + ctx.px(26)), "Decision Rule", ctx.px(40),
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
            boxes += self.place(lay, self.sprite("rule", rule), ramp(t, self.times[0], None, ctx.fps), rise=True)
        boxes += self.place(lay, self.sprite("cta", cta), ramp(t, self.times[1], None, ctx.fps), rise=True)
        boxes += self.place(lay, self.sprite("question", question), ramp(t, self.times[2], None, ctx.fps), rise=True)
        return lay, boxes

    def roi(self):
        return self._pad((self.area[0], self.rule_rect[1], self.area[2], self.area[3]), self.ctx.px(24))


# --------------------------------------------------------------------------- External / custom

class External(Scene):
    """A scene rendered elsewhere (e.g. Manim) and brought in as an MP4."""

    HAS_HERO = False

    def layout(self):
        self.file = Path(self.ctx.ep_dir) / str(self.p.get("file", ""))
        if not self.file.is_file():
            raise SceneError(f"[{self.id}] props.file: {self.p.get('file')!r} not found in the episode folder")

    def frame(self, t, hero=True):
        ctx = self.ctx
        raw = subprocess.run(
            ["ffmpeg", "-v", "error", "-ss", f"{max(0.0, t):.3f}", "-i", str(self.file), "-frames:v", "1",
             "-vf", f"scale={ctx.W}:{ctx.H}", "-f", "rawvideo", "-pix_fmt", "rgb24", "-"],
            capture_output=True).stdout
        if len(raw) != ctx.W * ctx.H * 3:
            return self.static_layer().copy()
        return Image.frombytes("RGB", (ctx.W, ctx.H), raw)


TEMPLATES: dict[str, type[Scene]] = {
    "TitleHook": TitleHook, "FlowDiagram": FlowDiagram, "ChartReveal": ChartReveal,
    "SplitCompare": SplitCompare, "MetricCallout": MetricCallout, "EndCard": EndCard, "External": External,
}


from . import signal_scenes  # noqa: E402,F401  (adds its scenes to TEMPLATES; it needs everything above)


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
from codecraft import draw, text
from codecraft.scenes import Scene
from codecraft.theme import ramp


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


def scene_api_main(argv: list[str]) -> int:
    """cc scene-api: print the contract a custom scene must follow, with an example."""
    print(__doc__)
    print(Scene.__doc__)
    print("Size every pixel value with self.ctx.px(v) so smoke renders (half size) match full renders.\n")
    print(EXAMPLE)
    return 0
