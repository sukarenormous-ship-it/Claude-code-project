"""Sound: place narration, effects and music on one 48 kHz timeline, set loudness, and mux AAC."""
from __future__ import annotations

import argparse
import hashlib
import json
import re
import subprocess
import tempfile
import wave
from pathlib import Path

import numpy as np

from ..episode import fingerprint, manifest, timeline as T
from ..validate import validate
from ..voice.wav import read_wav
from . import ffmpeg, render

SR = 48000
TARGET_LUFS, TARGET_TP = -16.0, -2.5
MAX_TP_AFTER_AAC = -2.0
SFX_BELOW_VO_DB = 13.5              # spec: 12-15 dB
BGM_BELOW_VO_DB = 20.0
BGM_DIP_DB = 6.0                    # further down during the scene that states the rule
MAX_HISS_DB = -50.0
QUIET_PERCENTILE = 5               # the quietest 5% of a narrated scene is taken as its background
SILENT_VO_DB = -26.0                # stand-in level when the narration is a silent stub


class SoundError(Exception):
    pass


# ---- building the tracks ----

def synth_sfx(name: str, sr: int = SR) -> np.ndarray:
    """A short, clean interface sound. Same name, same samples."""
    def tone(freq, seconds, decay):
        t = np.arange(int(seconds * sr)) / sr
        return np.sin(2 * np.pi * np.cumsum(np.broadcast_to(freq(t), t.shape)) / sr) * np.exp(-t * decay)
    if name == "click":
        x = tone(lambda t: 1800.0 + 0 * t, 0.045, 110)
    elif name == "tick":
        x = tone(lambda t: 2600.0 + 0 * t, 0.030, 170)
    elif name == "pop":
        x = tone(lambda t: 260 + 520 * np.exp(-t * 45), 0.120, 38)
    elif name == "blip":
        x = tone(lambda t: np.where(t < 0.05, 880.0, 1320.0), 0.130, 24)
    else:
        raise ValueError(f"unknown sfx {name!r}; choose one of: click, tick, pop, blip")
    fade_in, fade_out = int(0.002 * sr), int(0.010 * sr)
    x[:fade_in] *= np.linspace(0, 1, fade_in)
    x[-fade_out:] *= np.linspace(1, 0, fade_out)
    return 0.9 * x / np.abs(x).max()


