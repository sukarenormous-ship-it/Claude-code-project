"""The scenes every chart-signal episode reuses: hook with a picture, guess, bars, results table, what it does and does not mean."""
import copy
import re
from dataclasses import replace
from pathlib import Path

import numpy as np
import pytest

from codecraft import scenes
from codecraft.drawing import theme
from codecraft.drawing.core import Ctx
from codecraft.drawing.theme import FORMATS, THEMES
from codecraft.episode import fingerprint, timeline as T
from codecraft.facts import claims
from codecraft.paths import ART_DIR
from codecraft.validate import validate
from codecraft.video import lint
from helpers import edit, mini, scene

LABEL = {"range": "ม.ค. 1970 – ธ.ค. 2026", "assumptions": "20 วันทำการ ไม่รวมปันผล fee และ slippage"}
MARKETS = ("S&P 500", "Nasdaq 100", "Nikkei 225", "ทองคำ", "Bitcoin", "TDEX", "PTT", "AOT")
PROPS = {
    "AskHook": {"lines": [{"text": "RSI เกิน 70 ให้ขาย", "tone": "risk"}, {"text": "ต่ำกว่า 30 ให้ซื้อ", "tone": "do", "at": 1.0}],
                "question": "จริงไหม?", "question_at": 2.0, "picture": "art:owl-think"},
    "LevelGauge": {"title": "RSI: ช่วงที่ผ่านมา (ปกติ 14 วัน)\nฝั่งขึ้นหรือฝั่งลงแรงกว่ากัน",
                   "high": {"level": 70, "name": "overbought", "sub": "ขึ้นมาแรง", "at": 2.5},
                   "low": {"level": 30, "name": "oversold", "sub": "ลงมาแรง", "at": 4.5},
                   "belief": {"text": "คนเชื่อว่า เดี๋ยวราคาต้องกลับทิศ", "at": 6.0}},
    "GuessCards": {"title": "อันไหนได้ผลกว่ากัน?", "title_at": 6.0,
                   "cards": [{"title": "ข้าม 70", "sub": "แล้วขาย", "tone": "risk", "move": "up"},
                             {"title": "หลุด 30", "sub": "แล้วซื้อ", "tone": "do", "move": "down", "at": 1.5}],
                   "rule": {"title": "เกณฑ์ผ่าน", "text": "คนที่ไม่ดู RSI ทำได้เท่านี้\nไม่ถึง 5 ใน 100 คน", "picture": "art:scales", "at": 3.0},
                   "source_label": LABEL},
    "SignalBars": {"title": "หลุด 30 แล้วซื้อ", "count": "เกิดสัญญาณ 150 ครั้ง",
                   "bars": [{"label": "หลังหลุด 30", "value": 1.17, "tone": "do", "at": 0.5}, {"label": "ช่วงทั่วไป", "value": 0.71, "at": 1.5}],
                   "luck": {"text": "ไม่ดู RSI 100 คน ทำได้เท่านี้ราว 17 คน", "value": 17, "limit": 5, "unit": "คน", "at": 3.0},
                   "verdict": {"text": "ยังไม่ผ่าน", "tone": "warn", "at": 5.0},
                   "extra": {"text": "ลองเพิ่มทีหลัง: 40 กับ 60 วัน ผ่าน", "at": 6.0}, "source_label": LABEL},
    "ResultGrid": {"title": "ทดสอบ 16 แบบ ผ่าน 1 แบบ", "columns": [{"title": "ข้าม 70 ขาย", "tone": "risk"}, {"title": "หลุด 30 ซื้อ", "tone": "do"}],
                   "rows": [{"name": n, "sub": "ตั้งแต่ 1970", "results": [False, n == "ทองคำ"]} for n in MARKETS],
                   "fill": {"from": 0.4, "to": 3.0}, "pass_at": 3.5,
                   "luck": {"text": "ลอง 16 แบบ บังเอิญผ่านได้ราว 1 แบบ", "at": 5.5}, "source_label": LABEL},
    "HundredPeople": {"title": "1980 – 2026", "count": "100 คน จับสลากคนละ 2,239 ใบ", "fill": {"from": 0.2, "to": 1.4},
                      "lit": {"value": 12, "text": "12 คน แย่เท่าวันจันทร์", "tone": "warn", "at": 2.5},
                      "say": {"text": "เกณฑ์: ไม่ถึง 5 คน", "at": 4.0, "then": {"text": "เกินไปแล้ว", "at": 5.0}},
                      "verdict": {"text": "ไม่ผ่าน", "tone": "risk", "at": 6.0}, "source_label": LABEL},
    "CanSay": {"cannot": {"title": "ไม่ได้แปลว่า", "text": "RSI ใช้ไม่ได้"},
               "can": {"title": "แต่ 70 กับ 30", "text": "ยังไม่ใช่คำสั่งซื้อขาย", "at": 2.5}},
}


