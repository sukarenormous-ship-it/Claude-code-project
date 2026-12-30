import copy
import shutil

import numpy as np
import pytest
from PIL import Image, ImageChops

from codecraft import scenes, timeline as T
from codecraft.core import Ctx
from codecraft.theme import FORMATS, THEMES
from helpers import FIXTURE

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
        "from codecraft import draw\n"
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


def test_chart_annotation_waits_for_the_curve_to_reach_it():
    # the cue comes early (0.5 s) but the point it marks is 74% along a curve still being drawn
    sc, _ = build("s03", mutate=lambda s: s["props"]["annotations"][0].update(at=0.5))
    assert not any(b.id == "annotation0" for b in sc.boxes(1.5))
    assert any(b.id == "annotation0" for b in sc.boxes(sc.dur - 0.1))
