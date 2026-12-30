"""Rendering: single stills, per-scene MP4s named by content hash, and the joined clean video."""
from __future__ import annotations

import argparse
import hashlib
import json
import multiprocessing
import os
import subprocess
import tempfile
import time
from pathlib import Path

from . import fingerprint, manifest, scenes
from . import timeline as T
from .validate import validate

MAX_WORKERS = 4
MODES = {
    "smoke": {"scale": 0.5, "x264": ["-preset", "veryfast", "-crf", "24"]},
    "full": {"scale": 1.0, "x264": ["-preset", "fast", "-crf", "17"]},
}
VF = "scale=out_color_matrix=bt709,format=yuv420p"
ENCODE = ["-profile:v", "high", "-g", "60", "-colorspace", "bt709", "-color_primaries", "bt709",
          "-color_trc", "bt709", "-movflags", "+faststart"]


class RenderError(Exception):
    pass


def n_frames(spec: dict, fps: int) -> int:
    return max(1, round(float(spec["duration"]) * fps))


def scene_hash(spec: dict, ctx, mode: str = "full") -> str:
    """8 hex chars that change whenever this scene's pixels could change."""
    visual = {k: v for k, v in spec.items() if k not in fingerprint.AUDIO_ONLY_KEYS}
    payload = json.dumps({"spec": visual, "size": [ctx.W, ctx.H, ctx.fps, ctx.band, ctx.scale],
                          "theme": ctx.theme, "mode": [mode, MODES[mode]["x264"], VF, ENCODE]},
                         sort_keys=True, ensure_ascii=False)
    return hashlib.sha256((fingerprint.visual_hash(ctx.ep_dir) + payload).encode()).hexdigest()[:8]


def scene_path(ep_dir: Path | str, spec: dict, ctx, mode: str) -> Path:
    return Path(ep_dir) / "build" / "scenes" / mode / f"{spec['id']}-{scene_hash(spec, ctx, mode)}.mp4"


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


def _run_ffmpeg(args: list[str], feed=None) -> None:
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


def _encode_scene(spec: dict, ctx, mode: str, out: Path) -> None:
    n = n_frames(spec, ctx.fps)
    part = part_path(out)
    out.parent.mkdir(parents=True, exist_ok=True)
    x264 = ["-c:v", "libx264", *MODES[mode]["x264"], *ENCODE, "-r", str(ctx.fps), "-an", "-f", "mp4", str(part)]
    if spec.get("template") == "External":
        src = Path(ctx.ep_dir) / spec["props"]["file"]
        vf = (f"fps={ctx.fps},scale={ctx.W}:{ctx.H}:force_original_aspect_ratio=decrease,"
              f"pad={ctx.W}:{ctx.H}:(ow-iw)/2:(oh-ih)/2,tpad=stop_mode=clone:stop_duration={spec['duration']},{VF}")
        _run_ffmpeg(["-y", "-i", str(src), "-vf", vf, "-frames:v", str(n), *x264])
    else:
        sc = scenes.build_scene(spec, ctx)
        feed = (sc.frame(i / ctx.fps).tobytes() for i in range(n))
        _run_ffmpeg(["-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{ctx.W}x{ctx.H}", "-r", str(ctx.fps),
                     "-i", "-", "-vf", VF, *x264], feed)
    if frame_count(part) != n:
        raise RenderError(f"[{spec['id']}] encoded file has {frame_count(part)} frames, expected {n}")
    publish(part, out)


def render_scene(ep_dir: Path | str, scene_id: str, mode: str) -> Path:
    """Render one scene to build/scenes/<mode>/<id>-<hash8>.mp4, unless a complete file is already there."""
    tl = T.load(ep_dir)
    ctx = T.make_ctx(tl, ep_dir, MODES[mode]["scale"])
    spec = next(s for s in tl["scenes"] if s["id"] == scene_id)
    out = scene_path(ep_dir, spec, ctx, mode)
    if frame_count(out) != n_frames(spec, ctx.fps):      # missing, empty, truncated: all rendered again
        _encode_scene(spec, ctx, mode, out)
    return out


def _worker(job):
    ep_dir, scene_id, mode = job
    t0 = time.time()
    return scene_id, str(render_scene(ep_dir, scene_id, mode)), round(time.time() - t0, 2)