def ctx(fmt="T-Q1", theme="light_editorial", scale=0.5):
    f = FORMATS[fmt]
    return Ctx(W=int(f["W"] * scale), H=int(f["H"] * scale), fps=30, theme=THEMES[theme], band=round(f["band"] * scale), scale=scale)


def build(name, c=None, **change):
    return scenes.build_scene({"id": "s01", "template": name, "duration": 8.0, "props": {**copy.deepcopy(PROPS[name]), **change}}, c or ctx())


@pytest.mark.parametrize("theme", THEMES)
@pytest.mark.parametrize("fmt", FORMATS)
@pytest.mark.parametrize("name", PROPS)
def test_layout_is_clean_in_both_formats(name, fmt, theme):
    sc = build(name, ctx(fmt, theme))
    for t in (0.0, 1.2, 3.3, 5.8, 7.9):
        assert lint.check(sc.boxes(t), sc.ctx) == [], t


UNSEEN = {"at", "title_at", "text_at", "question_at", "from", "to", "pass_at", "tone", "picture", "move"}


def seen(value, path=()):
    """The place of every word, number and yes-or-no of the props that the viewer is meant to see (of a long list, its two ends)."""
    if isinstance(value, dict):
        for k, v in value.items():
            if k not in UNSEEN:
                yield from seen(v, (*path, k))
    elif isinstance(value, list):
        for i in {0, len(value) - 1}:
            yield from seen(value[i], (*path, i))
    else:
        yield path


def other(value):
    return not value if isinstance(value, bool) else value + 2 if isinstance(value, (int, float)) else value.replace(value.split()[-1], "อื่น")


def without_times(value):
    """The props with every time left out that may be: only a second line (`then`), and the box it stands in, must have one."""
    if isinstance(value, dict):
        return {k: v if k == "then" else without_times(v) for k, v in value.items() if k != "fill" and (not k.endswith("at") or k == "at" and "then" in value)}
    return [without_times(v) for v in value] if isinstance(value, list) else value


@pytest.mark.parametrize("timed", [True, False], ids=["on their words", "in their turn"])
@pytest.mark.parametrize("look", ["calm", "lively"])
@pytest.mark.parametrize("name", PROPS)
def test_all_that_the_timeline_says_is_on_the_screen_by_the_end(name, look, timed):
    """Change one word or number at a time: the last frame must change with it, or a viewer would never have seen it."""
    props, c = PROPS[name] if timed else without_times(PROPS[name]), replace(ctx(scale=0.25), look=look)
    last = lambda p: np.asarray(scenes.build_scene({"id": "s01", "template": name, "duration": 8.0, "props": p}, c).frame(7.9))
    whole = last(props)
    for *way, key in seen(props):
        changed = at = copy.deepcopy(props)
        for k in way:
            at = at[k]
        at[key] = other(at[key])
        assert not np.array_equal(last(changed), whole), (*way, key)


@pytest.mark.parametrize("value,tone", [(4.9, "do"), (5, "warn"), (17, "warn")])
def test_luck_is_green_only_when_it_is_rarer_than_the_pass_mark(value, tone):
    assert build("SignalBars", luck={**PROPS["SignalBars"]["luck"], "value": value}).luck_col == theme.tone(THEMES["light_editorial"], tone)


