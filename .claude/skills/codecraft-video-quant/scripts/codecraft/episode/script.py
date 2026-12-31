"""script.md: the sheet of what is known, the outline, and the table of scenes the user approves at step 2."""
from __future__ import annotations

import re
from typing import NamedTuple

SHEET, OUTLINE = "รู้อะไรบ้าง", "โครงเรื่อง"          # the two `## ` parts written before any scene
CELL = re.compile(r"(?<!\\)\|")                       # a `\|` inside a cell is a pause mark in the words, not a new cell


class Row(NamedTuple):
    id: str                     # as written: `s01`, `7`, `14b`
    template: str | None        # `s01 · AskHook` names the scene template too
    say: str
    show: str


def title(text: str) -> str:
    m = re.search(r"^# (.+)$", text, re.M)
    return m[1].strip() if m else ""


def parts(text: str) -> dict[str, str]:
    """The text under each `## ` heading."""
    found = re.split(r"^## (.+)$", text, flags=re.M)
    return {name.strip(): body for name, body in zip(found[1::2], found[2::2])}


def _cells(line: str) -> list[str]:
    """The cells of a table row; a line that is only `|` still has one, empty."""
    return [c.strip().replace("\\|", "|") for c in CELL.split(line.strip())[1:-1]] or [""]


def scenes(text: str) -> list[Row]:
    """The rows of the first table whose first column is `ฉาก`: one per scene, in order."""
    lines = text.splitlines()
    start = next((i for i, line in enumerate(lines) if line.startswith("|") and _cells(line)[0].startswith("ฉาก")), None)
    rows = []
    for line in lines[start + 2:] if start is not None else []:
        if not line.startswith("|"):
            break
        first, say, show = (_cells(line) + ["", "", ""])[:3]
        name, _, template = (s.strip() for s in first.partition("·"))
        rows.append(Row(name, template or None, say, show))
    return rows
