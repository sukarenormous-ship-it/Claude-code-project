"""The channel's settled words. Technical terms stay in English; a rendering the channel does not use,
or an English term nobody has settled, stops the script before the user sees the storyboard."""
from __future__ import annotations

import json
import re
from pathlib import Path

from . import SKILL_DIR

SHIPPED = SKILL_DIR / "references" / "glossary.json"
CHANNEL = SHIPPED               # the file read for every episode (tests point it at a fixture)
WORD = r"[A-Za-z][A-Za-z0-9'’&+-]*"
RUN_RE = re.compile(rf"{WORD}(?: {WORD})*")


class GlossaryError(Exception):
    """A glossary file cannot be used as it is."""


def project_file(ep_dir: Path | str) -> Path:
    """Words settled for this project only, beside pronunciation_map.json."""
    return Path(ep_dir).resolve().parent / "glossary.json"


def read(path: Path) -> dict:
    """One glossary file, checked. A file that is not there is an empty glossary."""
    if not Path(path).is_file():
        return {"terms": [], "names": []}
    try:
        g = json.loads(Path(path).read_text(encoding="utf-8"))
    except (json.JSONDecodeError, UnicodeDecodeError) as e:
        raise GlossaryError(f"{path} is not valid JSON: {e}") from None
    terms, names = (g.get("terms") or [], g.get("names") or []) if isinstance(g, dict) else (None, None)
    if not isinstance(terms, list) or not isinstance(names, list) or not all(isinstance(n, str) for n in names):
        raise GlossaryError(f'{path} must be {{"terms": [{{"use": "..."}}], "names": ["..."]}}')
    for i, t in enumerate(terms):
        if not isinstance(t, dict) or not isinstance(t.get("use"), str) or not t["use"].strip():
            raise GlossaryError(f'{path}: terms[{i}] needs "use": the word the channel says')
        for key in ("avoid", "also"):
            if not isinstance(t.get(key) or [], list) or not all(isinstance(x, str) and x.strip() for x in t.get(key) or []):
                raise GlossaryError(f'{path}: terms[{i}].{key} must be a list of words')
    return {"terms": terms, "names": names}


def load(ep_dir: Path | str) -> dict:
    """The channel's glossary with the project's on top: a project entry replaces the channel's for the same word."""
    channel, project = read(CHANNEL), read(project_file(ep_dir))
    terms = {t["use"].lower(): t for t in channel["terms"]}
    terms.update({t["use"].lower(): t for t in project["terms"]})
    return {"terms": list(terms.values()), "names": sorted({*channel["names"], *project["names"]})}


def files(ep_dir: Path | str) -> list[Path]:
    return [Path(CHANNEL), project_file(ep_dir)]


def _squash(text: str) -> str:
    return re.sub(r"[\s|]+", "", text).lower()


def problems(g: dict, text: str) -> list[tuple[str, str, dict | None]]:
    """("word", a rendering the channel does not use, its entry) and ("term", an English term nobody settled, None)."""
    out, flat = [], _squash(text)
    for t in g["terms"]:
        out += [("word", a, t) for a in t.get("avoid") or [] if _squash(a) in flat]
    known = sorted({*g["names"], *(x for t in g["terms"] for x in (t["use"], *(t.get("also") or [])))}, key=len, reverse=True)
    for run in RUN_RE.finditer(text):
        rest = run.group()
        for k in known:
            rest = re.sub(rf"(?<![A-Za-z0-9]){re.escape(k)}(?![A-Za-z0-9])", "\0", rest, flags=re.I)
        for part in (p.strip(" -&+'’") for p in rest.split("\0")):
            if sum(c.isalpha() for c in part) >= 2:
                out.append(("term", part, None))
    return out


def settled(g: dict) -> list[str]:
    """The glossary as lines for a reviewer."""
    return [f"- {t['use']}" + (f" — {t['means']}" if t.get("means") else "") +
            (f" (never: {', '.join(t['avoid'])})" if t.get("avoid") else "") for t in g["terms"]]
