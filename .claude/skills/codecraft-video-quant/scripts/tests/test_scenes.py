import copy
import json
import shutil

import numpy as np
import pytest
from PIL import Image, ImageChops

from codecraft import scenes
from codecraft.drawing import chart_kit
from codecraft.drawing.core import Ctx
from codecraft.drawing.theme import FORMATS, THEMES
from codecraft.episode import timeline as T
from helpers import FIXTURE, scene

TL = T.load(FIXTURE)

TL = T.load(FIXTURE)
SCENE_IDS = [s["id"] for s in TL["scenes"]]


def build(sid, fmt="T-Q1", theme="light_editorial", scale=0.5, mutate=None, ep_dir=FIXTURE):
    spec = copy.deepcopy(next(s for s in TL["scenes"] if s["id"] == sid))
    if fmt == "T-Q2" and spec["template"] == "FlowDiagram":
        spec["props"]["layout"] = "row"          # a column of 4 does not suit a landscape frame
    if mutate:
        mutate(spec)
    f = FORMATS[fmt]
    ctx = Ctx(W=int(f["W"] * scale), H=int(f["H"] * scale), fps=f["fps"], theme=THEMES[theme],
              band=round(f["band"] * scale), scale=scale, ep_dir=ep_dir)
    return scenes.build_scene(spec, ctx), ctx


def sample_times(sc):
    d = sc.dur
    return [0.0, 0.1, d * 0.25, d * 0.5, d * 0.75, d - 1 / 30]


def diff_bbox(a, b):
    return ImageChops.difference(a, b).getbbox()


COMBOS = [(sid, fmt, theme) for sid in SCENE_IDS for fmt in ("T-Q1", "T-Q2")
          for theme in ("light_editorial", "dark_blueprint")]


@pytest.mark.parametrize("sid,fmt,theme", COMBOS)
def test_frame_is_pure_function_of_t(sid, fmt, theme):
    sc, ctx = build(sid, fmt, theme)
    a = sc.frame(1.0)
    sc.frame(3.0); sc.frame(0.2)
    b = sc.frame(1.0)
    assert a.size == (ctx.W, ctx.H) and a.mode == "RGB"
    assert a.tobytes() == b.tobytes()
    fresh, _ = build(sid, fmt, theme)
    assert fresh.frame(1.0).tobytes() == a.tobytes()          # no hidden state across instances


@pytest.mark.parametrize("sid", SCENE_IDS)
@pytest.mark.parametrize("fmt", ["T-Q1", "T-Q2"])
def test_boxes_inside_frame_and_above_band(sid, fmt):
    sc, ctx = build(sid, fmt, scale=1.0)
    seen = 0
    for t in sample_times(sc):
        for b in sc.boxes(t):
            seen += 1
            assert 0 <= b.x0 < b.x1 <= ctx.W, (b, t)
            assert 0 <= b.y0 < b.y1 <= ctx.H - ctx.band, (b, t)
    assert seen > 0


@pytest.mark.parametrize("sid", SCENE_IDS)
def test_hero_off_changes_roi_only_where_expected(sid):
    sc, ctx = build(sid)
    t = sc.dur * 0.75
    box = diff_bbox(sc.frame(t), sc.frame(t, hero=False))
    assert box is not None, "hero element must change the picture"
    x0, y0, x1, y1 = sc.roi()
    assert x0 <= box[0] and y0 <= box[1] and box[2] <= x1 and box[3] <= y1


@pytest.mark.parametrize("sid", SCENE_IDS)
def test_static_layer_is_stable_and_not_mutated_by_frames(sid):
    sc, _ = build(sid)
    before = sc.static_layer().tobytes()
    sc.frame(1.0); sc.frame(2.0)
    assert sc.static_layer().tobytes() == before


@pytest.mark.parametrize("sid", SCENE_IDS)
def test_scene_moves_between_start_and_end(sid):
    sc, _ = build(sid)
    assert diff_bbox(sc.frame(0.0), sc.frame(sc.dur - 1 / 30)) is not None


def test_title_hook_shows_headline_on_frame_zero():
    sc, ctx = build("s01")
    assert any(b.id.startswith("headline") for b in sc.boxes(0.0))
    assert diff_bbox(sc.frame(0.0), Image.new("RGB", (ctx.W, ctx.H), ctx.theme["bg"])) is not None


def test_chart_scene_draws_source_label():
    sc, _ = build("s03")
    assert any(b.id == "source_label" for b in sc.boxes(0.0))


def test_metric_scene_draws_source_label():
    sc, _ = build("s04")
    assert any(b.id == "source_label" for b in sc.boxes(sc.dur - 0.1))


