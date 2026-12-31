"""The lively look: things arrive with a movement and the mascot moves with the voice. A clip that does not ask for it is drawn as before."""
import copy
from dataclasses import replace

import numpy as np
import pytest

from codecraft import scenes
from codecraft.drawing import lively
from codecraft.episode import takes, timeline as T
from codecraft.scenes.hundred_people import LIGHTING, ORDER
from codecraft.validate import validate
from codecraft.video import lint, render
from codecraft.voice import wav
from helpers import FIXTURE, demo, mini, speechy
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
    for i in (0, 7, 60):                                                                        # and its box is where it is drawn
        b, room = boxes[i], 20
        drawn = sc.dynamic_layer(0.5 + i / FPS).crop((b.x0 - room, b.y0 - room, b.x1 + room, b.y1 + room)).getbbox()
        assert np.abs(np.subtract(drawn, (room, room, room + b.x1 - b.x0, room + b.y1 - b.y0))).max() <= 12, (i, drawn)


def test_the_owl_starts_when_the_voice_is_heard_not_when_its_file_starts(tmp_path):
    sc = build("AskHook", replace(LIVELY, ep_dir=talking(tmp_path, np.concatenate([np.zeros(48000), speechy(1.0)]))), duration=3.0)
    tall = lambda a, b: max(o.y1 - o.y0 for o in (owl_box(sc, a + i / FPS) for i in range(round((b - a) * FPS))))
    assert tall(1.0 + T.LEAD_IN - 0.3, 1.0 + T.LEAD_IN) < tall(1.0 + T.LEAD_IN, 1.0 + T.LEAD_IN + 0.3)


def test_the_words_wait_for_the_first_people_to_light_up():
    sc = build("HundredPeople", lit={"value": 60, "text": "60 คน", "at": 2.5})
    assert not any(b.id == "lit.text" for b in sc.boxes(2.6)) and any(b.id == "lit.text" for b in sc.boxes(3.2))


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

def label_of(sc, t, id="lines[1].text"):
    """(share of the label's first rows in its colour, height of what is drawn there) at `t`."""
    b = next(b for b in sc.boxes(7.9) if b.id == id)
    rim = sc.ctx.px(80)
    drawn = sc.dynamic_layer(t).crop((sc.area[0], b.y0 - rim, sc.area[2], b.y1 + rim))
    top = np.asarray(sc.frame(t).crop((b.x0 + sc.ctx.px(20), b.y0 + 2, b.x1 - sc.ctx.px(20), b.y0 + 6))).reshape(-1, 3)
    x0, y0, x1, y1 = drawn.getchannel("A").getbbox()
    return (np.abs(top.astype(int) - sc.tone("risk")).max(axis=1) < 12).mean(), y1 - y0


def test_a_line_with_a_meaning_is_a_label_in_its_colour_that_comes_in_tilted_and_rests_straight():
    lines = [{"text": "ราคาขึ้นมาไกล"}, {"text": "ขายได้แล้ว", "tone": "risk", "at": 2.0}]
    sc = build("AskHook", lines=lines, question_at=6.0, picture=None)
    colour, height = label_of(sc, 5.0)
    assert colour == 1.0                                                                        # its upper edge is level
    assert label_of(sc, 2.0 + 2 / FPS)[1] > 1.15 * height and label_of(sc, 2.0 + 10 / FPS) == (colour, height)


def test_a_label_swings_past_level_once_and_ends_exactly_there():
    turn = [lively.swing(1.0 + i / FPS, 1.0, FPS) for i in range(1, 16)]
    assert turn[0] < -2 and 0 < max(turn) < 2 and set(turn[8:]) == {0.0}
    assert turn[:6] == sorted(turn[:6]) and turn[5:] == sorted(turn[5:], reverse=True)


def test_only_a_label_swings():
    lines = [{"text": "ราคาขึ้นมาไกล"}, {"text": "ขายได้แล้ว", "at": 2.0}]
    sc = build("AskHook", lines=lines, question_at=6.0, picture=None)
    assert label_of(sc, 2.0 + 2 / FPS)[1] < 1.1 * label_of(sc, 5.0)[1]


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


# ---- the older templates in the lively look ----

DEMO = T.load(FIXTURE)
OLDER = {s["template"]: s for s in DEMO["scenes"]}


def older(name, look="lively", fmt="T-Q1", ep_dir=FIXTURE, duration=None, **change):
    spec = copy.deepcopy(OLDER[name])
    spec["props"].update(change)
    spec["duration"] = duration or spec["duration"]
    if fmt == "T-Q2" and name == "FlowDiagram":
        spec["props"]["layout"] = "row"
    return scenes.build_scene(spec, replace(ctx(fmt), look=look, ep_dir=ep_dir))


