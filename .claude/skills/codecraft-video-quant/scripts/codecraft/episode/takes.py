"""The recorded takes of an episode: which scenes need a new one, and what was heard in each."""
from __future__ import annotations

import hashlib
import json
import wave
from pathlib import Path

import numpy as np

from ..drawing.theme import FORMATS
from . import manifest, timeline as T


def file_digest(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def take_path(ep_dir: Path, key: str) -> Path:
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
    if backend == "file" and src.is_file() and m.get("vo_sources", {}).get(sid) != file_digest(src):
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
        same_recording = backend == "file" and src.is_file() and sources.get(s["id"]) == file_digest(src)
        again = s["id"] in (retake or [])
        if again or stale(ep_dir, s, episode, mapping, m):
            out.append({"id": s["id"], "text": T.tts_text_for(s, mapping), "key": key,
                        "paid": backend == "gemini" and (again or not take_path(ep_dir, key).is_file()),
                        "same_recording": same_recording and made_from.get(s["id"]) not in (None, key)})
    return out


def record_take(ep_dir: Path, sid: str, key: str, wav_seconds: float, backend: str, source: str | None) -> None:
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


def remember_words(ep_dir: Path, sid: str, words: list) -> None:
    """Keep what was heard in the current WAV, so a marker added later can be timed without listening again."""
    wav = ep_dir / "audio_cache" / f"{sid}.wav"
    wav.with_suffix(".heard.json").write_text(json.dumps({"wav": file_digest(wav), "words": words}, ensure_ascii=False) + "\n",
                                              encoding="utf-8")


def loudness(ep_dir: Path | str, sid: str, fps: int) -> list[float]:
    """How loud the scene's voice is in each frame, 0..1, following syllables; [] while there is no recording."""
    try:
        with wave.open(str(Path(ep_dir) / "audio_cache" / f"{sid}.wav"), "rb") as w:
            step = w.getframerate() * w.getnchannels() // fps
            x = np.frombuffer(w.readframes(w.getnframes()), dtype=np.int16).astype(np.float64)
    except (OSError, EOFError, wave.Error):
        return []
    n = len(x) // step
    if not n or not (rms := np.sqrt((x[:n * step].reshape(n, step) ** 2).mean(axis=1))).any():
        return [0.0] * n
    smooth = np.convolve(np.minimum(1.0, rms / np.percentile(rms[rms > 0], 95)), np.ones(3) / 3, mode="same")
    return [round(float(v), 4) for v in smooth / smooth.max()]


def heard_words(ep_dir: Path | str, sid: str) -> list | None:
    """The transcript of the scene's current WAV, or None when nobody has listened to it."""
    wav = Path(ep_dir) / "audio_cache" / f"{sid}.wav"
    try:
        note = json.loads(wav.with_suffix(".heard.json").read_text(encoding="utf-8"))
        return note["words"] if note["wav"] == file_digest(wav) else None
    except (OSError, ValueError, KeyError):
        return None
