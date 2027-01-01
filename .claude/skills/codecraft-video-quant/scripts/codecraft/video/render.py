"""Rendering: per-scene MP4s named by content hash, joined into the clean video."""
from __future__ import annotations

import argparse
import hashlib
import json
import multiprocessing
import os
import time
from concurrent.futures import ProcessPoolExecutor
from concurrent.futures.process import BrokenProcessPool
from pathlib import Path

from .. import scenes
from ..episode import fingerprint, manifest, timeline as T
from ..episode.takes import file_digest
from ..facts import decisions
from ..files import part_path, publish
from ..scenes.base import MASCOT
from ..validate import refused
from .ffmpeg import ENCODE, VF, frame_count, RenderError, run_ffmpeg

MAX_WORKERS = 4
MODES = {
    "smoke": {"scale": 0.5, "x264": ["-preset", "veryfast", "-crf", "24"]},
    "full": {"scale": 1.0, "x264": ["-preset", "fast", "-crf", "17"]},
}


def n_frames(spec: dict, fps: int) -> int:
    return max(1, round(float(spec["duration"]) * fps))


def scene_hash(spec: dict, ctx, mode: str = "full") -> str:
    """8 hex chars that change whenever this scene's pixels could change."""
    visual = {k: v for k, v in spec.items() if k not in fingerprint.AUDIO_ONLY_KEYS}
    if ctx.look == "lively" and f'"{MASCOT}' in json.dumps(visual):       # the mascot moves with this very recording
        wav = Path(ctx.ep_dir) / "audio_cache" / f"{spec['id']}.wav"
        visual["voice"] = file_digest(wav) if wav.is_file() else None
    payload = json.dumps({"look": ctx.look, "spec": visual, "size": [ctx.W, ctx.H, ctx.fps, ctx.band, ctx.scale],
                          "theme": ctx.theme, "mode": [mode, MODES[mode]["x264"], VF, ENCODE]},
                         sort_keys=True, ensure_ascii=False)
    return hashlib.sha256((fingerprint.visual_hash(ctx.ep_dir) + payload).encode()).hexdigest()[:8]


def scene_path(ep_dir: Path | str, spec: dict, ctx, mode: str) -> Path:
    return Path(ep_dir) / "build" / "scenes" / mode / f"{spec['id']}-{scene_hash(spec, ctx, mode)}.mp4"


def _encode_scene(spec: dict, ctx, mode: str, out: Path) -> None:
    n = n_frames(spec, ctx.fps)
    part = part_path(out)
    out.parent.mkdir(parents=True, exist_ok=True)
    x264 = ["-c:v", "libx264", *MODES[mode]["x264"], *ENCODE, "-r", str(ctx.fps), "-an", "-f", "mp4", str(part)]
    if spec.get("template") == "External":
        src = Path(ctx.ep_dir) / spec["props"]["file"]
        vf = (f"fps={ctx.fps},scale={ctx.W}:{ctx.H}:force_original_aspect_ratio=decrease,"
              f"pad={ctx.W}:{ctx.H}:(ow-iw)/2:(oh-ih)/2,tpad=stop_mode=clone:stop_duration={spec['duration']},{VF}")
        run_ffmpeg(["-y", "-i", str(src), "-vf", vf, "-frames:v", str(n), *x264])
    else:
        sc = scenes.build_scene(spec, ctx)
        feed = (sc.frame(i / ctx.fps).tobytes() for i in range(n))
        run_ffmpeg(["-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{ctx.W}x{ctx.H}", "-r", str(ctx.fps),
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


def in_parallel(work, jobs: list) -> list:
    """[work(job) for job in jobs], one job a scene, shared out over the machine's cores."""
    workers = min(MAX_WORKERS, os.cpu_count() or 1, len(jobs))
    if workers < 2:
        return [work(j) for j in jobs]
    try:                                                    # multiprocessing.Pool would wait forever for a worker that was killed
        with ProcessPoolExecutor(workers, mp_context=multiprocessing.get_context("spawn")) as pool:
            return list(pool.map(work, jobs))
    except BrokenProcessPool:
        raise RenderError("a worker process was stopped before it finished, most often because the machine ran out of memory. "
                          "Run the command again: scenes already rendered are kept") from None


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
    done = in_parallel(_worker, jobs)
    total = sum(n_frames(s, ctx.fps) for s in specs)
    names = [paths[s["id"]].name for s in specs]
    tag = hashlib.sha256("\n".join(names).encode()).hexdigest()[:8]
    out = ep_dir / "build" / f"{tl['episode']['slug']}-{mode}-clean-{tag}.mp4"
    if frame_count(out) != total:
        listing = paths[specs[0]["id"]].parent / f"concat-{tag}.txt"
        listing.write_text("".join(f"file '{n}'\n" for n in names), encoding="utf-8")
        part = part_path(out)
        run_ffmpeg(["-y", "-f", "concat", "-safe", "0", "-i", str(listing), "-c", "copy",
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
        if why := decisions.refusal(ep, "full render"):
            print(why + "\n`cc render --mode smoke` still works for previews.")
            return 1
    started = fingerprint.compute(ep)
    if refused(ep, "nothing rendered", require_audio=not a.no_audio):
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
