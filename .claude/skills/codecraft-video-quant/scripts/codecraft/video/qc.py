"""Final QC: measure the finished, subtitled video against the delivery spec."""
from __future__ import annotations

import argparse
import json
import re
import subprocess
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

from .. import scenes
from ..drawing.core import Problem
from ..drawing.theme import FORMATS
from ..episode import fingerprint, manifest, subtitle_cues, takes, timeline as T
from ..files import write_json
from ..voice import transcript
from . import probe, sound

BLACK = "blackdetect=d=0.1:pix_th=0.02"     # low enough that the dark theme's background is not "black"


def _streams(video: Path) -> tuple[dict, dict]:
    r = subprocess.run(["ffprobe", "-v", "error", "-show_streams", "-of", "json", str(video)],
                       capture_output=True, text=True, check=True)
    by_type: dict = {}
    for s in json.loads(r.stdout)["streams"]:
        by_type.setdefault(s["codec_type"], s)
    return by_type.get("video", {}), by_type.get("audio", {})


def _black(video: Path) -> list[tuple[float, float]]:
    r = subprocess.run(["ffmpeg", "-v", "info", "-nostdin", "-i", str(video), "-map", "0:v:0", "-vf", BLACK,
                        "-f", "null", "-"], capture_output=True, text=True)
    return [(float(a), float(b)) for a, b in re.findall(r"black_start:([\d.]+) black_end:([\d.]+)", r.stderr)]


def _voice_notices(ep_dir: Path, tl: dict) -> list[str]:
    """What `cc tts` heard in each take: a hint for the ear, never a failure."""
    out, unheard = [], []
    for s in [s for s in tl["scenes"] if s.get("display_text")]:
        words = takes.heard_words(ep_dir, s["id"])
        if words is None:
            unheard.append(s["id"])
        elif misread := transcript.match(s["display_text"], words)["misread"]:
            out.append(f"[{s['id']}] not heard as written, listen to: {', '.join(misread)}")
    return out + ([f"nobody has listened back to {', '.join(unheard)}; listen to the narration yourself"] if unheard else [])


def _picture(v: dict, spec: dict, total: float):
    """The picture as delivered: frame rate, size, coding and length."""
    if v.get("r_frame_rate") != f"{spec['fps']}/1":
        yield Problem("episode", "fps", f"is {v.get('r_frame_rate')}, must be {spec['fps']}/1")
    if (v.get("width"), v.get("height")) != (spec["W"], spec["H"]):
        yield Problem("episode", "size", f"is {v.get('width')}x{v.get('height')}, must be {spec['W']}x{spec['H']}")
    want = {"codec_name": "h264", "profile": "High", "pix_fmt": "yuv420p", "color_space": "bt709"}
    if wrong := [f"{k} {v.get(k)} (must be {x})" for k, x in want.items() if v.get(k) != x]:
        yield Problem("episode", "video", "; ".join(wrong))
    length = float(v.get("duration") or 0)
    if abs(length - total) > 1 / spec["fps"] + 1e-3:
        yield Problem("episode", "duration", f"video is {length:.3f}s but the timeline is {total:.3f}s")


def _sound(a: dict, length: float, fps: int, measured: dict, voiced: bool, music: bool):
    """The sound as delivered: coding, length, level and hiss."""
    if (a.get("codec_name"), a.get("sample_rate")) != ("aac", "48000"):
        yield Problem("episode", "audio", f"is {a.get('codec_name')} at {a.get('sample_rate')} Hz, must be aac at 48000 Hz")
    if abs(float(a.get("duration") or 0) - length) > 1 / fps + 1e-3:
        yield Problem("episode", "audio", f"is {float(a.get('duration') or 0):.3f}s long but the video is {length:.3f}s")
    if measured["true_peak"] > sound.MAX_TP_AFTER_AAC:
        yield Problem("episode", "true_peak", f"is {measured['true_peak']} dBTP, must be at most {sound.MAX_TP_AFTER_AAC}")
    if voiced and abs(measured["lufs"] - sound.TARGET_LUFS) > 1:
        yield Problem("episode", "loudness", f"is {measured['lufs']} LUFS, must be {sound.TARGET_LUFS:g} within 1")
    if not music and measured["hiss_db"] >= sound.MAX_HISS_DB:
        yield Problem("episode", "hiss", f"above 6 kHz in the pauses is {measured['hiss_db']} dBFS, must be below {sound.MAX_HISS_DB:g}")


