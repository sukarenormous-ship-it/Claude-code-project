"""Check that this machine can render an episode. Exit 0 only when it can.

It must run where Pillow and numpy are missing, to say so: whatever needs them is imported where it is used."""
from __future__ import annotations

import json
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

from ..paths import FONTS_DIR, SKILL_DIR

REQUIRED_FONTS = ("Kanit-Regular.ttf", "Kanit-Medium.ttf", "Kanit-Bold.ttf",
                  "Kanit-ExtraBold.ttf", "DejaVuSans-Bold.ttf")
FFMPEG_FEATURES = ("--enable-libass", "--enable-libharfbuzz", "--enable-libx264")
MIN_FREE_GB = 2  # one 5-minute episode with scene files and probes stays well under this
REFERENCE = SKILL_DIR / "assets" / "reference"   # three scenes and the pictures of them that were kept: see its README.md
SHOWS = {"text": "text (Thai marks)"}
FAR, MOST = 48, 0.001    # a pixel more than 48 levels away is off; over 0.1% of them off is another drawing (measured: 2 pixels aside is 0.7% to 1.9%)


def drawn() -> dict:
    """Each reference scene as this machine draws it now: its last frame, when everything is on screen."""
    from .. import scenes
    from ..episode import timeline as T
    tl = json.loads((REFERENCE / "timeline.json").read_text(encoding="utf-8"))
    ctx = T.make_ctx(tl, REFERENCE, 1.0)
    built = [(spec["id"], scenes.build_scene(spec, ctx)) for spec in tl["scenes"]]
    return {sid: sc.frame(sc.dur - 1 / ctx.fps).convert("RGB") for sid, sc in built}


def off_share(a, b) -> float:
    """The share of pixels that are far apart in two pictures; all of them when the sizes differ."""
    import numpy as np
    if a.size != b.size:
        return 1.0
    return float((np.abs(np.asarray(a.convert("RGB"), np.int16) - np.asarray(b.convert("RGB"), np.int16)).max(axis=2) > FAR).mean())


def pictures() -> list[tuple[str, bool, str]]:
    """Does this machine draw Thai text, a chart and the mascot as the channel's clips have them?"""
    from PIL import Image
    try:
        now = drawn()
    except Exception as e:      # a missing library or font: the lines above say which
        return [("the reference pictures can be drawn", False, f"{type(e).__name__}: {e}")]
    out = []
    for sid, img in now.items():
        kept = REFERENCE / f"{sid}.png"
        share = off_share(img, Image.open(kept))
        detail = ""
        if share > MOST:
            here = Path(tempfile.gettempdir()) / f"codecraft-drawn-here-{sid}.png"
            img.save(here)
            detail = (f"{share:.1%} of it differs from {kept} (drawn here: {here}). Pillow, RAQM or a font on this machine draws "
                      "differently: look at both pictures; clips made here will not look like the channel's until they match")
        out.append((f"picture {SHOWS.get(sid, sid)} is drawn as kept", share <= MOST, detail))
    return out


def _checks() -> list[tuple[str, bool, str]]:
    out: list[tuple[str, bool, str]] = []
    out.append(("python >= 3.10", sys.version_info >= (3, 10), sys.version.split()[0]))
    try:
        import numpy
        import PIL
        from PIL import features
        out.append(("Pillow + numpy", True, f"Pillow {PIL.__version__}, numpy {numpy.__version__}"))
        out.append(("Pillow RAQM (Thai shaping)", bool(features.check("raqm")),
                    "install libraqm and a Pillow build that links it"))
    except ImportError as e:
        out.append(("Pillow + numpy", False, f"pip install pillow numpy ({e})"))
    for tool in ("ffmpeg", "ffprobe"):
        out.append((tool, shutil.which(tool) is not None, "install ffmpeg >= 6"))
    if shutil.which("ffmpeg"):
        conf = subprocess.run(["ffmpeg", "-hide_banner", "-buildconf"], capture_output=True, text=True).stdout
        for feat in FFMPEG_FEATURES:
            out.append((f"ffmpeg {feat}", feat in conf, "use an ffmpeg build with this option"))
        enc = subprocess.run(["ffmpeg", "-hide_banner", "-encoders"], capture_output=True, text=True).stdout
        out.append(("ffmpeg aac encoder", " aac " in enc, "use an ffmpeg build with the native aac encoder"))
    for name in REQUIRED_FONTS:
        out.append((f"font {name}", (FONTS_DIR / name).is_file(), f"missing from {FONTS_DIR}"))
    if all(ok for _, ok, _ in out):
        out += pictures()
    free_gb = shutil.disk_usage(".").free / 1e9
    out.append((f"disk free >= {MIN_FREE_GB} GB", free_gb >= MIN_FREE_GB, f"{free_gb:.1f} GB free"))
    return out


def main(argv: list[str]) -> int:
    failed = 0
    for name, ok, detail in _checks():
        print(f"{'ok  ' if ok else 'FAIL'} {name}" + ("" if ok else f" -- {detail}"))
        failed += not ok
    try:
        from ..voice import local
        print(f"info voice: {'ready' if local.ready() else 'the local voice is not installed; `cc voice setup` (about 9 GB)'}")
    except ImportError:         # no numpy: said above
        pass
    print("preflight: " + ("PASS" if not failed else f"{failed} check(s) failed"))
    return 1 if failed else 0
