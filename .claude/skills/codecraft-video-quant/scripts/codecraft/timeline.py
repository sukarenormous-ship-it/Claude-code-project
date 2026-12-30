"""Read timeline.json and answer questions about it: text views, markers, times.

Pure functions only. The schema is documented in references/timeline-schema.md.
"""
from __future__ import annotations

import hashlib
import json
import re
import sys
from pathlib import Path

from .core import Ctx
from .theme import FORMATS, THEMES

# Silence before and after the voice inside each scene, in seconds. The lead-in
# lets the picture settle before speech; the hold stops cuts landing on a word.
LEAD_IN = 0.2
HOLD = 0.35

TEMPLATE_NAMES = ("TitleHook", "FlowDiagram", "ChartReveal", "SplitCompare",
                  "MetricCallout", "EndCard", "External")
BEATS = ("hook", "mechanism", "tradeoff", "rule", "cta", "summary")
MARKER_RE = re.compile(r"\[#([A-Za-z0-9_]+)\]")
# Thai marks that sit above or below a consonant: they take no time of their own.
_THAI_COMBINING = set(range(0x0E31, 0x0E32)) | set(range(0x0E34, 0x0E3B)) | set(range(0x0E47, 0x0E4F))


def load(ep_dir: Path | str) -> dict:
    path = Path(ep_dir) / "timeline.json"
    if not path.is_file():
        print(f"{path} not found. Create the episode with `cc init <episode_dir>`.", file=sys.stderr)
        raise SystemExit(2)
    try:
        return json.loads(path.read_text(encoding="utf-8"))
    except json.JSONDecodeError as e:
        print(f"{path} is not valid JSON: line {e.lineno}, column {e.colno}: {e.msg}", file=sys.stderr)
        raise SystemExit(2)


def save(ep_dir: Path | str, tl: dict) -> None:
    path = Path(ep_dir) / "timeline.json"
    tmp = path.with_suffix(".json.part")
    tmp.write_text(json.dumps(tl, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    tmp.replace(path)


def markers(display_text: str) -> list[str]:
    return MARKER_RE.findall(display_text or "")


def strip_markers(display_text: str) -> str:
    return re.sub(r" {2,}", " ", MARKER_RE.sub("", display_text or "")).strip()


def spoken_text(display_text: str) -> str:
    """What is said and shown: no marker tags, no '|' break hints."""
    return re.sub(r"\s+", " ", strip_markers(display_text).replace("|", " ")).strip()


def cue_parts(display_text: str) -> list[str]:
    """The pieces a subtitle cue may be built from (split at spaces and '|')."""
    return [p for p in re.split(r"[ |]+", strip_markers(display_text)) if p]


def _sounded(s: str) -> int:
    return sum(1 for ch in s if ch.isalnum() and ord(ch) not in _THAI_COMBINING)


def marker_times(scene: dict) -> dict[str, float]:
    """Tier 2 estimate of when the word after each [#marker] is spoken.

    The voiced span runs from LEAD_IN to duration - HOLD; a marker's time is
    that span split by the share of sounded characters that come before it.
    """
    text, dur = scene.get("display_text") or "", scene.get("duration")
    if not dur:
        return {}
    total = _sounded(MARKER_RE.sub("", text)) or 1
    span = max(0.0, dur - HOLD - LEAD_IN)
    out: dict[str, float] = {}
    for m in MARKER_RE.finditer(text):
        before = _sounded(MARKER_RE.sub("", text[:m.start()]))
        out.setdefault(m.group(1), LEAD_IN + span * before / total)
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
                if k in ("at", "from", "to", "until"):
                    yield p, v
                elif k == "items_at":
                    yield from ((f"{p}[{i}]", x) for i, x in enumerate(v or []))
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
               band=round(f["band"] * scale), scale=scale, ep_dir=Path(ep_dir))


# ---- narration text and its cache key (shared by `cc tts` and `cc validate`) ----

def load_pronunciation(ep_dir: Path | str) -> dict:
    """The channel-wide map lives beside the episode folders."""
    path = Path(ep_dir).resolve().parent / "pronunciation_map.json"
    return json.loads(path.read_text(encoding="utf-8")) if path.is_file() else {}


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


def expected_tts_hash(scene: dict, episode: dict, mapping: dict) -> str:
    v = episode.get("voice", {})
    return cache_key(tts_text_for(scene, mapping), v.get("name", ""), v.get("speed", 1.0), v.get("model", ""),
                     v.get("style", ""))


def snap_up(seconds: float, fps: int) -> float:
    """Round up to a whole number of frames."""
    frames = int(seconds * fps + 0.999999)
    return frames / fps
