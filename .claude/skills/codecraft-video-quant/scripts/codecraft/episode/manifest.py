"""manifest.json: which commands have finished, and for which version of the episode."""
from __future__ import annotations

import json
from datetime import datetime, timezone
from pathlib import Path

from . import fingerprint

STEPS = ("probe", "smoke", "full", "mix", "subs", "qc", "review", "pack")
STEP_COMMAND = {"probe": "cc probe", "smoke": "cc render --mode smoke", "full": "cc render --mode full",
                "mix": "cc mix", "subs": "cc subs", "qc": "cc qc", "review": "cc review", "pack": "cc pack"}


def timestamp() -> str:
    return datetime.now(timezone.utc).isoformat(timespec="seconds")


def read(ep_dir: Path | str) -> dict:
    path = Path(ep_dir) / "manifest.json"
    m = json.loads(path.read_text(encoding="utf-8")) if path.is_file() else {}
    m.setdefault("approved_gates", {})
    m.setdefault("steps", {})
    return m


def write(ep_dir: Path | str, m: dict) -> None:
    path = Path(ep_dir) / "manifest.json"
    tmp = path.with_suffix(".json.part")
    tmp.write_text(json.dumps(m, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    tmp.replace(path)


def update(ep_dir: Path | str, **fields) -> dict:
    m = read(ep_dir)
    m.update(fields)
    write(ep_dir, m)
    return m


class ChangedDuringRun(Exception):
    """The episode was edited while a step ran, so its result belongs to neither version."""


def mark_step(ep_dir: Path | str, name: str, started: str | None = None, **info) -> None:
    """Record a finished step. `started` is fingerprint.compute() from before the step read anything."""
    now = fingerprint.compute(ep_dir)
    if started is not None and now != started:
        raise ChangedDuringRun(f"the episode changed while `{STEP_COMMAND[name]}` ran, so the result was not recorded. "
                               "Run it again.")
    m = read(ep_dir)
    m["steps"][name] = {"at": timestamp(), "fingerprint": now, **info}
    # a step that is redone invalidates everything after it
    for later in STEPS[STEPS.index(name) + 1:]:
        m["steps"].pop(later, None)
    write(ep_dir, m)


def current_output(ep_dir: Path | str, step: str) -> Path | None:
    """The file a finished step made, or None if it is missing or the episode changed since."""
    info = read(ep_dir)["steps"].get(step) or {}
    if not info.get("output") or info.get("fingerprint") != fingerprint.compute(ep_dir):
        return None
    path = Path(ep_dir) / info["output"]
    return path if path.is_file() else None
