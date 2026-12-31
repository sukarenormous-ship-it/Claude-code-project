"""facts.json: the claims an episode makes, the words the viewer meets, and what a finding looks like."""
from __future__ import annotations

import json
import re
from dataclasses import dataclass
from pathlib import Path

from ..episode import script, timeline as T
from .numbers import labelled, number_key, numbers_around, numbers_in

GUIDE = "references/fact-check.md"
NOT_SHOWN = {"at", "from", "to", "until", "id", "tone", "emphasis_tone", "layout", "opening", "chart", "side",
             "activate", "packet", "edges", "file", "picture", "x", "y", "data", "reveal", "series_tone",
             "emphasis", "count_up", "move", "on"}


class FactsError(Exception):
    """facts.json is missing or cannot be read; nothing was checked."""


@dataclass(frozen=True)
class Finding:
    level: str          # "block": fix or have the user accept it; "judge": the user decides; "note"
    scene: str
    claim_id: str       # the id `cc facts accept` takes
    message: str        # for the agent: what is wrong and how to fix it
    thai: str = ""      # for the user's report

    def __str__(self) -> str:
        return f"[{self.scene}] {self.claim_id}: {self.message}"


def viewer_text(scene: dict) -> list[tuple[str, str]]:
    """(field path, text) for everything the viewer hears or reads in a scene."""
    out = []
    if scene.get("display_text"):
        out.append(("display_text", T.spoken_text(scene["display_text"])))
    if scene.get("tts_text"):
        out.append(("tts_text", " ".join(scene["tts_text"].split())))

    def walk(node, path, key=""):
        if isinstance(node, dict):
            for k, v in node.items():
                if k not in NOT_SHOWN and not k.endswith("_at"):   # `..._at` is when something shows, in every scene
                    walk(v, f"{path}.{k}", k)
        elif isinstance(node, list):
            for i, v in enumerate(node):
                walk(v, f"{path}[{i}]", key)
        elif isinstance(node, str) and node.strip():
            out.append((path, " ".join(node.split())))
        elif key == "results" and isinstance(node, bool):
            out.append((path, "ผ่าน" if node else "ไม่ผ่าน"))
        elif key in ("value", "limit", "level") and isinstance(node, (int, float)) and not isinstance(node, bool):
            out.append((path, re.sub(r"\.0$", "", str(node))))
    walk(scene.get("props") or {}, "props")
    return out


_PAUSE = re.compile(r"([0-9A-Za-z]?)\s+(?=([0-9A-Za-z]?))")      # between two numbers or English words a space parts them: "70 30", "back test"


def viewer_words(scene: dict) -> list[str]:
    """The same words in the same order, without where they are written: another template or prop name changes nothing for the viewer.
    Nor does a pause: a space in what is spoken is where the speaker breathes, and moving one needs no new review."""
    fields = dict(viewer_text(scene))
    said = {k: _PAUSE.sub(lambda m: m[1] + (" " if m[1] and m[2] else ""), fields[k].strip()) for k in ("display_text", "tts_text") if k in fields}
    if said.get("tts_text") == said.get("display_text"):
        said.pop("tts_text", None)
        fields.pop("tts_text", None)
    return list({**fields, **said}.values())


def load(ep_dir: Path | str) -> dict:
    path = Path(ep_dir) / "facts.json"
    if not path.is_file():
        raise FactsError(f"{path} not found")
    try:
        facts = json.loads(path.read_text(encoding="utf-8"))
    except json.JSONDecodeError as e:
        raise FactsError(f"{path} is not valid JSON: {e}") from e
    if not isinstance(facts, dict):
        raise FactsError(f"{path} must be an object with \"claims\"")
    claims = facts.get("claims") or []
    if not isinstance(claims, list) or not all(isinstance(c, dict) for c in claims):
        raise FactsError(f'{path}: "claims" must be a list of objects, one for each claim')
    for i, c in enumerate(claims):
        if not isinstance(c.get("scenes") or [], list) or not all(isinstance(x, str) for x in c.get("scenes") or []):
            raise FactsError(f'{path}: claims[{i}].scenes must be a list of scene ids, such as ["s03"]')
        for key in ("evidence", "numbers", "viewer_is_told"):
            if not isinstance(c.get(key) or {}, dict):
                raise FactsError(f"{path}: claims[{i}].{key} must be an object")
    if not isinstance(facts.get("no_claims") or {}, dict):
        raise FactsError(f'{path}: "no_claims" must be an object: {{"s01": "why this scene states nothing"}}')
    return facts