def test_flow_inactive_nodes_are_dimmer_than_active():
    sc, ctx = build("s02", scale=1.0)
    t = sc.at("#signal") + 0.5                      # signal is active, data is not
    frame = np.asarray(sc.frame(t).convert("L")).astype(int)
    bg = int(np.asarray(Image.new("RGB", (1, 1), ctx.theme["bg"]).convert("L"))[0, 0])
    def label_contrast(node):
        b = next(b for b in sc.boxes(t) if b.id == f"node.{node}.label")
        return np.abs(frame[b.y0:b.y1, b.x0:b.x1] - bg).max()
    assert label_contrast("signal") > label_contrast("data") * 1.5


def test_flow_packet_arrives_when_node_activates():
    sc, _ = build("s02")
    t = sc.at("#risk")
    mid = sc.frame(t - 0.3)
    assert diff_bbox(mid, sc.frame(t - 0.3, hero=False)) is not None     # packet in flight


def test_chart_curve_grows_left_to_right():
    sc, ctx = build("s03", scale=1.0)
    x0, y0, x1, y1 = sc.roi()
    def right_edge(t):
        box = diff_bbox(sc.frame(t), sc.frame(t, hero=False))
        return box[2] if box else x0
    a, b, c = right_edge(1.5), right_edge(3.0), right_edge(sc.dur - 0.2)
    assert a < b < c


def test_metric_counts_up_to_value():
    sc, _ = build("s04")
    assert sc.shown_value(0.0) == 0
    assert sc.shown_value(sc.dur) == 12
    assert 0 < sc.shown_value(0.8) < 12


def test_endcard_requires_and_shows_all_parts():
    sc, _ = build("s06")
    ids = {b.id for b in sc.boxes(sc.dur - 0.1)}
    assert {"title", "rule", "cta", "question"} <= ids


def test_text_that_cannot_fit_raises_with_scene_and_prop():        # Review Focus 1
    with pytest.raises(scenes.SceneError) as e:
        sc, _ = build("s05", mutate=lambda s: s["props"]["left"]["items"].__setitem__(0, "ก" * 90))
        sc.frame(sc.dur - 0.1)
    assert "s05" in str(e.value) and "left" in str(e.value)


@pytest.mark.parametrize("opening", ["contrarian", "broken_chart", "split", "three_line"])
def test_every_opening_renders_and_moves(opening):
    sc, _ = build("s01", mutate=lambda s: s["props"].update(opening=opening))
    assert diff_bbox(sc.frame(0.0), sc.frame(sc.dur - 1 / 30)) is not None
    if opening == "broken_chart":
        assert any(b.id == "source_label" for b in sc.boxes(1.0))


@pytest.mark.parametrize("chart", ["equity", "drawdown", "distribution", "bars"])
def test_every_chart_kind_renders(chart):
    def m(s):
        s["props"]["chart"] = chart
        if chart == "distribution":
            s["props"]["data"] = {"sim": "returns_normal", "seed": 3, "params": {"mu": 0.0, "sigma": 0.02, "n": 400}}
    sc, _ = build("s03", mutate=m)
    assert diff_bbox(sc.frame(0.0), sc.frame(sc.dur - 0.2)) is not None


def test_custom_scene_loads_from_episode_file(tmp_path):
    shutil.copytree(FIXTURE, tmp_path / "ep")
    (tmp_path / "ep" / "custom_scenes.py").write_text(
        "from codecraft.scenes import Scene\n"
        "from codecraft.drawing import draw\n"
        "class Pulse(Scene):\n"
        "    def render(self, t, hero=True):\n"
        "        lay = draw.layer(self.ctx)\n"
        "        b = draw.badge(lay, (40, 40 + int(t * 10)), 'custom', self.ctx, 'accent')\n"
        "        return lay, [b]\n")
    spec = {"id": "s09", "beat": "mechanism", "template": "custom:Pulse", "duration": 2.0, "props": {}}
    ctx = Ctx(W=540, H=960, fps=30, theme=THEMES["light_editorial"], band=200, scale=0.5, ep_dir=tmp_path / "ep")
    sc = scenes.build_scene(spec, ctx)
    assert type(sc).__name__ == "Pulse" and diff_bbox(sc.frame(0.0), sc.frame(1.0)) is not None


