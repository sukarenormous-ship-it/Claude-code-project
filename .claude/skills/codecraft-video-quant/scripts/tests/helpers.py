"""Shared test helpers: copy the demo episode and mutate its timeline."""
import json
import shutil
from pathlib import Path
from codecraft.episode import manifest, timeline as T
from codecraft.voice import narration, wav

FIXTURE = Path(__file__).parent / "fixtures" / "ep00-demo"


def demo(tmp_path: Path, mutate=None) -> Path:
    """A private copy of the demo episode at tmp_path/videos/ep00-demo."""
    ep = tmp_path / "videos" / "ep00-demo"
    shutil.copytree(FIXTURE, ep)
    manifest.write(ep, {"approved_gates": {}, "steps": {}})             # as `cc init` leaves it
    if mutate:
        edit(ep, mutate)
        write_script(ep)
    return ep


def write_script(ep: Path) -> None:
    """script.md as its writer would show it at step 2: the title and one row for each scene that speaks."""
    tl = json.loads((ep / "timeline.json").read_text(encoding="utf-8"))
    rows = "".join(f"| {s['id']} · {s.get('template', '')} | {T.strip_markers(s['display_text']).replace('|', chr(92) + '|')} | ({s.get('beat', '')}) |\n"
                   for s in (tl.get("scenes") if isinstance(tl, dict) and isinstance(tl.get("scenes"), list) else [])
                   if isinstance(s, dict) and isinstance(s.get("display_text"), str) and s.get("id"))
    title = tl["episode"].get("title", "") if isinstance(tl, dict) and isinstance(tl.get("episode"), dict) else ""
    (ep / "script.md").write_text(f"# {title}\n\n| ฉาก | เสียงพูด | บนจอ |\n|---|---|---|\n{rows}", encoding="utf-8")


def edit(ep: Path, fn) -> None:
    """Change an episode's timeline.json in place."""
    tl = json.loads((ep / "timeline.json").read_text(encoding="utf-8"))
    fn(tl)
    (ep / "timeline.json").write_text(json.dumps(tl, ensure_ascii=False, indent=2), encoding="utf-8")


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


def record_takes(ep: Path) -> None:
    """Tell the manifest that each scene's WAV was made from its current words."""
    tl = T.load(ep)
    manifest.update(ep, tts_made_from={s["id"]: s.get("tts_hash") for s in tl["scenes"]},
                    tts_backends={s["id"]: tl["episode"]["voice"]["backend"] for s in tl["scenes"]})


def mini(tmp_path: Path, wav_seconds: float = 0.4, audio: bool = True, mutate=None) -> Path:
    """A fast two-scene episode (TitleHook + EndCard) with matching audio, for render tests."""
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
        record_takes(ep)
        for sid in ("s01", "s06"):
            write_wav(ep / "audio_cache" / f"{sid}.wav", wav_seconds, freq=220.0)
    return ep


def ffprobe(path, entries: str, stream: str = "v:0") -> dict:
    import subprocess
    out = subprocess.run(["ffprobe", "-v", "error", "-select_streams", stream, "-show_entries", entries,
                          "-of", "json", str(path)], capture_output=True, text=True, check=True).stdout
    data = json.loads(out)
    return {**data.get("format", {}), **(data.get("streams") or [{}])[0]}


def speechy(seconds: float, sr: int = 48000, f0: float = 200.0, noise: float = 0.0, seed: int = 1):
    """Voice-like test signal: harmonics of f0 in syllable-sized bursts, with speech-like peaks."""
    import numpy as np
    t = np.arange(int(seconds * sr)) / sr
    x = sum(np.sin(2 * np.pi * f0 * k * t + k) / k for k in range(1, 12))
    env = np.clip(np.sin(2 * np.pi * 3.5 * t), 0, 1) ** 0.5 * (0.6 + 0.4 * np.sin(2 * np.pi * 0.7 * t))
    x = x * env
    x[:: sr // 5] *= 3                                                    # a few sharp peaks
    x = 0.2 * x / np.abs(x).max()
    return x + noise * np.random.default_rng(seed).standard_normal(len(x))


def voiced_mini(tmp_path: Path, seconds: float = 2.5, noise: float = 0.0, mutate=None) -> Path:
    """The two-scene episode narrated by speech-like audio through the `file` backend."""
    def prep(tl):
        tl["episode"]["voice"]["backend"] = "file"
        if mutate:
            mutate(tl)
    ep = mini(tmp_path, audio=False, mutate=prep)
    (ep / "vo_in").mkdir()
    for i, sid in enumerate(("s01", "s06")):
        wav.write_wav(ep / "vo_in" / f"{sid}.wav", speechy(seconds, noise=noise, seed=i))
    narration.synthesize(ep)
    return ep