def _scenes(tl: dict, ctx, spec: dict):
    """What each scene has to show: where its numbers come from, and subtitles that fit."""
    for s in tl["scenes"]:
        if s.get("template") in ("ChartReveal", "MetricCallout"):
            sc = scenes.build_scene(s, ctx)
            if not any(b.id == "source_label" for b in sc.boxes(sc.dur - 1 / ctx.fps)):
                yield Problem(s["id"], "source_label", "the chart or number shows no source label")
        if not s.get("display_text"):
            continue
        try:
            cues = subtitle_cues.cues_for_scene(s, spec["sub_max_w"], tl["episode"]["subtitle_style"])
        except subtitle_cues.SubsError as e:
            yield Problem(s["id"], "subtitles", str(e))
            continue
        if any(y.start < x.end - 1e-6 for x, y in zip(cues, cues[1:])):
            yield Problem(s["id"], "subtitles", "two cues are on screen at once")


def inspect(ep_dir: Path | str, video: Path) -> dict:
    """Every check on one video: {"problems": [Problem], "notices": [str], "measured": {...}}."""
    ep_dir, video = Path(ep_dir), Path(video)
    tl = T.load(ep_dir)
    spec, silent = FORMATS[tl["episode"]["format"]], manifest.read(ep_dir).get("tts_backend") == "stub"
    v, a = _streams(video)
    with ThreadPoolExecutor(4) as pool:     # each of these decodes the whole file, so run them side by side
        frozen, black = pool.submit(probe.freezes, video), pool.submit(_black, video)
        heard = [pool.submit(sound.measure, video), pool.submit(sound.silence_hiss_db, ep_dir, video)] if a else []
    measured = {**heard[0].result(), "hiss_db": round(heard[1].result(), 1)} if a else {}
    where = lambda seconds: T.scene_at(tl, seconds + 0.01)[0]["id"]
    problems = [*_picture(v, spec, T.total_duration(tl)),
                *(_sound(a, float(v.get("duration") or 0), spec["fps"], measured, not silent, bool(tl["episode"].get("bgm"))) if a else
                  [Problem("episode", "audio", "there is no audio stream")]),
                *(Problem(where(hit["start"]), "freeze", f"nothing moves for {hit['duration'] or probe.FREEZE_SECONDS}s from {hit['start']}s")
                  for hit in frozen.result()),
                *(Problem(where(start), "black", f"frames from {start}s to {end}s") for start, end in black.result()),
                *_scenes(tl, T.make_ctx(tl, ep_dir), spec)]
    notices = _voice_notices(ep_dir, tl) if not silent else \
        ["narration is silent stub audio: loudness not judged, and `cc pack` will refuse it"] if a else []
    return {"problems": problems, "notices": notices, "measured": measured}


def qc_main(argv: list[str]) -> int:
    """cc qc <episode_dir> [--json]"""
    ap = argparse.ArgumentParser(prog="cc qc", description="Check the finished video against the delivery spec.")
    ap.add_argument("episode_dir")
    ap.add_argument("--json", action="store_true", help="print a short machine-readable result")
    a = ap.parse_args(argv)
    ep = Path(a.episode_dir)
    started = fingerprint.compute(ep)
    video = manifest.current_output(ep, "subs")
    if video is None:
        print("no subtitled video matches the current timeline. Run `cc subs` first.")
        return 1
    r = inspect(ep, video)
    ok = not r["problems"]
    result = {"pass": ok, "video": str(video.relative_to(ep)), "problems": [str(p) for p in r["problems"]],
              "notices": r["notices"], "measured": r["measured"]}
    out = ep / "build" / "qc.json"
    write_json(out, result)
    if ok:
        manifest.mark_step(ep, "qc", started, output=str(video.relative_to(ep)))
    if a.json:
        print(json.dumps(result, ensure_ascii=False))
    else:
        for p in result["problems"]:
            print(f"FAIL {p}")
        for n in r["notices"]:
            print(f"note: {n}")
        m = r["measured"]
        if m:
            print(f"loudness {m['lufs']} LUFS, true peak {m['true_peak']} dBTP, hiss in pauses {m['hiss_db']} dBFS")
        print(f"{'PASS' if ok else 'FAIL'}: {video}")
        if ok:
            print("Still to do by eye and ear: compare every number on screen with its source; listen on headphones.")
    return 0 if ok else 1
