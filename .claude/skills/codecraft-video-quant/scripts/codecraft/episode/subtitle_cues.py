"""Subtitle cues: cut a scene's narration into short lines and time each one from the voice."""
from __future__ import annotations

from dataclasses import dataclass

from ..drawing import text
from . import timeline as T

FONT_PX = {"A": 62, "B": 48}            # at full frame size
MAX_WORDS = {"A": 4, "B": 99}
FORBIDDEN = "{}\\"                      # .ass control characters


class SubsError(Exception):
    """Subtitles that cannot be shown as written. The message names the scene and text."""


@dataclass(frozen=True)
class Cue:
    start: float                        # scene-relative seconds
    end: float
    text: str
    words: list                         # [(start, end, word)]


def word_times(scene: dict) -> list[tuple[float, float, str]]:
    """Every word of the scene with a start and end: `heard_at` where the voice was heard, shared by length in between."""
    clock, said, out = T.speech_clock(scene), 0, []
    for w in T.cue_parts(scene["display_text"]):
        k = max(1, T.sounded(w))
        out.append((clock(said), clock(said + k), w))
        said += k
    return out


def _split(fits, n: int, cost) -> list[tuple[int, int]]:
    """The cheapest way to cut n words into cues that fit: [(first, last + 1)].

    `cost(i, j)` is a tuple compared in order; costs add up over the cues.
    """
    best: list = [((0, 0, 0.0), None)] + [None] * n
    for j in range(1, n + 1):
        for i in range(j):
            if best[i] is None or not fits(i, j):
                continue
            cand = (tuple(a + b for a, b in zip(best[i][0], cost(i, j))), i)
            if best[j] is None or cand[0] < best[j][0]:
                best[j] = cand
    out, j = [], n
    while j > 0:
        out.append((best[j][1], j))
        j = best[j][1]
    return out[::-1]


def cues_for_scene(scene: dict, sub_max_w: int, style: str) -> list[Cue]:
    sid, px = scene["id"], FONT_PX[style]
    timed = word_times(scene)
    words = [w for _, _, w in timed]
    for w in words:
        if bad := [c for c in FORBIDDEN if c in w]:
            raise SubsError(f"[{sid}] display_text: {w!r} contains {bad[0]!r}, which subtitles cannot show")
        width = text.measure(w, px, "bold")[0]
        if width > sub_max_w:
            raise SubsError(f"[{sid}] display_text: {w!r} is {width}px wide and the limit is {sub_max_w}px; "
                            "add a space or | where the line may break")

    def width(i, j):
        return text.measure(" ".join(words[i:j]), px, "bold")[0]
    written, n = set(), 0               # word counts after which the author put a "|"
    for chunk in scene["display_text"].split("|"):
        n += len(T.cue_parts(chunk))
        written.add(n)

    def fits(i, j):
        """A number is read together with the word beside it, so it does not count as a word: "25 จาก 28 ครั้ง" stays whole."""
        return sum(not w[-1].isdigit() for w in words[i:j]) <= MAX_WORDS[style] and width(i, j) <= sub_max_w

    def break_cost(j):
        """Cutting at a plain space splits a phrase; after a number or before a repeat mark is worse."""
        if j in written:
            return 0
        return 100 if words[j].startswith("ๆ") else 3 if words[j - 1][-1].isdigit() else 1
    # first the fewest cuts inside a phrase, then the fewest cues, then the most even ones
    spans = _split(fits, len(words), lambda i, j: (break_cost(j), 1, (width(i, j) / sub_max_w) ** 2))
    return [Cue(timed[i][0], timed[j - 1][1], " ".join(words[i:j]), timed[i:j]) for i, j in spans]
