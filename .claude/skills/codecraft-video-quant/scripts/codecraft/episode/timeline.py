"""Read timeline.json and answer questions about it: text views, markers, times.

Pure functions only. The schema is documented in references/timeline-schema.md.
"""
from __future__ import annotations

import hashlib
import json
import re
from pathlib import Path

from ..drawing.core import Ctx
from ..drawing.theme import FORMATS, THEMES
from ..files import read_json, Unreadable, write_json
from ..paths import VOICES_DIR

# Silence before and after the voice inside each scene, in seconds. The lead-in
# lets the picture settle before speech; the hold stops cuts landing on a word.
LEAD_IN = 0.2
HOLD = 0.35

BEATS = ("hook", "mechanism", "tradeoff", "rule", "cta", "summary")
MARKER_RE = re.compile(r"\[#([A-Za-z0-9_]+)\]")
# Thai marks that sit above or below a consonant: they take no time of their own.
_THAI_COMBINING = set(range(0x0E31, 0x0E32)) | set(range(0x0E34, 0x0E3B)) | set(range(0x0E47, 0x0E4F))


def read(ep_dir: Path | str):
    """Whatever JSON is in timeline.json. For `cc validate`, which says what is wrong with it; everything else uses load()."""
    path = Path(ep_dir) / "timeline.json"
    if not path.is_file():
        raise Unreadable(f"{path} not found. Create the episode with `cc init <episode_dir>`.")
    return read_json(path, shape=object)


def load(ep_dir: Path | str, empty: bool = False) -> dict:
    """The timeline: an episode and its scenes, each with an id. A file without them ends the command, in the same words everywhere.
    `empty`: no scene at all will do, for the caller that is about to put them in."""
    tl = read(ep_dir)
    scenes = tl.get("scenes") if isinstance(tl, dict) and isinstance(tl.get("episode"), dict) else None
    if not isinstance(scenes, list) or not (scenes or empty) or not all(isinstance(s, dict) and isinstance(s.get("id"), str) for s in scenes):
        raise Unreadable(f"{Path(ep_dir) / 'timeline.json'} is not a timeline yet. `cc validate {ep_dir}` lists what is wrong in it.")
    return tl


def save(ep_dir: Path | str, tl: dict) -> None:
    write_json(Path(ep_dir) / "timeline.json", tl)


def markers(display_text: str) -> list[str]:
    return MARKER_RE.findall(display_text or "")


def strip_markers(display_text: str) -> str:
    return re.sub(r" {2,}", " ", MARKER_RE.sub("", display_text or "")).strip()


def spoken_text(display_text: str) -> str:
    """What is said: no marker tags, no '|' break hints. A space is a breath, and '|' with no space beside it is not."""
    return " ".join(strip_markers(display_text).replace("|", "").split())


def cue_parts(display_text: str) -> list[str]:
    """The pieces a subtitle cue may be built from (split at spaces and '|')."""
    return [p for p in re.split(r"[ |]+", strip_markers(display_text)) if p]


_DIGITS = "ศูนย์ หนึ่ง สอง สาม สี่ ห้า หก เจ็ด แปด เก้า".split()
_PLACES = ("", "สิบ", "ร้อย", "พัน", "หมื่น", "แสน")
NUMBER_RE = re.compile(r"(\d{1,3}(?:,\d{3})+|\d+)(\.\d+)?(%?)")
_INITIALS_RE = re.compile(r"(?<![A-Za-z])[A-Z](?:&?[A-Z])+(?![A-Za-z])")


def _read_whole(digits: str) -> str:
    digits = digits.lstrip("0")
    if len(digits) > 6:
        return _read_whole(digits[:-6]) + "ล้าน" + _read_whole(digits[-6:])
    out = ""
    for place, d in zip(range(len(digits) - 1, -1, -1), map(int, digits)):
        if d:
            word = "" if place == 1 and d == 1 else "ยี่" if place == 1 and d == 2 else _DIGITS[d]
            out += "เอ็ด" if place == 0 and d == 1 and len(digits) > 1 else word + _PLACES[place]
    return out


