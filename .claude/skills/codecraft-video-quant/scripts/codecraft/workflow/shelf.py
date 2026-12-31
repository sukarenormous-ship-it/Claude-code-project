"""What is already there, read from the folders every time: in each episode, and for the whole channel."""
from __future__ import annotations

import json
import re
from pathlib import Path

import numpy as np

from .. import scenes
from ..episode import script
from ..paths import ART_DIR, KEPT_PRICES, MARKETS, VOICES_DIR


def _n(count: int, word: str) -> str:
    return f"{count} {word}{'' if count == 1 else 's'}"


def episode(ep: Path) -> str:
    """One line on what the folder holds that can be used again; empty for an episode that has only been started."""
    has = []
    if (ep / "script.md").is_file():
        text = (ep / "script.md").read_text(encoding="utf-8")
        found, rows = script.parts(text), script.scenes(text)
        inside = ["what is known"] * (script.SHEET in found) + ["outline"] * (script.OUTLINE in found) + [_n(len(rows), "scene")] * bool(rows)
        has += [f'"{script.title(text)}"'] * bool(script.title(text)) + [f"script: {', '.join(inside)}"] * bool(inside)
    results = sorted(p.name for p in (ep / "data").glob("*.json") if p.name != "prices.json")
    if results:
        code = ", ".join(sorted(p.name for p in (ep / "data").glob("*.py")))
        has.append(f"data: {', '.join(results)}" + f" ({code})" * bool(code))
    if (ep / "data" / "prices.json").is_file():
        record = json.loads((ep / "data" / "prices.json").read_text(encoding="utf-8"))
        has.append(f"prices: {_n(len(record['markets']), 'market')} to {record['until']}")
    if (ep / "custom_scenes.py").is_file():
        own = re.findall(r"^class ([A-Z]\w*)\(", (ep / "custom_scenes.py").read_text(encoding="utf-8"), re.M)
        has += [f"own scenes: {', '.join(own)}"] * bool(own)
    if voiced := len(list((ep / "audio_cache").glob("s*.wav"))):
        has.append(f"voice kept: {_n(voiced, 'scene')}")
    return " · ".join(has)


def channel(videos: Path) -> list[str]:
    """What every episode may use. Each line is a folder or a file read now, so it cannot fall behind."""
    lines = ["the channel has (look here before making anything new):",
             f"  pictures (`art:<name>`): {', '.join(sorted(p.stem for p in ART_DIR.glob('*.png')))}",
             f"  English words recorded for the voice: {', '.join(sorted(p.stem for p in VOICES_DIR.glob('*-words/*.wav')))}",
             f"  scene templates: {', '.join(scenes.TEMPLATES)}",
             f"  markets of `cc prices`: {', '.join(json.loads(MARKETS.read_text(encoding='utf-8')))}",
             "  a test of a belief on real prices: references/test-a-belief.md"]
    kept = []
    for f in sorted((videos / KEPT_PRICES).glob("*.npz")):
        with np.load(f) as z:
            kept.append(str(z["complete_to"]))
    if kept:
        lines.append(f"  prices kept on this machine: {_n(len(kept), 'market')}, complete to {min(kept)} or later")
    return lines


def episodes(videos: Path) -> list[Path]:
    return sorted(p.parent for p in videos.glob("*/timeline.json"))


def report(videos: Path, skip: Path | None = None) -> list[str]:
    """For a new episode: the channel's own things, then what each earlier episode holds."""
    earlier = [f"  {ep}: {line}" for ep in episodes(videos) if ep != skip and (line := episode(ep))]
    return channel(videos) + ["earlier episodes:"] * bool(earlier) + earlier
