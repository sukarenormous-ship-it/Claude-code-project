import pytest

from codecraft.episode import subtitle_cues, timeline as T
from codecraft.files import Unreadable
from helpers import FIXTURE, scene


def test_resolve_at():
    assert T.resolve_at(1.5, 4.0, {}) == 1.5
    assert T.resolve_at("end-0.5", 4.0, {}) == 3.5
    assert T.resolve_at("end", 4.0, {}) == 4.0
    assert T.resolve_at("#risk", 4.0, {"risk": 2.1}) == 2.1


def test_resolve_at_unknown_marker_raises():
    with pytest.raises(ValueError):
        T.resolve_at("#nope", 4.0, {"risk": 2.1})


def test_markers_and_text_views():
    d = "เริ่มจาก Data | แล้วเป็น [#signal] Signal | ผ่าน [#risk] Risk Check"
    assert T.markers(d) == ["signal", "risk"]
    assert T.strip_markers(d) == "เริ่มจาก Data | แล้วเป็น Signal | ผ่าน Risk Check"
    assert T.spoken_text(d) == "เริ่มจาก Data แล้วเป็น Signal ผ่าน Risk Check"
    assert T.cue_parts(d) == ["เริ่มจาก", "Data", "แล้วเป็น", "Signal", "ผ่าน", "Risk", "Check"]


def test_marker_times_are_monotonic_and_inside_voiced_span():
    s = {"display_text": "หนึ่ง [#a] สอง [#b] สาม [#c] สี่", "duration": 4.0}
    mt = T.marker_times(s)
    assert list(mt) == ["a", "b", "c"]
    assert T.LEAD_IN <= mt["a"] < mt["b"] < mt["c"] <= 4.0 - T.HOLD


def test_marker_time_ignores_thai_combining_marks():
    # same consonants, with and without tone marks: marker lands at the same time
    a = T.marker_times({"display_text": "กกก [#m] กกก", "duration": 4.0})["m"]
    b = T.marker_times({"display_text": "ก้ก้ก้ [#m] กกก", "duration": 4.0})["m"]
    assert a == pytest.approx(b)


def test_marker_at_very_start_lands_on_lead_in():
    assert T.marker_times({"display_text": "[#m] คำ", "duration": 4.0})["m"] == pytest.approx(T.LEAD_IN)


def test_scene_starts_accumulate():
    tl = T.load(FIXTURE)
    starts = T.scene_starts(tl)
    assert starts["s01"] == 0.0 and starts["s02"] == 3.5 and starts["s03"] == 10.5
    assert T.total_duration(tl) == 35.0


def test_cache_key_changes_with_each_input():
    base = T.cache_key("สวัสดี", "v", 1.0, "m")
    assert len(base) == 64
    assert len({base, T.cache_key("สวัสดี!", "v", 1.0, "m"), T.cache_key("สวัสดี", "w", 1.0, "m"),
                T.cache_key("สวัสดี", "v", 1.1, "m"), T.cache_key("สวัสดี", "v", 1.0, "n")}) == 5


def test_tts_text_defaults_to_spoken_display_text_with_map_applied():
    s = {"display_text": "ทดสอบ [#x] Backtest | ก่อน"}
    assert T.tts_text_for(s, {"Backtest": "แบ็คเทสต์"}) == "ทดสอบ แบ็คเทสต์ ก่อน"
    s2 = {"display_text": "x", "tts_text": "อ่าน Backtest"}
    assert T.tts_text_for(s2, {"Backtest": "แบ็คเทสต์"}) == "อ่าน แบ็คเทสต์"


def test_a_missing_timeline_says_how_to_make_one(tmp_path):
    with pytest.raises(Unreadable, match="timeline.json not found. Create the episode with `cc init"):
        T.load(tmp_path)


def test_demo_has_six_templates():
    tl = T.load(FIXTURE)
    assert [s["template"] for s in tl["scenes"]] == [
        "TitleHook", "FlowDiagram", "ChartReveal", "MetricCallout", "SplitCompare", "EndCard"]
    assert scene(tl, "s06")["props"]["title_lines"][1] == "≠ เทรดจริงกำไร"


def test_scenes_follow_each_other_like_one_person_talking():       # user note: 1 s of silence at every cut sounds read out
    assert 0.4 <= T.LEAD_IN + T.HOLD <= 0.6


@pytest.mark.parametrize("shown,spoken", [
    ("0.78%", "ศูนย์จุดเจ็ดแปดเปอร์เซ็นต์"), ("70", "เจ็ดสิบ"), ("21", "ยี่สิบเอ็ด"), ("11", "สิบเอ็ด"), ("100", "หนึ่งร้อย"),
    ("1,000", "หนึ่งพัน"), ("1970", "หนึ่งพันเก้าร้อยเจ็ดสิบ"), ("2,500,000", "สองล้านห้าแสน"), ("0", "ศูนย์"), ("RSI", "อาร์เอสไอ"),
    ("กำไร 5% ต่อปี", "กำไร ห้าเปอร์เซ็นต์ ต่อปี"),
])
def test_numbers_and_initials_take_as_long_as_they_sound(shown, spoken):
    assert abs(T.sounded(shown) - T.sounded(spoken)) <= 2


def test_marker_after_a_long_number_waits_for_it():
    # heard on the RSI Short: the picture came 1.5 s before the voice, because 0.78% was counted as three letters
    shown = {"display_text": "บวก 0.78% [#b]แทบไม่ต่างกัน", "duration": 6.0}
    said = {"display_text": "บวก ศูนย์จุดเจ็ดแปดเปอร์เซ็นต์ [#b]แทบไม่ต่างกัน", "duration": 6.0}
    assert T.marker_times(shown)["b"] == pytest.approx(T.marker_times(said)["b"], abs=0.15)


HEARD = {"display_text": "กกกก [#a]กกกก [#b]กกกก", "duration": 6.55}         # voiced span 0.2-6.2: estimates 2.2 and 4.2


def test_a_heard_time_replaces_the_estimate_and_moves_what_follows():
    mt = T.marker_times({**HEARD, "heard_at": {"a": 3.2}})
    assert mt["a"] == pytest.approx(3.2)
    assert mt["b"] == pytest.approx(4.7)                    # halfway between 3.2 and the end of speech


def test_subtitles_follow_heard_times_too():
    words = subtitle_cues.word_times({**HEARD, "heard_at": {"a": 3.2}})
    assert [round(a, 2) for a, _, _ in words] == [0.2, 3.2, 4.7]


def test_a_tight_break_mark_is_not_a_breath():
    """`|` alone only says where a subtitle may break; a space beside it is where the speaker breathes."""
    assert T.spoken_text("แล้วเทียบกับ|คนสมมติ [#a]100 คน|[#b]ที่ไม่ดู RSI | แค่คนละวัน |จบ") == "แล้วเทียบกับคนสมมติ 100 คนที่ไม่ดู RSI แค่คนละวัน จบ"
