"""script.md: the sheet of what is known, the outline, and the table of scenes the user approves at step 2."""
from __future__ import annotations

import re
from typing import NamedTuple

SHEET, OUTLINE = "รู้อะไรบ้าง", "โครงเรื่อง"          # the two `## ` parts written before any scene
HEAD = "| ฉาก | เสียงพูด | บนจอ |"                    # how the table of scenes begins; more columns may follow
FROM_MEMORY = "[จำได้]"                               # the mark of a line of the sheet nobody has checked
CELL = re.compile(r"(?<!\\)\|")                       # a `\|` inside a cell is a pause mark in the words, not a new cell


class ScriptError(Exception):
    """The table of scenes is not laid out as the guide says, so nothing is read from it."""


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
    """The rows of the first table whose first column is `ฉาก`: one per scene, in order. No such table: no scenes.
    A table whose second column is not the words said, or whose third is not the screen, is refused: guessing which
    column is which would put the wrong words in the voice."""
    lines = text.splitlines()
    start = next((i for i, line in enumerate(lines) if line.startswith("|") and _cells(line)[0].startswith("ฉาก")), None)
    if start is None:
        return []
    head = _cells(lines[start])
    if len(head) < 3 or "เสียง" not in head[1] or "จอ" not in head[2]:
        raise ScriptError(f"the table of scenes begins `{lines[start].strip()}`; it must begin `{HEAD}`: the scene, the words said, what is on screen")
    rows = []
    for line in lines[start + 2:]:
        if not line.startswith("|"):
            break
        cells = _cells(line)
        if len(cells) < 3:
            raise ScriptError(f"row `{cells[0]}` of the table of scenes has {len(cells)} of its 3 cells: the scene, the words said, what is on screen")
        name, _, template = (s.strip() for s in cells[0].partition("·"))
        rows.append(Row(name, template or None, cells[1], cells[2]))
    return rows


def from_memory(text: str) -> list[str]:
    """The lines of the sheet that end with the mark of memory: nothing in the script may rest on one."""
    return [line.strip() for line in parts(text).get(SHEET, "").splitlines() if line.rstrip().endswith(FROM_MEMORY)]
