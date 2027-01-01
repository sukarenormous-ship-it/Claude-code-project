import json

import numpy as np
import pytest
from PIL import Image, ImageDraw

from codecraft import scenes
from codecraft.drawing.core import Ctx
from codecraft.drawing.theme import THEMES
from codecraft.episode import fingerprint, manifest, timeline as T
from codecraft.video import lint, probe, render, sheets
from codecraft.voice import wav
from codecraft.workflow import steps
from helpers import FIXTURE, demo, mini, scene, speechy, voiced_mini

TL = T.load(FIXTURE)
IDS = [s["id"] for s in TL["scenes"]]


def built(sid, theme="light_editorial", scale=0.5):
    tl = json.loads(json.dumps(TL))
    tl["episode"]["theme"] = theme
    ctx = T.make_ctx(tl, FIXTURE, scale)
    return scenes.build_scene(scene(tl, sid), ctx), ctx


def test_roi_mad_of_identical_frames_is_zero():
    a = Image.new("RGB", (200, 100), "#808080")
    assert probe.roi_mad(a, a.copy(), (0, 0, 200, 100)) == 0.0
    assert probe.changed_pct(a, a.copy(), (0, 0, 200, 100)) == 0.0


def test_roi_metrics_measure_only_the_roi():
    a = Image.new("RGB", (200, 100), "black")
    b = a.copy()
    ImageDraw.Draw(b).rectangle((0, 0, 99, 99), fill="white")           # left half turns white
    assert probe.roi_mad(a, b, (0, 0, 100, 100)) == 255.0
    assert probe.roi_mad(a, b, (100, 0, 200, 100)) == 0.0
    assert probe.changed_pct(a, b, (0, 0, 200, 100)) == 50.0
    c = Image.new("RGB", (200, 100), (10, 10, 10))                      # below the threshold of 12
    assert probe.changed_pct(a, c, (0, 0, 200, 100)) == 0.0


def test_flow_diagram_fixture_meets_roi_threshold():
    sc, ctx = built("s02")
    m = probe.motion(sc, ctx)
    assert m["roi_mad"] >= 8 or m["changed_pct"] >= 3
    assert m["pass"]


@pytest.mark.parametrize("theme", ["light_editorial", "dark_blueprint"])
@pytest.mark.parametrize("sid", IDS)
def test_every_fixture_scene_passes_motion(sid, theme):
    sc, ctx = built(sid, theme)
    assert probe.motion(sc, ctx)["pass"], probe.motion(sc, ctx)


@pytest.mark.parametrize("theme", ["light_editorial", "dark_blueprint"])
@pytest.mark.parametrize("sid", IDS)
def test_hero_vs_control_thresholds(sid, theme):
    sc, ctx = built(sid, theme)
    h = probe.hero_control(sc, ctx)
    assert h["mad"] >= 10 and h["changed_pct"] >= 25, h
    assert h["pass"]


def test_hero_check_fails_when_hero_is_a_speck(tmp_path):
    ep = demo(tmp_path)
    (ep / "custom_scenes.py").write_text(
        "from PIL import ImageDraw\nfrom codecraft.drawing import draw\nfrom codecraft.scenes import Scene\n"
        "class Speck(Scene):\n"
        "    def render(self, t, hero=True):\n"
        "        lay = draw.layer(self.ctx)\n"
        "        d = ImageDraw.Draw(lay)\n"
        "        d.rectangle((100, 100, 400, 400), outline=(120, 120, 120, 255))\n"
        "        if hero:\n"
        "            d.line((100, 100 + int(t * 20), 400, 100 + int(t * 20)), fill=(90, 90, 90, 255))\n"
        "        return lay, []\n")
    ctx = T.make_ctx(TL, ep, 0.5)
    sc = scenes.build_scene({"id": "s09", "template": "custom:Speck", "duration": 3.0, "props": {}}, ctx)
    assert not probe.hero_control(sc, ctx)["pass"]


STATIC_SCENE = ("from codecraft.scenes import Scene\n"
                "class Still(Scene):\n"
                "    HAS_HERO = False\n"
                "    def draw_static(self, img):\n"
                "        from codecraft.drawing import text\n"
                "        return [text.draw_text(img, (60, 200), 'นิ่ง', self.ctx.px(120), self.col('text'))]\n")


def frozen_episode(tmp_path):
    def mut(tl):
        tl["scenes"].insert(1, {"id": "s05", "beat": "mechanism", "template": "custom:Still",
                                "duration": 4.0, "props": {}})
    ep = mini(tmp_path, mutate=mut)
    (ep / "custom_scenes.py").write_text(STATIC_SCENE)
    return ep


