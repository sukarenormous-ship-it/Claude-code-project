"""External: a scene rendered elsewhere and brought in as an MP4."""
from __future__ import annotations

import subprocess
from pathlib import Path

from PIL import Image

from .base import Scene, SceneError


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