def test_custom_scene_missing_class_names_it(tmp_path):
    shutil.copytree(FIXTURE, tmp_path / "ep")
    (tmp_path / "ep" / "custom_scenes.py").write_text("x = 1\n")
    ctx = Ctx(W=540, H=960, fps=30, theme=THEMES["light_editorial"], band=200, scale=0.5, ep_dir=tmp_path / "ep")
    with pytest.raises(scenes.SceneError) as e:
        scenes.build_scene({"id": "s09", "template": "custom:Nope", "duration": 2.0, "props": {}}, ctx)
    assert "Nope" in str(e.value)


def test_scene_api_prints_contract(capsys):
    assert scenes.scene_api_main([]) == 0
    out = capsys.readouterr().out
    assert "def render(self, t" in out and "custom_scenes.py" in out
    for name in ("later", "label", "pill", "figure", "fixed", "words", "moving"):          # what a scene that stands on Board places things with
        assert f"{name}(" in out, name


@pytest.mark.parametrize("look", ["calm", "lively"])
@pytest.mark.parametrize("example,template,props", [("EXAMPLE", "custom:Pulse", {"title": "หัวข้อ", "label": "ป้าย"}),
                                                    ("BOARD_EXAMPLE", "custom:Answer", {"title": "หัวข้อ", "answer": "คำตอบ", "at": "#now"})])
def test_the_printed_examples_work_as_they_stand(tmp_path, look, example, template, props):
    (tmp_path / "custom_scenes.py").write_text(getattr(scenes, example), encoding="utf-8")
    tl = json.loads(json.dumps(TL))
    tl["episode"]["look"] = look
    sc = scenes.build_scene({"id": "s09", "template": template, "duration": 4.0, "display_text": "คำพูด [#now] ตรงนี้", "props": props}, T.make_ctx(tl, tmp_path, 0.5))
    assert diff_bbox(sc.frame(0.0), sc.frame(3.9)) and sc.boxes(3.9)


def test_a_scene_where_nothing_moves_is_its_page():
    _, ctx = build("s01")
    sc = scenes.Scene({"id": "s09", "duration": 2.0}, ctx)
    assert diff_bbox(sc.frame(1.0), sc.background()) is None


def test_a_place_left_of_or_above_a_point_scales_like_one_right_of_or_below_it():
    _, ctx = build("s01", scale=0.5)
    assert (ctx.px(40), ctx.px(-40), ctx.px(1), ctx.px(-1), ctx.px(0)) == (20, -20, 1, -1, 1)


def test_the_parts_of_an_end_card_can_wait_for_their_words():
    props = scene(TL, "s06")["props"]
    first = lambda sc, part: next(i for i in range(int(sc.dur * 30)) if any(b.id == part for b in sc.boxes(i / 30))) / 30
    own, _ = _build("EndCard", props, dur=8.0)
    sc, _ = _build("EndCard", {**props, "rule_at": "#now", "question_at": 7.0}, dur=8.0, words="คำพูดที่ยาวกว่าเดิมอีกหน่อยหนึ่ง [#now] ตรงนี้")
    said = T.marker_times(sc.spec)["now"]
    assert first(sc, "rule") == pytest.approx(said, abs=0.07) and said > first(own, "rule") + 1
    assert first(sc, "rule") < first(sc, "cta") < first(sc, "question") == pytest.approx(7.0, abs=0.07)


def test_chart_annotation_waits_for_the_curve_to_reach_it():
    # the cue comes early (0.5 s) but the point it marks is 74% along a curve still being drawn
    sc, _ = build("s03", mutate=lambda s: s["props"]["annotations"][0].update(at=0.5))
    assert not any(b.id == "annotation0" for b in sc.boxes(1.5))
    assert any(b.id == "annotation0" for b in sc.boxes(sc.dur - 0.1))


def _build(tpl, props, dur=5.0, words="คำพูด [#now] ตรงนี้", ep_dir=FIXTURE, fmt="T-Q1"):
    tl = json.loads(json.dumps(TL))
    tl["episode"]["format"] = fmt
    ctx = T.make_ctx(tl, ep_dir, 1.0)
    return scenes.build_scene({"id": "s09", "beat": "mechanism", "template": tpl, "display_text": words,
                               "duration": dur, "props": props}, ctx), ctx


METRIC = {"metric": "กำไรเฉลี่ย", "value": 1.1, "unit": "%", "count_up": True, "caption": "คำอธิบาย",
          "source_label": "Illustrative / ข้อมูลจำลอง"}


@pytest.mark.parametrize("value", [1.1, 34.4, 111, -11.1])
def test_metric_never_leaves_its_area_while_counting(value):
    sc, _ = _build("MetricCallout", {**METRIC, "value": value, "prefix": "+" if value > 0 else ""})
    for t in np.arange(0, 5, 0.1):
        for b in sc.boxes(float(t)):
            assert b.x0 >= sc.area[0] - 2 and b.x1 <= sc.area[2] + 2, (t, b)


