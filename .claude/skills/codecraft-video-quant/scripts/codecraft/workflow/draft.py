"""What `cc status <episode>` says of a script that has no yes yet: how long it will run, which words are not settled,
and what is still from memory. All of it is cheap to change now, and dear after the voice is made."""
from __future__ import annotations

from pathlib import Path

from ..drawing.theme import FORMATS
from ..episode import script, timeline as T
from ..facts import glossary
from ..voice import transcript


def _n(count: int, word: str) -> str:
    return f"{count} {word}{'' if count == 1 else 's'}"


def _words(ep: Path, rows: list[script.Row]) -> list[str]:
    """Terms nobody settled, in one line; and each word the channel does not use, with the one it uses."""
    settled, terms, ruled_out = glossary.load(ep), {}, {}
    for r in rows:
        for kind, word, entry in glossary.problems(settled, f"{r.say}\n{r.show}"):
            where = terms.setdefault(word.lower(), (word, [])) if kind == "term" else ruled_out.setdefault(word, (entry["use"], []))
            where[1].extend([r.id] * (r.id not in where[1]))
    out = [f"  ! the channel says «{use}», not «{word}» ({', '.join(ids)})" for word, (use, ids) in ruled_out.items()]
    if terms:
        named = ", ".join(f"{word} ({', '.join(ids)})" for word, ids in terms.values())
        out.append(f"  ! not settled in the glossary: {named}. Each needs the user's choice before step 3 "
                   '(references/narrative.md, "Words the channel uses")')
    return out


def report(ep: Path) -> list[str]:
    text = (Path(ep) / "script.md").read_text(encoding="utf-8")
    memory = script.from_memory(text)
    memory = [f"  ! {_n(len(memory), 'line')} of `{script.SHEET}` {'is' if len(memory) == 1 else 'are'} still `{script.FROM_MEMORY}`: "
              "nothing in the script may rest on such a line"] * bool(memory) + [f"      {line}" for line in memory]
    try:
        rows = script.scenes(text)
    except script.ScriptError as e:
        return [f"script.md: ! {e}"]
    if not rows:
        return [f"script.md: no table of scenes yet (its first row: `{script.HEAD}`)"] + memory
    each = [transcript.seconds(r.say) + T.LEAD_IN + T.HOLD for r in rows]
    total, ceiling = sum(each), FORMATS.get(T.load(ep)["episode"].get("format"), {}).get("aim_s")
    out = [f"script.md: {_n(len(rows), 'scene')}, about {total:.0f} s at the channel voice's pace" + f" (aim: under {ceiling} s)" * bool(ceiling),
           "  " + " · ".join(f"{r.id} {s:.0f} s" for r, s in zip(rows, each))]
    if ceiling and total > ceiling:
        out.append(f"  ! about {total - ceiling:.0f} s over {ceiling} s: cut what is said twice, then see whether it is two clips or one with less in it "
                   '(references/narrative.md, "One clip, or several?")')
    if ids := script.waiting(rows):
        out.append(f"  ! still `{script.NO_NUMBER_YET}` in {ids}: put the real number in before the user is asked for a yes")
    return out + _words(Path(ep), rows) + memory