def sources(claim: dict) -> list[str]:
    """The JSON files a claim takes its numbers from."""
    return sorted({src.partition("#")[0] for src in (claim.get("numbers") or {}).values() if isinstance(src, str) and "#" in src})


def exemptions(ep_dir: Path | str) -> list[tuple[str, str, str]]:
    """(scenes, what, the writer's reason) for everything the writer marked as needing no source."""
    facts, out = load(ep_dir), []
    for c in facts.get("claims") or []:
        where = ", ".join(c.get("scenes") or [])
        for key, src in (c.get("numbers") or {}).items():
            if isinstance(src, dict) and src.get("why"):
                out.append((where, key, src["why"]))
        if c.get("kind") == "advice":
            out.append((where, c.get("says", ""), c.get("why", "")))
    out += [(sid, "ไม่มีข้ออ้าง", str(why)) for sid, why in (facts.get("no_claims") or {}).items()]
    return out


# ---- a first facts.json, so that no word and no number is copied by hand ----

MARK = re.compile(r"\[(แหล่ง|ทำเอง):\s*([^\]\s]+)\]")        # how a line of the sheet is known: a page that was opened, or the episode's own data


def _sheet_marks(ep_dir: Path) -> dict[str, set[tuple[str, str]]]:
    """number → the marks of every line of the sheet in script.md that it stands on (a line with neither mark counts as one more)."""
    try:
        sheet = script.parts((ep_dir / "script.md").read_text(encoding="utf-8")).get(script.SHEET, "")
    except OSError:
        return {}
    out: dict[str, set[tuple[str, str]]] = {}
    for line in sheet.splitlines():
        marks = set(MARK.findall(line)) or {("", "")}
        for n in numbers_in(MARK.sub("", line)):
            out.setdefault(number_key(n), set()).update(marks)
    return out


def starter(ep_dir: Path | str) -> dict:
    """A claim for each scene the viewer hears or reads, with its words and every number met there. A number that stands on the sheet
    under one mark brings that source: the data file (its key is the writer's to find) or, when the whole scene has one page, the page.
    Everything else is left empty, and an empty source never passes the check."""
    ep_dir = Path(ep_dir)
    known, out = _sheet_marks(ep_dir), []
    for s in T.load(ep_dir)["scenes"]:
        fields = viewer_text(s)
        if not fields:
            continue
        hint = {n: next(iter(m)) if len(m := known.get(number_key(n), set())) == 1 else ("", "")
                for n in sorted({labelled(n, rest) for _, text in fields for n, _, rest in numbers_around(text)})}
        agreed = {m for m in hint.values() if m[0]}
        how, where = next(iter(agreed)) if len(agreed) == 1 else ("", "")
        out.append({"id": f"c{len(out) + 1:02d}", "scenes": [s["id"]], "says": fields[0][1],
                    "kind": {"ทำเอง": "computed", "แหล่ง": "sourced"}.get(how, ""),
                    "evidence": {"ทำเอง": {"data": where}, "แหล่ง": {"url": where, "passage": ""}}.get(how, {}),
                    "numbers": {n: f"{t}#" if k == "ทำเอง" else "passage" if k and (k, t) == (how, where) else "" for n, (k, t) in hint.items()}})
    return {"claims": out, "no_claims": {}}