def ink(sc, t, rect):
    """How much is painted inside `rect` by what moves, 0 to 1."""
    return np.asarray(sc.dynamic_layer(t).crop(rect).getchannel("A")).mean() / 255


@pytest.mark.parametrize("fmt", ["T-Q1", "T-Q2"])
@pytest.mark.parametrize("name", list(OLDER))
def test_an_older_template_says_the_same_and_fits_in_both_looks(name, fmt):
    calm, moving = older(name, "calm", fmt), older(name, "lively", fmt)
    end = calm.dur - 1 / FPS
    words = lambda sc: sorted(b.id for b in sc.boxes(end) if b.kind == "text")
    assert words(calm) == words(moving)
    assert not [p for k in (0.05, 0.3, 0.5, 0.7, 0.99) for p in lint.check(moving.boxes(calm.dur * k), moving.ctx)]


def arrives(sc, at, rect):
    """The sizes of what is painted around `rect` in the frames after `at`, as shares of its size at rest."""
    r = (max(0, rect[0] - 60), max(0, rect[1] - 60), rect[2] + 60, rect[3] + 60)
    before = np.asarray(sc.frame(at - 1 / FPS).crop(r)).astype(int)
    seen = [(np.abs(np.asarray(sc.frame(at + i / FPS).crop(r)).astype(int) - before).max(axis=2) > 12).sum() for i in range(1, 14)]
    return [n / seen[-1] for n in seen]


def test_the_box_of_a_flow_pops_when_the_voice_gets_there_and_stays_readable_after():
    sc, calm = older("FlowDiagram"), older("FlowDiagram", "calm")
    first, second, last = sc.steps[0], sc.steps[1], sc.steps[-1]
    rect = sc.rects[second["activate"]]
    assert max(arrives(sc, second["_t"], rect)) > 1.02 >= max(arrives(calm, second["_t"], rect)[2:])
    done, waiting = sc.rects[first["activate"]], sc.rects[last["activate"]]
    t = second["_t"] + 1.0
    if t < last["_t"]:
        assert ink(sc, t, waiting) < 0.6                                                        # what has not been told is still dim
    middle = lambda r: (r[0] + 20, r[1] + 20, r[2] - 20, r[3] - 20)
    assert ink(sc, t, middle(done)) == 1.0 > ink(calm, t, middle(done))                         # what has been told is not


def test_a_number_that_counts_does_not_jump_and_its_caption_pops():
    sc = older("MetricCallout")
    counted = [sc.shown_value(i / FPS) for i in range(round(sc.dur * FPS))]
    assert sc.p["count_up"] and max(counted) == sc.value and counted == sorted(counted)
    assert all(np.array_equal(np.asarray(sc.frame(t).crop((0, 0, sc.ctx.W, sc.cy))), np.asarray(older("MetricCallout", "calm").frame(t).crop((0, 0, sc.ctx.W, sc.cy))))
               for t in (0.4, 0.8, sc.count_end + 0.1))
    caption = next(b for b in sc.boxes(sc.dur - 0.1) if b.id == "caption")
    assert max(arrives(sc, sc.caption_t, (caption.x0, caption.y0, caption.x1, caption.y1))) > 1.02


def test_a_number_that_does_not_count_pops_in_on_its_word():
    sc = older("MetricCallout", count_up=False, at=1.0)
    box = next(b for b in sc.boxes(3.0) if b.id == "value")
    assert max(arrives(sc, 1.0, (box.x0, box.y0, box.x1, box.y1))) > 1.02


@pytest.mark.parametrize("side", ["left", "right"])
def test_a_side_of_a_comparison_pops_when_it_is_told(side):
    sc = older("SplitCompare")
    assert max(arrives(sc, sc.side_t[side], sc.rects[side])) > 1.02


def test_the_words_that_matter_in_a_title_become_a_label():
    sc, calm = older("TitleHook"), older("TitleHook", "calm")
    i, b = sc.marks[0]
    solid = lambda s: (np.abs(np.asarray(s.frame(s.dur - 0.1).crop((b.x0, b.y0, b.x1, b.y1))).astype(int) - s.emph).max(axis=2) < 12).mean()
    assert solid(sc) > 0.5 > solid(calm)


@pytest.mark.parametrize("opening", ["contrarian", "three_line", "split"])
@pytest.mark.parametrize("i", [0, 1, 2])
def test_the_words_on_the_label_can_be_read_on_every_line(opening, i):
    """A line that arrives late was drawn over its own label, in the label's colour: the key words were gone, and the probe passed."""
    lines = ["ต้นทุนต่อรอบ", "กำหนดเกณฑ์"]
    lines.insert(i, "หลักประกัน 5%")
    sc = older("TitleHook", opening=opening, headline="\n".join(lines), emphasis="หลักประกัน 5%", emphasis_tone="accent")
    (_, b), = sc.marks
    seen = lambda t: (np.abs(np.asarray(sc.frame(t).crop((b.x0, b.y0, b.x1, b.y1))).astype(int) - sc.col("bg")).max(axis=2) < 25).mean()
    assert seen(sc.dur - 0.1) > 0.25
    here = np.arange(sc._line_t(i) + 0.5 if i else 0.5, sc.dur, 0.04)                      # and at no moment while the label comes in
    assert len(here) > 20 and [round(t, 2) for t in here if lint.unreadable(sc.frame(t), [b])] == []


