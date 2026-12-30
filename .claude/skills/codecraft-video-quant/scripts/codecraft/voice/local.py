"""The channel's own voice on this machine: install it, speak with it, and listen back."""
from __future__ import annotations

import argparse
import fcntl
import json
import os
import shutil
import subprocess
import sys
import tempfile
import time
from pathlib import Path

from ..paths import VOICES_DIR
from . import words
from .transcript import spoken
from .wav import F0_RANGE, SR, f0_median

HOME = Path(os.environ.get("CODECRAFT_VOICE_HOME") or Path.home() / ".cache" / "codecraft" / "voice")
WORKER = Path(__file__).with_name("worker.py")
PACKAGES = ("torch==2.9.1", "torchaudio==2.9.1", "voxcpm==2.0.3", "faster-whisper==1.2.1")
CPU_INDEX = "https://download.pytorch.org/whl/cpu"
MODELS = {"voxcpm2": ("openbmb/VoxCPM2", "7936080b41163874f38610f46f438e2c0757f9fd"),
          "whisper": ("mobiuslabsgmbh/faster-whisper-large-v3-turbo", "0a363e9161cbc7ed1431c9597a8ceaf0c4f78fcf")}
NEED_GB = 12
MAX_SHIFT = 1.12        # a take this far above the pitch range is lowered; further off, it is spoken again


class VoiceError(Exception):
    """The voice tools could not do their job. The message says which step."""


# ---- the models ----

def _python(home: Path | None = None) -> Path:
    return (home or HOME) / "env" / "bin" / "python"


def ready() -> bool:
    return (HOME / "ready.json").is_file() and _python().is_file()


def _work(task: str, payload) -> dict:
    """Run worker.py in the voice environment. It loads one model, does the whole list, and exits. A second run waits for the first."""
    with open(HOME / "busy", "w") as turn, tempfile.TemporaryDirectory() as tmp:
        fcntl.flock(turn, fcntl.LOCK_EX)
        ask, answer = Path(tmp) / "ask.json", Path(tmp) / "answer.json"
        ask.write_text(json.dumps(payload, ensure_ascii=False), encoding="utf-8")
        r = subprocess.run([str(_python()), str(WORKER), task, str(HOME), str(ask), str(answer)],
                           stderr=subprocess.PIPE, text=True, env={**os.environ, "HF_HUB_OFFLINE": "1"})
        if r.returncode == -9:
            raise VoiceError(f"the voice was stopped by the system while trying to {task}, most likely for lack of memory: it needs about 8 GB. "
                             "Close other heavy programs and run the command again (finished scenes are kept)")
        if r.returncode or not answer.is_file():
            raise VoiceError(f"the voice tools failed while trying to {task}: {' | '.join(r.stderr.strip().splitlines()[-3:])}")
        return json.loads(answer.read_text(encoding="utf-8"))


def listen(wavs: list) -> dict[str, list]:
    """What is said in each WAV: {path: [[word, start, end], ...]}, seconds from the start of the file."""
    return _work("listen", [str(w) for w in wavs])


def _filters() -> str:
    return subprocess.run(["ffmpeg", "-hide_banner", "-filters"], capture_output=True, text=True).stdout


def finish(raw: Path, out: Path, speed: float, f0_range: tuple[int, int]) -> None:
    """Raw model output -> 48 kHz mono at the channel's pace. A take slightly too high is lowered, vowels kept as they are."""
    f0, high = f0_median(raw), f0_range[1]
    pitch = 0.95 * high / f0 if high < f0 <= high * MAX_SHIFT else 1.0
    if " rubberband " in _filters():
        af = [f"rubberband=tempo={speed:g}:pitch={pitch:.4f}:formant=preserved"] if (speed, pitch) != (1.0, 1.0) else []
    else:
        af = [f"atempo={speed:g}"] if speed != 1.0 else []      # without rubberband, a high take is spoken again
    part = out.with_suffix(".part")
    r = subprocess.run(["ffmpeg", "-v", "error", "-nostdin", "-y", "-i", str(raw), *(["-af", ",".join(af)] if af else []),
                        "-ac", "1", "-ar", str(SR), "-c:a", "pcm_s16le", "-f", "wav", str(part)], capture_output=True, text=True)
    if r.returncode:
        raise VoiceError(f"could not finish {raw.name}: {r.stderr.strip()[-300:]}")
    os.replace(part, out)