def test_frozen_scene_is_detected(tmp_path, capsys):
    ep = frozen_episode(tmp_path)
    assert probe.probe_main([str(ep)]) == 1
    out = capsys.readouterr().out
    assert "freeze" in out and "s05" in out
    result = json.loads((ep / "build" / "probe" / "probe.json").read_text())
    assert len(result["freezes"]) >= 1 and result["freezes"][0]["scene"] == "s05"
    assert not result["pass"] and "probe" not in manifest.read(ep)["steps"]


def test_probe_passes_and_records_fingerprint(tmp_path):
    ep = mini(tmp_path)
    assert probe.probe_main([str(ep), "--json"]) == 0
    result = json.loads((ep / "build" / "probe" / "probe.json").read_text())
    assert result["fingerprint"] == fingerprint.compute(ep)             # test_probe_json_contains_fingerprint
    assert manifest.read(ep)["steps"]["probe"]["fingerprint"] == result["fingerprint"]
    assert result["pass"] and result["freezes"] == []
    for name in ("storyboard.jpg", "contact_sheet.jpg", "peak.jpg", "lint.json", "probe.json"):
        assert (ep / "build" / "probe" / name).stat().st_size > 0
    assert json.loads((ep / "build" / "probe" / "lint.json").read_text()) == []
    peak = Image.open(ep / "build" / "probe" / "peak.jpg")
    assert peak.size == (1080, 1920)


def test_probe_runs_validate_first(tmp_path, capsys):
    ep = mini(tmp_path, mutate=lambda tl: scene(tl, "s06")["props"].pop("rule"))
    assert probe.probe_main([str(ep)]) == 1
    assert "s06" in capsys.readouterr().out and not (ep / "build" / "probe").exists()


def test_probe_no_audio_is_a_preview(tmp_path):
    ep = mini(tmp_path, audio=False)
    assert probe.probe_main([str(ep)]) == 1
    assert probe.probe_main([str(ep), "--no-audio"]) == 0
    assert "probe" not in manifest.read(ep)["steps"]


def test_probe_reports_lint_problem_with_scene(tmp_path, capsys):
    ep = mini(tmp_path)
    (ep / "custom_scenes.py").write_text(
        "from codecraft.drawing import draw, text\nfrom codecraft.scenes import Scene\n"
        "class Low(Scene):\n"
        "    def render(self, t, hero=True):\n"
        "        lay = draw.layer(self.ctx)\n"
        "        y = self.ctx.H - self.ctx.px(300) - int(t * 40)\n"
        "        if not hero:\n            return lay, []\n"
        "        return lay, [text.draw_text(lay, (60, y), 'ทับแถบซับ', self.ctx.px(160), self.col('accent') + (255,))]\n")
    tl = json.loads((ep / "timeline.json").read_text())
    tl["scenes"].insert(1, {"id": "s05", "beat": "mechanism", "template": "custom:Low", "duration": 2.0, "props": {}})
    (ep / "timeline.json").write_text(json.dumps(tl, ensure_ascii=False))
    assert probe.probe_main([str(ep)]) == 1
    assert "in_subtitle_band" in capsys.readouterr().out
    lint_rows = json.loads((ep / "build" / "probe" / "lint.json").read_text())
    assert lint_rows and lint_rows[0]["scene"] == "s05" and lint_rows[0]["rule"] == "in_subtitle_band"


@pytest.mark.parametrize("colour, lost", [("accent", True), ("bg", False)])
def test_words_in_the_colour_behind_them_are_reported(tmp_path, colour, lost):
    """A box says where the words are, not whether they can be seen: a title whose key words had vanished passed the probe."""
    ep = mini(tmp_path)
    (ep / "custom_scenes.py").write_text(
        "from codecraft.drawing import draw, text\nfrom codecraft.scenes import Scene\n"
        "class Label(Scene):\n"
        "    def render(self, t, hero=True):\n"
        "        lay = draw.layer(self.ctx)\n"
        "        x = self.ctx.px(80) + int(t * 60)\n"
        "        lay.paste(self.col('accent') + (255,), (x, self.ctx.px(300), x + self.ctx.px(700), self.ctx.px(700)))\n"
        f"        return lay, [text.draw_text(lay, (x + self.ctx.px(60), self.ctx.px(400)), 'คำเน้น', self.ctx.px(160), self.col('{colour}') + (255,))]\n")
    tl = json.loads((ep / "timeline.json").read_text())
    tl["scenes"].insert(1, {"id": "s05", "beat": "mechanism", "template": "custom:Label", "duration": 2.0, "props": {}})
    (ep / "timeline.json").write_text(json.dumps(tl, ensure_ascii=False))
    rows = probe.look_at((ep, "s05"))["lint"]
    assert [r["rule"] for r in rows] == (["text_unreadable"] if lost else [])
    assert lint.unreadable(Image.new("RGB", (100, 100)), [lint.Box("out", "text", 10, -30, 90, -5)]) == []        # `off_frame` has said it