def covered(sc, bare):
    """The most px of other words that the label hides at any moment. `bare` is the same scene without its label."""
    words, worst = [np.array(sc.col(c)) for c in ("text", "text2")], 0
    start = min(sc._sweep_t(i) for i, _ in sc.marks)
    moves = [sc._sweep_t(i) for i, _ in sc.marks] + [sc._line_t(i) for i in sc.late if sc._line_t(i) > start]
    for t in [*sorted(at + k / FPS for at in moves for k in range(1, 10)), sc.dur - 0.1]:
        a, b = (np.asarray(s.frame(t)).astype(int) for s in (sc, bare))
        ink = np.min([np.abs(b - w).max(axis=2) for w in words], axis=0) < 40
        worst = max(worst, int((ink & (np.abs(a - b).max(axis=2) > 40)).sum()))
    return worst


@pytest.mark.parametrize("fmt", ["T-Q1", "T-Q2"])
@pytest.mark.parametrize("opening, headline, emphasis", [
    ("contrarian", "ขาดทุน -5%ต่อปี\nจริงไหม?", "-5%"), ("contrarian", "กำไร15%ที่นี่\nจริงไหม?", "15%"), ("three_line", "ต้นทุน\nกำไร +5% ต่อปี\nจริงไหม?", "+5%"),
    ("three_line", "ญู่ฐาน ผู้ใหญ่\nปั๊ม0.05%ที่นี่\nน้ำ ปั๊ม ที่นี่", "0.05%"), ("split", "ผู้ใหญ่ญี่ปุ่น\nปั๊ม ที่นี่\nได้−5%", "−5%"),
    ("contrarian", "ญู่ฐาน ผู้ใหญ่\nปั๊ม ที่นี่\nน้ำ ปั๊ม ที่นั่น", "ปั๊ม ที่นี่"),
    ("contrarian", "ญู่ฐาน ผู้ใหญ่ ญี่ปุ่น ผู้ใหญ่ ญี่ปุ่น\nปั๊ม ที่นี่\nน้ำ ปั๊ม ที่นั่น", "ปั๊ม ที่นี่"),            # small letters, lines close together
    ("three_line", "ปั๊ม ที่นี่\nญู่ฐาน ผู้ใหญ่ ญี่ปุ่น ผู้ใหญ่ ญี่ปุ่น", "ปั๊ม ที่นี่"), ("split", "น้ำ\nกำไรเฉลี่ยราว15%ต่อปี", "15%")])
def test_the_label_hides_no_other_word_at_any_moment(fmt, opening, headline, emphasis):
    """It reached 28 px over what stood beside it: 5% of -5% was read as a gain, and the letters next to a whole number were gone."""
    sc, bare = (older("TitleHook", fmt=fmt, opening=opening, headline=headline, emphasis=emphasis, kicker="ผู้ใหญ่ญี่ปุ่น") for _ in range(2))
    assert [sc.lines[i][sc.lines[i].find(emphasis):][:len(emphasis)] for i, _ in sc.marks] == [emphasis]
    bare.marks = []
    assert covered(sc, bare) == 0
    x0, _, x1, _ = sc.area
    assert all(b.x1 - b.x0 <= x1 - x0 - sc.ctx.px(40) for b in sc.line_boxes)                      # the room for the label is counted in the size of the words


@pytest.mark.parametrize("headline, emphasis", [
    ("ขาดทุน -5%", "5%"), ("ขาดทุน −5%", "5%"), ("กำไร +5%", "5%"), ("กำไร 15%", "5%"), ("ต้นทุน 0.05%", "5%"), ("ต้นทุน 0.05%", "0.05"), ("ต้นทุน 0.05%", "05%"),
    ("กำไร 1,500 บาท", "500"), ("กำไร 1,500 บาท", "1,"), ("กำไร 1,500 บาท", "1"), ("กำไร ๑๕%", "๕%"), ("≈5% ต่อปี", "5%"), ("เกิน ≥70", "70"), ("กำไร ฿500", "500"), ("แค่ MA50", "50"), ("Backtest สวย", "test"),
    ("ที่นี่", "ที"), ("น้ำ", "น้"), ("เกม", "กม"), ("ปั๊ม", "ั๊ม"), ("ราคา", "ราค")])