def speak(jobs: list[dict]) -> None:
    """Speak every job {"text", "out", "seed", "gender", "speed"}: `out` appears once its take is complete."""
    work = []
    for j in jobs:
        ref = VOICES_DIR / f"{j['gender']}.wav"
        if not ref.is_file():
            raise VoiceError(f"assets/voices has no {j['gender']} voice; choose one of: "
                             f"{', '.join(sorted(p.stem for p in VOICES_DIR.glob('*.wav')))}")
        about = json.loads(ref.with_suffix(".json").read_text(encoding="utf-8"))
        work.append({"text": spoken(j["text"]), "seed": j["seed"], "out": str(Path(j["out"]).with_suffix(".raw.wav")),
                     "ref": str(ref), "ref_text": about["text"]})
    _work("speak", work)
    for j, w in zip(jobs, work):
        finish(Path(w["out"]), Path(j["out"]), float(j["speed"]), F0_RANGE[j["gender"]])
        Path(w["out"]).unlink()


# ---- setting it up ----

_FETCH = """
import re, sys, time
from huggingface_hub import snapshot_download
repo, revision, folder = sys.argv[1:]
for n in range(12):
    try:
        snapshot_download(repo, revision=revision, local_dir=folder); break
    except Exception as e:
        text = str(e) + str(e.__cause__)
        if "429" not in text or n == 11: raise
        wait = int((re.search(r"Retry after (\\d+)", text) or [0, 60])[1]) + 5
        print(f"  the model site asks to wait {wait}s", flush=True); time.sleep(wait)
"""


def setup() -> None:
    """Install the voice tools under HOME. Run again after a break: finished parts are kept."""
    HOME.mkdir(parents=True, exist_ok=True)
    if ready():
        print(f"already set up in {HOME}")
        return
    have = sum(f.stat().st_size for f in HOME.rglob("*") if f.is_file() and not f.is_symlink()) / 1e9
    free = shutil.disk_usage(HOME).free / 1e9
    if free < NEED_GB - have:
        raise VoiceError(f"needs about {NEED_GB - have:.0f} GB free, and there is {free:.0f} GB. "
                         "Use recorded or imported audio instead (voice.backend 'file').")

    def step(name, *cmd):
        t = time.time()
        print(f"{name} ...", flush=True)
        if subprocess.run([str(c) for c in cmd]).returncode:
            raise VoiceError(f"{name} failed; run `cc voice setup` again to carry on from here")
        print(f"  done in {time.time() - t:.0f}s", flush=True)
    if not _python().is_file():
        step("Python environment", sys.executable, "-m", "venv", HOME / "env")
    step("packages", _python(), "-m", "pip", "install", "-q", "--disable-pip-version-check", "--extra-index-url", CPU_INDEX, *PACKAGES)
    for folder, (repo, revision) in MODELS.items():
        step(f"model {repo}", _python(), "-c", _FETCH, repo, revision, HOME / folder)
    (HOME / "ready.json").write_text(json.dumps({"packages": PACKAGES, "models": MODELS}, indent=1) + "\n", encoding="utf-8")


def make_word(word: str, sentence: str, out: Path, gender: str, speed: float) -> None:
    """Say an English sentence in the channel's voice and cut one word out of it."""
    with tempfile.TemporaryDirectory() as tmp:
        said = Path(tmp) / "sentence.wav"
        speak([{"text": sentence, "out": str(said), "seed": 1, "gender": gender, "speed": speed}])
        words.cut(said, word, sentence, listen([said])[str(said)], out)


def voice_main(argv: list[str]) -> int:
    """cc voice [setup | word <word> "<English sentence>" <out.wav>]"""
    ap = argparse.ArgumentParser(prog="cc voice", description="The channel's own Thai voice on this machine (free, offline "
                                 "once set up), also used to listen back to any narration.")
    sub = ap.add_subparsers(dest="action")
    sub.add_parser("status", help="is it installed? (the default)")
    sub.add_parser("setup", help="install it once per machine")
    w = sub.add_parser("word", help="an English word the voice says badly in Thai: cut it from an English sentence, to listen to")
    w.add_argument("word")
    w.add_argument("sentence", help="an English sentence with the word near its end, and another short sentence after it")
    w.add_argument("out", type=Path)
    w.add_argument("--gender", default="male")
    w.add_argument("--speed", type=float, default=1.1, help="the pace of the narration it goes into (default 1.1)")
    a = ap.parse_args(argv)
    try:
        if a.action == "setup":
            setup()
        if a.action == "word":
            if not ready():
                raise VoiceError("the local voice is not set up; run `cc voice setup`")
            make_word(a.word, a.sentence, a.out, a.gender, a.speed)
            print(f"{a.out}: let the user listen to it first; once they like it, it goes to "
                  f"assets/voices/{a.gender}-words/{a.word.lower()}.wav and is used in every take")
            return 0
    except (VoiceError, ValueError) as e:
        print(e)
        return 2 if isinstance(e, ValueError) else 1
    print(f"voice: {'ready' if ready() else 'not set up; run `cc voice setup`'} ({HOME})")
    return 0 if ready() else 1