def test_metric_waits_for_its_word_and_shows_its_sign():
    sc, _ = _build("MetricCallout", {**METRIC, "at": "#now", "prefix": "+"})
    at = T.marker_times(sc.spec)["now"]
    has = lambda t: any(b.id == "value" for b in sc.boxes(t))
    assert not has(at - 0.1) and has(at + 0.5)
    assert sc._fmt(1.1) == "+1.1"


@pytest.mark.parametrize("tpl,dur", [("EndCard", 8.0), ("MetricCallout", 7.5)])
def test_long_scene_has_no_long_still_stretch(tpl, dur):
    props = METRIC if tpl == "MetricCallout" else scene(TL, "s06")["props"]
    sc, ctx = _build(tpl, props, dur=dur)
    sig = [np.asarray(sc.frame(t).resize((108, 192)), dtype=np.int16) for t in np.arange(0, dur, 0.25)]
    moves = [0.0] + [0.25 * i for i in range(1, len(sig)) if np.abs(sig[i] - sig[i - 1]).max() > 8] + [dur]
    assert max(b - a for a, b in zip(moves, moves[1:])) < 3.5, moves


@pytest.mark.parametrize("fmt", ["T-Q1", "T-Q2"])
@pytest.mark.parametrize("x", [0.12, 0.35, 0.5, 0.74, 0.95])
def test_annotation_does_not_cover_the_curve(fmt, x):
    sc, _ = _build("ChartReveal", {"chart": "equity", "title": "เงินทุน", "source_label": "Illustrative / ข้อมูลจำลอง",
                                   "data": {"sim": "gbm", "seed": 61, "params": {"mu": 0.1, "sigma": 0.2, "n": 250}},
                                   "annotations": [{"at": 1.0, "x": x, "text": "เริ่มข้อมูลใหม่", "tone": "warn"}]}, fmt=fmt)
    (b,) = [b for b in sc.boxes(4.9) if b.id == "annotation0"]
    px, py = chart_kit.curve_px(sc.plot, sc.x, sc.y, sc.zero)
    inside = (px >= b.x0) & (px <= b.x1) & (py >= b.y0) & (py <= b.y1)
    assert not inside.any()


def test_two_annotations_do_not_overlap():
    sc, _ = _build("ChartReveal", {"chart": "equity", "source_label": "Illustrative / ข้อมูลจำลอง",
                                   "data": {"sim": "gbm", "seed": 61, "params": {"n": 250}},
                                   "annotations": [{"at": 1.0, "x": 0.45, "text": "ช่วงที่ใช้เลือก"},
                                                   {"at": 1.0, "x": 0.5, "text": "เริ่มข้อมูลใหม่", "tone": "warn"}]})
    a, b = [b for b in sc.boxes(4.9) if b.id.startswith("annotation")]
    assert a.x1 <= b.x0 or b.x1 <= a.x0 or a.y1 <= b.y0 or b.y1 <= a.y0


def test_short_lists_use_larger_text_and_both_cards_match():
    side = lambda *items: {"title": "ข้อดี", "tone": "do", "items": list(items)}
    short, _ = _build("SplitCompare", {"left": side("เจอกฎดีง่ายขึ้น"), "right": side("โชคดี", "ง่ายขึ้นด้วย")})
    assert short.plan["left"][0] == short.plan["right"][0] > 64


def test_each_list_item_can_wait_for_its_own_words():      # user note: longer spoken sentences left the cards still
    side = lambda *items: {"title": "DO", "tone": "do", "items": list(items)}
    sc, _ = _build("SplitCompare", {"left": side("ก", "ข"), "right": side("ค", "ง"),
                                    "reveal": [{"at": 0.4, "side": "left"},
                                               {"at": 1.0, "side": "right", "items_at": [1.2, "#now"]}]})
    seen = lambda t: {b.id for b in sc.boxes(t)}
    now = sc.at("#now")
    assert "right.item0" in seen(now - 0.1) and "right.item1" not in seen(now - 0.1)
    assert "right.item1" in seen(now + 0.5)
    assert "left.item1" in seen(1.5)                       # without items_at the list still follows its card


