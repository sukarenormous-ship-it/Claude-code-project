import os
import shutil

import pytest
from PIL import Image

from codecraft.episode import fingerprint, manifest, timeline as T
from codecraft.paths import CODE_DIR
from codecraft.video import render, still
from codecraft.workflow import steps
from helpers import demo, edit, ffprobe, mini, scene, voiced_mini


def scene_files(ep, mode="smoke"):
    return sorted((ep / "build" / "scenes" / mode).glob("*.mp4"))


def test_smoke_output_stream_properties(tmp_path):
    ep = mini(tmp_path)
    out = render.render_episode(ep, "smoke")
    v = ffprobe(out, "stream=r_frame_rate,pix_fmt,width,height:format=duration")
    assert v["r_frame_rate"] == "30/1" and v["pix_fmt"] == "yuv420p"
    assert (v["width"], v["height"]) == (540, 960)
    assert abs(float(v["duration"]) - T.total_duration(T.load(ep))) <= 1 / 30


def test_full_output_is_high_profile_bt709(tmp_path):
    ep = mini(tmp_path, mutate=lambda tl: tl.update(scenes=tl["scenes"][-1:]))
    manifest.mark_step(ep, "probe")
    out = render.render_episode(ep, "full")
    v = ffprobe(out, "stream=profile,color_space,width,height,pix_fmt")
    assert v["profile"] == "High" and v["color_space"] == "bt709"
    assert (v["width"], v["height"], v["pix_fmt"]) == (1080, 1920, "yuv420p")


def test_second_run_reuses_scene_files(tmp_path):
    ep = mini(tmp_path)
    out1 = render.render_episode(ep, "smoke")
    before = {p: p.stat().st_mtime_ns for p in scene_files(ep)}
    out2 = render.render_episode(ep, "smoke")
    assert out1 == out2 and len(before) == 2
    assert {p: p.stat().st_mtime_ns for p in scene_files(ep)} == before


def test_changing_one_scene_rerenders_only_it(tmp_path):
    ep = mini(tmp_path)
    out1 = render.render_episode(ep, "smoke")
    before = {p: p.stat().st_mtime_ns for p in scene_files(ep)}
    edit(ep, lambda tl: scene(tl, "s06")["props"].update(cta="ติดตามตอนหน้า"))
    out2 = render.render_episode(ep, "smoke")
    after = scene_files(ep)
    assert len(after) == 3                                             # the old s06 file is kept, not replaced
    assert all(p.stat().st_mtime_ns == m for p, m in before.items())
    assert out2 != out1 and out1.is_file()                             # never overwrites an earlier output


def test_partial_file_is_not_reused(tmp_path):                         # Review Focus 3
    ep = mini(tmp_path)
    tl = T.load(ep)
    ctx = T.make_ctx(tl, ep, 0.5)
    target = render.scene_path(ep, tl["scenes"][0], ctx, "smoke")
    target.parent.mkdir(parents=True)
    target.write_bytes(b"")                                            # an interrupted run left an empty file
    target.with_name(target.name + ".part").write_bytes(b"junk")
    out = render.render_episode(ep, "smoke")
    assert target.stat().st_size > 1000
    assert int(ffprobe(target, "stream=nb_frames")["nb_frames"]) == round(tl["scenes"][0]["duration"] * 30)
    assert abs(float(ffprobe(out, "format=duration")["duration"]) - T.total_duration(tl)) <= 1 / 30


def test_truncated_scene_file_is_rerendered(tmp_path):
    ep = mini(tmp_path)
    render.render_episode(ep, "smoke")
    victim = scene_files(ep)[0]
    victim.write_bytes(victim.read_bytes()[:200])
    render.render_episode(ep, "smoke")
    assert victim.stat().st_size > 1000


def test_full_refuses_without_matching_probe(tmp_path, capsys):
    ep = mini(tmp_path)
    assert render.render_main([str(ep), "--mode", "full"]) == 1
    assert "cc probe" in capsys.readouterr().out
    manifest.mark_step(ep, "probe")
    edit(ep, lambda tl: scene(tl, "s06")["props"].update(cta="เปลี่ยนหลัง probe"))
    assert render.render_main([str(ep), "--mode", "full"]) == 1         # probe no longer matches the timeline
    assert not (ep / "build" / "scenes" / "full").exists()


def test_render_refuses_invalid_timeline(tmp_path, capsys):
    ep = mini(tmp_path, mutate=lambda tl: scene(tl, "s06")["props"].pop("rule"))
    assert render.render_main([str(ep), "--mode", "smoke"]) == 1
    assert "s06" in capsys.readouterr().out


def test_smoke_main_records_step_and_no_audio_preview_does_not(tmp_path):
    ep = mini(tmp_path, audio=False)
    assert render.render_main([str(ep), "--mode", "smoke"]) == 1         # no audio yet
    assert render.render_main([str(ep), "--mode", "smoke", "--no-audio"]) == 0
    assert "smoke" not in manifest.read(ep)["steps"]
    ep2 = mini(tmp_path / "b")
    assert render.render_main([str(ep2), "--mode", "smoke", "--json"]) == 0
    assert manifest.read(ep2)["steps"]["smoke"]["output"].endswith(".mp4")