def test_a_part_of_a_number_or_of_a_letter_is_not_a_thing_to_mark(headline, emphasis):
    """A label on "5%" of "-5%" says another number. The whole one is asked for, before anything is drawn."""
    (field, why), = scenes.TEMPLATES["TitleHook"].problems({"headline": headline, "emphasis": emphasis}, None)
    assert field == "props.emphasis" and "whole" in why and repr(emphasis) in why


@pytest.mark.parametrize("headline, emphasis, at", [
    ("ขาดทุน -5%", "-5%", 7), ("15% ไม่ใช่ 5%", "5%", 11), ("RSI เกิน 70, ขาย", "70", 9), ("กำไร5%ต่อปี", "5%", 4), ("“วันจันทร์”\nจะผ่านไหม?", "ผ่านไหม?", 2), ("จบที่ 5.", "5", 6),
    ("Backtest สวย\n≠ เทรดจริง", "≠ เทรดจริง", 0), ("กำไร (5%)", "5%", 6)])
def test_the_place_marked_is_the_one_that_stands_alone(headline, emphasis, at):
    assert list(scenes.TEMPLATES["TitleHook"].problems({"headline": headline, "emphasis": emphasis}, None)) == []
    sc = older("TitleHook", headline=headline, emphasis=emphasis)
    (i, _), = sc.marks
    assert len(sc._segments(sc.lines[i])[0][0]) == at


def test_words_to_mark_that_break_over_two_lines_are_judged_line_by_line():
    check = lambda h, e: [f for f, _ in scenes.TEMPLATES["TitleHook"].problems({"headline": h, "emphasis": e}, None)]
    assert check("กำไร 5%\nต่อปี", "5%\nต่อปี") == [] and check("กำไร 15%\nต่อปี", "5%\nต่อปี") == ["props.emphasis"]


def test_a_note_on_a_chart_pops_but_its_point_stays_on_the_curve():
    sc = older("ChartReveal")
    (x, y), *_ = sc.notes[0]
    note = sc.p["annotations"][0]
    at = max(sc.at(note.get("at"), 0.0), sc.t0 + (sc.t1 - sc.t0) * note["x"])
    dot = lambda t: np.asarray(sc.dynamic_layer(t).crop((x - 4, y - 4, x + 4, y + 4)))
    assert all(np.array_equal(dot(at + i / FPS), dot(sc.dur - 0.1)) for i in range(6, 12))      # it has faded in by then; the words are still settling
    badge = next(b for b in sc.boxes(sc.dur - 0.1) if b.id == "annotation0")
    assert badge.y1 <= y or badge.y0 >= y
    above = (badge.x0 - 30, badge.y0 - 30, badge.x1 + 30, badge.y1 + 30)
    painted = [np.asarray(sc.dynamic_layer(at + i / FPS).crop(above).getchannel("A")).astype(int).sum() for i in range(1, 9)]
    assert max(painted) > painted[-1] * 1.01                                                    # at rest after 8 frames; later the curve grows behind it


def test_the_owl_of_the_end_card_is_a_sticker_that_moves_with_the_voice(tmp_path):
    ep = talking(tmp_path, speechy(3.0))
    sc = older("EndCard", ep_dir=ep, picture="art:owl-ok", duration=4.0)
    boxes = [owl_box(sc, 0.6 + i / FPS) for i in range(40)]
    assert len({b.y1 for b in boxes}) == 1 and len({b.y0 for b in boxes}) > 3
    still = older("EndCard", "calm", ep_dir=ep, picture="art:owl-ok", duration=4.0)
    assert len({(b.x0, b.y0) for b in (owl_box(still, t / 5) for t in range(3, 15))}) == 1


def test_a_person_hops_when_lit_and_stands_again():
    sc = build("HundredPeople", lit={"value": 60, "text": "60 คน", "at": 2.5})
    k = next(k for k, i in enumerate(ORDER[:60]) if i < 10)                                     # somebody in the back row: nobody stands behind
    x, y = sc.people[ORDER[k]]
    at = sc.lit_at + LIGHTING * k / 60
    top = lambda t: np.asarray(sc.dynamic_layer(t).crop((x, y - sc.cell // 2, x + sc.cell, y + sc.cell)).getchannel("A")).any(axis=1).argmax()
    assert min(top(at + f / FPS) for f in range(1, 8)) < top(7.9) == top(at + 10 / FPS) == top(at - 2 / FPS)


def test_a_new_episode_is_lively(tmp_path, capsys):
    from codecraft.workflow import steps
    assert steps.init_main([str(tmp_path / "videos" / "ep99-new")]) == 0
    assert T.load(tmp_path / "videos" / "ep99-new")["episode"]["look"] == "lively"