def read_number(m: re.Match) -> str:
    whole, decimals, percent = m.groups()
    said = _read_whole(whole.replace(",", "")) or _DIGITS[0]
    if decimals:
        said += "จุด" + "".join(_DIGITS[int(d)] for d in decimals[1:])
    return said + ("เปอร์เซ็นต์" if percent else "")


def sounded(s: str) -> int:
    """Characters that take time to say. "0.78%" and "RSI" are short to read but long to say, so they are spelled out first."""
    s = NUMBER_RE.sub(read_number, s)
    s = _INITIALS_RE.sub(lambda m: "กกก" * sum(ch.isalpha() for ch in m.group()), s)
    return sum(1 for ch in s if ch.isalnum() and ord(ch) not in _THAI_COMBINING)


def weight(text: str) -> int:
    """How long a stretch of display_text takes to say, in sounded characters; every word takes some time."""
    return sum(max(1, sounded(w)) for w in cue_parts(text))


def anchors(text: str) -> dict[str, int]:
    """The points of display_text that can be tied to the voice: {name: index of the first character after it}.

    A [#marker] goes by its own name. A subtitle break goes by how much has been said before it ("|34"), so its name
    stays right when other breaks are added or removed. A break beside a marker is the same moment, and left out.
    """
    out, seen, end = {}, {0, weight(text)}, weight(text)
    for m in MARKER_RE.finditer(text):
        out.setdefault(m.group(1), m.end())
        seen.add(weight(text[:m.start()]))
    for m in re.finditer(r"\|", text):
        at = weight(text[:m.start()])
        if at not in seen and at < end:
            seen.add(at)
            out[f"|{at}"] = m.end()
    return dict(sorted(out.items(), key=lambda kv: kv[1]))


def speech_clock(scene: dict):
    """A function from "characters said so far" to scene seconds.

    The voiced span runs from LEAD_IN to duration - HOLD and is shared out by sounded characters.
    `heard_at` ({anchor: seconds}, see `anchors`) pins the voice to where it really is; the rest is shared out between the pins.
    """
    text, end = scene.get("display_text") or "", max(LEAD_IN, float(scene["duration"]) - HOLD)
    heard, pins = scene.get("heard_at") or {}, [(0, LEAD_IN)]
    at = {m.group(1): weight(text[:m.start()]) for m in MARKER_RE.finditer(text)}
    at |= {name: int(name[1:]) for name in heard if name.startswith("|") and name[1:].isdigit()}
    for name in sorted((n for n in heard if n in at), key=at.get):
        if pins[-1][0] < at[name] and pins[-1][1] <= heard[name] <= end:
            pins.append((at[name], float(heard[name])))
    pins.append((max(weight(text), pins[-1][0] + 1), end))

    def clock(said: float) -> float:
        for (a, u), (b, v) in zip(pins, pins[1:]):
            if said <= b:
                return u + (v - u) * (said - a) / (b - a)
        return end
    return clock


def marker_times(scene: dict) -> dict[str, float]:
    """When the word after each [#marker] is spoken: heard (`heard_at`), or else estimated (see speech_clock)."""
    text = scene.get("display_text") or ""
    if not scene.get("duration"):
        return {}
    clock, out = speech_clock(scene), {}
    for m in MARKER_RE.finditer(text):
        out.setdefault(m.group(1), clock(weight(text[:m.start()])))
    return out


def resolve_at(at, duration: float, marker_times: dict[str, float]) -> float:
    """Scene-relative seconds for an `at` value: number, "#marker", or "end-<s>"."""
    if isinstance(at, (int, float)) and not isinstance(at, bool):
        return float(at)
    if isinstance(at, str):
        if at.startswith("#"):
            if at[1:] not in marker_times:
                raise ValueError(f"marker {at} is not defined in display_text")
            return marker_times[at[1:]]
        if at == "end":
            return float(duration)
        if at.startswith("end-"):
            return float(duration) - float(at[4:])
    raise ValueError(f"cannot read time {at!r}; use seconds, \"#marker\", or \"end-<seconds>\"")


