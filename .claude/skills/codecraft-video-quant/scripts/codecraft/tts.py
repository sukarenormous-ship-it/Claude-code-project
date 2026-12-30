"""Per-scene narration: synthesize or import, check, cache, and time every scene from its audio."""
from __future__ import annotations

import argparse
import base64
import hashlib
import json
import os
import shutil
import subprocess
import tempfile
import urllib.error
import urllib.request
import wave
from pathlib import Path

import numpy as np

from . import manifest, voice as local_voice
from . import timeline as T
from .theme import FORMATS
from .timeline import apply_pronunciation, cache_key  # noqa: F401  (part of this module's interface)
from .validate import validate

SR = 48000
F0_RANGE = {"male": (85, 155), "female": (165, 255)}
STUB_CHARS_PER_SECOND = 14          # rough Thai narration pace, used only to size silent placeholders
# https://aistudio.google.com/docs/speech-generation (read 2026-12-30)
GEMINI_URL = "https://generativelanguage.googleapis.com/v1beta/interactions"
GEMINI_TIMEOUT = 180
MAX_TAKES = 3                       # readings of one scene by the local voice before a person is asked


class TTSError(Exception):
    """A take could not be made or was rejected. The message names the scene."""


class NeedsApproval(Exception):
    """A paid call was needed but not confirmed, or the key is missing."""


# ---- audio helpers ----

def read_wav(path: Path) -> tuple[np.ndarray, int]:
    """A 16-bit WAV as mono float (-1..1) and its sample rate."""
    with wave.open(str(path), "rb") as w:
        sr, ch = w.getframerate(), w.getnchannels()
        data = np.frombuffer(w.readframes(w.getnframes()), dtype=np.int16).astype(np.float64) / 32768
    return (data.reshape(-1, ch).mean(axis=1) if ch > 1 else data), sr


def write_wav(path: Path, samples: np.ndarray, sr: int = SR) -> None:
    with wave.open(str(path), "wb") as w:
        w.setnchannels(1)
        w.setsampwidth(2)
        w.setframerate(sr)
        w.writeframes((np.clip(samples, -1, 1) * 32767).astype(np.int16).tobytes())


def to_48k_mono(src: Path, dst: Path) -> None:
    r = subprocess.run(["ffmpeg", "-v", "error", "-nostdin", "-y", "-i", str(src), "-ac", "1", "-ar", str(SR),
                        "-c:a", "pcm_s16le", "-f", "wav", str(dst)], capture_output=True, text=True)
    if r.returncode != 0:
        raise TTSError(f"{src} is not readable audio: {r.stderr.strip()[-300:]}")


def f0_median(wav_path: Path | str) -> float:
    """Median voice pitch in Hz over the voiced frames (autocorrelation), or 0.0 if none."""
    x, sr = read_wav(Path(wav_path))
    size, hop = int(sr * 0.05), int(sr * 0.02)
    lo, hi = int(sr / 400), int(sr / 60)
    if len(x) < size or np.abs(x).max() < 1e-3:
        return 0.0
    frames = np.lib.stride_tricks.sliding_window_view(x, size)[::hop]
    rms = np.sqrt((frames ** 2).mean(axis=1))
    pitches = []
    n_fft = 2 ** int(np.ceil(np.log2(size * 2)))
    for f in frames[rms > max(1e-3, 0.25 * rms.max())]:
        f = f - f.mean()
        ac = np.fft.irfft(np.abs(np.fft.rfft(f, n_fft)) ** 2)[:hi + 2]
        ac = ac / ((ac[0] or 1.0) * (1 - np.arange(len(ac)) / size))      # undo the window's taper
        peak = ac[lo:hi + 1].max()
        if peak < 0.5:
            continue                                                      # unvoiced
        # first local maximum close to the best one, so a multiple of the period is not taken
        for k in range(lo, hi + 1):
            if ac[k] >= 0.9 * peak and ac[k] >= ac[k - 1] and ac[k] >= ac[k + 1]:
                pitches.append(sr / k)
                break
    return float(np.median(pitches)) if pitches else 0.0


# ---- backends: each writes a 48 kHz mono WAV to `out` ----

