"""English words the voice cannot say in a Thai sentence: a good recording of the word takes their place in the take."""
import json
from pathlib import Path

import numpy as np
import pytest

from codecraft.voice import transcript, wav, words

REAL = json.loads((Path(__file__).parent / "fixtures" / "heard-rsi.json").read_text(encoding="utf-8"))
SR = wav.SR


# ---- where a word was said ----

@pytest.mark.parametrize("sid,overbought,oversold", [("s02", (7.36, 7.82), (9.68, 10.08)),
                                                     ("s02-misread", (8.58, 9.10), (11.46, 12.04))])
def test_a_word_is_found_by_its_neighbours_even_when_it_was_misheard(sid, overbought, oversold):
    script = REAL[sid]["display_text"]
    got = transcript.where(script, REAL[sid]["words"], ["overbought", "oversold"])
    assert [g[0] for g in got] == ["overbought", "oversold"]
    assert got[0][1:] == pytest.approx(overbought, abs=0.02) and got[1][1:] == pytest.approx(oversold, abs=0.02)


def heard(text: str, step: float = 0.1) -> list:
    return [[c, round(i * step, 3), round((i + 1) * step, 3)] for i, c in enumerate(text)]


def test_a_word_whose_neighbour_was_not_heard_has_no_place():
    script = "เกิน 70 เรียก overbought คือขึ้นมาแรง"
    assert transcript.where(script, heard("เกิน 70 เรียด Overboard คือขึ้นมาแรง"), ["overbought"]) == [("overbought", None, None)]
    assert transcript.where(script, heard("เกิน 70 เรียกคือขึ้นมาแรง"), ["overbought"]) == [("overbought", None, None)]


def test_a_word_at_either_end_of_the_line_and_a_word_said_twice():
    script = "overbought คือขึ้นมาแรง ตรงข้ามกับ oversold"
    got = transcript.where(script, heard("overboard คือขึ้นมาแรง ตรงข้ามกับ oversold"), ["overbought", "oversold"])
    assert got[0][1:] == pytest.approx((0.0, 0.9), abs=0.02) and got[1][2] == pytest.approx(4.4, abs=0.35)
    twice = "เรียก oversold แล้วก็ oversold อีก"
    assert len({g[1] for g in transcript.where(twice, heard(twice), ["oversold"])}) == 2


# ---- the bank ----

def test_the_bank_says_which_words_of_a_line_it_has():
    assert words.banked("เกิน 70 เรียก Overbought ต่ำกว่า 30 เรียก oversold", "male") == ["overbought", "oversold"]
    assert words.banked("backtest กับ overboughtness", "male") == []
    assert words.banked("เรียก overbought", "female") == []                       # recorded in the male voice only


def tone(seconds: float, f: float, level: float = 0.3):
    return level * np.sin(2 * np.pi * f * np.arange(int(seconds * SR)) / SR)


@pytest.fixture
def bank(tmp_path, monkeypatch):
    """One word, "oversold": 0.8 s of a 1000 Hz tone."""
    monkeypatch.setattr(words, "VOICES_DIR", tmp_path / "voices")
    (tmp_path / "voices" / "male-words").mkdir(parents=True)
    wav.write_wav(tmp_path / "voices" / "male-words" / "oversold.wav", tone(0.8, 1000))


def strength(x, f):
    return np.abs(np.fft.rfft(x * np.hanning(len(x))))[int(round(f * len(x) / SR))] / len(x)


def test_the_recording_takes_the_place_of_the_word_and_the_rest_moves(bank, tmp_path):
    take = tmp_path / "take.wav"
    gap = np.zeros(int(0.05 * SR))
    wav.write_wav(take, np.concatenate([tone(1.0, 200), gap, tone(0.4, 300, 0.1), gap, tone(1.0, 400)]))
    said = [["ก", 0.0, 1.0], [" Over", 1.05, 1.25], ["sold", 1.25, 1.45], [" ข", 1.5, 2.0], ["ค", 2.0, 2.5]]
    after = words.put_in(take, [("oversold", 1.05, 1.45)], said, "male")
    x, _ = wav.read_wav(take)
    grew = len(x) / SR - 2.5
    assert grew == pytest.approx(0.8 - 0.4, abs=0.07)
    word = x[int(1.15 * SR):int(1.75 * SR)]
    assert strength(word, 1000) > 20 * strength(word, 300)                                    # the old word is gone
    assert np.sqrt((word ** 2).mean()) == pytest.approx(0.3 / np.sqrt(2), rel=0.15)           # as loud as the speech before it
    end = x[int((1.6 + grew) * SR):]
    assert strength(end, 400) > 20 * strength(end, 1000)
    assert np.abs(np.diff(x)).max() < 0.06                                                    # no click where it was joined
    assert [w for w, _, _ in after] == ["ก", " oversold", " ข", "ค"]
    assert after[0] == said[0] and after[2][1:] == pytest.approx([1.5 + grew, 2.0 + grew], abs=0.01)


def test_two_words_in_one_take_both_land_where_they_belong(bank, tmp_path):
    take = tmp_path / "take.wav"
    gap = np.zeros(int(0.05 * SR))
    one = np.concatenate([tone(1.0, 200), gap, tone(0.4, 300), gap])
    wav.write_wav(take, np.concatenate([one, one, tone(0.5, 400)]))
    said = [["ก", 0.0, 1.0], ["x", 1.05, 1.45], ["ข", 1.5, 2.5], ["y", 2.55, 2.95], ["ค", 3.0, 3.5]]
    after = words.put_in(take, [("oversold", 1.05, 1.45), ("oversold", 2.55, 2.95)], said, "male")
    x, _ = wav.read_wav(take)
    for _, a, b in [w for w in after if w[0] == " oversold"]:
        mid = x[int((a + 0.1) * SR):int((b - 0.1) * SR)]
        assert strength(mid, 1000) > 20 * strength(mid, 300)
    assert after[-1][2] == pytest.approx(len(x) / SR, abs=0.01)


def test_a_word_that_opens_the_line_is_as_loud_as_the_speech_after_it(bank, tmp_path):
    take = tmp_path / "take.wav"
    gap = np.zeros(int(0.05 * SR))
    wav.write_wav(take, np.concatenate([gap, tone(0.4, 300, 0.02), gap, tone(1.0, 400, 0.2)]))
    words.put_in(take, [("oversold", 0.05, 0.45)], [["x", 0.05, 0.45], ["ข", 0.5, 1.5]], "male")
    x, _ = wav.read_wav(take)
    assert np.sqrt((x[int(0.2 * SR):int(0.7 * SR)] ** 2).mean()) == pytest.approx(0.2 / np.sqrt(2), rel=0.15)


def test_cutting_a_word_out_of_an_english_sentence(tmp_path):
    src, out = tmp_path / "sentence.wav", tmp_path / "word.wav"
    gap = np.zeros(int(0.05 * SR))
    wav.write_wav(src, np.concatenate([tone(1.0, 200), gap, tone(0.6, 700), gap, tone(1.0, 400)]))
    said = [["call it", 0.0, 1.0], [" oversold", 1.06, 1.64], [". When", 1.7, 2.7]]
    words.cut(src, "oversold", "call it oversold. When", said, out)
    x, sr = wav.read_wav(out)
    assert sr == SR and len(x) / SR == pytest.approx(0.65, abs=0.06) and strength(x, 700) > 20 * strength(x, 200)
    with pytest.raises(ValueError, match="oversold.*not heard"):
        words.cut(src, "oversold", "call it oversold. When", [["nothing", 0.0, 2.0]], out)
