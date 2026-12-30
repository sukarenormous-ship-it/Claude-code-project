"""review.html: one offline page where the user watches the video and captures timed notes."""
from __future__ import annotations

import argparse
import base64
import html
import json
import tempfile
from pathlib import Path

from ..episode import fingerprint, manifest, timeline as T
from ..video import ffmpeg

TEMPLATE = Path(__file__).with_name("review.html")


def scene_map(tl: dict) -> list[dict]:
    starts = T.scene_starts(tl)
    return [{"id": s["id"], "start": starts[s["id"]], "end": round(starts[s["id"]] + s["duration"], 6)}
            for s in tl["scenes"]]


def build(ep_dir: Path | str, video: Path) -> Path:
    """build/review.html with a reduced copy of the video embedded. Sound is copied untouched."""
    ep_dir, video = Path(ep_dir), Path(video)
    tl = T.load(ep_dir)
    with tempfile.TemporaryDirectory(dir=ep_dir / "build") as tmp:
        small = Path(tmp) / "small.mp4"
        ffmpeg.run_ffmpeg(["-y", "-i", str(video), "-vf", "scale='trunc(iw/4)*2':'trunc(ih/4)*2'", "-c:v", "libx264",
                            "-preset", "veryfast", "-crf", "26", "-pix_fmt", "yuv420p", "-c:a", "copy",
                            "-movflags", "+faststart", str(small)])
        data = base64.b64encode(small.read_bytes()).decode()
    ep, scenes = tl["episode"], scene_map(tl)
    fields = {"__TITLE__": html.escape(str(ep.get("title") or ep["slug"])),
              "__META__": html.escape(f"{len(scenes)} ฉาก · {T.total_duration(tl):.1f} วินาที · {video.name}"),
              "__SCENES__": json.dumps(scenes, ensure_ascii=False).replace("<", "\\u003c"),
              "__KEY__": "".join(c for c in video.stem if c.isalnum() or c in "-_"),
              "__VIDEO__": data}
    page = TEMPLATE.read_text(encoding="utf-8")
    for k, v in fields.items():
        page = page.replace(k, v)
    out = ep_dir / "build" / "review.html"
    part = ffmpeg.part_path(out)
    part.write_text(page, encoding="utf-8")
    ffmpeg.publish(part, out)
    return out


def review_main(argv: list[str]) -> int:
    """cc review <episode_dir> [--json]"""
    ap = argparse.ArgumentParser(prog="cc review", description="Build the offline review page for the user.")
    ap.add_argument("episode_dir")
    ap.add_argument("--json", action="store_true", help="print a short machine-readable result")
    a = ap.parse_args(argv)
    ep = Path(a.episode_dir)
    started = fingerprint.compute(ep)
    video = manifest.current_output(ep, "qc")
    if video is None:
        print("no video that passed QC matches the current timeline. Run `cc qc` first.")
        return 1
    out = build(ep, video)
    manifest.mark_step(ep, "review", started, output=str(out.relative_to(ep)))
    if a.json:
        print(json.dumps({"output": str(out), "video": str(video)}))
    else:
        print(f"{out}\nStep 5: give this page and {video} to the user, and wait. When they say there are no more "
              "notes, run `cc gate <episode_dir> approve 5 --note \"<their words>\"`.")
    return 0
