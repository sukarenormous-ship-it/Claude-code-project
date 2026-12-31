"""An episode's files: written so that each is there whole or not at all, and named when one cannot be read."""
from __future__ import annotations

import json
import os
from pathlib import Path


class Unreadable(Exception):
    """A file the command needs is missing or is not what it should be. `cc.py` says why and ends the command with exit code 2."""


def read_json(path: Path | str, shape: type = dict):
    """What is in a JSON file. A mistake in it (a hand edit, a merge left half done) is given with its line."""
    try:
        data = json.loads(Path(path).read_text(encoding="utf-8"))
    except json.JSONDecodeError as e:
        raise Unreadable(f"{path} is not valid JSON: line {e.lineno}, column {e.colno}: {e.msg}") from None
    except UnicodeDecodeError:
        raise Unreadable(f"{path} is not valid JSON: it is not UTF-8 text") from None
    if not isinstance(data, shape):
        raise Unreadable(f"{path} must hold one JSON object")
    return data


def part_path(final: Path) -> Path:
    """Where to build `final` before publish(): one name per process, so a leftover worker cannot spoil it."""
    return final.with_name(f"{final.name}.{os.getpid()}.part")


def publish(part: Path, final: Path) -> None:
    """Move a finished .part file into place."""
    os.replace(part, final)


def write_text(path: Path, text: str) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    part = part_path(path)
    part.write_text(text, encoding="utf-8")
    publish(part, path)


def write_json(path: Path, data, indent: int | None = 2) -> None:
    write_text(path, json.dumps(data, ensure_ascii=False, indent=indent) + "\n")
