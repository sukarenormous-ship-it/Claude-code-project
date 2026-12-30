"""Final QC: measure the finished, subtitled video against the delivery spec."""
from __future__ import annotations

import argparse
import json
import re
import subprocess
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

from . import fingerprint, manifest, probe, render, scenes, sound, subs
from . import timeline as T
from .core import Problem
from .theme import FORMATS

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


def _load_whisper():
    """A function wav path -> transcript, or None when faster-whisper is not installed."""
    try:
        from faster_whisper import WhisperModel
    except ImportError:
        return None
    model = WhisperModel("small", device="cpu", compute_type="int8")
    return lambda wav: " ".join(s.text for s in model.transcribe(str(wav), language="th")[0])


def _asr_notices(ep_dir: Path, tl: dict) -> list[str]:
    listen = _load_whisper()
    if listen is None:
        return ["pronunciation check skipped: faster-whisper is not installed; listen to the narration yourself"]
    out = []
    for s in tl["scenes"]:
        if not s.get("display_text"):
            continue
        heard = re.sub(r"\s+", "", listen(ep_dir / "audio_cache" / f"{s['id']}.wav")).lower()
        missing = [w for w in T.cue_parts(s["display_text"]) if w.lower() not in heard]
        if missing:
            out.append(f"[{s['id']}] not heard as written, listen to: {', '.join(missing)}")
    return out


def inspect(ep_dir: Path | str, video: Path) -> dict:
    """Every check on one video: {"problems": [Problem], "notices": [str], "measured": {...}}."""
    ep_dir, video = Path(ep_dir), Path(video)
    tl = T.load(ep_dir)
    f, ctx = FORMATS[tl["episode"]["format"]], T.make_ctx(tl, ep_dir)
    problems: list[Problem] = []
    notices: list[str] = []
    measured: dict = {}

    def bad(field, message, sid="episode"):
        problems.append(Problem(sid, field, message))

    v, a = _streams(video)
    pool = ThreadPoolExecutor(4)            # each of these decodes the whole file, so run them side by side
    frozen, black = pool.submit(probe.freezes, video), pool.submit(_black, video)
    if a:
        level_job, hiss_job = pool.submit(sound.measure, video), pool.submit(sound.silence_hiss_db, ep_dir, video)
    pool.shutdown(wait=False)
    if v.get("r_frame_rate") != f"{f['fps']}/1":
        bad("fps", f"is {v.get('r_frame_rate')}, must be {f['fps']}/1")
    if (v.get("width"), v.get("height")) != (f["W"], f["H"]):
        bad("size", f"is {v.get('width')}x{v.get('height')}, must be {f['W']}x{f['H']}")
    want = {"codec_name": "h264", "profile": "High", "pix_fmt": "yuv420p", "color_space": "bt709"}
    if wrong := [f"{k} {v.get(k)} (must be {x})" for k, x in want.items() if v.get(k) != x]:
        bad("video", "; ".join(wrong))
    total, length = T.total_duration(tl), float(v.get("duration") or 0)
    if abs(length - total) > 1 / f["fps"] + 1e-3:
        bad("duration", f"video is {length:.3f}s but the timeline is {total:.3f}s")

    stub = manifest.read(ep_dir).get("tts_backend") == "stub"
    if not a:
        bad("audio", "there is no audio stream")
    else:
        if (a.get("codec_name"), a.get("sample_rate")) != ("aac", "48000"):
            bad("audio", f"is {a.get('codec_name')} at {a.get('sample_rate')} Hz, must be aac at 48000 Hz")
        if abs(float(a.get("duration") or 0) - length) > 1 / f["fps"] + 1e-3:
            bad("audio", f"is {float(a.get('duration') or 0):.3f}s long but the video is {length:.3f}s")
        level = level_job.result()
        measured.update(level, hiss_db=round(hiss_job.result(), 1))
        if level["true_peak"] > sound.MAX_TP_AFTER_AAC:
            bad("true_peak", f"is {level['true_peak']} dBTP, must be at most {sound.MAX_TP_AFTER_AAC}")
        if stub:
            notices.append("narration is silent stub audio: loudness not judged, and `cc pack` will refuse it")
        elif abs(level["lufs"] - sound.TARGET_LUFS) > 1:
            bad("loudness", f"is {level['lufs']} LUFS, must be {sound.TARGET_LUFS:g} within 1")
        if not tl["episode"].get("bgm") and measured["hiss_db"] >= sound.MAX_HISS_DB:
            bad("hiss", f"above 6 kHz in the pauses is {measured['hiss_db']} dBFS, must be below {sound.MAX_HISS_DB:g}")

    for hit in frozen.result():
        bad("freeze", f"nothing moves for {hit['duration'] or probe.FREEZE_SECONDS}s from {hit['start']}s",
            T.scene_at(tl, hit["start"] + 0.01)[0]["id"])
    for start, end in black.result():
        bad("black", f"frames from {start}s to {end}s", T.scene_at(tl, start + 0.01)[0]["id"])

    for s in tl["scenes"]:
        if s.get("template") in ("ChartReveal", "MetricCallout"):
            sc = scenes.build_scene(s, ctx)
            if not any(b.id == "source_label" for b in sc.boxes(sc.dur - 1 / ctx.fps)):
                bad("source_label", "the chart or number shows no source label", s["id"])
        if s.get("display_text"):
            try:
                cues = subs.cues_for_scene(s, f["sub_max_w"], tl["episode"]["subtitle_style"])
            except subs.SubsError as e:
                bad("subtitles", str(e), s["id"])
                continue
            if any(y.start < x.end - 1e-6 for x, y in zip(cues, cues[1:])):
                bad("subtitles", "two cues are on screen at once", s["id"])
    notices += _asr_notices(ep_dir, tl)
    return {"problems": problems, "notices": notices, "measured": measured}


def run(ep_dir: Path | str, video: Path) -> list[Problem]:
    return inspect(ep_dir, video)["problems"]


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
    part = render.part_path(out)
    part.write_text(json.dumps(result, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    render.publish(part, out)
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
