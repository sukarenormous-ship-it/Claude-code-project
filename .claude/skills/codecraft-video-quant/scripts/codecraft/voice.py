"""The channel's own voice on this machine, and listening back: which words were heard, and when.

The models need torch, so they live in their own Python environment (HOME) and run through voice_worker.py.
The rest of the toolkit never imports them. Everything here is free and works offline once it is set up.
"""
from __future__ import annotations

import argparse
import difflib
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
import time
from pathlib import Path

import numpy as np

from . import timeline as T

HOME = Path(os.environ.get("CODECRAFT_VOICE_HOME") or Path.home() / ".cache" / "codecraft" / "voice")
VOICES = Path(__file__).resolve().parents[2] / "assets" / "voices"
WORKER = Path(__file__).with_name("voice_worker.py")
PACKAGES = ("torch==2.9.1", "torchaudio==2.9.1", "voxcpm==2.0.3", "faster-whisper==1.2.1")
CPU_INDEX = "https://download.pytorch.org/whl/cpu"
MODELS = {"voxcpm2": ("openbmb/VoxCPM2", "7936080b41163874f38610f46f438e2c0757f9fd"),
          "whisper": ("mobiuslabsgmbh/faster-whisper-large-v3-turbo", "0a363e9161cbc7ed1431c9597a8ceaf0c4f78fcf")}
NEED_GB = 12
MIN_COVERAGE = 0.9      # share of the script's characters that must be heard; good takes give 0.95-1.00
NEAR = 8                # a marker's time counts only when this many characters after it...
NEAR_HIT = 3            # ...hold this many that were heard
MAX_SHIFT = 1.12        # a take this far above the pitch range is lowered; further off, it is spoken again

_WORD_RE = re.compile(r"[A-Za-z]+(?:&[A-Za-z]+)*")
_UNITS = "วัน|รอบ|ครั้ง|ปี|เดือน|แบบ|ตัว|บาท|นาที|วินาที|เท่า"
_YEAR = r"(?<![\d.,])(?:19|20|25)\d\d(?![\d.,%])"
# `keep`: a number inside an English name ("S&P 500"), or a year: the voice reads these well as written
_SAY_RE = re.compile(rf"(?P<keep>[A-Za-z][A-Za-z&]* \d[\d,]*(?![\d.%])|{_YEAR})"
                     rf"|(?:(?<=[\u0e01-\u0e4e]) )?(?!{_YEAR})(?P<number>{T._NUMBER_RE.pattern})(?: (?={_UNITS}))?")


class VoiceError(Exception):
    """The voice tools could not do their job. The message says which step."""


# ---- text ----

def spoken(words: str) -> str:
    """Numbers written out in Thai, so the voice never guesses how to read them. The space that sets a number
    apart from its Thai neighbours is dropped with it: the voice would pause there."""
    return _SAY_RE.sub(lambda m: m["keep"] or T._read_number(T._NUMBER_RE.fullmatch(m["number"])), words)


def _letters(s: str) -> list[str]:
    """The characters that carry sound, with numbers written out, so "70" and "เจ็ดสิบ" compare as equal."""
    return [c.lower() for c in T._NUMBER_RE.sub(T._read_number, s) if c.isalnum() or "\u0e31" <= c <= "\u0e4e"]


def _heard_letters(words) -> tuple[list[str], list[float]]:
    """The same for a transcript [[word, start, end], ...], with the time of every character. Whisper may split a
    number over two words, so numbers are read from the joined text."""
    raw, when = "", []
    for word, start, end in words:
        when += [start + (end - start) * i / len(word) for i in range(len(word))]
        raw += word
    when.append(words[-1][2] if words else 0.0)
    out, times, last = [], [], 0
    for m in [*T._NUMBER_RE.finditer(raw), None]:
        for i in range(last, m.start() if m else len(raw)):
            kept = _letters(raw[i])
            out += kept
            times += [when[i]] * len(kept)
        if m:
            said, a, b = _letters(m.group()), when[m.start()], when[m.end()]
            out += said
            times += [a + (b - a) * i / len(said) for i in range(len(said))]
            last = m.end()
    return out, times