def iter_times(scene: dict):
    """Yield (field path, value) for every time reference in a scene."""
    def walk(node, path):
        if isinstance(node, dict):
            for k, v in node.items():
                p = f"{path}.{k}"
                if k == "items_at":
                    yield from ((f"{p}[{i}]", x) for i, x in enumerate(v or []))
                elif k in ("at", "from", "to", "until") or k.endswith("_at"):
                    yield p, v
                else:
                    yield from walk(v, p)
        elif isinstance(node, list):
            for i, v in enumerate(node):
                yield from walk(v, f"{path}[{i}]")
    yield from walk(scene.get("props", {}), "props")
    yield from walk(scene.get("sfx", []), "sfx")


def scene_starts(tl: dict) -> dict[str, float]:
    t, out = 0.0, {}
    for s in tl["scenes"]:
        out[s["id"]] = round(t, 6)
        t += float(s.get("duration") or 0.0)
    return out


def total_duration(tl: dict) -> float:
    return round(sum(float(s.get("duration") or 0.0) for s in tl["scenes"]), 6)


def scene_at(tl: dict, episode_t: float) -> tuple[dict, float]:
    """The scene playing at an episode time, and the time inside that scene."""
    starts = scene_starts(tl)
    for s in reversed(tl["scenes"]):
        if episode_t >= starts[s["id"]]:
            return s, episode_t - starts[s["id"]]
    return tl["scenes"][0], 0.0


def parse_clock(value: str) -> float:
    """Seconds from "83.4" or "1:23.4" (the form the review page and notes use)."""
    parts = str(value).split(":")
    try:
        nums = [float(p) for p in parts]
    except ValueError:
        nums = []
    if not nums or len(nums) > 3 or min(nums) < 0:
        raise ValueError(f"cannot read time {value!r}; use seconds (83.4) or minutes:seconds (1:23.4)")
    out = 0.0
    for n in nums:
        out = out * 60 + n
    return out


def make_ctx(tl: dict, ep_dir: Path | str, scale: float = 1.0) -> Ctx:
    f = FORMATS[tl["episode"]["format"]]
    # even dimensions: yuv420p needs them
    W, H = (int(f["W"] * scale) // 2 * 2, int(f["H"] * scale) // 2 * 2)
    return Ctx(W=W, H=H, fps=f["fps"], theme=THEMES[tl["episode"]["theme"]],
               band=round(f["band"] * scale), scale=scale, ep_dir=Path(ep_dir), look=tl["episode"].get("look") or "calm")


# ---- narration text and its cache key (shared by `cc tts` and `cc validate`) ----

def load_pronunciation(ep_dir: Path | str) -> dict:
    """The channel-wide map lives beside the episode folders."""
    path = Path(ep_dir).resolve().parent / "pronunciation_map.json"
    return read_json(path) if path.is_file() else {}


def apply_pronunciation(text: str, mapping: dict) -> str:
    for term in sorted(mapping, key=len, reverse=True):   # longest first: "Sharpe Ratio" before "Sharpe"
        text = text.replace(term, mapping[term])
    return text


def tts_text_for(scene: dict, mapping: dict) -> str:
    raw = scene.get("tts_text") or spoken_text(scene.get("display_text") or "")
    return apply_pronunciation(raw, mapping)


def cache_key(tts_text: str, voice: str, speed: float, model: str, style: str = "") -> str:
    blob = json.dumps([tts_text, voice, float(speed), model, *([style] if style else [])], ensure_ascii=False)
    return hashlib.sha256(blob.encode("utf-8")).hexdigest()


def _speaker(voice: dict) -> str:
    """Who speaks. The local voice is its reference recording: a new recording is a new speaker, and says every scene again."""
    ref = VOICES_DIR / f"{voice.get('gender')}.wav"
    return hashlib.sha256(ref.read_bytes()).hexdigest() if voice.get("backend") == "local" and ref.is_file() else voice.get("name", "")


def expected_tts_hash(scene: dict, episode: dict, mapping: dict) -> str:
    v = episode.get("voice", {})
    return cache_key(tts_text_for(scene, mapping), _speaker(v), v.get("speed", 1.0), v.get("model", ""),
                     v.get("style", ""))


def snap_up(seconds: float, fps: int) -> float:
    """Round up to a whole number of frames."""
    frames = int(seconds * fps + 0.999999)
    return frames / fps
