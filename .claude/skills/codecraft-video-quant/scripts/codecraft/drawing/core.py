"""Small shared types: what a scene draws on, what it reports, what a check finds."""
from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path


@dataclass(frozen=True)
class Box:
    """One drawn element, reported so layout lint can see it."""
    id: str
    kind: str            # "text" | "shape"
    x0: int
    y0: int
    x1: int
    y1: int
    font_px: int | None = None


@dataclass(frozen=True)
class Problem:
    """One failed check, specific enough to fix without reading code."""
    scene_id: str
    field: str
    message: str

    def __str__(self) -> str:
        return f"[{self.scene_id}] {self.field}: {self.message}"


@dataclass(frozen=True)
class Ctx:
    """Everything a scene needs in order to draw."""
    W: int
    H: int
    fps: int
    theme: dict
    band: int            # reserved bottom pixels (already scaled)
    scale: float = 1.0   # 0.5 in smoke mode
    ep_dir: Path = Path(".")
    look: str = "calm"   # or "lively": see drawing/lively.py

    def px(self, v: float) -> int:
        """Scale a full-size pixel value to this render's size. Nothing shrinks to less than one pixel; a negative one stays negative."""
        return min(-1, round(v * self.scale)) if v < 0 else max(1, round(v * self.scale))