def render_episode(ep_dir: Path | str, mode: str, only: list[str] | None = None, report: dict | None = None) -> Path:
    """Render every scene (or just `only`) and join them. Returns build/<slug>-<mode>-clean-<hash8>.mp4."""
    ep_dir = Path(ep_dir)
    tl = T.load(ep_dir)
    ctx = T.make_ctx(tl, ep_dir, MODES[mode]["scale"])
    specs = [s for s in tl["scenes"] if only is None or s["id"] in only]
    paths = {s["id"]: scene_path(ep_dir, s, ctx, mode) for s in specs}
    todo = [s["id"] for s in specs if frame_count(paths[s["id"]]) != n_frames(s, ctx.fps)]
    jobs = [(str(ep_dir), sid, mode) for sid in todo]
    workers = min(MAX_WORKERS, os.cpu_count() or 1, len(jobs))
    if workers > 1:
        with multiprocessing.get_context("spawn").Pool(workers) as pool:
            done = pool.map(_worker, jobs, chunksize=1)
    else:
        done = [_worker(j) for j in jobs]
    total = sum(n_frames(s, ctx.fps) for s in specs)
    names = [paths[s["id"]].name for s in specs]
    tag = hashlib.sha256("\n".join(names).encode()).hexdigest()[:8]
    out = ep_dir / "build" / f"{tl['episode']['slug']}-{mode}-clean-{tag}.mp4"
    if frame_count(out) != total:
        listing = paths[specs[0]["id"]].parent / f"concat-{tag}.txt"
        listing.write_text("".join(f"file '{n}'\n" for n in names), encoding="utf-8")
        part = part_path(out)
        _run_ffmpeg(["-y", "-f", "concat", "-safe", "0", "-i", str(listing), "-c", "copy",
                     "-movflags", "+faststart", "-f", "mp4", str(part)])
        if frame_count(part) != total:
            raise RenderError(f"joined video has {frame_count(part)} frames, expected {total}")
        publish(part, out)
    if report is not None:
        report.update(mode=mode, output=str(out), frames=total, duration=round(total / ctx.fps, 3),
                      size=[ctx.W, ctx.H], rendered=[{"scene": s, "seconds": sec} for s, _, sec in done],
                      reused=[s["id"] for s in specs if s["id"] not in todo])
    return out


def probe_is_current(ep_dir: Path | str) -> bool:
    step = manifest.read(ep_dir)["steps"].get("probe") or {}
    return step.get("fingerprint") == fingerprint.compute(ep_dir)


def render_main(argv: list[str]) -> int:
    """cc render <episode_dir> --mode smoke|full [--scenes s01,s02] [--no-audio] [--json]"""
    ap = argparse.ArgumentParser(prog="cc render", description="Render scenes in parallel and join them "
                                 "into a clean (silent, no subtitles) video. Unchanged scenes are reused.")
    ap.add_argument("episode_dir")
    ap.add_argument("--mode", required=True, choices=tuple(MODES), help="smoke: half size, fast. full: delivery quality")
    ap.add_argument("--scenes", help="comma-separated scene ids to render alone (a preview; not recorded as the step)")
    ap.add_argument("--no-audio", action="store_true",
                    help="smoke only: preview the visuals before `cc tts`, using the durations in the timeline")
    ap.add_argument("--json", action="store_true", help="print a short machine-readable result")
    a = ap.parse_args(argv)
    ep = Path(a.episode_dir)
    if a.no_audio and a.mode == "full":
        print("--no-audio is for smoke previews; a full render needs the final audio durations (run `cc tts`).")
        return 2
    if a.mode == "full":
        from . import facts
        if why := facts.refusal(ep, "full render"):
            print(why + "\n`cc render --mode smoke` still works for previews.")
            return 1
    started = fingerprint.compute(ep) if (ep / "timeline.json").is_file() else ""
    problems = validate(ep, require_audio=not a.no_audio)
    if problems:
        print(f"timeline has {len(problems)} problem(s); nothing rendered:")
        for p in problems:
            print(f"  {p}")
        return 1
    only = [s for s in a.scenes.split(",") if s] if a.scenes else None
    ids = [s["id"] for s in T.load(ep)["scenes"]]
    if only and (unknown := [s for s in only if s not in ids]):
        print(f"unknown scene id(s): {', '.join(unknown)}; scenes are: {', '.join(ids)}")
        return 2
    if a.mode == "full" and not probe_is_current(ep):
        print("full render refused: no probe matches the current timeline, code and data. Run `cc probe` first.")
        return 1
    report: dict = {}
    t0 = time.time()
    try:
        out = render_episode(ep, a.mode, only, report)
    except (scenes.SceneError, RenderError) as e:
        print(f"render failed: {e}")
        return 1
    report["seconds"] = round(time.time() - t0, 1)
    preview = bool(only) or a.no_audio
    if not preview:
        manifest.mark_step(ep, a.mode, started, output=str(out.relative_to(ep)))
    if a.json:
        print(json.dumps(report, ensure_ascii=False))
    else:
        print(f"{a.mode}: {len(report['rendered'])} scene(s) rendered, {len(report['reused'])} reused, "
              f"{report['duration']}s of video in {report['seconds']}s")
        print(f"output: {out}" + ("  (preview only; not recorded as a finished step)" if preview else ""))
    return 0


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
            from .subs import video_still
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