def _stub(text: str, out: Path) -> None:
    write_wav(out, np.zeros(int(SR * max(1.0, len(text) / STUB_CHARS_PER_SECOND))))


def gemini_body(text: str, voice: dict) -> dict:
    item: dict = {"type": "text", "text": text}
    speed = float(voice.get("speed", 1.0))
    style = [voice["style"]] if voice.get("style") else []
    if speed != 1.0:        # the API has no numeric speed: pace is asked for in words
        style.append(f"speaking {'faster' if speed > 1 else 'slower'} than normal, about {speed:g}x pace")
    if style:
        item["annotations"] = [{"type": "speech_metadata", "style": ", ".join(style)}]
    return {"model": voice["model"], "input": [{"type": "user_input", "content": [item]}],
            "response_format": {"type": "audio"},
            "generation_config": {"speech_config": [{"voice": voice["name"]}]}}


def _gemini(sid: str, text: str, voice: dict, raw: Path) -> None:
    """Fetch one take and write the bytes as received: they are paid for before anything can reject them."""
    req = urllib.request.Request(GEMINI_URL, method="POST",
                                 data=json.dumps(gemini_body(text, voice), ensure_ascii=False).encode("utf-8"),
                                 headers={"Content-Type": "application/json",
                                          "x-goog-api-key": os.environ["GEMINI_API_KEY"]})
    try:
        with urllib.request.urlopen(req, timeout=GEMINI_TIMEOUT) as r:
            payload = json.loads(r.read())
    except urllib.error.HTTPError as e:
        raise TTSError(f"[{sid}] Gemini returned HTTP {e.code}: {e.read().decode(errors='replace')[:400]}")
    except (urllib.error.URLError, TimeoutError) as e:
        raise TTSError(f"[{sid}] Gemini could not be reached: {e}")
    blocks = [c for s in payload.get("steps", []) if s.get("type") == "model_output"
              for c in s.get("content", []) if c.get("type") == "audio" and c.get("data")]
    if not blocks:
        raise TTSError(f"[{sid}] Gemini returned no audio (response keys: {', '.join(payload)})")
    raw.write_bytes(base64.b64decode(blocks[-1]["data"]))


# ---- planning and running ----