def _misread(script: str, heard: str) -> list[str]:
    """English words of the script that came out as another English word ("overbought" heard as "overboard").
    A word heard in Thai letters says nothing: the recogniser often writes a well-read "Bitcoin" that way."""
    want, got = _WORD_RE.findall(script), _WORD_RE.findall(heard)
    low = [w.lower() for w in want], [w.lower() for w in got]
    out = []
    for op, a, b, c, d in difflib.SequenceMatcher(None, *low, autojunk=False).get_opcodes():
        if op == "replace":
            out += [w for w in want[a:b] if any(difflib.SequenceMatcher(None, w.lower(), g).ratio() >= 0.5 for g in low[1][c:d])]
    return out


def match(display_text: str, words: list) -> dict:
    """Lay the script over what was heard: {"times": {anchor: seconds in the WAV}, "coverage": 0..1, "misread": [...]}.

    The words come from the script and the times from the voice. Between characters that agree, time is shared out.
    An anchor whose own words were not heard gets no time: a missing sentence must be noticed, not guessed over.
    """
    script = T.strip_markers(display_text).replace("|", "")
    want, (got, when) = _letters(script), _heard_letters(words)
    at, secs = [], []
    for a, b, n in difflib.SequenceMatcher(None, want, got, autojunk=False).get_matching_blocks():
        if n >= 2:                                      # single characters agree by chance
            at += range(a, a + n)
            secs += when[b:b + n]
    hit, times = set(at), {}
    for name, i in T.anchors(display_text).items():
        k = len(_letters(T.strip_markers(display_text[:i]).replace("|", "")))
        if sum(j in hit for j in range(k, k + NEAR)) >= NEAR_HIT:
            times[name] = round(float(np.interp(k, at, secs)), 2)
    # an English word that was not matched may be read well and written in Thai letters, so it counts neither way
    counted = [j for j, c in enumerate(want) if j in hit or not c.isascii()]
    return {"times": times, "coverage": round(len(hit) / max(1, len(counted)), 3),
            "misread": _misread(script, "".join(w for w, _, _ in words))}


# ---- the models ----

def _python(home: Path | None = None) -> Path:
    return (home or HOME) / "env" / "bin" / "python"


def ready() -> bool:
    return (HOME / "ready.json").is_file() and _python().is_file()


def _work(task: str, payload) -> dict:
    """Run voice_worker.py in the voice environment. It loads one model, does the whole list, and exits."""
    with tempfile.TemporaryDirectory() as tmp:
        ask, answer = Path(tmp) / "ask.json", Path(tmp) / "answer.json"
        ask.write_text(json.dumps(payload, ensure_ascii=False), encoding="utf-8")
        r = subprocess.run([str(_python()), str(WORKER), task, str(HOME), str(ask), str(answer)],
                           stderr=subprocess.PIPE, text=True, env={**os.environ, "HF_HUB_OFFLINE": "1"})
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
    from .tts import SR, f0_median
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
    from .tts import F0_RANGE
    work = []
    for j in jobs:
        ref = VOICES / f"{j['gender']}.wav"
        if not ref.is_file():
            raise VoiceError(f"assets/voices has no {j['gender']} voice; choose one of: "
                             f"{', '.join(sorted(p.stem for p in VOICES.glob('*.wav')))}")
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


def voice_main(argv: list[str]) -> int:
    """cc voice [setup]"""
    ap = argparse.ArgumentParser(prog="cc voice", description="The channel's own Thai voice on this machine (free, offline "
                                 "once set up), also used to listen back to any narration.")
    ap.add_argument("action", nargs="?", choices=("status", "setup"), default="status")
    a = ap.parse_args(argv)
    if a.action == "setup":
        try:
            setup()
        except VoiceError as e:
            print(e)
            return 1
    print(f"voice: {'ready' if ready() else 'not set up; run `cc voice setup`'} ({HOME})")
    return 0 if ready() else 1
