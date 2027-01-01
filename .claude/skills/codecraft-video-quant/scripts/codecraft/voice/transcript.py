"""What was heard, laid over the script: when each word is said, and which were misread. No model runs here."""
from __future__ import annotations

import difflib
import re

import numpy as np

from ..episode import timeline as T

MIN_COVERAGE = 0.9      # share of the script's characters that must be heard; good takes give 0.95-1.00
PACE = 13.8             # characters a second in the channel's local voice, numbers written out and single spaces counted (two finished clips, 30 scenes)
DROPPED = 3             # a word is lost when this many Thai letters of the script have nothing in their place (ไม่, ได้, เกิน)
NEAR = 8                # a marker's time counts only when this many characters after it...
NEAR_HIT = 3            # ...hold this many that were heard

WORD_RE = re.compile(r"[A-Za-z]+(?:&[A-Za-z]+)*")
# what a number counts, or is counted out of: said in one breath with it
_UNITS = ("จาก|ใน|ถึง|ปุ๊บ|คน|ตัว|ใบ|ข้อ|ขั้น|แบบ|อัน|ชุด|กลุ่ม|คู่|เส้น|จุด|ไม้|หุ้น|กองทุน|ตลาด|หน่วย|สัญญา|รอบ|ครั้ง|เท่า|"
          "วินาที|นาที|ชั่วโมง|วัน|สัปดาห์|เดือน|ไตรมาส|ปี|ร้อย|พัน|หมื่น|แสน|ล้าน|บาท|ดอลลาร์|เหรียญ|เปอร์เซ็นต์")
# `keep`: the number in a name written with & ("S&P 500") is read well as written. After any other English word it is not ("RSI 70"), nor is a year
_SAY_RE = re.compile(rf"(?P<keep>[A-Za-z]+(?:&[A-Za-z]+)+ \d[\d,]*(?![\d.%]))"
                     rf"|(?:(?<=[\u0e01-\u0e4e]) )?(?P<number>{T.NUMBER_RE.pattern})(?: (?={_UNITS}))?")

_RANGE = re.compile(r"(?<=\d)-(?=\d)")          # "0 ถึง 100" comes back from the listener as "0-100", the dash often a word of its own


def spoken(words: str) -> str:
    """Numbers written out in Thai, so the voice never guesses how to read them. The space that sets a number
    apart from its Thai neighbours is dropped with it: the voice would pause there."""
    return _SAY_RE.sub(lambda m: m["keep"] or T.read_number(T.NUMBER_RE.fullmatch(m["number"])), words)


def seconds(words: str) -> float:
    """About how long the channel's voice takes to say it. Over a whole clip this was within 2% of the real voice;
    one scene can be a third off, most of all a scene full of numbers."""
    return len(spoken(T.spoken_text(words))) / PACE


def _letters(s: str) -> list[str]:
    """The characters that carry sound, with numbers written out, so "70" and "เจ็ดสิบ" compare as equal."""
    return [c.lower() for c in T.NUMBER_RE.sub(T.read_number, s) if c.isalnum() or "\u0e31" <= c <= "\u0e4e"]


def _heard_letters(words) -> tuple[list[str], list[float], list[int]]:
    """The same for a transcript [[word, start, end], ...], with the time of every character and which word it is in.
    Whisper may split a number over two words, so numbers are read from the joined text."""
    raw, when, inside = "", [], []
    said = "".join(w for w, _, _ in words)
    dashes, at = {m.start() for m in _RANGE.finditer(said)}, 0
    for n, (word, start, end) in enumerate(words):
        word, at = "".join("ถึง" if at + i in dashes else c for i, c in enumerate(word)), at + len(word)
        when += [start + (end - start) * i / len(word) for i in range(len(word))]
        inside += [n] * len(word)
        raw += word
    when.append(words[-1][2] if words else 0.0)
    out, times, which, last = [], [], [], 0
    for m in [*T.NUMBER_RE.finditer(raw), None]:
        for i in range(last, m.start() if m else len(raw)):
            kept = _letters(raw[i])
            out += kept
            times += [when[i]] * len(kept)
            which += [inside[i]] * len(kept)
        if m:
            said, a, b = _letters(m.group()), when[m.start()], when[m.end()]
            out += said
            times += [a + (b - a) * i / len(said) for i in range(len(said))]
            which += [inside[m.start()]] * len(said)
            last = m.end()
    return out, times, which