def test_contact_sheet_has_3_columns_per_scene():
    ctx = Ctx(W=1080, H=1920, fps=30, theme=THEMES["light_editorial"], band=400)
    tile = Image.new("RGB", (1080, 1920), "#336699")
    rows = [(f"s{i:02d}", "TitleHook 3.5s", [tile, tile, tile]) for i in range(1, 5)]
    (sheet,) = sheets.contact_sheets(rows, ctx)
    lay = sheets.sheet_layout(ctx)
    assert lay["columns_per_scene"] == 3
    assert sheet.width == lay["scenes_per_row"] * (3 * lay["tile"][0] + lay["gap"]) + lay["gap"]
    many = [(f"s{i:02d}", "x", [tile, tile, tile]) for i in range(1, lay["scenes_per_sheet"] + 2)]
    assert len(sheets.contact_sheets(many, ctx)) == 2


@pytest.mark.parametrize("size", [(1080, 1920), (1920, 1080)])
def test_the_storyboard_shows_each_scene_once_with_its_words_under_it(size):
    ctx = Ctx(W=size[0], H=size[1], fps=30, theme=THEMES["light_editorial"], band=400)
    red = Image.new("RGB", size, "#FF0000")
    long = "ส่วนหลุด 30 |[#a]เฉลี่ยบวก 1.15% |ดูดีกว่า |แต่ถ้าดูช่วงอื่น |ก็มีหลายช่วงที่ได้ดีเท่านี้ |" * 3
    rows = [(f"s{i:02d}", 4.0, long if i == 1 else "สั้นๆ", red) for i in range(1, 7)]
    (sheet,) = sheets.storyboard(rows, ctx)
    px = np.asarray(sheet).astype(int)
    is_red = (px[..., 0] > 250) & (px[..., 1] < 5)
    tw, th = sheets.board_layout(ctx)["tile"]
    assert is_red.sum() == 6 * tw * th                                                  # no words over any picture
    first = np.flatnonzero(is_red[:, sheets.board_layout(ctx)["gap"] + 5])
    under = px[first[0] + th:first[0] + th + 60]
    assert np.abs(under - px[0, 0]).max() > 100                                         # the words are there
    assert len(sheets.storyboard(rows * 4, ctx)) > 1


def test_storyboard_words_keep_their_spaces():
    """A subtitle break after a space is still a space; one inside a phrase is only a place to turn the line."""
    ctx = Ctx(W=1080, H=1920, fps=30, theme=THEMES["light_editorial"], band=400)
    size, lines = sheets.words("ใครๆ ก็บอกว่า |[#a]RSI เกิน 70|ให้ขาย", 2000)
    assert "".join(lines) == "ใครๆ ก็บอกว่า RSI เกิน 70ให้ขาย" and size == 22
    assert sheets.words("", 300)[1] == [] and sheets.storyboard([("s01", 3.0, "", Image.new("RGB", (1080, 1920)))], ctx)


def test_fixture_layout_is_lint_clean_in_both_formats():
    for fmt in ("T-Q1", "T-Q2"):
        tl = json.loads(json.dumps(TL))
        tl["episode"]["format"] = fmt
        if fmt == "T-Q2":
            scene(tl, "s02")["props"]["layout"] = "row"
        ctx = T.make_ctx(tl, FIXTURE, 1.0)
        for spec in tl["scenes"]:
            sc = scenes.build_scene(spec, ctx)
            for t in (0.0, sc.dur / 2, sc.dur - 1 / 30):
                assert lint.check(sc.boxes(t), ctx, spec["id"]) == [], (fmt, spec["id"], t)


def test_probe_also_counts_as_the_smoke_step(tmp_path):
    # probe renders the smoke video itself, so status must not ask for it again
    ep = voiced_mini(tmp_path, seconds=0.8)
    steps.approve(ep, 2, "ok"); steps.approve(ep, 3, "ok")
    assert probe.probe_main([str(ep), "--json"]) == 0
    assert manifest.current_output(ep, "smoke").name.count("smoke") == 1
    assert "render --mode full" in steps.next_step(ep)


def test_freeze_message_gives_the_time_inside_the_scene(tmp_path, monkeypatch):
    ep = mini(tmp_path)
    start = T.scene_starts(T.load(ep))["s06"]
    monkeypatch.setattr(probe, "freezes", lambda v: [{"start": start + 0.25, "duration": 4.0, "end": start + 4.25}])
    (msg,) = [f for f in probe.run(ep)["failures"] if "freeze" in f]
    assert "[s06]" in msg and "0.25s into the scene" in msg and "too little changes" in msg


