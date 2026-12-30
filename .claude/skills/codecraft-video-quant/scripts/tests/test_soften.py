"""The channel's sound: what is done to every take of the local voice, and what must stay as it was spoken."""
import numpy as np
import pytest

from codecraft.voice import local, soften, wav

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


def test_what_is_said_keeps_its_length_and_its_pitch(tmp_path):
    """Speeding a take up and lowering its pitch was the echo the user heard."""
    out = finished(tmp_path, said((3.0, .5), f0=148))
    assert len(out) / SR == pytest.approx(3.0, abs=0.02)
    assert wav.f0_median(tmp_path / "out.wav") == pytest.approx(148, rel=0.01)


@pytest.mark.parametrize("stop,left", [(0.6, 0.2), (0.35, 0.2), (0.1, 0.1)])
def test_a_long_stop_becomes_a_short_one_and_a_short_one_stays(stop, left):
    out = soften.soften(said((1.0, .5), (stop, 0), (1.0, .5)))
    assert len(out) / SR == pytest.approx(2.0 + left, abs=0.03)


def test_silence_before_the_first_word_and_after_the_last_goes():
    """The voice waits 0.1 to 0.8 s before it starts, a different time in every take."""
    out = soften.soften(np.concatenate([np.zeros(int(0.8 * SR)), said((1.0, .5)), np.zeros(int(0.5 * SR))]))
    assert len(out) / SR == pytest.approx(1.06, abs=0.03)


def test_a_syllable_that_hits_hard_starts_gently():
    x = said((0.5, .1), (0.3, .7), (0.5, .1), (0.3, .7), (0.5, .1))
    out, hit = soften.soften(x), slice(int(0.51 * SR), int(0.54 * SR))
    before, after = level(x[hit]) - level(x[int(.2 * SR):int(.4 * SR)]), level(out[hit]) - level(out[int(.2 * SR):int(.4 * SR)])
    assert before > 15 and after < before - 5


def test_every_scene_comes_out_equally_loud(tmp_path):
    out = [finished(tmp_path, said((1.0, loud), (0.2, 0), (1.0, loud))) for loud in (0.1, 0.9)]
    assert level(out[0]) == pytest.approx(level(out[1]), abs=0.2) and max(np.abs(x).max() for x in out) < 0.95


def test_a_silent_take_does_not_crash(tmp_path):
    """The voice sometimes says nothing at all: the listening step names that take, so it must get there."""
    assert np.abs(finished(tmp_path, np.zeros(SR))).max() < 1e-3