def _misread(script: str, heard: str) -> list[str]:
    """English words of the script that came out as another English word ("overbought" heard as "overboard").
    A word heard in Thai letters says nothing: the recogniser often writes a well-read "Bitcoin" that way."""
    want, got = WORD_RE.findall(script), WORD_RE.findall(heard)
    low = [w.lower() for w in want], [w.lower() for w in got]
    out = []
    for op, a, b, c, d in difflib.SequenceMatcher(None, *low, autojunk=False).get_opcodes():
        if op == "replace":
            out += [w for w in want[a:b] if any(difflib.SequenceMatcher(None, w.lower(), g).ratio() >= 0.5 for g in low[1][c:d])]
    return out


def _dropped(script: str, words: list) -> list[str]:
    """Thai words of the script that were not said, each with the letters around it: "ไม่[ได้]แปลว". Nearly every letter was heard,
    so the share alone does not show it, and a lost ไม่ turns the meaning around. A word spelt as it sounds is not one."""
    want, got, out = _letters(script), _heard_letters(words)[0], []
    for op, i, j, k, l in difflib.SequenceMatcher(None, want, got, autojunk=False).get_opcodes() if got else ():
        if op == "equal" or sum(not c.isascii() for c in want[i:j]) - (l - k) < DROPPED:
            continue
        while i and want[i - 1] == want[j - 1] and want[i - 1] in "เแโใไ":      # a word begins with its leading vowel: [เกิน]เ, not เ[กินเ]
            i, j = i - 1, j - 1
        out.append("".join([*want[max(0, i - 6):i], "[", *want[i:j], "]", *want[j:j + 6]]))
    return out


def _lay(script: str, words: list) -> tuple[list[str], list[float], list[int], dict[int, int]]:
    """The script's letters; the time and the heard word of every heard letter; and which heard letter each script letter is."""
    want, (got, when, which) = _letters(script), _heard_letters(words)
    blocks = difflib.SequenceMatcher(None, want, got, autojunk=False).get_matching_blocks()
    return want, when, which, {a + i: b + i for a, b, n in blocks if n >= 2 for i in range(n)}   # single letters agree by chance


def match(display_text: str, words: list) -> dict:
    """Lay the script over what was heard: {"times": {anchor: seconds in the WAV}, "coverage": 0..1, "misread": [...], "dropped": [...]}.

    The words come from the script and the times from the voice. Between characters that agree, time is shared out.
    An anchor whose own words were not heard gets no time: a missing sentence must be noticed, not guessed over.
    """
    script = T.strip_markers(display_text).replace("|", "")
    want, when, _, hit = _lay(script, words)
    at, secs, times = list(hit), [when[j] for j in hit.values()], {}
    for name, i in T.anchors(display_text).items():
        k = len(_letters(T.strip_markers(display_text[:i]).replace("|", "")))
        if sum(j in hit for j in range(k, k + NEAR)) >= NEAR_HIT:
            times[name] = round(float(np.interp(k, at, secs)), 2)
    # an English word that was not matched may be read well and written in Thai letters, so it counts neither way
    counted = [j for j, c in enumerate(want) if j in hit or not c.isascii()]
    return {"times": times, "coverage": round(len(hit) / max(1, len(counted)), 3),
            "misread": _misread(script, "".join(w for w, _, _ in words)), "dropped": _dropped(script, words)}


def where(display_text: str, words: list, wanted: list[str]) -> list[tuple]:
    """Every place a wanted English word was said: (word, start, end), or (word, None, None) when it cannot be told.

    Its place is what was heard between the letters on both sides of it: the word itself may have been misheard."""
    script, out = T.strip_markers(display_text).replace("|", ""), []
    want, _, which, hit = _lay(script, words)
    for m in WORD_RE.finditer(script):
        if (word := m.group().lower()) not in wanted:
            continue
        k = len(_letters(script[:m.start()]))
        end = k + len(_letters(m.group()))
        first = hit.get(k - 1, -1 if k == 0 else None)
        after = hit.get(end, len(which) if end == len(want) else None)
        said = which[first + 1:after] if None not in (first, after) else []
        alone = said and which[first:first + 1] != said[:1] and which[after:after + 1] != said[-1:]
        out.append((word, words[said[0]][1], words[said[-1]][2]) if alone else (word, None, None))
    return out
