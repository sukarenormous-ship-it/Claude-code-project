"""Check that this machine can render an episode. Exit 0 only when it can."""
from __future__ import annotations

import shutil
import subprocess
import sys

from ..paths import FONTS_DIR
from ..voice import local

REQUIRED_FONTS = ("Kanit-Regular.ttf", "Kanit-Medium.ttf", "Kanit-Bold.ttf",
                  "Kanit-ExtraBold.ttf", "DejaVuSans-Bold.ttf")
FFMPEG_FEATURES = ("--enable-libass", "--enable-libharfbuzz", "--enable-libx264")
MIN_FREE_GB = 2  # one 5-minute episode with scene files and probes stays well under this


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
    free_gb = shutil.disk_usage(".").free / 1e9
    out.append((f"disk free >= {MIN_FREE_GB} GB", free_gb >= MIN_FREE_GB, f"{free_gb:.1f} GB free"))
    return out


def main(argv: list[str]) -> int:
    failed = 0
    for name, ok, detail in _checks():
        print(f"{'ok  ' if ok else 'FAIL'} {name}" + ("" if ok else f" -- {detail}"))
        failed += not ok
    print(f"info voice: {'ready' if local.ready() else 'the local voice is not installed; `cc voice setup` (about 9 GB)'}")
    print("preflight: " + ("PASS" if not failed else f"{failed} check(s) failed"))
    return 1 if failed else 0