def test_scenes_option_renders_only_those(tmp_path):
    ep = mini(tmp_path)
    assert render.render_main([str(ep), "--mode", "smoke", "--scenes", "s06"]) == 0
    assert len(scene_files(ep)) == 1 and "smoke" not in manifest.read(ep)["steps"]
    assert render.render_main([str(ep), "--mode", "smoke", "--scenes", "s99"]) == 2


def test_still_at_episode_time_maps_to_right_scene(tmp_path):
    ep = demo(tmp_path)
    a = still.still(ep, at=12.4)                # s01 3.5 + s02 7.0 = 10.5, so 12.4 is s03 at t=1.9
    b = still.still(ep, scene_id="s03", t=1.9)
    assert Image.open(a).tobytes() == Image.open(b).tobytes()
    assert Image.open(a).size == (1080, 1920)
    assert still.still_main([str(ep), "--at", "12.4"]) == 0
    assert still.still_main([str(ep), "--scene", "s03"]) == 2           # --scene needs --t
    assert still.still_main([str(ep), "--scene", "nope", "--t", "1"]) == 2


def test_fingerprint_changes_with_timeline_data_and_custom_code(tmp_path):
    ep = demo(tmp_path)
    f0 = fingerprint.compute(ep)
    assert fingerprint.compute(ep) == f0
    (ep / "timeline.json").write_text((ep / "timeline.json").read_text(encoding="utf-8") + "\n", encoding="utf-8")
    assert fingerprint.compute(ep) == f0                                # whitespace is not a change
    (ep / "data" / "equity.csv").write_text("date,equity\n1,100\n2,101\n")
    f1 = fingerprint.compute(ep)
    assert f1 != f0
    (ep / "custom_scenes.py").write_text("x = 1\n")
    assert fingerprint.compute(ep) != f1


@pytest.mark.parametrize("name,draws", [("scenes/title_hook.py", True), ("drawing/draw.py", True), ("episode/timeline.py", True), ("video/ffmpeg.py", True),
                                        ("workflow/shelf.py", False), ("facts/rules.py", False), ("voice/trim.py", False), ("video/qc.py", False), ("validate.py", False)])
def test_only_code_that_draws_makes_a_finished_scene_out_of_date(tmp_path, monkeypatch, name, draws):
    """A better check or a new word in `cc status` used to cost a new render of every scene of every episode."""
    ep, code = demo(tmp_path), shutil.copytree(CODE_DIR, tmp_path / "code", ignore=shutil.ignore_patterns("__pycache__"))
    monkeypatch.setattr(fingerprint, "CODE_DIR", code)
    scene_code, everything = fingerprint.visual_hash(ep), fingerprint.compute(ep)
    (code / name).write_text((code / name).read_text(encoding="utf-8") + "\n# changed\n", encoding="utf-8")
    assert (fingerprint.visual_hash(ep) != scene_code) is draws
    assert fingerprint.compute(ep) != everything                       # the checks themselves are always run again


def test_status_reports_stale_steps(tmp_path):
    ep = voiced_mini(tmp_path, seconds=0.8)
    steps.approve(ep, 2, "ok"); steps.approve(ep, 3, "ok")
    manifest.mark_step(ep, "probe")
    assert "render --mode smoke" in steps.next_step(ep)
    edit(ep, lambda tl: scene(tl, "s06")["props"].update(cta="แก้ทีหลัง"))
    assert "cc probe" in steps.next_step(ep)                         # the timeline changed since the probe


def test_still_accepts_the_time_format_of_the_review_page(tmp_path, capsys):
    ep = mini(tmp_path)
    assert still.still_main([str(ep), "--at", "00:00.8"]) == 0
    assert "s01-t000800" in capsys.readouterr().out


def test_a_worker_that_dies_stops_the_command_instead_of_waiting_for_it_forever():
    with pytest.raises(render.RenderError, match="memory"):
        render.in_parallel(os._exit, [1, 1])


def test_two_renders_at_once_do_not_share_a_part_file(tmp_path, monkeypatch):
    ep, parts = mini(tmp_path), []
    monkeypatch.setattr(render, "run_ffmpeg", lambda args, feed=None: parts.append(args[-1]))
    monkeypatch.setattr(render, "frame_count", lambda p: 10 ** 6)
    tl = T.load(ep)
    ctx = T.make_ctx(tl, ep, 0.5)
    monkeypatch.setattr(render, "n_frames", lambda s, f: 10 ** 6)
    monkeypatch.setattr(render, "publish", lambda a, b: None)
    for pid in (11, 22):
        monkeypatch.setattr(render.os, "getpid", lambda pid=pid: pid)
        render._encode_scene(tl["scenes"][0], ctx, "smoke", render.scene_path(ep, tl["scenes"][0], ctx, "smoke"))
    assert parts[0] != parts[1]