@pytest.mark.parametrize("sid", IDS)
def test_every_template_passes_in_landscape(sid):                # review I8
    tl = json.loads(json.dumps(TL))
    tl["episode"]["format"] = "T-Q2"
    s = scene(tl, sid)
    if s["template"] == "FlowDiagram":
        s["props"]["layout"] = "row"
    ctx = T.make_ctx(tl, FIXTURE, 0.5)
    sc = scenes.build_scene(s, ctx)
    m, h = probe.motion(sc, ctx), probe.hero_control(sc, ctx)
    assert m["pass"] and h["pass"], (m, h)


def test_small_hero_is_reported_as_small(tmp_path, monkeypatch):
    ep = mini(tmp_path)
    monkeypatch.setattr(render, "MAX_WORKERS", 1)                         # worker processes would not see the patch
    monkeypatch.setattr(probe, "hero_control", lambda sc, ctx: {
        "t": 1.0, "box": [0, 0, 10, 10], "area_pct": 0.4, "mad": 69.0, "changed_pct": 52.0, "pass": False})
    fails = [f for f in probe.run(ep)["failures"] if "hero" in f]
    assert fails and all("0.4%" in f and "2%" in f and "too faint" not in f for f in fails)


def test_freeze_advice_fits_the_template(tmp_path, monkeypatch):
    ep = mini(tmp_path)
    monkeypatch.setattr(probe, "freezes", lambda v: [{"start": 0.0, "duration": 4.0}])
    (msg,) = [f for f in probe.run(ep)["failures"] if "freeze" in f]
    assert "TitleHook" in msg and "add a step" not in msg and "another scene" in msg


def owl_talking(tmp_path, question_at, look="lively"):
    """An opening of 9 s where the owl moves with the voice all the way through; the question comes at `question_at`."""
    ep = mini(tmp_path, wav_seconds=8.0, mutate=lambda tl: tl["episode"].update(look=look))
    wav.write_wav(ep / "audio_cache" / "s01.wav", speechy(8.0))
    tl = T.load(ep)
    spec = {"id": "s01", "template": "AskHook", "duration": 9.0, "props": {
        "lines": [{"text": "RSI เกิน 70 ให้ขาย", "tone": "risk", "at": 0.3}], "question": "จริงไหม?", "question_at": question_at, "picture": "art:owl-think"}}
    return scenes.build_scene(spec, T.make_ctx(tl, ep, 0.5))


def test_a_talking_owl_does_not_hide_that_nothing_new_comes(tmp_path):
    slow = probe.quiet(owl_talking(tmp_path / "a", 7.5))
    assert slow["duration"] > probe.QUIET_SECONDS and 0.3 <= slow["start"] <= 1.5
    assert probe.quiet(owl_talking(tmp_path / "b", 4.0))["duration"] < 5.1                      # 4.0 to 9.0: only the end is long
    assert probe.quiet(owl_talking(tmp_path / "c", 4.0, "calm")) is None                        # a picture that never moves is left to the freeze check


def test_probe_reports_a_long_wait_beside_the_owl(tmp_path, monkeypatch):
    ep = mini(tmp_path, mutate=lambda tl: (tl["episode"].update(look="lively"), scene(tl, "s06")["props"].update(picture="art:owl-ok")))
    monkeypatch.setattr(render, "MAX_WORKERS", 1)                         # worker processes would not see the patch
    monkeypatch.setattr(probe, "quiet", lambda sc: {"start": 1.0, "duration": 4.6} if sc.figures else None)
    result = probe.run(ep)
    (msg,) = [f for f in result["failures"] if "nothing new" in f]
    assert "[s06]" in msg and "4.6s" in msg and "1.0s" in msg and not result["pass"]


def test_scenes_probed_side_by_side_are_judged_as_one_by_one(tmp_path, monkeypatch):
    ep = mini(tmp_path, mutate=lambda tl: scene(tl, "s01").update(duration=9.0))           # a scene with something wrong in it
    together = probe.run(ep)
    monkeypatch.setattr(render, "MAX_WORKERS", 1)
    assert probe.run(ep) == together and together["failures"]


def test_edit_during_a_run_is_not_recorded(tmp_path, monkeypatch, capsys):      # review I7
    import cc
    ep = mini(tmp_path)
    real = probe.run
    def edited(e):
        r = real(e)
        tl = T.load(e)
        tl["scenes"][0]["props"]["headline"] = "แก้ระหว่างรัน"
        T.save(e, tl)
        return r
    monkeypatch.setattr(probe, "run", edited)
    assert cc.main(["probe", str(ep)]) == 1
    assert "changed while" in capsys.readouterr().out
    assert "probe" not in manifest.read(ep)["steps"]
