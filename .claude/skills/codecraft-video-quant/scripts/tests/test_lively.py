"""The lively look: things arrive with a movement and the mascot moves with the voice. A clip that does not ask for it is drawn as before."""
import copy
from dataclasses import replace

import numpy as np
import pytest

from codecraft import scenes
from codecraft.drawing import lively
from codecraft.episode import takes, timeline as T
from codecraft.validate import validate
from codecraft.video import lint, render
from codecraft.voice import wav
from helpers import demo, mini, speechy
from test_signal_scenes import PROPS, ctx

LIVELY = replace(ctx(), look="lively")
FPS = 30


def build(name, c=LIVELY, duration=8.0, **change):
    return scenes.build_scene({"id": "s01", "template": name, "duration": duration, "props": {**copy.deepcopy(PROPS[name]), **change}}, c)


def after(move, at=1.0, n=16):
    """(size or height left, alpha) for the frames that follow the cue."""
    return [move(at + i / FPS, at, FPS) for i in range(1, n)]


# ---- the movements ----

def test_a_pop_goes_a_little_past_and_ends_exactly_at_full_size():
    sizes = [s for s, _ in after(lively.pop)]
    assert sizes[0] < 1 and max(sizes) == pytest.approx(1.06, abs=0.01) and set(sizes[7:]) == {1.0}


def test_a_stamp_comes_from_above_and_is_never_smaller_than_the_real_thing():
    sizes = [s for s, _ in after(lively.stamp)]
    assert sizes[0] > 1.2 and min(sizes) == 1.0 and set(sizes[5:]) == {1.0} and sizes == sorted(sizes, reverse=True)


def test_a_drop_lands_and_does_not_bounce():
    left = [h for h, _ in after(lively.drop)]
    assert left[0] > 0.5 and left == sorted(left, reverse=True) and set(left[6:]) == {0.0}


@pytest.mark.parametrize("move", [lively.pop, lively.stamp, lively.drop])
def test_nothing_is_seen_before_its_cue_and_all_of_it_soon_after(move):
    assert move(1.0, 1.0, FPS)[1] == 0 and move(0.2, 1.0, FPS)[1] == 0
    assert [a for _, a in after(move)][3:] == [1.0] * 12


def test_the_owl_only_breathes_when_nobody_speaks_and_stretches_when_somebody_does():
    quiet, loud = ([lively.sway(t / 10, v) for t in range(100)] for v in (0.0, 1.0))
    assert all(abs(h - 1) <= 0.011 for _, h in quiet) and len({round(h, 4) for _, h in quiet}) > 5
    assert max(h for _, h in loud) <= 1.052 and min(h for _, h in loud) >= 1.028
    assert all(w * h == pytest.approx(1.0) for w, h in quiet + loud)                            # it stretches, it does not grow


# ---- a clip asks for it ----

def test_a_clip_without_a_look_is_calm_and_one_with_it_is_lively(tmp_path):
    ep = demo(tmp_path)
    assert T.make_ctx(T.load(ep), ep).look == "calm"
    tl = T.load(ep)
    tl["episode"]["look"] = "lively"
    assert T.make_ctx(tl, ep).look == "lively"


def test_an_unknown_look_is_named(tmp_path):
    ep = demo(tmp_path, lambda tl: tl["episode"].update(look="livley"))
    assert [p.message for p in validate(ep, require_audio=False) if p.field == "look"] == ["'livley' is not allowed; choose one of: calm, lively"]


@pytest.mark.parametrize("name", list(PROPS))
def test_both_looks_end_on_the_same_words_and_the_calm_one_is_the_default(name):
    calm, moving = build(name, ctx()), build(name)
    words = lambda sc: sorted(b.id for b in sc.boxes(7.9) if b.kind == "text")
    assert words(calm) == words(moving)
    assert np.array_equal(np.asarray(build(name, replace(ctx(), look="calm")).frame(3.1)), np.asarray(calm.frame(3.1)))