def test_a_frame_goes_around_as_many_of_the_people_as_the_pass_mark_says():
    sc = build("SignalBars", replace(ctx(), look="lively"))
    (x, y), cell = sc.people[0], sc.people[1][0] - sc.people[0][0]
    side = lambda n: np.asarray(sc.frame(7.9).crop((x + n * cell - 3, y + cell // 3, x + n * cell + 3, y + cell // 2)), int)
    red = lambda px: np.abs(px - theme.tone(THEMES["light_editorial"], "risk")).max(axis=2).min() < 40
    assert [n for n in range(1, 11) if red(side(n))] == [5]


@pytest.mark.parametrize("value", [17, 60, 100])
def test_the_count_never_runs_off_its_track(value):
    sc = build("SignalBars", luck={**PROPS["SignalBars"]["luck"], "value": value})
    assert sc.track[0] < sc.tx(value) <= sc.track[2]


@pytest.mark.parametrize("name", PROPS)
def test_a_frame_depends_only_on_time(name):
    a, b = build(name), build(name)
    a.frame(7.0)
    assert np.array_equal(np.asarray(a.frame(2.6)), np.asarray(b.frame(2.6)))


@pytest.mark.parametrize("name", PROPS)
def test_the_hero_is_big_enough_to_see(name):
    for fmt in FORMATS:
        sc = build(name, ctx(fmt))
        with_, without = (np.asarray(sc.frame(7.9, hero=h), int) for h in (True, False))
        assert (np.abs(with_ - without).max(axis=2) > 24).mean() >= 0.02, fmt


def test_bars_share_one_scale_and_grow_from_zero():
    sc = build("SignalBars")
    a, b = (sc.bar_rect(i, 8.0) for i in (0, 1))
    assert (a[3] - a[1]) / (b[3] - b[1]) == pytest.approx(1.17 / 0.71, rel=0.03)
    assert sc.bar_rect(1, 1.4) is None and sc.bar_rect(0, 0.7)[3] == a[3]


def test_a_falling_result_hangs_below_the_line():
    sc = build("SignalBars", bars=[{"label": "หลังสัญญาณ", "value": -2.5}, {"label": "ช่วงทั่วไป", "value": 1.0}])
    a, b = (sc.bar_rect(i, 8.0) for i in (0, 1))
    assert a[1] == pytest.approx(b[3], abs=2) and a[3] > b[3]
    assert lint.check(sc.boxes(7.9), sc.ctx) == []


def test_words_too_long_name_the_prop():
    with pytest.raises(scenes.SceneError, match=r"props\.question"):
        build("AskHook", question="ยาว" * 200)


def in_episode(tmp_path, name, change=lambda p: None):
    p = copy.deepcopy(PROPS[name])
    change(p)
    def silent(tl):                                     # the props above use typed seconds, which only a scene without speech may
        s = scene(tl, "s01")
        s.update(template=name, props=p)
        s.pop("display_text")
    return mini(tmp_path, wav_seconds=7.5, mutate=silent)


@pytest.mark.parametrize("name", PROPS)
def test_validate_accepts_the_documented_props(tmp_path, name):
    assert validate(in_episode(tmp_path, name)) == []


@pytest.mark.parametrize("name,change,field", [
    ("AskHook", lambda p: p.update(picture="art:unicorn"), "props.picture"),
    ("AskHook", lambda p: p.pop("question"), "props.question"),
    ("LevelGauge", lambda p: p["low"].update(level=80), "props.low.level"),
    ("SignalBars", lambda p: p["extra"].update(then={"text": "ไม่บอกเวลา"}), "props.extra.then.at"),
    ("GuessCards", lambda p: p["cards"].pop(), "props.cards"),
    ("GuessCards", lambda p: p["cards"][0].update(move="sideways"), "props.cards[0].move"),
    ("SignalBars", lambda p: p.pop("source_label"), "props.source_label"),
    ("SignalBars", lambda p: p.update(source_label="from Yahoo"), "props.source_label"),
    ("SignalBars", lambda p: p["bars"].pop(), "props.bars"),
    ("SignalBars", lambda p: p["luck"].update(value=180), "props.luck.value"),
    ("SignalBars", lambda p: p["luck"].pop("unit"), "props.luck.unit"),
    ("ResultGrid", lambda p: p["rows"][2]["results"].pop(), "props.rows[2].results"),
    ("ResultGrid", lambda p: p.pop("source_label"), "props.source_label"),
    ("HundredPeople", lambda p: p["lit"].update(value=101), "props.lit.value"),
    ("HundredPeople", lambda p: p["lit"].update(value=12.3), "props.lit.value"),
    ("HundredPeople", lambda p: p.pop("source_label"), "props.source_label"),
])
def test_validate_names_the_wrong_prop(tmp_path, name, change, field):
    assert field in {p.field for p in validate(in_episode(tmp_path, name, change))}


def test_numbers_and_verdicts_reach_the_content_check():
    seen = dict(claims.viewer_text({"props": PROPS["SignalBars"]}))
    assert seen["props.bars[0].value"] == "1.17" and seen["props.luck.value"] == "17" and seen["props.luck.limit"] == "5"
    assert not [k for k in seen if k.endswith(("tone", ".at"))]
    seen = dict(claims.viewer_text({"props": PROPS["ResultGrid"]}))
    assert seen["props.rows[3].results[1]"] == "ผ่าน" and seen["props.rows[0].results[0]"] == "ไม่ผ่าน"
    assert "props.cards[0].move" not in dict(claims.viewer_text({"props": PROPS["GuessCards"]}))


@pytest.mark.parametrize("value,first,second", [(0, "luck.value", "luck.limit"), (8, "luck.limit", "luck.value")])
def test_a_result_near_the_pass_mark_is_named_on_its_own_side_of_it(value, first, second):
    """0 of 100 was written at the far right of the track, which then read as a scale running from 5 down to 0."""
    luck = {**PROPS["SignalBars"]["luck"], "value": value, "unit": "คนใน 100"}
    at = {b.id: b for b in build("SignalBars", luck=luck).boxes(7.9)}
    assert at[first].x1 <= at[second].x0


def test_shared_pictures_are_part_of_the_fingerprint(tmp_path, monkeypatch):
    before = fingerprint.code_hash()
    (tmp_path / "owl.png").write_bytes(b"x")
    monkeypatch.setattr(fingerprint, "ART_DIR", tmp_path)
    assert fingerprint.code_hash() != before


@pytest.mark.parametrize("name", ["scenes/new.py", "workflow/page.html"])
def test_code_in_a_subfolder_is_part_of_the_fingerprint(tmp_path, monkeypatch, name):
    monkeypatch.setattr(fingerprint, "CODE_DIR", tmp_path)
    (tmp_path / name).parent.mkdir()
    (tmp_path / name).write_text("a")
    before = fingerprint.code_hash()
    (tmp_path / name).write_text("b")
    assert fingerprint.code_hash() != before


def test_end_card_takes_a_shared_picture(tmp_path):
    ep = mini(tmp_path, mutate=lambda tl: scene(tl, "s06")["props"].update(picture="art:owl-ok"))
    assert validate(ep) == []
    s = scene(T.load(ep), "s06")
    assert any(b.id == "picture" for b in scenes.build_scene(s, T.make_ctx(T.load(ep), ep, 0.5)).boxes(0.0))


def test_a_picture_of_the_episode_lives_where_a_new_one_would_be_drawn_again(tmp_path):
    """A picture beside timeline.json was drawn once and never again: only data/ and external/ are watched for changes."""
    ep = mini(tmp_path, mutate=lambda tl: scene(tl, "s06")["props"].update(picture="owl.png"))
    (ep / "owl.png").write_bytes((ART_DIR / "owl-ok.png").read_bytes())
    (problem,) = validate(ep)
    assert "external/" in problem.message and "owl.png" in problem.message
    (ep / "external").mkdir(exist_ok=True)
    (ep / "owl.png").rename(ep / "external" / "owl.png")
    edit(ep, lambda tl: scene(tl, "s06")["props"].update(picture="external/owl.png"))
    assert validate(ep) == []


# ---- indicator lines on a price chart ----

def chart_episode(tmp_path, lines, rows=60):
    def put(tl):
        scene(tl, "s01").update(template="ChartReveal", props={
            "chart": "equity", "title": "S&P 500", "data": {"file": "data/p.csv", "x": "d", "y": "close"}, "lines": lines,
            "source_label": {"source": "Yahoo Finance", "range": "2020"}})
    ep = mini(tmp_path, wav_seconds=3.0, mutate=put)
    (ep / "data").mkdir(exist_ok=True)
    (ep / "data" / "p.csv").write_text("d,close,ma\n" + "".join(
        f"{i},{100 + i % 7},{'' if i < 20 else 160 + i}\n" for i in range(rows)))
    return ep


def test_a_chart_draws_indicator_lines_on_the_same_axis(tmp_path):
    ep = chart_episode(tmp_path, [{"y": "ma", "label": "MA 20", "tone": "warn"}])
    assert validate(ep) == []
    tl = T.load(ep)
    sc = scenes.build_scene(tl["scenes"][0], T.make_ctx(tl, ep, 0.5))
    assert sc.y_all.max() == 219                                       # the axis makes room for the line
    assert any(b.id == "legend0" for b in sc.boxes(0.0)) and lint.check(sc.boxes(sc.dur - 0.1), sc.ctx) == []
    warn = np.array(theme.tone(sc.ctx.theme, "warn"))
    def drawn(t):
        x0, y0, x1, y1 = sc.plot
        return (np.abs(np.asarray(sc.frame(t), int)[y0:y1, x0:x1] - warn).max(axis=2) < 12).sum()
    assert drawn(0.0) == 0 < drawn(sc.dur - 0.1)


def test_a_note_can_point_at_an_indicator_line_instead_of_the_price(tmp_path):
    ep = chart_episode(tmp_path, [{"y": "ma", "label": "MA 20", "tone": "warn"}])
    tl = T.load(ep)
    s = tl["scenes"][0]
    def spot(**on):
        s["props"]["annotations"] = [{"at": 0.5, "x": 0.8, "text": "ตัดกัน", **on}]
        sc = scenes.build_scene(s, T.make_ctx(tl, ep, 0.5))
        return sc.notes[0][0][1]
    assert spot(on="ma") < spot() - 20                                 # the line runs far above the price here
    T.save(ep, tl)
    assert validate(ep) == [] and "ma" not in dict(claims.viewer_text(s)).values()
    s["props"]["annotations"][0]["on"] = "nope"
    T.save(ep, tl)
    assert [p.field for p in validate(ep)] == ["props.annotations[0].on"]


def test_a_line_with_a_hole_or_unknown_column_is_refused(tmp_path):
    ep = chart_episode(tmp_path, [{"y": "nope", "label": "MA"}])
    assert any(p.field == "props.lines[0].y" and "nope" in p.message for p in validate(ep))


def test_names_in_the_results_table_share_one_size():
    for fmt in FORMATS:
        sc = build("ResultGrid", ctx(fmt))
        sc.static_layer()
        assert len({b.font_px for b in sc.boxes(0.0) if b.id.endswith(".name")}) == 1, fmt


@pytest.mark.parametrize("fmt", FORMATS)
def test_the_price_path_stays_off_the_card_border(fmt):
    sc = build("GuessCards", ctx(fmt, scale=1.0))
    for (x0, y0, x1, y1), curve, *_ in sc.cards:
        ys = [y for _, y in sc.path_points(curve, 1)] + [y for _, y in sc.path_points(curve, -1)]
        assert min(ys) - y0 >= 28 and y1 - max(ys) >= 28


def test_the_pointer_is_past_each_level_when_it_is_named():
    sc = build("LevelGauge")
    assert 30 < sc.level(0.5) < 70 and sc.level(2.5 + 0.6) > 70 and sc.level(4.5 + 0.8) < 30 and sc.level(7.9) > 30


SECOND = {"GuessCards": {"rule": {"title": "เกณฑ์ผ่าน", "text": "คนที่ไม่ดู RSI ทำได้เท่านี้", "picture": "art:scales", "at": 2.0,
                                  "then": {"text": "ไม่ถึง 5 ใน 100 คน", "at": 5.0}}},
          "SignalBars": {"extra": {"text": "ลองทีหลัง: 40 กับ 60 วัน ผ่าน", "at": 2.0, "then": {"text": "แต่ลองเพิ่มทีหลัง ยังสรุปไม่ได้", "at": 5.0}}},
          "ResultGrid": {"luck": {"text": "ลอง 16 แบบ", "at": 2.0, "then": {"text": "บังเอิญผ่านได้ราว 1 แบบ", "at": 5.0}}}}


@pytest.mark.parametrize("fmt", FORMATS)
@pytest.mark.parametrize("name", SECOND)
def test_a_box_can_say_its_second_line_when_the_voice_does(name, fmt):
    sc = build(name, ctx(fmt), **SECOND[name])
    box = next(iter(SECOND[name]))
    shown = lambda t: {b.id for b in sc.boxes(t)}
    assert f"{box}.text" in shown(4.8) and f"{box}.then.text" not in shown(4.8) and f"{box}.then.text" in shown(6.5)
    assert lint.check(sc.boxes(7.9), sc.ctx, "s01") == []


def test_recounting_the_tries_can_start_before_the_conclusion_is_shown():
    luck = {"text": "บังเอิญผ่านได้ราว 1 แบบ", "at": 6.0}
    early, plain = build("ResultGrid", recount_at=4.0, luck=luck), build("ResultGrid", luck=luck)
    shown = lambda t: {b.id for b in early.boxes(t)}
    assert "luck.text" not in shown(5.8) and "luck.text" in shown(7.5)
    assert np.abs(np.asarray(early.frame(5.5), int) - np.asarray(plain.frame(5.5), int)).max() > 40


@pytest.mark.parametrize("value", [0, 12, 100])
def test_exactly_as_many_people_light_up_as_the_result_says(value):
    sc = build("HundredPeople", lit={"value": value, "text": "คน", "at": 2.5})
    assert len(sc.people) == 100 and sc.lit(2.4) == set() and len(sc.lit(7.9)) == value
    assert sc.lit(3.0) <= sc.lit(7.9) <= set(range(100))


def test_a_hundred_people_can_stand_there_before_there_is_a_result(tmp_path):
    ep = in_episode(tmp_path, "HundredPeople", lambda p: [p.pop(k) for k in ("lit", "verdict", "source_label")])
    assert validate(ep) == []
    sc = build("HundredPeople", lit=None, verdict=None)
    assert sc.lit(7.9) == set() and lint.check(sc.boxes(7.9), sc.ctx) == []


def test_the_second_line_is_part_of_what_the_viewer_reads():
    s = {"id": "s01", "beat": "tradeoff", "template": "SignalBars", "display_text": "ก", "props": {**PROPS["SignalBars"], **SECOND["SignalBars"]}}
    assert any("ยังสรุปไม่ได้" in str(x) for x in claims.viewer_text(s))


def test_the_pass_mark_heading_can_wait_for_the_word_pass():
    sc = build("GuessCards", rule={**SECOND["GuessCards"]["rule"], "title_at": 6.2})
    shown = lambda t: {b.id for b in sc.boxes(t)}
    assert "rule.title" not in shown(6.0) and "rule.title" in shown(7.5) and "rule.text" in shown(3.5)


def test_the_track_counts_in_the_unit_the_script_says(monkeypatch):
    said, words = [], scenes.TEMPLATES["SignalBars"].words
    monkeypatch.setattr(scenes.TEMPLATES["SignalBars"], "words", lambda self, name, text, *a, **k: (said.append(text), words(self, name, text, *a, **k))[1])
    build("SignalBars")
    assert "17 คน" in said and "เกณฑ์: ไม่ถึง 5 คน" in said


def test_a_prop_that_would_do_nothing_is_refused(tmp_path):
    ep = in_episode(tmp_path, "CanSay", lambda p: p["cannot"].update(tone="risk"))
    assert [p.field for p in validate(ep)] == ["props.cannot.tone"]


@pytest.mark.parametrize("template, prop", [("SignalBars", "verdict"), ("HundredPeople", "verdict"), ("LevelGauge", "belief")])
def test_a_second_line_nobody_would_draw_is_refused(tmp_path, template, prop):
    ep = in_episode(tmp_path, template, lambda p: p.update({prop: {"text": "ยังไม่พอ", "then": {"text": "อีกบรรทัด", "at": 0.5}}}))
    assert f"props.{prop}.then" in [p.field for p in validate(ep)]


GUIDE = (Path(__file__).parents[2] / "references" / "timeline-schema.md").read_text(encoding="utf-8")


def told(name):
    """What the guide says of one template: its row in a table, or its own section."""
    row = re.search(rf"^\| `{name}` \|.*$", GUIDE, re.M)
    return row[0] if row else re.split(r"^##+ ", GUIDE.split(f"### `{name}`", 1)[1], maxsplit=1, flags=re.M)[0]


@pytest.mark.parametrize("name", [n for n in scenes.TEMPLATES if n != "External"])
def test_every_prop_is_where_the_guide_tells_of_its_template(name):
    """A prop that only the source mentions is found by nobody: a first-time user had to read can_say.py for `text_at`.
    Looking for the name anywhere on the page hid five more: another template's row had the same word."""
    def keys(shape):
        for k, v in shape.items() if isinstance(shape, dict) else [(None, v) for v in shape] if isinstance(shape, (list, tuple)) else ():
            yield from [k.rstrip("!")] if k else []
            yield from keys(v)
    here, props = told(name), scenes.TEMPLATES[name].PROPS
    once = GUIDE.split("\n## Chart data and source labels", 1)[1] if "data" in props else ""        # told there for every chart
    assert sorted({*keys({k: v for k, v in props.items() if k != "source_label"})} - set(re.findall(r"\w+", here + once))) == []
    if here.startswith("|"):                                # in the tables a `?` says that it may be left out
        may_go = {k for k in props if re.search(rf"`{k}\?`", here)}
        assert may_go == set(props) - set(scenes.TEMPLATES[name].REQUIRED)


@pytest.mark.parametrize("value, signed, shown", [(25, None, "+25 ครั้ง"), (25, True, "+25 ครั้ง"), (25, False, "25 ครั้ง"), (7858, False, "7,858 ครั้ง")])
def test_a_count_is_shown_without_a_plus_sign_and_thousands_with_a_comma(monkeypatch, value, signed, shown):
    from codecraft.drawing import text
    drawn, draw_text = [], text.draw_text
    monkeypatch.setattr(text, "draw_text", lambda lay, xy, s, *a, **k: (drawn.append(s), draw_text(lay, xy, s, *a, **k))[1])
    change = {} if signed is None else {"signed": signed}
    build("SignalBars", unit=" ครั้ง", bars=[{"label": "golden cross", "value": value, "at": 0.1}, {"label": "วันไหนก็ได้", "value": 21, "at": 0.1}], **change).render(8.0)
    assert shown in drawn


@pytest.mark.parametrize("change, shown", [({}, "Decision Rule"), ({"rule_title": "จำแค่นี้"}, "จำแค่นี้")])
def test_the_reviewer_reads_the_words_the_end_card_adds(tmp_path, change, shown):
    from codecraft.facts import reviewer
    ep = mini(tmp_path, audio=False, mutate=lambda tl: scene(tl, "s06")["props"].update(change))
    assert validate(ep, require_audio=False) == []
    (ep / "facts.json").write_text('{"claims": [], "no_claims": {}}')
    page = reviewer.brief(ep, ["s06"]).read_text(encoding="utf-8").split("## Script")[1].split("## The rest")[0]
    assert page.count(f"- {shown}\n") == 1 and ("Decision Rule" in page) == (not change)
