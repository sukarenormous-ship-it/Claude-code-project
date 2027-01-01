"""What every scene shares: the Scene class, its cached sprites, and pictures by name."""
from __future__ import annotations

from dataclasses import dataclass, replace
from pathlib import Path

import numpy as np
from PIL import Image

from ..drawing import draw, lively, text
from ..drawing.core import Box, Ctx
from ..drawing.theme import ILLUSTRATIVE, ramp, rgb
from ..episode import takes, timeline as T
from ..episode.fingerprint import VISUAL_DIRS
from ..episode.shape import TEXT
from ..paths import ART_DIR

LABEL = (TEXT, {"source": TEXT, "range": TEXT, "assumptions": TEXT})      # the shape of every source_label
MASCOT = "art:owl-"
RISE = 18             # px an element rises while it fades in
FALL = 170            # px a card falls in the lively look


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
        raise SceneError(f"[{scene.id}] props.{prop}: {name} not found; put a PNG in the episode's external/ folder, or use one of: "
                         + ", ".join(f"art:{p.stem}" for p in sorted(ART_DIR.glob("*.png"))))
    pic = Image.open(path).convert("RGBA")
    pic = pic.crop(pic.getbbox())
    k = min(max_w / pic.width, max_h / pic.height)
    return pic.resize((max(1, round(pic.width * k)), max(1, round(pic.height * k))), Image.LANCZOS)


def picture_problems(ep_dir, path: str, name: str | None):
    if name and not art_path(ep_dir, name).is_file():
        yield path, f"{name} not found: neither a file in the episode folder nor one of the skill's own pictures (assets/art, \"art:<name>\")"
    elif name and not name.startswith("art:") and Path(name).parts[0] not in VISUAL_DIRS:
        yield path, (f"{name} is outside {' and '.join(d + '/' for d in VISUAL_DIRS)}, the folders watched for changes: a new picture "
                     f"under that name would not be drawn again. Move it to external/ and write external/{Path(name).name}")


def says_where_from(label) -> bool:
    """Does a source_label tell the viewer the period, and either the source or the test's assumptions?"""
    return label == ILLUSTRATIVE or bool(isinstance(label, dict) and label.get("range") and (label.get("assumptions") or label.get("source")))


def label_problems(props: dict):
    if props.get("source_label") and not says_where_from(props["source_label"]):
        yield ("props.source_label", f'use "{ILLUSTRATIVE}", or {{"source": ..., "range": ...}}, '
                                     'or {"range": ..., "assumptions": ...} for a backtest')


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
    PROPS: dict | None = None               # the shape of props (episode/shape.py); None: a custom scene, any props
    ADDS: dict = {}                         # words drawn when their prop is left out: the independent reviewer is shown them too
    REQUIRED: tuple[str, ...] = ()          # props that must not be empty

    @classmethod
    def problems(cls, props: dict, ep_dir: Path):
        """What else `cc validate` must refuse, as (field, message). Shape, required props and tones are checked already."""
        yield from ()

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
        self._base: Image.Image | None = None
        self._static_boxes: list[Box] = []
        self._sprites: dict = {}
        self.figures: list = []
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

    @property
    def lively(self) -> bool:
        return self.ctx.look == "lively"

    def arrive(self, lay: Image.Image, sp: Sprite, t: float, at: float, how: str = "pop", until: float | None = None, rise: bool = True,
               label: bool = False) -> list[Box]:
        """A sprite from its cue on: it fades in in the calm look (lifting into place, unless `rise` is off), and does `how` (pop, stamp, drop)
        in the lively one, where a `label` also swings to level. With `until` it is gone again by then."""
        shown = ramp(t, at, until, self.ctx.fps)
        if not self.lively:
            return self.place(lay, sp, shown, rise=rise)
        amount, alpha = getattr(lively, how)(t, at, self.ctx.fps)
        alpha = min(alpha, shown) if until is not None else alpha
        if alpha <= 0.02:
            return []
        fall, size = (round(amount * self.ctx.px(FALL)), 1.0) if how == "drop" else (0, amount)
        img, x, y = lively.sized(sp.img, sp.x, sp.y, size, size)
        if label and (turn := lively.swing(t, at, self.ctx.fps)):
            img, x, y = lively.turned(img, x, y, turn)
        lively.put(lay, draw.fade(img, alpha), x, y - fall)
        return _shift(sp.boxes, -fall)

    def sticker(self, name: str, pic: Image.Image, x: int, y: int) -> None:
        """A picture of the lively look, its corner at x, y: outlined, and when it is the mascot it moves with the voice."""
        img, pad = lively.sticker(pic, self.ctx)
        loud = takes.loudness(self.ctx.ep_dir, self.id, self.ctx.fps) if name.startswith(MASCOT) else None
        self.figures.append((img, pad, x, y, loud))

    def draw_figures(self, lay: Image.Image, t: float) -> list[Box]:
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
        static, lay = self.static_layer(), self.render(t, hero)[0]
        if lay is None:
            return static
        if self._base is None:                              # the page behind every frame, ready to be drawn on
            self._base = static.convert("RGBA")
        return Image.alpha_composite(self._base, lay).convert("RGB")

    def _pad(self, box, pad: int) -> tuple[int, int, int, int]:
        return (max(0, box[0] - pad), max(0, box[1] - pad),
                min(self.ctx.W, box[2] + pad), min(self.ctx.H - self.ctx.band, box[3] + pad))


def source_label_text(label) -> str:
    if isinstance(label, dict):
        parts = [label.get("source"), label.get("range"), label.get("assumptions")]
        return " · ".join(str(x) for x in parts if x)
    return str(label or "")