@pytest.mark.parametrize("fmt", ["T-Q1", "T-Q2"])
@pytest.mark.parametrize("name", list(PROPS))
def test_every_scene_fits_in_the_lively_look_too(name, fmt):
    sc = build(name, replace(ctx(fmt), look="lively"))
    assert not [p for t in (0.5, 3.05, 5.1, 7.9) for p in lint.check(sc.boxes(t), sc.ctx)]


def test_a_block_pops_in_and_then_stands_still():
    sc = build("AskHook", question_at=2.0, picture=None)
    at = lambda t: np.asarray(sc.dynamic_layer(t).getchannel("A")).astype(int).sum()
    rest = at(4.0)
    assert at(2.0) < at(2.0 + 1.01 / FPS) and max(at(2.0 + i / FPS) for i in range(3, 8)) > rest == at(2.0 + 9 / FPS) == at(6.0)


def test_a_cue_at_the_very_end_is_finished_before_the_scene_is():
    sc = build("AskHook", question_at="end-0.35")
    assert np.array_equal(np.asarray(sc.frame(7.95).crop(sc.area)), np.asarray(build("AskHook", question_at=2.0).frame(7.95).crop(sc.area)))


# ---- the owl and the voice ----

def talking(tmp_path, samples):
    ep = mini(tmp_path, wav_seconds=2.0)
    wav.write_wav(ep / "audio_cache" / "s01.wav", samples)
    return ep


def test_loudness_follows_the_voice(tmp_path):
    ep = talking(tmp_path, np.concatenate([np.zeros(48000), speechy(1.0)]))
    loud = takes.loudness(ep, "s01", FPS)
    assert len(loud) == 60 and max(loud[:28]) == 0 and max(loud) == 1.0 and np.mean(loud[32:]) > 0.3


def test_loudness_of_silence_is_zero_and_of_no_recording_is_nothing(tmp_path):
    ep = talking(tmp_path, np.zeros(48000))
    assert set(takes.loudness(ep, "s01", FPS)) == {0.0} and takes.loudness(ep, "s99", FPS) == []


def owl_box(sc, t):
    return next(b for b in sc.boxes(t) if b.id == "picture")


def test_the_owl_stands_on_its_foot_and_moves_with_the_voice(tmp_path):
    ep = talking(tmp_path, np.concatenate([speechy(1.0), np.zeros(3 * 48000)]))
    sc = build("AskHook", replace(LIVELY, ep_dir=ep), duration=4.0)
    boxes = [owl_box(sc, 0.5 + i / FPS) for i in range(80)]
    assert len({b.y1 for b in boxes}) == 1 and len({b.y0 for b in boxes[:20]}) > 3
    tall = lambda bs: max(b.y1 - b.y0 for b in bs)
    assert tall(boxes[:15]) > tall(boxes[40:])                                                  # speaking, then only breathing


def test_an_owl_with_no_voice_yet_breathes(tmp_path):
    sc = build("AskHook", replace(LIVELY, ep_dir=mini(tmp_path, audio=False)))
    heights = {owl_box(sc, t / 5).y1 - owl_box(sc, t / 5).y0 for t in range(5, 35)}
    assert 1 < len(heights) and max(heights) - min(heights) <= 0.025 * max(heights)


def test_only_the_mascot_moves_with_the_voice(tmp_path):
    ep = talking(tmp_path, speechy(2.0))
    sc = build("AskHook", replace(LIVELY, ep_dir=ep), picture="art:dice")
    assert len({(owl_box(sc, t / 10).y0, owl_box(sc, t / 10).y1) for t in range(10, 20)}) == 1