def active_rms_db(x: np.ndarray) -> float:
    """RMS level in dBFS of the parts that actually sound (within 30 dB of the loudest 20 ms)."""
    n = SR // 50
    blocks = np.sqrt((x[: len(x) // n * n].reshape(-1, n) ** 2).mean(axis=1))
    if not len(blocks) or blocks.max() < 1e-5:
        return -120.0
    on = blocks[blocks > blocks.max() * 10 ** (-30 / 20)]
    return float(20 * np.log10(np.sqrt((on ** 2).mean())))


def _empty(tl: dict) -> np.ndarray:
    return np.zeros(round(T.total_duration(tl) * SR))


def _add(track: np.ndarray, x: np.ndarray, at: float) -> None:
    i = round(at * SR)
    n = min(len(x), len(track) - i)
    if n > 0:
        track[i:i + n] += x[:n]


def build_vo_track(ep_dir: Path | str) -> np.ndarray:
    """Every scene's narration at scene start + LEAD_IN."""
    tl = T.load(ep_dir)
    track, starts = _empty(tl), T.scene_starts(tl)
    for s in tl["scenes"]:
        if s.get("display_text"):
            x, sr = read_wav(Path(ep_dir) / "audio_cache" / f"{s['id']}.wav")
            if sr != SR:
                raise SoundError(f"[{s['id']}] audio_cache/{s['id']}.wav is {sr} Hz, not {SR}; run `cc tts`")
            _add(track, x, starts[s["id"]] + T.LEAD_IN)
    return track


def _vo_level(ep_dir) -> float:
    level = active_rms_db(build_vo_track(ep_dir))
    return level if level > -60 else SILENT_VO_DB


def sfx_events(tl: dict) -> list[tuple[float, str]]:
    starts = T.scene_starts(tl)
    return sorted((starts[s["id"]] + T.resolve_at(fx["at"], s["duration"], T.marker_times(s)), fx["name"])
                  for s in tl["scenes"] for fx in s.get("sfx") or [])


def build_sfx_track(ep_dir: Path | str) -> np.ndarray:
    tl = T.load(ep_dir)
    track = _empty(tl)
    level = _vo_level(ep_dir) - SFX_BELOW_VO_DB
    for at, name in sfx_events(tl):
        x = synth_sfx(name)
        _add(track, x * 10 ** ((level - active_rms_db(x)) / 20), at)
    return track


def _decode(path: Path) -> np.ndarray:
    """Any audio file as 48 kHz mono float."""
    r = subprocess.run(["ffmpeg", "-v", "error", "-nostdin", "-i", str(path), "-map", "0:a:0", "-ac", "1",
                        "-ar", str(SR), "-f", "f32le", "-"], capture_output=True)
    if r.returncode != 0 or not r.stdout:
        raise SoundError(f"{path} is not readable audio: {r.stderr.decode(errors='replace').strip()[-300:]}")
    return np.frombuffer(r.stdout, dtype=np.float32).astype(np.float64)


def build_bgm_track(ep_dir: Path | str) -> np.ndarray:
    """Music under the voice: looped to length, dipping where the rule is stated. Silence if none is set."""
    tl = T.load(ep_dir)
    track, bgm = _empty(tl), tl["episode"].get("bgm")
    if not bgm:
        return track
    x, fade = _decode(Path(ep_dir) / bgm["file"]), int(0.5 * SR)
    x = x * 10 ** ((_vo_level(ep_dir) - BGM_BELOW_VO_DB - active_rms_db(x)) / 20)
    if len(x) > 2 * fade:                    # overlap the loop ends so the joins are not heard
        edge = np.sin(np.linspace(0, np.pi / 2, fade))
        x[:fade] *= edge
        x[-fade:] *= edge[::-1]
        step = len(x) - fade
    else:
        step = len(x)
    for i in range(0, len(track), step):
        _add(track, x, i / SR)
    points = [(0.0, 0.0), (1.0, 1.0)]        # gain over time: fade in, dip, fade out
    dip, starts, end = 10 ** (-BGM_DIP_DB / 20), T.scene_starts(tl), T.total_duration(tl)
    gain = np.interp(np.arange(len(track)) / SR, *zip(*points, (max(1.0, end - 1.5), 1.0), (end, 0.0)))
    for s in tl["scenes"]:
        if s.get("beat") == "rule":
            a, b = starts[s["id"]], starts[s["id"]] + s["duration"]
            gain *= np.interp(np.arange(len(track)) / SR, (a - 0.4, a, b, b + 0.4), (1, dip, dip, 1))
    return track * gain


# ---- level ----

def limit(x: np.ndarray, ceiling: float) -> np.ndarray:
    """Look-ahead peak limiter: gain dips smoothly around peaks and is 1 everywhere else."""
    n = SR // 1000
    pad = -len(x) % n
    peaks = np.abs(np.pad(x, (0, pad))).reshape(-1, n).max(axis=1)
    need = np.minimum(1.0, ceiling / np.maximum(peaks, 1e-12))
    hold, smooth = 8, 7                       # ms each side; the smoothing never reaches past the hold
    held = np.lib.stride_tricks.sliding_window_view(np.pad(need, hold, constant_values=1.0), 2 * hold + 1).min(axis=1)
    win = np.hanning(2 * smooth + 1)
    gain = np.convolve(np.pad(held, smooth, mode="edge"), win / win.sum(), mode="valid")
    full = np.interp(np.arange(len(x)), np.arange(len(gain)) * n + n / 2, gain)
    return np.clip(x * full, -ceiling, ceiling)


def write_stereo(path: Path, x: np.ndarray) -> None:
    """16-bit 48 kHz stereo WAV. A mono track is written to both channels."""
    if x.ndim == 1:
        x = np.stack([x, x], axis=1)
    with wave.open(str(path), "wb") as w:
        w.setnchannels(2)
        w.setsampwidth(2)
        w.setframerate(SR)
        w.writeframes((np.clip(x, -1, 1) * 32767).round().astype(np.int16).tobytes())


def _loudnorm(path: Path, extra: str = "", out: Path | None = None) -> dict:
    """Run one loudnorm pass and return the numbers it prints."""
    spec = f"loudnorm=I={TARGET_LUFS:g}:TP={TARGET_TP:g}:LRA=20{extra}:print_format=json"
    sink = ["-ar", str(SR), "-c:a", "pcm_s16le", "-f", "wav", str(out)] if out else ["-f", "null", "-"]
    r = subprocess.run(["ffmpeg", "-v", "info", "-hide_banner", "-nostdin", "-y", "-i", str(path), "-map", "0:a:0",
                        "-af", spec, *sink], capture_output=True, text=True)
    m = re.search(r"\{[^{}]*\"input_i\"[^{}]*\}", r.stderr)
    if r.returncode != 0 or not m:
        raise SoundError(f"loudnorm failed: {r.stderr.strip()[-400:]}")
    return json.loads(m.group(0))


def measure(path: Path | str) -> dict:
    """Integrated loudness (LUFS), true peak (dBTP) and loudness range of a file's audio."""
    d = _loudnorm(Path(path))
    num = {k: float(d[k]) for k in ("input_i", "input_tp", "input_lra")}
    return {"lufs": max(-99.0, num["input_i"]), "true_peak": max(-99.0, num["input_tp"]), "lra": num["input_lra"]}


def silence_hiss_db(ep_dir: Path | str, path: Path | str) -> float:
    """Steady level above 6 kHz under the voice (effects excluded): recording hiss, in dBFS.

    Two places are measured: the silence between scenes, which the toolkit adds itself, and the
    quietest moments inside each narrated scene, which is where a noisy recording shows.
    """
    tl, x = T.load(ep_dir), _decode(Path(path))
    starts, fx = T.scene_starts(tl), [t for t, _ in sfx_events(tl)]
    worst = -120.0
    for s in tl["scenes"]:
        a, b = starts[s["id"]], starts[s["id"]] + s["duration"]
        for lo, hi in ((a + 0.05, a + T.LEAD_IN - 0.05), (b - T.HOLD + 0.1, b - 0.05)):
            if any(lo - 0.2 < t < hi + 0.05 for t in fx):
                continue
            seg = x[round(lo * SR):round(hi * SR)]
            if len(seg) < 1024:
                continue
            win = np.hanning(len(seg))
            power = np.abs(np.fft.rfft(seg * win)) ** 2
            high = power[np.fft.rfftfreq(len(seg), 1 / SR) >= 6000].sum()
            worst = max(worst, 10 * np.log10(2 * high / (len(seg) * (win ** 2).sum()) + 1e-12))
        if s.get("display_text"):
            size, win = 2048, np.hanning(2048)
            voiced = x[round((a + T.LEAD_IN) * SR):round((b - T.HOLD) * SR)]
            at = np.arange(0, len(voiced) - size, size // 2)
            at = [i for i in at if not any(-0.4 < a + T.LEAD_IN + i / SR - t < 0.4 for t in fx)] if fx else at
            if len(at) >= 8:
                power = np.abs(np.fft.rfft(np.stack([voiced[i:i + size] for i in at]) * win, axis=1)) ** 2
                high = power[:, np.fft.rfftfreq(size, 1 / SR) >= 6000].sum(axis=1)
                floor = np.percentile(high, QUIET_PERCENTILE)
                worst = max(worst, 10 * np.log10(2 * floor / (size * (win ** 2).sum()) + 1e-12))
    return float(worst)


# ---- the mix ----

def _master(x: np.ndarray, tmp: Path, voiced: bool) -> tuple[Path, dict]:
    """Two-pass loudnorm in linear mode. Peaks are limited first so one fixed gain is enough.

    Without a voice there is nothing to normalise to: effects alone would be blown up to full level.
    """
    raw, out = tmp / "raw.wav", tmp / "master.wav"
    peak = np.abs(x).max()
    if peak > 0.95:
        x = x * 0.95 / peak
    write_stereo(raw, x)
    if not voiced:
        return raw, {"normalized": False, "passes": 0, "linear": None, "gain_db": 0.0}
    first = _loudnorm(raw)
    for _ in range(4):
        gain = TARGET_LUFS - float(first["input_i"])
        if float(first["input_tp"]) + gain <= TARGET_TP - 0.1:
            break
        x = limit(x, 10 ** ((TARGET_TP - 0.6 - gain) / 20))
        write_stereo(raw, x)
        first = _loudnorm(raw)
    second = _loudnorm(raw, f":linear=true:measured_I={first['input_i']}:measured_TP={first['input_tp']}"
                            f":measured_LRA={first['input_lra']}:measured_thresh={first['input_thresh']}"
                            f":offset={first['target_offset']}", out)
    linear = second["normalization_type"] == "linear"
    if not linear:
        raise SoundError("loudnorm fell back to dynamic mode, which pumps the voice; "
                         f"first pass measured {first['input_i']} LUFS, {first['input_tp']} dBTP, LRA {first['input_lra']}")
    return out, {"normalized": True, "passes": 2, "linear": True,
                 "gain_db": round(TARGET_LUFS - float(first["input_i"]), 2)}


def write_sources(ep_dir: Path | str) -> Path:
    """sources.json: where every sound came from and under what licence."""
    ep_dir = Path(ep_dir)
    tl = T.load(ep_dir)
    voice, bgm = tl["episode"]["voice"], tl["episode"].get("bgm")
    rows = [{"kind": "voice", "name": voice.get("name") or voice["backend"], "source": voice["backend"],
             "license": {"local": "generated for this episode with VoxCPM2 and the channel's own synthetic voice",
                         "gemini": "generated for this episode", "file": "recorded by the user",
                         "stub": "silent placeholder"}[voice["backend"]]}]
    rows += [{"kind": "sfx", "name": n, "source": "numpy_synth", "license": "generated by this toolkit"}
             for n in sorted({n for _, n in sfx_events(tl)})]
    if bgm:
        rows.append({"kind": "bgm", "name": bgm["file"], **{k: bgm[k] for k in ("source", "license", "attribution")
                                                             if k in bgm}})
    out = ep_dir / "sources.json"
    part = ffmpeg.part_path(out)
    part.write_text(json.dumps(rows, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    ffmpeg.publish(part, out)
    return out


def _report_path(mixed: Path) -> Path:
    return mixed.with_suffix(".mix.json")


def mix_report(mixed: Path) -> dict:
    return json.loads(_report_path(Path(mixed)).read_text(encoding="utf-8"))


def mix(ep_dir: Path | str, video: Path) -> Path:
    """Add the mastered soundtrack to a clean video. Picture is copied, not re-encoded."""
    ep_dir, video = Path(ep_dir), Path(video)
    tag = hashlib.sha256(f"{fingerprint.compute(ep_dir)}{video.name}".encode()).hexdigest()[:8]
    out = ep_dir / "build" / f"{video.name.split('-clean-')[0]}-mixed-{tag}.mp4"
    frames = ffmpeg.frame_count(video)
    write_sources(ep_dir)
    if ffmpeg.frame_count(out) == frames and _report_path(out).is_file():
        return out
    vo = build_vo_track(ep_dir)
    track = vo + build_sfx_track(ep_dir) + build_bgm_track(ep_dir)
    part = ffmpeg.part_path(out)
    with tempfile.TemporaryDirectory(dir=ep_dir / "build") as tmp:
        master, report = _master(track, Path(tmp), voiced=active_rms_db(vo) > -60)
        ffmpeg.run_ffmpeg(["-y", "-i", str(video), "-i", str(master), "-map", "0:v:0", "-map", "1:a:0",
                            "-c:v", "copy", "-c:a", "aac", "-b:a", "256k", "-ar", str(SR), "-ac", "2",
                            "-movflags", "+faststart", "-f", "mp4", str(part)])
    got = measure(part)
    report.update(got, hiss_db=round(silence_hiss_db(ep_dir, part), 1), bgm=bool(T.load(ep_dir)["episode"].get("bgm")))
    if got["true_peak"] > MAX_TP_AFTER_AAC:
        raise SoundError(f"true peak after AAC is {got['true_peak']} dBTP; the limit is {MAX_TP_AFTER_AAC}")
    if report["normalized"] and abs(got["lufs"] - TARGET_LUFS) > 1:
        raise SoundError(f"loudness is {got['lufs']} LUFS; the target is {TARGET_LUFS:g} within 1")
    if not report["bgm"] and report["hiss_db"] >= MAX_HISS_DB:
        raise SoundError(f"hiss above 6 kHz in the pauses is {report['hiss_db']} dBFS; it must be below "
                         f"{MAX_HISS_DB:g}. Clean the narration recording, then run `cc tts` again")
    _report_path(out).write_text(json.dumps(report, indent=2) + "\n", encoding="utf-8")
    ffmpeg.publish(part, out)
    return out


def mix_main(argv: list[str]) -> int:
    """cc mix <episode_dir> [--mode full|smoke] [--json]"""
    ap = argparse.ArgumentParser(prog="cc mix", description="Add narration, effects and music to the clean video "
                                 "and set loudness. Writes sources.json.")
    ap.add_argument("episode_dir")
    ap.add_argument("--mode", choices=("full", "smoke"), default="full",
                    help="smoke: a quick half-size preview, not recorded as the step")
    ap.add_argument("--json", action="store_true", help="print a short machine-readable result")
    a = ap.parse_args(argv)
    ep = Path(a.episode_dir)
    started = fingerprint.compute(ep) if (ep / "timeline.json").is_file() else ""
    if problems := validate(ep):
        print(f"timeline has {len(problems)} problem(s); nothing mixed:")
        for p in problems:
            print(f"  {p}")
        return 1
    try:
        video = render.render_episode(ep, "smoke") if a.mode == "smoke" else manifest.current_output(ep, "full")
        if video is None:
            print("no full render matches the current timeline. Run `cc render --mode full` first.")
            return 1
        out = mix(ep, video)
    except (SoundError, ffmpeg.RenderError) as e:
        print(f"mix failed: {e}")
        return 1
    r = mix_report(out)
    if a.mode == "full":
        manifest.mark_step(ep, "mix", started, output=str(out.relative_to(ep)), lufs=r["lufs"], true_peak=r["true_peak"])
    if a.json:
        print(json.dumps({"output": str(out), **r}))
    else:
        print(f"loudness {r['lufs']} LUFS, true peak {r['true_peak']} dBTP, hiss in pauses {r['hiss_db']} dBFS"
              + ("" if r["normalized"] else "  (narration is silent: loudness not set)"))
        print(f"output: {out}" + ("  (preview only)" if a.mode == "smoke" else ""))
    return 0
