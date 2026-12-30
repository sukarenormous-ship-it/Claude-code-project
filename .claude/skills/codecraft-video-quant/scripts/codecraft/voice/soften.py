"""The channel's sound, chosen by the user by ear from nine versions of one line. The speech itself is never stretched or moved in pitch: that echoes."""
from __future__ import annotations

import numpy as np

from .wav import SR

LEVEL = -17.3           # dB of the loud parts, so that every take reaches the steps below, and the clip, equally loud
SILENT = 34             # this many dB under the loud parts, nobody is speaking
HOLD_BACK = 10          # most dB taken off a syllable that hits hard
LIFT = 12               # most dB given to the soft parts between two syllables
STOP = 0.2              # seconds: a longer stop inside a line is cut down to this
EDGE = 0.03             # seconds left as they are round everything that is said
# after that, in ffmpeg: fuller below, smoother above, evened out, and set to about -16 LUFS
FILTER = ("bass=g=9:f=260:t=q:w=0.7,treble=g=-7:f=4500:t=q:w=0.6,"
          "acompressor=threshold=-24dB:ratio=2.5:attack=5:release=120:knee=8:detection=peak,"
          "volume=12dB,alimiter=limit=0.84:level=disabled")
_MS = SR // 1000


def _smooth(x: np.ndarray, ms: int) -> np.ndarray:
    w = np.hanning(ms + 2)[1:-1]
    return np.convolve(x, w / w.sum(), "same")


def _loudness(x: np.ndarray) -> np.ndarray:
    """dB for every millisecond."""
    return 10 * np.log10(_smooth((x[:len(x) // _MS * _MS].reshape(-1, _MS) ** 2).mean(axis=1), 23) + 1e-10)


def _gain(loud: np.ndarray, top: float) -> np.ndarray:
    """dB for every millisecond: a rise faster than a calm speaker's is held back, and the dips between syllables come up a little."""
    calm, follows = loud[0], np.empty_like(loud)
    for i, now in enumerate(loud):
        calm += (now - calm) * (1 / 60 if now > calm else 1 / 90)
        follows[i] = max(calm, top - SILENT)        # `calm` itself keeps falling in a stop, so the first word after it starts gently too
    dips = np.where(loud > top - SILENT, np.clip((top - 14 - loud) * .45, 0, LIFT), 0)
    return _smooth(dips - np.clip((loud - follows) * .45, 0, HOLD_BACK), 23)


def soften(x: np.ndarray) -> np.ndarray:
    """A take at 48 kHz with gentle starts, short stops, and no silence before the first word or after the last."""
    if len(x) < SR // 10 or np.abs(x).max() < 1e-3:
        return x
    loud = _loudness(x)
    top = np.percentile(loud, 95)
    ms = np.arange(len(loud))
    y = x * 10 ** (np.interp(np.arange(len(x)) / _MS, ms, _gain(loud, top)) / 20)
    y *= 10 ** ((LEVEL - np.percentile(_loudness(y), 95)) / 20)
    edge = int(EDGE * 1000)
    said = np.convolve(loud > top - SILENT, np.ones(2 * edge + 1), "same") > 0
    turns = [0, *(np.flatnonzero(np.diff(said)) + 1), len(said)]
    half, out = int((STOP - 2 * EDGE) / 2 * SR), []
    fade = np.linspace(0, 1, half)
    for a, b in zip(turns, turns[1:]):
        part = y[a * _MS:b * _MS]
        if said[a]:
            out.append(part)
        elif 0 < a and b < len(said):
            out += [part[:half] * fade[::-1], part[-half:] * fade] if len(part) > 2 * half else [part]
    return np.concatenate(out)
