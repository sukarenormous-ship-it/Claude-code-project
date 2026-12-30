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
