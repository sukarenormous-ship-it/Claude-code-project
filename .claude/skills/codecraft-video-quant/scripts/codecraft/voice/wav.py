"""WAV files: read, write, convert to 48 kHz mono, and measure the pitch and the brightness."""
from __future__ import annotations

import subprocess
import wave
from pathlib import Path

import numpy as np

SR = 48000
F0_RANGE = {"male": (85, 155), "female": (165, 255)}


class TTSError(Exception):
    """A take could not be made or was rejected. The message names the scene."""


def read_wav(path: Path) -> tuple[np.ndarray, int]:
    """A 16-bit WAV as mono float (-1..1) and its sample rate."""
    with wave.open(str(path), "rb") as w:
        sr, ch = w.getframerate(), w.getnchannels()
        data = np.frombuffer(w.readframes(w.getnframes()), dtype=np.int16).astype(np.float64) / 32768
    return (data.reshape(-1, ch).mean(axis=1) if ch > 1 else data), sr


def write_wav(path: Path, samples: np.ndarray, sr: int = SR) -> None:
    with wave.open(str(path), "wb") as w:
        w.setnchannels(1)
        w.setsampwidth(2)
        w.setframerate(sr)
        w.writeframes((np.clip(samples, -1, 1) * 32767).astype(np.int16).tobytes())


def to_48k_mono(src: Path, dst: Path) -> None:
    r = subprocess.run(["ffmpeg", "-v", "error", "-nostdin", "-y", "-i", str(src), "-ac", "1", "-ar", str(SR),
                        "-c:a", "pcm_s16le", "-f", "wav", str(dst)], capture_output=True, text=True)
    if r.returncode != 0:
        raise TTSError(f"{src} is not readable audio: {r.stderr.strip()[-300:]}")


def brightness(wav_path: Path | str) -> float:
    """Where the weight of the voice's sound lies, in Hz (spectral centroid below 8 kHz over the loud frames), or 0.0 if silent."""
    x, sr = read_wav(Path(wav_path))
    size, hop = int(sr * 0.04), int(sr * 0.02)
    if len(x) < size or np.abs(x).max() < 1e-3:
        return 0.0
    frames = np.lib.stride_tricks.sliding_window_view(x, size)[::hop]
    rms = np.sqrt((frames ** 2).mean(axis=1))
    power = (np.abs(np.fft.rfft(frames[rms > 0.25 * rms.max()] * np.hanning(size), axis=1)) ** 2).mean(axis=0)
    hz = np.fft.rfftfreq(size, 1 / sr)
    low = hz <= 8000
    return float((hz[low] * power[low]).sum() / power[low].sum())


def f0_median(wav_path: Path | str) -> float:
    """Median voice pitch in Hz over the voiced frames (autocorrelation), or 0.0 if none."""
    x, sr = read_wav(Path(wav_path))
    size, hop = int(sr * 0.05), int(sr * 0.02)
    lo, hi = int(sr / 400), int(sr / 60)
    if len(x) < size or np.abs(x).max() < 1e-3:
        return 0.0
    frames = np.lib.stride_tricks.sliding_window_view(x, size)[::hop]
    rms = np.sqrt((frames ** 2).mean(axis=1))
    pitches = []
    n_fft = 2 ** int(np.ceil(np.log2(size * 2)))
    for f in frames[rms > max(1e-3, 0.25 * rms.max())]:
        f = f - f.mean()
        ac = np.fft.irfft(np.abs(np.fft.rfft(f, n_fft)) ** 2)[:hi + 2]
        ac = ac / ((ac[0] or 1.0) * (1 - np.arange(len(ac)) / size))      # undo the window's taper
        peak = ac[lo:hi + 1].max()
        if peak < 0.5:
            continue                                                      # unvoiced
        # first local maximum close to the best one, so a multiple of the period is not taken
        for k in range(lo, hi + 1):
            if ac[k] >= 0.9 * peak and ac[k] >= ac[k - 1] and ac[k] >= ac[k + 1]:
                pitches.append(sr / k)
                break
    return float(np.median(pitches)) if pitches else 0.0
