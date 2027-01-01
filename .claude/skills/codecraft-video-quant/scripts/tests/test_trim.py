"""The channel's sound: what is done to every take of the local voice, and what must stay as it was spoken."""
import numpy as np
import pytest

from codecraft.voice import local, trim, wav

SR = wav.SR


def said(*parts: tuple[float, float], f0: float = 120.0) -> np.ndarray:
    """A voice-like tone in blocks of (seconds, level). A level of 0 is a stop."""
    t = np.arange(int(sum(s for s, _ in parts) * SR)) / SR
    x = sum(np.sin(2 * np.pi * f0 * k * t) / k for k in range(1, 12)) / 3
    return x * np.repeat([level for _, level in parts], [int(s * SR) for s, _ in parts])[:len(x)]


def finished(tmp_path, x: np.ndarray) -> np.ndarray:
    wav.write_wav(tmp_path / "raw.wav", x)
    local.finish(tmp_path / "raw.wav", tmp_path / "out.wav")
    out, sr = wav.read_wav(tmp_path / "out.wav")
    assert sr == SR
    return out


def level(x: np.ndarray) -> float:
    return 10 * np.log10((x ** 2).mean() + 1e-12)


def test_what_is_said_only_gets_louder_or_softer_as_a_whole(tmp_path):
    """The user chose this voice with nothing done to it. Every filter tried before brought out hiss or echo."""
    x = said((0.5, .1), (0.3, .5), (0.5, .1), (0.3, .5), (0.5, .1))
    out = finished(tmp_path, x)
    assert len(out) == pytest.approx(len(x), abs=SR // 100)
    out, x = out[:len(x)], x[:len(out)]
    gain = (out * x).sum() / (x ** 2).sum()
    assert np.abs(out - gain * x).max() < 0.002


@pytest.mark.parametrize("stop,left", [(0.6, 0.3), (0.35, 0.3), (0.1, 0.1)])
def test_a_long_stop_becomes_a_short_one_and_a_short_one_stays(stop, left):
    out = trim.trim(said((1.0, .5), (stop, 0), (1.0, .5)))
    assert len(out) / SR == pytest.approx(2.0 + left, abs=0.03)


def test_silence_before_the_first_word_and_after_the_last_goes():
    """The voice waits 0.1 to 0.8 s before it starts, a different time in every take."""
    out = trim.trim(np.concatenate([np.zeros(int(0.8 * SR)), said((1.0, .5)), np.zeros(int(0.5 * SR))]))
    assert len(out) / SR == pytest.approx(1.06, abs=0.03)


def test_every_scene_comes_out_equally_loud(tmp_path):
    out = [finished(tmp_path, said((1.0, loud), (0.2, 0), (1.0, loud))) for loud in (0.1, 0.9)]
    assert level(out[0]) == pytest.approx(level(out[1]), abs=0.2) and max(np.abs(x).max() for x in out) < 0.95


def test_a_take_with_one_sharp_peak_is_not_clipped(tmp_path):
    x = said((2.0, .05))
    x[SR] = 0.9
    assert 0.5 < np.abs(finished(tmp_path, x)).max() < 0.95


def test_a_silent_take_does_not_crash(tmp_path):
    """The voice sometimes says nothing at all: the listening step names that take, so it must get there."""
    assert np.abs(finished(tmp_path, np.zeros(SR))).max() < 1e-3
