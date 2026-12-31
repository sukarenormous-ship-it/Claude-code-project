"""script.md: the sheet of what is known, the outline, and the table of scenes the user approves at step 2."""
from __future__ import annotations

import re
from difflib import SequenceMatcher
from typing import NamedTuple

from . import timeline as T

SHEET, OUTLINE = "รู้อะไรบ้าง", "โครงเรื่อง"          # the two `## ` parts written before any scene
HEAD = "| ฉาก | เสียงพูด | บนจอ |"                    # how the table of scenes begins; more columns may follow
FROM_MEMORY = "[จำได้]"                               # the mark of a line of the sheet nobody has checked
NO_NUMBER_YET = "[รอเลข]"                             # stands where a real number goes, when no price could be fetched
CELL = re.compile(r"(?<!\\)\|")                       # a `\|` inside a cell is a pause mark in the words, not a new cell


class ScriptError(Exception):
    """The table of scenes is not laid out as the guide says, so nothing is read from it."""


class Row(NamedTuple):
    id: str                     # as the timeline names the scene: `s01`, also where the table says `1` or `ฉาก 1`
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


def _scene_id(cell: str) -> str:
    m = re.fullmatch(r"(?:ฉาก\s*|s)?(\d+)([a-z]?)", cell)
    return f"s{int(m[1]):02d}{m[2]}" if m else cell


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
        rows.append(Row(_scene_id(name), template or None, cells[1], cells[2]))
    return rows


def begun(text: str) -> str:
    """How far the file is: `table` (scenes to say yes to, also a table laid out wrongly), `outline`, or `sheet`."""
    try:
        if scenes(text):
            return "table"
    except ScriptError:
        return "table"
    return "outline" if parts(text).get(OUTLINE, "").strip() else "sheet"


def waiting(rows: list[Row]) -> str:
    """The scenes that still have a place left for a number, named in one line."""
    return ", ".join(r.id for r in rows if NO_NUMBER_YET in r.say + r.show)


def from_memory(text: str) -> list[str]:
    """The lines of the sheet that end with the mark of memory: nothing in the script may rest on one."""
    return [line.strip() for line in parts(text).get(SHEET, "").splitlines() if line.rstrip().endswith(FROM_MEMORY)]


# ---- the words the user said yes to: laid out as scenes, and compared with what the scenes say later ----

def words(rows: list[Row]) -> list[list[str]]:
    """[scene, the words said] for the record of a yes."""
    return [[r.id, T.spoken_text(r.say)] for r in rows]


def layout(rows: list[Row], scenes: list[dict]) -> list[dict]:
    """The scenes with every row of the script in its place. A scene that is there already is left as it is; a new one
    holds its words, and its template when the table names one. The rest of a scene is the writer's to choose."""
    out, named = list(scenes), {r.id for r in rows}
    at = 0
    for r in rows:
        here = next((i for i, s in enumerate(out) if s["id"] == r.id), None)
        if here is None:
            out.insert(at, {"id": r.id, "display_text": r.say, **({"template": r.template} if r.template else {})})
            here = at
        at = here + 1
        while at < len(out) and out[at]["id"] not in named:        # scenes the row was told in, added at the storyboard
            at += 1
    return out


def _letters(text: str) -> str:
    return re.sub(r"[\s|]", "", T.strip_markers(text))


def _owner(spans: list[tuple[str, int]], at: int) -> int:
    """Which of the pieces, laid end to end, holds position `at`: the last one when it is past them all."""
    end = 0
    for i, (_, n) in enumerate(spans):
        end += n
        if at < end:
            return i
    return len(spans) - 1


def changed(approved: list[list[str]], scenes: list[dict]) -> list[tuple[str, str]]:
    """(scene, what is wrong) wherever the scenes no longer say the words the user said yes to. Both are read as one run
    of letters, so a row told in two scenes, a `|` or a `[#marker]` changes nothing."""
    said = [(s["id"], T.spoken_text(s.get("display_text") or "")) for s in scenes if s.get("display_text")]
    a, b = [_letters(w) for _, w in approved], [_letters(w) for _, w in said]
    if not approved or "".join(a) == "".join(b):
        return []
    if not said:
        return [(scenes[0]["id"], "no scene says anything, and the user approved a script")]
    spans_a, spans_b, out = [(i, len(x)) for i, x in enumerate(a)], [(i, len(x)) for i, x in enumerate(b)], {}
    for tag, i1, i2, j1, j2 in SequenceMatcher(None, "".join(a), "".join(b), autojunk=False).get_opcodes():
        if tag == "equal":
            continue
        scene, text = said[_owner(spans_b, j1)]
        touched = range(_owner(spans_a, i1), _owner(spans_a, max(i1, i2 - 1)) + 1)
        rows = " ".join(approved[k][1] for k in touched)
        gone = tag == "delete" and i2 - i1 >= 0.8 * sum(len(a[k]) for k in touched)       # whole rows, not a word inside one
        out.setdefault(scene, f"leaves out «{rows}», which the user approved" if gone else
                       f"says «{text}» where the script the user approved says «{rows}»")
    return list(out.items())
