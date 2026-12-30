"""The channel's sound. The user chose this voice by ear with nothing done to it, so a take only loses its long stops
and gets its level. Tone filters, noise filters and compressors were tried: each brought out hiss or echo."""
from __future__ import annotations

import numpy as np

from .wav import SR

LEVEL = -15             # dB of the loud parts, the same in every take; `cc mix` sets the loudness of the clip
PEAK = 0.9
SILENT = 34             # this many dB under the loud parts, nobody is speaking
STOP = 0.3              # seconds: a longer stop inside a line is cut down to this
EDGE = 0.03             # seconds left as they are round everything that is said
_MS = SR // 1000


def _loudness(x: np.ndarray) -> np.ndarray:
    """dB for every millisecond."""
    w = np.hanning(25)[1:-1]
    return 10 * np.log10(np.convolve((x[:len(x) // _MS * _MS].reshape(-1, _MS) ** 2).mean(axis=1), w / w.sum(), "same") + 1e-10)


def trim(x: np.ndarray) -> np.ndarray:
    """A take at 48 kHz with short stops, no silence before the first word or after the last, and the channel's level."""
    if len(x) < SR // 10 or np.abs(x).max() < 1e-3:
        return x
    loud = _loudness(x)
    top = np.percentile(loud, 95)
    y = x * min(10 ** ((LEVEL - top) / 20), PEAK / np.abs(x).max())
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
