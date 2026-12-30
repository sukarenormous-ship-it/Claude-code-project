import pytest

from codecraft import timeline as T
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


def test_load_missing_timeline_exits_2(tmp_path):
    with pytest.raises(SystemExit) as e:
        T.load(tmp_path)
    assert e.value.code == 2


def test_demo_has_six_templates():
    tl = T.load(FIXTURE)
    assert [s["template"] for s in tl["scenes"]] == [
        "TitleHook", "FlowDiagram", "ChartReveal", "MetricCallout", "SplitCompare", "EndCard"]
    assert scene(tl, "s06")["props"]["title_lines"][1] == "≠ เทรดจริงกำไร"


def test_scenes_follow_each_other_like_one_person_talking():       # user note: 1 s of silence at every cut sounds read out
    assert 0.4 <= T.LEAD_IN + T.HOLD <= 0.6