def test_a_scene_with_the_owl_is_drawn_again_when_it_is_spoken_again(tmp_path):
    ep = talking(tmp_path, speechy(2.0))
    c = replace(LIVELY, ep_dir=ep)
    spec = lambda **p: {"id": "s01", "template": "AskHook", "duration": 3.0, "props": {**PROPS["AskHook"], **p}}
    keys = lambda: [render.scene_hash(spec(), c), render.scene_hash(spec(picture="art:dice"), c), render.scene_hash(spec(), replace(c, look="calm"))]
    before = keys()
    wav.write_wav(ep / "audio_cache" / "s01.wav", speechy(2.0, seed=2, noise=0.01))
    assert [a == b for a, b in zip(before, keys())] == [False, True, True]


# ---- tags, people, falling cards ----

def test_a_line_with_a_meaning_is_a_tilted_label_in_its_colour():
    sc = build("AskHook")
    label = next(b for b in sc.boxes(7.9) if b.id == "lines[0].text")
    img = np.asarray(sc.frame(7.9))[label.y0:label.y1, label.x0:label.x1].reshape(-1, 3)
    red = (np.abs(img.astype(int) - sc.tone("risk")).max(axis=1) < 12).mean()
    assert red > 0.35 and abs(sc.tilts["lines[0].text"]) >= 1


def test_as_many_people_light_up_as_the_data_says():
    sc = build("SignalBars")                                                                    # luck: 17 people, the mark at 5
    at = sc.luck[2]
    assert len(sc.people) == 100 and sc.lit(at) == 0 and sc.lit(8.0) == 17
    counts = [sc.lit(at + i / FPS) for i in range(90)]
    assert counts == sorted(counts) and max(counts) == 17


@pytest.mark.parametrize("value, lit", [(4.9, 4), (5.2, 5), (0, 0), (100, 100)])
def test_people_never_show_another_verdict_than_the_number(value, lit):
    sc = build("SignalBars", luck={"text": "ไม่ดู RSI 100 คน", "value": value, "limit": 5, "unit": "คน", "at": 3.0})
    assert sc.lit(8.0) == lit


@pytest.mark.parametrize("look", ["lively", "calm"])
def test_the_count_and_the_pass_mark_can_each_wait_for_their_own_words(look):
    luck = {"text": "ไม่ดู RSI 100 คน", "value": 17, "limit": 5, "unit": "คน", "at": 2.0, "value_at": 3.5, "limit_at": 6.0}
    sc = build("SignalBars", replace(LIVELY, look=look), luck=luck)
    ids = lambda t: {b.id for b in sc.boxes(t)}
    assert "luck.text" in ids(3.0) and not {"luck.value", "luck.limit"} & ids(3.4)
    assert "luck.value" in ids(5.5) and "luck.limit" not in ids(5.9) and "luck.limit" in ids(6.6)
    red = lambda t: (np.abs(np.asarray(sc.frame(t)).astype(int) - sc.tone("risk")).max(axis=2) < 12).sum()
    assert red(5.9) == red(3.0) < red(7.5)                                                      # the mark itself waits too
    if look == "lively":
        assert sc.lit(3.4) == 0 and sc.lit(5.5) == 17
    else:
        x0, y0, _, y1 = sc.track
        assert sc.dynamic_layer(5.5).getpixel((round(sc.tx(5)), (y0 + y1) // 2))[3] == 255         # no hole where the mark will be


def test_a_bar_never_passes_its_value():
    sc = build("SignalBars")
    full = sc.bar_rect(0, 8.0)
    assert all((r := sc.bar_rect(0, t / FPS)) is None or r[1] >= full[1] for t in range(8 * FPS))


def test_the_cards_of_a_table_fall_in_one_by_one_and_only_a_pass_is_stamped():
    sc = build("ResultGrid")
    first, last = sc.cells[0], sc.cells[-1]
    seen = lambda r, t: np.asarray(sc.dynamic_layer(t).crop(r).getchannel("A")).mean() > 200
    assert seen(first, 1.0) and not seen(last, 1.0) and seen(last, 3.4)
    assert [how for key, _, _, how in sc.blocks if key == "pass"] == ["stamp"]
