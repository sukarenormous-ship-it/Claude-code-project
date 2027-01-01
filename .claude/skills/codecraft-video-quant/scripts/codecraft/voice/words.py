"""English words the voice cannot say inside a Thai sentence. A good recording takes the word's place in the take.

The recordings are in assets/voices/<gender>-words/, and the file name is the word: that folder is the whole list.
"""
from __future__ import annotations

from pathlib import Path

import numpy as np

from ..paths import VOICES_DIR
from .transcript import WORD_RE, where
from .wav import read_wav, SR, write_wav

NEAR_CUT = 0.06         # a cut moves up to this many seconds to the quietest moment, so it never lands inside a sound
FADE = 0.008
AROUND = int(0.9 * SR)  # a word is set against this much of the speech before it, or after it when it opens the line...
UNDER = 0.92            # ...and a little under it: the user chose this level by ear


def _file(word: str, gender: str) -> Path:
    return VOICES_DIR / f"{gender}-words" / f"{word.lower()}.wav"


def banked(text: str, gender: str) -> list[str]:
    """The words of this line that have a recording, once each."""
    return list(dict.fromkeys(w.lower() for w in WORD_RE.findall(text) if _file(w, gender).is_file()))


def _quiet(x: np.ndarray, t: float) -> int:
    """The sample of the quietest 10 ms near time t."""
    a, b, n = max(0, int((t - NEAR_CUT) * SR)), min(len(x), int((t + NEAR_CUT) * SR)), int(SR * 0.01)
    if b - a <= n:
        return min(len(x), max(0, int(t * SR)))
    return a + n // 2 + int(np.convolve(x[a:b] ** 2, np.ones(n), "valid").argmin())


def _loud(x: np.ndarray) -> float:
    """How loud the loud parts are."""
    n = SR // 100
    return float(np.sqrt(np.percentile((x[:len(x) // n * n].reshape(-1, n) ** 2).mean(axis=1), 85))) if len(x) >= n else 0.0


def _faded(x: np.ndarray) -> np.ndarray:
    n = int(SR * FADE)
    ramp = np.linspace(0, 1, n)
    return np.concatenate([x[:n] * ramp, x[n:-n], x[-n:] * ramp[::-1]])


def put_in(take: Path, found: list[tuple], heard: list, gender: str) -> list:
    """Replace each (word, start, end) in the WAV with its recording. Returns the transcript with the new times."""
    x, _ = read_wav(take)
    for word, start, end in sorted(found, key=lambda f: -f[1]):        # last first, so the earlier times stay right
        new, _ = read_wav(_file(word, gender))
        i, j = _quiet(x, start), _quiet(x, end)
        around = _loud(x[max(0, i - AROUND):i]) if i > AROUND // 3 else _loud(x[j:j + AROUND])
        x = np.concatenate([x[:i], _faded(new * UNDER * around / _loud(new)), x[j:]])
        moved = (len(new) - (j - i)) / SR
        heard = [*(w for w in heard if w[1] < start and w[2] <= end), [f" {word}", i / SR, i / SR + len(new) / SR],
                 *([w, a + moved, b + moved] for w, a, b in heard if a >= end)]
    write_wav(take, x)
    return heard


def cut(sentence_wav: Path, word: str, sentence: str, heard: list, out: Path) -> None:
    """Cut one word out of a spoken English sentence: a candidate for the folder, once a person likes how it sounds."""
    _, start, end = next(iter(where(sentence, heard, [word])), (word, None, None))
    if start is None:
        raise ValueError(f"{word!r} was not heard clearly in the sentence; try another sentence")
    x, _ = read_wav(sentence_wav)
    write_wav(out, _faded(x[_quiet(x, start):_quiet(x, end)]))
