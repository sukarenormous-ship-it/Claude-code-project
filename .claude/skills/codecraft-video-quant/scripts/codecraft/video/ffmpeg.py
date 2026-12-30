"""Running ffmpeg: encode settings, frame counts, and files that appear only when complete."""
from __future__ import annotations

import os
import subprocess
import tempfile
from pathlib import Path

VF = "scale=out_color_matrix=bt709,format=yuv420p"
ENCODE = ["-profile:v", "high", "-g", "60", "-colorspace", "bt709", "-color_primaries", "bt709",
          "-color_trc", "bt709", "-movflags", "+faststart"]


class RenderError(Exception):
    pass


def frame_count(path: Path) -> int:
    """Frames in a finished MP4, or 0 if the file is missing, empty, or unreadable."""
    if not path.is_file() or path.stat().st_size == 0:
        return 0
    r = subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries", "stream=nb_frames",
                        "-of", "csv=p=0", str(path)], capture_output=True, text=True)
    try:
        return int(r.stdout.strip().split(",")[0])
    except ValueError:
        return 0


def probe_size(path: Path) -> tuple[int, int]:
    r = subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries", "stream=width,height",
                        "-of", "csv=p=0", str(path)], capture_output=True, text=True, check=True)
    w, h = r.stdout.strip().split(",")[:2]
    return int(w), int(h)


def run_ffmpeg(args: list[str], feed=None) -> None:
    """Run ffmpeg; `feed` yields raw frame bytes for stdin. Raises RenderError with ffmpeg's message."""
    with tempfile.TemporaryFile() as err:
        proc = subprocess.Popen(["ffmpeg", "-v", "error", "-nostdin" if feed is None else "-y", *args],
                                stdin=subprocess.PIPE if feed is not None else None, stderr=err)
        try:
            if feed is not None:
                for chunk in feed:
                    proc.stdin.write(chunk)
                proc.stdin.close()
        except BrokenPipeError:
            pass
        code = proc.wait()
        if code != 0:
            err.seek(0)
            raise RenderError(f"ffmpeg failed ({code}): {err.read().decode(errors='replace').strip()[-600:]}")


def publish(part: Path, final: Path) -> None:
    """Move a finished .part file into place."""
    os.replace(part, final)


def part_path(final: Path) -> Path:
    """Where to build `final` before publish(): one name per process, so a leftover worker cannot spoil it."""
    return final.with_name(f"{final.name}.{os.getpid()}.part")
