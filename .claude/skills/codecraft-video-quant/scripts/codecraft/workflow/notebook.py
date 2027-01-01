"""The channel's notebook (videos/NOTEBOOK.md): what is going on, what waits for the owner, what comes next."""
from __future__ import annotations

import re
from datetime import datetime, timezone
from pathlib import Path

from ..episode import manifest
from ..files import Unreadable

NAME = "NOTEBOOK.md"
SHOWN = ("ตอนนี้", "รอเจ้าของช่อง", "ทำต่อ")       # printed in full by `cc status`; every other part is only counted
MAX_LINES = 80                                      # a page: past this it stops being read
WRITTEN = re.compile(r"^ปรับล่าสุด:\s*(\d{4}-\d{2}-\d{2})[ T](\d{2}:\d{2})", re.M)


def parts(text: str) -> dict[str, list[str]]:
    """The lines under each `## ` heading, blank lines left out."""
    found: dict[str, list[str]] = {}
    under = None
    for line in text.splitlines():
        if line.startswith("## "):
            under = found.setdefault(line[3:].strip(), [])
        elif under is not None and line.strip():
            under.append(line.rstrip())
    return found


def written(text: str) -> datetime | None:
    """When the notebook says it was last brought up to date (UTC), to the minute."""
    m = WRITTEN.search(text)
    return datetime.fromisoformat(f"{m[1]}T{m[2]}:00+00:00") if m else None


def events(eps: list[Path]) -> list[tuple[datetime, str]]:
    """What the notebook should know about: an episode made, a step approved, an episode closed. Re-running a check is not one."""
    out = []
    for ep in eps:
        try:
            m = manifest.read(ep)
        except Unreadable:          # its own line in the list says so
            continue
        marks = [(m.get("created"), "made"), ((m.get("closed") or {}).get("at"), "closed")]
        marks += [(g.get("at"), f"step {n} approved") for n, g in m["approved_gates"].items()]
        out += [(datetime.fromisoformat(at).astimezone(timezone.utc).replace(second=0), f"{ep.name} {what}") for at, what in marks if at]
    return sorted(out)


def report(videos: Path, eps: list[Path]) -> list[str]:
    """The lines `cc status` opens with."""
    path = videos / NAME
    if not path.is_file():
        return [f"no {path} yet: it is where the channel's open questions, queue and decisions are kept between sessions (SKILL.md, \"The notebook\")"]
    text = path.read_text(encoding="utf-8")
    at, found = written(text), parts(text)
    lines = [f"notebook ({path}{f', written {at:%Y-%m-%d %H:%M} UTC' if at else ''}):"]
    for name in SHOWN:
        if found.get(name):
            lines += [f"  {name}", *(f"    {line}" for line in found[name])]
    rest = [f"{name} {sum(line.startswith('- ') for line in body)}" for name, body in found.items() if name not in SHOWN and body]
    if rest:
        lines.append(f"  also there: {' · '.join(rest)}")
    if at is None:
        lines.append(f"  ! {NAME} has no `ปรับล่าสุด: YYYY-MM-DD HH:MM UTC` line, so nothing can tell how old it is. Add it.")
    elif late := [(when, what) for when, what in events(eps) if when > at]:
        named = ", ".join(f"{what} ({when:%Y-%m-%d %H:%M})" for when, what in late[-3:])
        lines.append(f"  ! the notebook is older than: {named}{f' and {len(late) - 3} more' if len(late) > 3 else ''}. "
                     "Bring it up to date before anything else.")
    if (n := len(text.splitlines())) > MAX_LINES:
        lines.append(f"  ! {NAME} is {n} lines, more than a page ({MAX_LINES}): drop what is done, and move what is settled for good into the skill's guides.")
    return lines
