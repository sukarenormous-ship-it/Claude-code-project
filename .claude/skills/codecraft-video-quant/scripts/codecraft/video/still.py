"""`cc still`: one frame as a PNG, from the scene itself or from the finished video."""
from __future__ import annotations

import argparse
from pathlib import Path

from .. import scenes
from ..episode import manifest, timeline as T
from ..files import part_path, publish
from . import ffmpeg
from .ffmpeg import RenderError


def still(ep_dir: Path | str, scene_id: str | None = None, t: float | None = None, at: float | None = None,
          scale: float = 1.0) -> Path:
    """One frame as a PNG in build/stills/. Give `at` (episode seconds) or `scene_id` and `t` (scene seconds)."""
    ep_dir = Path(ep_dir)
    tl = T.load(ep_dir)
    if at is not None:
        spec, t = T.scene_at(tl, float(at))
    else:
        spec = next((s for s in tl["scenes"] if s["id"] == scene_id), None)
        if spec is None:
            raise KeyError(scene_id)
    ctx = T.make_ctx(tl, ep_dir, scale)
    sc = scenes.build_scene(spec, ctx)
    t = min(max(0.0, float(t)), sc.dur - 1 / ctx.fps)
    out = ep_dir / "build" / "stills" / f"{spec['id']}-t{round(t * 1000):06d}.png"
    out.parent.mkdir(parents=True, exist_ok=True)
    part = part_path(out)
    sc.frame(t).save(part, "PNG")
    publish(part, out)
    return out


def still_main(argv: list[str]) -> int:
    """cc still <episode_dir> (--at <episode s> | --scene <id> --t <scene s>) [--video]"""
    def clock(value):
        try:
            return T.parse_clock(value)
        except ValueError as e:
            raise argparse.ArgumentTypeError(str(e))
    ap = argparse.ArgumentParser(prog="cc still", description="Save one frame as a PNG so you can look at it. "
                                 "Drawn straight from the timeline unless --video is given.")
    ap.add_argument("episode_dir")
    ap.add_argument("--at", type=clock, help="time in the episode: seconds, or MM:SS.s as in the review notes")
    ap.add_argument("--scene", help="scene id (with --t)")
    ap.add_argument("--t", type=clock, help="time inside --scene, seconds")
    ap.add_argument("--video", action="store_true",
                    help="grab the frame from the current subtitled video instead (shows the burned-in subtitles)")
    a = ap.parse_args(argv)
    if (a.at is None) == (a.scene is None) or (a.scene is not None and a.t is None):
        print("give either --at <episode seconds>, or --scene <id> together with --t <seconds in that scene>")
        return 2
    try:
        if a.video:
            out = video_still(a.episode_dir, a.at if a.at is not None else
                              T.scene_starts(T.load(a.episode_dir))[a.scene] + a.t)
        else:
            out = still(a.episode_dir, a.scene, a.t, a.at)
    except KeyError:
        print(f"no scene {a.scene!r}; scenes are: {', '.join(s['id'] for s in T.load(a.episode_dir)['scenes'])}")
        return 2
    except (scenes.SceneError, RenderError, FileNotFoundError) as e:
        print(f"still failed: {e}")
        return 1
    print(out)
    return 0


def latest_video(ep_dir: Path | str) -> Path:
    """The subtitled video of the current version; before `cc subs` has been recorded, the newest preview."""
    if done := manifest.current_output(ep_dir, "subs"):
        return done
    vids = sorted((Path(ep_dir) / "build").glob("*-subbed-*.mp4"), key=lambda p: p.stat().st_mtime_ns)
    if not vids:
        raise FileNotFoundError("no subtitled video yet; run `cc subs` first")
    return vids[-1]


def video_still(ep_dir: Path | str, at: float) -> Path:
    """A frame of the current subtitled video, as a PNG in build/stills/."""
    video = latest_video(ep_dir)
    out = Path(ep_dir) / "build" / "stills" / f"video-{video.stem[-8:]}-t{round(at * 1000):06d}.png"
    out.parent.mkdir(parents=True, exist_ok=True)
    ffmpeg.run_ffmpeg(["-y", "-ss", f"{max(0.0, at):.3f}", "-i", str(video), "-frames:v", "1", "-update", "1", str(out)])
    if not out.is_file():
        raise FileNotFoundError(f"{at}s is past the end of {video.name}")
    return out
