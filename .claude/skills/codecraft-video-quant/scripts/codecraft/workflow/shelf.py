"""What is already there, read from the folders every time: in each episode, and for the whole channel."""
from __future__ import annotations

import json
import re
from pathlib import Path

import numpy as np

from .. import scenes
from ..episode import script
from ..episode.fingerprint import VISUAL_DIRS
from ..facts import glossary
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
    own = _own_scenes(ep)
    has += [f"own scenes: {', '.join(own)}"] * bool(own)
    if voiced := len(list((ep / "audio_cache").glob("s*.wav"))):
        has.append(f"voice kept: {_n(voiced, 'scene')}")
    return " · ".join(has)


def _own_scenes(ep: Path) -> list[str]:
    path = ep / "custom_scenes.py"
    return re.findall(r"^class ([A-Z]\w*)\(", path.read_text(encoding="utf-8"), re.M) if path.is_file() else []


def new(ep: Path) -> list[str]:
    """What this episode made that the skill does not have, for the hand-over; nothing when it made nothing."""
    pictures = sorted(p.relative_to(ep).as_posix() for d in VISUAL_DIRS for p in (ep / d).rglob("*")
                      if p.suffix.lower() in (".png", ".jpg", ".jpeg", ".webp") and not (ART_DIR / f"{p.stem}.png").is_file())
    mine, shipped = glossary.read(glossary.project_file(ep)), glossary.read(glossary.CHANNEL)
    settled = {t["use"].lower() for t in shipped["terms"]} | {n.lower() for n in shipped["names"]}
    kinds = [("own scenes", [c for c in _own_scenes(ep) if c not in scenes.TEMPLATES], "scripts/codecraft/scenes/, references/timeline-schema.md"),
             ("pictures", pictures, "assets/art/"),
             ("data scripts that count on their own, without `codecraft.signals`",
              sorted(p.name for p in (ep / "data").glob("*.py") if not re.search(r"^(?:from|import) codecraft\b", p.read_text(encoding="utf-8"), re.M)),
              "scripts/codecraft/signals/, references/test-a-belief.md"),
             ("words settled for this project only", [w for w in [t["use"] for t in mine["terms"]] + mine["names"] if w.lower() not in settled],
              "references/glossary.json, with the user's yes")]
    lines = [f"  {what}: {', '.join(items)}  (moved up: {where})" for what, items, where in kinds if items]
    return ["new in this episode (the first use stays in the episode; when a second episode needs one, move it into the skill with a test and a "
            "dated line in references/registry.md). Tell the user what is new:"] * bool(lines) + lines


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