def _digest(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def _take_path(ep_dir: Path, key: str) -> Path:
    """Paid takes are kept by content, so going back to earlier wording is free."""
    return ep_dir / "audio_cache" / "takes" / f"{key}.wav"


def stale(ep_dir: Path, s: dict, episode: dict, mapping: dict, m: dict) -> tuple[str, str] | None:
    """Why this scene's WAV is not the narration the timeline asks for: (field, message), or None if it is."""
    sid, backend = s["id"], (episode.get("voice") or {}).get("backend")
    name = f"audio_cache/{sid}.wav"
    if not (ep_dir / name).is_file():
        return "audio", f"{name} is missing; run `cc tts`"
    if m.get("tts_made_from", {}).get(sid) != s.get("tts_hash"):
        return "audio", f"{name} was made from other words (were scenes renumbered?); run `cc tts`"
    if s.get("tts_hash") != T.expected_tts_hash(s, episode, mapping):
        return "tts_hash", "narration, voice, or pronunciation map changed since this audio was generated; run `cc tts`"
    made_by = m.get("tts_backends", {}).get(sid)
    if made_by != backend:
        return "audio", f"{name} came from the {made_by} backend but the episode now uses {backend}; run `cc tts`"
    src = ep_dir / "vo_in" / f"{sid}.wav"
    if backend == "file" and src.is_file() and m.get("vo_sources", {}).get(sid) != _digest(src):
        return "audio", f"vo_in/{sid}.wav is a new recording; run `cc tts`"
    return None


def plan(ep_dir: Path | str, only: list[str] | None = None, retake: list[str] | None = None) -> list[dict]:
    """Scenes whose audio is missing or out of date: [{id, text, key, paid, same_recording}].

    The WAV is named by scene id, so the manifest records which words it was made from:
    ids move when a scene is inserted, and the timeline's own hash moves with them.
    Scenes in `retake` are always listed: the user wants another reading of the same words.
    """
    ep_dir = Path(ep_dir)
    tl = T.load(ep_dir)
    episode, mapping = tl["episode"], T.load_pronunciation(ep_dir)
    backend, m = episode["voice"]["backend"], manifest.read(ep_dir)
    sources, made_from = m.get("vo_sources", {}), m.get("tts_made_from", {})
    out = []
    for s in tl["scenes"]:
        if not s.get("display_text") or (only and s["id"] not in only):
            continue
        key = T.expected_tts_hash(s, episode, mapping)
        src = ep_dir / "vo_in" / f"{s['id']}.wav"
        same_recording = backend == "file" and src.is_file() and sources.get(s["id"]) == _digest(src)
        again = s["id"] in (retake or [])
        if again or stale(ep_dir, s, episode, mapping, m):
            out.append({"id": s["id"], "text": T.tts_text_for(s, mapping), "key": key,
                        "paid": backend == "gemini" and (again or not _take_path(ep_dir, key).is_file()),
                        "same_recording": same_recording and made_from.get(s["id"]) not in (None, key)})
    return out


def _check_pitch(sid: str, wav: Path, gender: str) -> None:
    f0, (lo, hi) = f0_median(wav), F0_RANGE[gender]
    if not lo <= f0 <= hi:
        raise TTSError(f"[{sid}] take rejected: median pitch {f0:.0f} Hz is outside the {gender} range "
                       f"{lo}-{hi} Hz. Check voice.gender and voice.name, or make the take again "
                       f"(record it again, or `cc tts --retake {sid}` for a generated voice)")


def _store(ep_dir: Path, sid: str, key: str, wav_seconds: float, backend: str, source: str | None) -> None:
    """Record one finished scene at once, so a later failure never loses it."""
    tl = T.load(ep_dir)
    spec = next(s for s in tl["scenes"] if s["id"] == sid)
    spec["duration"] = T.snap_up(T.LEAD_IN + wav_seconds + T.HOLD, FORMATS[tl["episode"]["format"]]["fps"])
    spec["tts_hash"] = key
    spec.pop("heard_at", None)              # it was heard in the old take
    (ep_dir / "audio_cache" / f"{sid}.heard.json").unlink(missing_ok=True)
    T.save(ep_dir, tl)
    m = manifest.read(ep_dir)
    sources, made_by = dict(m.get("vo_sources", {})), {**m.get("tts_backends", {}), sid: backend}
    if source:
        sources[sid] = source
    # one silent placeholder makes the whole episode a stub: `cc pack` must refuse it
    in_use = {made_by[s["id"]] for s in tl["scenes"] if s["id"] in made_by}
    manifest.update(ep_dir, tts_backend="stub" if "stub" in in_use else backend, tts_backends=made_by,
                    tts_made_from={**m.get("tts_made_from", {}), sid: key}, vo_sources=sources)


def _buy_take(sid: str, text: str, voice: dict, take: Path) -> None:
    """Make a paid take and keep it whatever happens next; an earlier take of the same words is kept beside it."""
    take.parent.mkdir(exist_ok=True)
    raw = take.with_suffix(".raw")
    _gemini(sid, text, voice, raw)
    fresh = take.with_suffix(".new")
    try:
        to_48k_mono(raw, fresh)
    except TTSError as e:
        fresh.unlink(missing_ok=True)
        raise TTSError(f"[{sid}] the paid audio could not be decoded and is kept as {raw}: {e}")
    if take.is_file():
        n = 1
        while (old := take.with_name(f"{take.stem}-old{n}.wav")).exists():
            n += 1
        os.replace(take, old)
    os.replace(fresh, take)
    raw.unlink()


def _retime(ep_dir: Path, only: list[str] | None) -> None:
    """Set every narrated scene's duration from its WAV, so a number edited by hand never survives."""
    tl = T.load(ep_dir)
    fps, changed = FORMATS[tl["episode"]["format"]]["fps"], False
    for s in tl["scenes"]:
        wav = ep_dir / "audio_cache" / f"{s['id']}.wav"
        if not s.get("display_text") or not wav.is_file() or (only and s["id"] not in only):
            continue
        with wave.open(str(wav)) as w:
            right = T.snap_up(T.LEAD_IN + w.getnframes() / w.getframerate() + T.HOLD, fps)
        if s.get("duration") != right:
            s["duration"], changed = right, True
    if changed:
        T.save(ep_dir, tl)


# ---- the local voice, and listening back ----

def _judge(s: dict, wav: Path, words: list, gender: str) -> tuple[str, list[str]]:
    """Why this take cannot be used ("" when it can), and the English words that were misread in it."""
    f0, (lo, hi), got = f0_median(wav), F0_RANGE[gender], local_voice.match(s["display_text"], words)
    if not lo <= f0 <= hi:
        return f"pitch {f0:.0f} Hz is outside {lo}-{hi} Hz", got["misread"]
    if lost := [a for a in T.markers(s["display_text"]) if a not in got["times"]]:
        return "the words after " + ", ".join(f"[#{a}]" for a in lost) + " were not heard", got["misread"]
    if got["coverage"] < local_voice.MIN_COVERAGE:
        return f"only {got['coverage']:.0%} of the words were heard", got["misread"]
    return "", got["misread"]


def _speak_local(ep_dir: Path, jobs: list[dict], voice: dict, retake: list[str]) -> list[str]:
    """Speak, listen, and speak again what came out wrong. A take with a misread English word is a last resort."""
    scenes, takes = {s["id"]: s for s in T.load(ep_dir)["scenes"]}, ep_dir / "audio_cache" / "takes"
    takes.mkdir(parents=True, exist_ok=True)
    first = {j["id"]: len(list(takes.glob(f"{j['key']}-*.wav"))) if j["id"] in retake else 0 for j in jobs}
    best: dict[str, tuple] = {}         # sid -> (misread, take, words)
    why: dict[str, str] = {}
    todo = list(jobs)

    def keep(j):
        misread, take, words = best[j["id"]]
        final = ep_dir / "audio_cache" / f"{j['id']}.wav"
        shutil.copyfile(take, final.with_suffix(".part"))
        os.replace(final.with_suffix(".part"), final)
        with wave.open(str(final)) as w:
            _store(ep_dir, j["id"], j["key"], w.getnframes() / w.getframerate(), "local", None)
        _remember(ep_dir, j["id"], words)
    for n in range(1, MAX_TAKES + 1):
        path = {j["id"]: takes / f"{j['key']}-{first[j['id']] + n}.wav" for j in todo}
        if new := [{**j, "out": str(path[j["id"]]), "seed": first[j["id"]] + n, "gender": voice["gender"],
                    "speed": voice.get("speed", 1.0)} for j in todo if not path[j["id"]].is_file()]:
            local_voice.speak(new)
        heard = local_voice.listen([path[j["id"]] for j in todo]) if todo else {}
        for j in list(todo):
            sid, take = j["id"], path[j["id"]]
            why[sid], misread = _judge(scenes[sid], take, heard[str(take)], voice["gender"])
            if not why[sid] and (sid not in best or len(misread) < len(best[sid][0])):
                best[sid] = (misread, take, heard[str(take)])
            if sid in best and not best[sid][0]:
                keep(j)
                todo.remove(j)
    for j in [j for j in todo if j["id"] in best]:
        keep(j)
        todo.remove(j)
    if todo:
        raise TTSError("; ".join(f"[{j['id']}] none of {MAX_TAKES} takes could be used: {why[j['id']]}" for j in todo)
                       + f". Reword the line, or try new takes with `cc tts --retake {','.join(j['id'] for j in todo)}`")
    return [j["id"] for j in jobs]


def _remember(ep_dir: Path, sid: str, words: list) -> None:
    """Keep what was heard in the current WAV, so a marker added later can be timed without listening again."""
    wav = ep_dir / "audio_cache" / f"{sid}.wav"
    wav.with_suffix(".heard.json").write_text(json.dumps({"wav": _digest(wav), "words": words}, ensure_ascii=False) + "\n",
                                              encoding="utf-8")


def heard_words(ep_dir: Path | str, sid: str) -> list | None:
    """The transcript of the scene's current WAV, or None when nobody has listened to it."""
    wav = Path(ep_dir) / "audio_cache" / f"{sid}.wav"
    try:
        note = json.loads(wav.with_suffix(".heard.json").read_text(encoding="utf-8"))
        return note["words"] if note["wav"] == _digest(wav) else None
    except (OSError, ValueError, KeyError):
        return None


def _time_markers(ep_dir: Path, only: list[str] | None) -> None:
    """Listen to every real take not heard yet, and fill `heard_at` from it. A time set by hand is left alone."""
    tl = T.load(ep_dir)
    scenes = [s for s in tl["scenes"] if s.get("display_text") and (not only or s["id"] in only)
              and (ep_dir / "audio_cache" / f"{s['id']}.wav").is_file()]
    new = [s["id"] for s in scenes if heard_words(ep_dir, s["id"]) is None]
    if new and local_voice.ready():
        heard = local_voice.listen([ep_dir / "audio_cache" / f"{sid}.wav" for sid in new])
        for sid in new:
            _remember(ep_dir, sid, heard[str(ep_dir / "audio_cache" / f"{sid}.wav")])
    changed = False
    for s in scenes:
        words = heard_words(ep_dir, s["id"])
        times = local_voice.match(s["display_text"], words)["times"] if words else {}
        filled = {**{k: round(v + T.LEAD_IN, 2) for k, v in times.items()}, **s.get("heard_at", {})}
        if filled and filled != s.get("heard_at"):
            s["heard_at"], changed = filled, True
    if changed:
        T.save(ep_dir, tl)


def synthesize(ep_dir: Path | str, only: list[str] | None = None, confirm_paid: bool = False,
               retake: list[str] | None = None) -> list[str]:
    """Bring audio_cache/ and the durations up to date. Returns the ids of the scenes that were regenerated."""
    ep_dir = Path(ep_dir)
    voice = T.load(ep_dir)["episode"]["voice"]
    backend = voice["backend"]
    jobs = plan(ep_dir, only, retake)
    if any(j["paid"] for j in jobs):
        if not os.environ.get("GEMINI_API_KEY"):
            raise NeedsApproval("GEMINI_API_KEY is not set. Ask the user to add it in their environment settings; "
                                "never ask for a key in the chat.")
        if not confirm_paid:
            raise NeedsApproval("this run would call a paid API. Show the user `cc tts --dry-run`, and add "
                                "--confirm-paid only after they agree to this run.")
    if backend == "gemini" and jobs and not (voice.get("model") and voice.get("name")):
        raise TTSError("episode.voice.model and episode.voice.name must be set for the gemini backend")
    if backend == "local" and jobs and not local_voice.ready():
        raise NeedsApproval("the local voice is not set up on this machine. Run `cc voice setup` once (free, about 9 GB to "
                            "download), or set voice.backend to \"file\" and put recordings in vo_in/.")
    cache = ep_dir / "audio_cache"
    cache.mkdir(parents=True, exist_ok=True)
    done = _speak_local(ep_dir, jobs, voice, retake or []) if backend == "local" and jobs else []
    for j in jobs if backend != "local" else []:
        sid, final, source = j["id"], cache / f"{j['id']}.wav", None
        with tempfile.TemporaryDirectory(dir=cache) as tmp:
            part = Path(tmp) / "take.wav"
            if backend == "stub":
                _stub(j["text"], part)
            elif backend == "file":
                src = ep_dir / "vo_in" / f"{sid}.wav"
                if not src.is_file():
                    raise TTSError(f"[{sid}] vo_in/{sid}.wav is missing; record it and put it there")
                to_48k_mono(src, part)
                source = _digest(src)
            else:
                take = _take_path(ep_dir, j["key"])
                if j["paid"]:
                    _buy_take(sid, j["text"], voice, take)
                shutil.copyfile(take, part)
            if backend != "stub":
                _check_pitch(sid, part, voice["gender"])
            with wave.open(str(part)) as w:
                seconds = w.getnframes() / w.getframerate()
            os.replace(part, final)
        _store(ep_dir, sid, j["key"], seconds, backend, source)
        done.append(sid)
    _retime(ep_dir, only)
    if backend != "stub":
        _time_markers(ep_dir, only)
    return done


def tts_main(argv: list[str]) -> int:
    """cc tts <episode_dir> [--scenes s01,s02] [--retake s03] [--dry-run] [--confirm-paid] [--json]"""
    ap = argparse.ArgumentParser(prog="cc tts", description="Make or import the narration, and set every scene's "
                                 "duration from it. Only scenes whose words or voice changed are redone.")
    ap.add_argument("episode_dir")
    ap.add_argument("--scenes", help="comma-separated scene ids; default: every scene that needs it")
    ap.add_argument("--retake", help="comma-separated scene ids to generate again with the same words (a paid voice "
                                     "charges again); earlier takes are kept")
    ap.add_argument("--dry-run", action="store_true", help="list what would be sent and its character count")
    ap.add_argument("--confirm-paid", action="store_true", help="the user agreed to the cost of this run")
    ap.add_argument("--json", action="store_true", help="print a short machine-readable result")
    a = ap.parse_args(argv)
    ep = Path(a.episode_dir)
    problems = validate(ep, require_audio=False, retiming=True)
    if problems:
        print(f"timeline has {len(problems)} problem(s); no audio made:")
        for p in problems:
            print(f"  {p}")
        return 1
    tl = T.load(ep)
    backend, ids = tl["episode"]["voice"]["backend"], [s["id"] for s in tl["scenes"]]
    only = [s for s in a.scenes.split(",") if s] if a.scenes else None
    retake = [s for s in a.retake.split(",") if s] if a.retake else None
    if retake and backend == "file":
        print("--retake is for generated voices. Put the new recording in vo_in/ and run `cc tts`.")
        return 2
    if retake and not only:
        only = retake
    if unknown := [s for s in [*(only or []), *(retake or [])] if s not in ids]:
        print(f"unknown scene id(s): {', '.join(unknown)}; scenes are: {', '.join(ids)}")
        return 2
    if backend != "stub" and not a.dry_run:      # a real voice costs money or the user's time: the script must be checked first
        from . import facts
        if why := facts.refusal(ep, "narration"):
            print(why + "\nA silent `stub` voice still works for layout and timing.")
            return 1
    if a.dry_run:
        jobs = plan(ep, only, retake)
        chars, paid = sum(len(j["text"]) for j in jobs), sum(len(j["text"]) for j in jobs if j["paid"])
        if a.json:
            print(json.dumps({"backend": backend, "scenes": [{"id": j["id"], "chars": len(j["text"]), "paid": j["paid"]}
                                                             for j in jobs], "chars": chars, "paid_chars": paid}))
        else:
            for j in jobs:
                print(f"  {j['id']}  {len(j['text']):>4} chars  {'PAID' if j['paid'] else 'free'}  {j['text']}")
            print(f"{len(jobs)} scene(s), {chars} characters, backend {backend}; paid characters: {paid}")
        return 0
    unchanged = [j["id"] for j in plan(ep, only) if j["same_recording"]]
    try:
        done = synthesize(ep, only, a.confirm_paid, retake)
    except NeedsApproval as e:
        print(e)
        return 2
    except (TTSError, local_voice.VoiceError) as e:
        print(f"tts failed: {e}")
        return 1
    total = T.total_duration(T.load(ep))
    if a.json:
        print(json.dumps({"backend": backend, "generated": done, "duration": total,
                          "same_recording": unchanged}))
    else:
        print(f"{backend}: {len(done)} scene(s) regenerated ({', '.join(done) or 'none'}); episode is {total:.1f}s")
        for sid in unchanged:
            print(f"CHECK {sid}: its words changed but vo_in/{sid}.wav is the same recording as before. If scenes "
                  "were renumbered, rename the recordings to match; if the words are new, record them again.")
        if backend == "stub":
            print("stub audio is silent: good for layout work, and `cc pack` will refuse it")
    for s in T.load(ep)["scenes"] if not a.json else []:
        if words := heard_words(ep, s["id"]) if s.get("display_text") else None:
            if misread := local_voice.match(s["display_text"], words)["misread"]:
                print(f"CHECK {s['id']}: {', '.join(misread)} did not sound right; listen, then `cc tts --retake {s['id']}` if so")
    # cue times are only checkable against the new lengths, and markers only once the voice was heard
    if left := validate(ep, require_audio=False) + [p for p in validate(ep) if backend != "stub" and "not heard" in p.message]:
        print(f"audio is done, but {len(left)} problem(s) remain with the new durations:")
        for p in left:
            print(f"  {p}")
        return 1
    return 0