@pytest.mark.parametrize("fmt", ["T-Q1", "T-Q2"])
def test_card_titles_shrink_to_fit_or_fail_by_name(fmt):          # review I3
    side = lambda title: {"title": title, "tone": "do", "items": ["ข้อหนึ่ง"]}
    sc, ctx = _build("SplitCompare", {"left": side("สิ่งที่ควรทำก่อนลงทุน"), "right": side("DON'T")}, fmt=fmt)
    b = next(b for b in sc._card("left").boxes if b.id == "left.title")
    assert b.x1 <= sc.rects["left"][2] - ctx.px(30)
    with pytest.raises(scenes.SceneError, match="left.title"):
        _build("SplitCompare", {"left": side("สิ่งที่ควรทำก่อนลงเงินจริงทุกครั้งไม่ว่าจะมั่นใจแค่ไหนก็ตามนะครับเพื่อนๆ" * 2),
                                "right": side("DON'T")}, fmt=fmt)


def test_chart_shows_first_and_last_date():
    ann = {"chart": "equity", "source_label": {"source": "x", "range": "y"}, "data": {"file": "data/equity.csv", "x": "date", "y": "equity"}}
    sc, _ = _build("ChartReveal", ann)
    ids = {b.id: b for b in sc.boxes(1.0)}
    assert "xlabel0" in ids and "xlabel1" in ids and ids["xlabel0"].y1 <= ids["source_label"].y0 + 12


def test_each_bar_is_named_when_there_is_room(tmp_path):
    (tmp_path / "m.csv").write_text("m,r\nม.ค.,5\nก.พ.,-8\nมี.ค.,3\n", encoding="utf-8")
    sc, _ = _build("ChartReveal", {"chart": "bars", "source_label": {"source": "x", "range": "y"},
                                   "data": {"file": "m.csv", "x": "m", "y": "r"}}, ep_dir=tmp_path)
    assert {f"xlabel{i}" for i in range(3)} <= {b.id for b in sc.boxes(1.0)}


def test_long_hook_keeps_moving():
    sc, _ = _build("TitleHook", scene(TL, "s01")["props"], dur=6.0)
    changed = [t for t in np.arange(0.1, 6, 0.1)
               if np.abs(np.asarray(sc.frame(t), np.int16) - np.asarray(sc.frame(t - 0.1), np.int16)).max() > 8]
    assert max(b - a for a, b in zip([0.0, *changed], [*changed, 6.0])) < 3.5


# ---- a picture on the end card (the channel's mascot) ----
def owl_ep(tmp_path):
    (tmp_path / "external").mkdir()
    Image.new("RGBA", (300, 600), (200, 30, 30, 255)).save(tmp_path / "external" / "owl.png")
    return tmp_path


@pytest.mark.parametrize("fmt", ["T-Q1", "T-Q2"])
def test_end_card_picture_covers_no_words(tmp_path, fmt):
    sc, ctx = build("s06", fmt, mutate=lambda s: s["props"].update(picture="external/owl.png"), ep_dir=owl_ep(tmp_path))
    boxes = sc.boxes(sc.dur - 0.05)
    pic = next(b for b in boxes if b.id == "picture")
    assert pic.y1 <= ctx.H - ctx.band and pic.y1 - pic.y0 > 0.2 * (ctx.H - ctx.band)
    for b in boxes:
        if b.id != "picture":
            assert min(pic.x1, b.x1) <= max(pic.x0, b.x0) or min(pic.y1, b.y1) <= max(pic.y0, b.y0), b.id
    r, g, b = sc.frame(sc.dur - 0.05).getpixel(((pic.x0 + pic.x1) // 2, (pic.y0 + pic.y1) // 2))
    assert r > 180 and g < 60


def test_end_card_without_a_picture_is_unchanged():
    sc, _ = build("s06")
    assert not [b for b in sc.boxes(sc.dur - 0.05) if b.id == "picture"]


def test_end_card_missing_picture_names_the_file(tmp_path):
    with pytest.raises(scenes.SceneError, match="external/none.png"):
        build("s06", mutate=lambda s: s["props"].update(picture="external/none.png"), ep_dir=tmp_path)


def test_a_box_told_in_two_steps_is_let_go_when_the_next_box_is_told():
    """A second step on the same box (a badge, say) kept it lit to the end of the scene."""
    def twice(spec):
        a, b = (n["id"] for n in spec["props"]["nodes"][:2])
        spec["props"]["steps"] = [{"at": 0.3, "activate": a}, {"at": 1.5, "activate": a, "badge": {"text": "x"}}, {"at": 3.0, "activate": b}]
    sc, _ = build("s02", mutate=twice)
    a, b = (n["id"] for n in sc.p["nodes"][:2])
    assert sc._level(a, 1.0) == sc._level(a, 2.9) == 1.0 and sc._level(a, 4.0) == 0.0 and sc._level(b, 4.0) == 1.0
