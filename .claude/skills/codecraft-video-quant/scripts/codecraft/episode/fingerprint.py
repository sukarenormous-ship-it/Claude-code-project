"""Content hashes: has anything that affects the output changed since a step ran?"""
from __future__ import annotations

import hashlib
import json
from pathlib import Path

from ..paths import ART_DIR, CODE_DIR, FONTS_DIR
from . import timeline

VISUAL_DIRS = ("data", "external")              # episode folders that change what a frame looks like
EPISODE_DIRS = VISUAL_DIRS + ("audio_cache", "bgm")
# The code a frame is drawn and encoded by. The rest of the toolkit checks, speaks and packs: a change there leaves a finished
# scene as good as it was. No folder here uses one that is missing here (MAP.md, "Who may use whom"; tests/test_map.py).
DRAWS = ("paths.py", "drawing", "episode", "scenes", "signals", "video/render.py", "video/ffmpeg.py")
AUDIO_ONLY_KEYS = ("sfx", "tts_hash", "tts_text")   # scene keys that never change a frame


def _add_file(h, path: Path, label: str) -> None:
    h.update(label.encode() + b"\0")
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    h.update(b"\0")


def _add_tree(h, root: Path, label: str, skip: frozenset = frozenset()) -> None:
    if root.is_file():
        _add_file(h, root, label)
    elif root.is_dir():
        for p in sorted(q for q in root.rglob("*") if q.is_file() and not q.name.endswith(".part")):
            if f"{label}/{p.relative_to(root).as_posix()}" not in skip:
                _add_file(h, p, f"{label}/{p.relative_to(root).as_posix()}")


def _proof_only(ep_dir: Path) -> frozenset:
    """Files that only say where a number comes from: the JSON a claim reads its numbers from and the script that
    writes it. No frame is drawn from them, unless the timeline or custom_scenes.py names them."""
    try:
        claims = json.loads((ep_dir / "facts.json").read_text(encoding="utf-8")).get("claims") or []
    except (OSError, ValueError, AttributeError):
        return frozenset()
    names = set()
    for c in claims if isinstance(claims, list) else []:
        if not isinstance(c, dict):
            continue
        ev, numbers = c.get("evidence"), c.get("numbers")
        if isinstance(ev, dict) and isinstance(ev.get("script"), str) and ev["script"].endswith(".py"):
            names.add(ev["script"])
        for src in numbers.values() if isinstance(numbers, dict) else ():
            if isinstance(src, str) and ".json#" in src:
                names.add(src.partition("#")[0])
    drawn = "".join(p.read_text(encoding="utf-8", errors="replace") for p in (ep_dir / "timeline.json", ep_dir / "custom_scenes.py")
                    if p.is_file())
    return frozenset(n for n in names if Path(n).name not in drawn)


def code_hash(only: tuple[str, ...] = ("",)) -> str:
    """The toolkit itself: every code file in every folder (or in `only` these), bundled font and shared picture."""
    h = hashlib.sha256()
    for p in sorted(p for p in CODE_DIR.rglob("*") if p.suffix in (".py", ".html")):
        name = p.relative_to(CODE_DIR)
        if any(name.is_relative_to(part) for part in only):
            _add_file(h, p, f"code/{name}")
    _add_tree(h, FONTS_DIR, "fonts")
    _add_tree(h, ART_DIR, "art")
    return h.hexdigest()


def visual_hash(ep_dir: Path | str) -> str:
    """The code that draws + the episode files a frame can depend on (not the timeline)."""
    ep_dir = Path(ep_dir)
    h = hashlib.sha256(code_hash(DRAWS).encode())
    _add_tree(h, ep_dir / "custom_scenes.py", "custom_scenes.py")
    skip = _proof_only(ep_dir)
    for d in VISUAL_DIRS:
        _add_tree(h, ep_dir / d, d, skip)
    return h.hexdigest()


def compute(ep_dir: Path | str) -> str:
    """sha256 of everything an episode's output depends on. Whitespace in timeline.json is ignored."""
    ep_dir = Path(ep_dir)
    h = hashlib.sha256(code_hash().encode())
    h.update(json.dumps(timeline.read(ep_dir), sort_keys=True, ensure_ascii=False).encode())
    _add_tree(h, ep_dir / "custom_scenes.py", "custom_scenes.py")
    skip = _proof_only(ep_dir)
    for d in EPISODE_DIRS:
        _add_tree(h, ep_dir / d, d, skip)
    return h.hexdigest()
