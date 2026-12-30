"""What was heard, laid over the script: when each word is said, and which were misread. No model runs here."""
from __future__ import annotations

import difflib
import re

import numpy as np

from ..episode import timeline as T

MIN_COVERAGE = 0.9      # share of the script's characters that must be heard; good takes give 0.95-1.00
NEAR = 8                # a marker's time counts only when this many characters after it...
NEAR_HIT = 3            # ...hold this many that were heard

_WORD_RE = re.compile(r"[A-Za-z]+(?:&[A-Za-z]+)*")
_UNITS = "วัน|รอบ|ครั้ง|ปี|เดือน|แบบ|ตัว|บาท|นาที|วินาที|เท่า"
_YEAR = r"(?<![\d.,])(?:19|20|25)\d\d(?![\d.,%])"
# `keep`: a number inside an English name ("S&P 500"), or a year: the voice reads these well as written
_SAY_RE = re.compile(rf"(?P<keep>[A-Za-z][A-Za-z&]* \d[\d,]*(?![\d.%])|{_YEAR})"
                     rf"|(?:(?<=[\u0e01-\u0e4e]) )?(?!{_YEAR})(?P<number>{T.NUMBER_RE.pattern})(?: (?={_UNITS}))?")


def spoken(words: str) -> str:
    """Numbers written out in Thai, so the voice never guesses how to read them. The space that sets a number
    apart from its Thai neighbours is dropped with it: the voice would pause there."""
    return _SAY_RE.sub(lambda m: m["keep"] or T.read_number(T.NUMBER_RE.fullmatch(m["number"])), words)


def _letters(s: str) -> list[str]:
    """The characters that carry sound, with numbers written out, so "70" and "เจ็ดสิบ" compare as equal."""
    return [c.lower() for c in T.NUMBER_RE.sub(T.read_number, s) if c.isalnum() or "\u0e31" <= c <= "\u0e4e"]


def _heard_letters(words) -> tuple[list[str], list[float]]:
    """The same for a transcript [[word, start, end], ...], with the time of every character. Whisper may split a
    number over two words, so numbers are read from the joined text."""
    raw, when = "", []
    for word, start, end in words:
        when += [start + (end - start) * i / len(word) for i in range(len(word))]
        raw += word
    when.append(words[-1][2] if words else 0.0)
    out, times, last = [], [], 0
    for m in [*T.NUMBER_RE.finditer(raw), None]:
        for i in range(last, m.start() if m else len(raw)):
            kept = _letters(raw[i])
            out += kept
            times += [when[i]] * len(kept)
        if m:
            said, a, b = _letters(m.group()), when[m.start()], when[m.end()]
            out += said
            times += [a + (b - a) * i / len(said) for i in range(len(said))]
            last = m.end()
    return out, times


def _misread(script: str, heard: str) -> list[str]:
    """English words of the script that came out as another English word ("overbought" heard as "overboard").
    A word heard in Thai letters says nothing: the recogniser often writes a well-read "Bitcoin" that way."""
    want, got = _WORD_RE.findall(script), _WORD_RE.findall(heard)
    low = [w.lower() for w in want], [w.lower() for w in got]
    out = []
    for op, a, b, c, d in difflib.SequenceMatcher(None, *low, autojunk=False).get_opcodes():
        if op == "replace":
            out += [w for w in want[a:b] if any(difflib.SequenceMatcher(None, w.lower(), g).ratio() >= 0.5 for g in low[1][c:d])]
    return out


def match(display_text: str, words: list) -> dict:
    """Lay the script over what was heard: {"times": {anchor: seconds in the WAV}, "coverage": 0..1, "misread": [...]}.

    The words come from the script and the times from the voice. Between characters that agree, time is shared out.
    An anchor whose own words were not heard gets no time: a missing sentence must be noticed, not guessed over.
    """
    script = T.strip_markers(display_text).replace("|", "")
    want, (got, when) = _letters(script), _heard_letters(words)
    at, secs = [], []
    for a, b, n in difflib.SequenceMatcher(None, want, got, autojunk=False).get_matching_blocks():
        if n >= 2:                                      # single characters agree by chance
            at += range(a, a + n)
            secs += when[b:b + n]
    hit, times = set(at), {}
    for name, i in T.anchors(display_text).items():
        k = len(_letters(T.strip_markers(display_text[:i]).replace("|", "")))
        if sum(j in hit for j in range(k, k + NEAR)) >= NEAR_HIT:
            times[name] = round(float(np.interp(k, at, secs)), 2)
    # an English word that was not matched may be read well and written in Thai letters, so it counts neither way
    counted = [j for j, c in enumerate(want) if j in hit or not c.isascii()]
    return {"times": times, "coverage": round(len(hit) / max(1, len(counted)), 3),
            "misread": _misread(script, "".join(w for w, _, _ in words))}
