"""Cuts the mascot's poses out of the owner's pictures in owl/: the white background becomes transparent.

    python3 cut_owl.py <folder for the PNGs>

The owl is never redrawn here. A new pose is a new picture from the owner, made with owl/Quant_Owl_Mascot_Prompts.md, saved in owl/ and cut the same way.
"""
import sys
from collections import deque
from pathlib import Path

import numpy as np
from PIL import Image, ImageFilter

HERE = Path(__file__).parent / "owl"


def cut(path: Path) -> Image.Image:
    """Flood from the edges only, so the white shirt and the eyes stay."""
    im = Image.open(path).convert("RGB")
    white = np.asarray(im).astype(int).min(axis=2) > 236
    h, w = white.shape
    bg, q = np.zeros((h, w), bool), deque()
    for x in range(w):
        q += [(0, x), (h - 1, x)]
    for y in range(h):
        q += [(y, 0), (y, w - 1)]
    while q:
        y, x = q.popleft()
        if 0 <= y < h and 0 <= x < w and white[y, x] and not bg[y, x]:
            bg[y, x] = True
            q += [(y + 1, x), (y - 1, x), (y, x + 1), (y, x - 1)]
    alpha = Image.fromarray(np.where(bg, 0, 255).astype("uint8")).filter(ImageFilter.MinFilter(3)).filter(ImageFilter.GaussianBlur(0.8))
    out = im.convert("RGBA")
    out.putalpha(alpha)
    return out.crop(out.getbbox())


if __name__ == "__main__":
    for picture in sorted(HERE.glob("*.jpg")):
        cut(picture).save(Path(sys.argv[1]) / f"owl-{picture.stem}.png")
