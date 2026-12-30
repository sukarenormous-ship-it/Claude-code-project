"""Shared test helpers: copy the demo episode and mutate its timeline."""
import json
import shutil
from pathlib import Path

FIXTURE = Path(__file__).parent / "fixtures" / "ep00-demo"


def demo(tmp_path: Path, mutate=None) -> Path:
    """A private copy of the demo episode at tmp_path/videos/ep00-demo."""
    ep = tmp_path / "videos" / "ep00-demo"
    shutil.copytree(FIXTURE, ep)
    if mutate:
        tl = json.loads((ep / "timeline.json").read_text(encoding="utf-8"))
        mutate(tl)
        (ep / "timeline.json").write_text(json.dumps(tl, ensure_ascii=False, indent=2), encoding="utf-8")
    return ep


def scene(tl: dict, sid: str) -> dict:
    return next(s for s in tl["scenes"] if s["id"] == sid)


def write_wav(path: Path, seconds: float, sr: int = 48000, freq: float = 0.0) -> None:
    """A mono 16-bit WAV: silence, or a quiet tone when freq is given."""
    import wave
    import numpy as np
    path.parent.mkdir(parents=True, exist_ok=True)
    t = np.arange(int(seconds * sr)) / sr
    data = (np.sin(2 * np.pi * freq * t) * 6000).astype(np.int16) if freq else np.zeros(len(t), dtype=np.int16)
    with wave.open(str(path), "wb") as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(sr)
        w.writeframes(data.tobytes())


def mini(tmp_path: Path, wav_seconds: float = 0.4, audio: bool = True, mutate=None) -> Path:
    """A fast two-scene episode (TitleHook + EndCard) with matching audio, for render tests."""
    from codecraft import timeline as T
    def prep(tl):
        tl["scenes"] = [s for s in tl["scenes"] if s["id"] in ("s01", "s06")]
        for s in tl["scenes"]:
            s["duration"] = T.snap_up(T.LEAD_IN + wav_seconds + T.HOLD, 30)
            if audio:
                s["tts_hash"] = T.expected_tts_hash(s, tl["episode"], {})
        if mutate:
            mutate(tl)
    ep = demo(tmp_path, prep)
    if audio:
        for sid in ("s01", "s06"):
            write_wav(ep / "audio_cache" / f"{sid}.wav", wav_seconds, freq=220.0)
    return ep


def ffprobe(path, entries: str, stream: str = "v:0") -> dict:
    import subprocess
    out = subprocess.run(["ffprobe", "-v", "error", "-select_streams", stream, "-show_entries", entries,
                          "-of", "json", str(path)], capture_output=True, text=True, check=True).stdout
    data = json.loads(out)
    return {**data.get("format", {}), **(data.get("streams") or [{}])[0]}
