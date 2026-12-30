import json
import subprocess

import numpy as np
import pytest

from codecraft.episode import manifest, timeline as T
from codecraft.validate import BACKENDS, validate
from codecraft.video import ffmpeg, render, sound, still, subs
from codecraft.voice import narration, wav
from helpers import demo, ffprobe, mini, scene, voiced_mini

SR = 48000


@pytest.mark.parametrize("name", ["click", "tick", "pop", "blip"])
def test_synth_sfx_is_short_clean_and_repeatable(name):
    a = sound.synth_sfx(name)
    assert np.array_equal(a, sound.synth_sfx(name))
    assert 0.01 <= len(a) / SR <= 0.3 and np.abs(a).max() <= 1.0
    assert abs(a[0]) < 0.05 and abs(a[-1]) < 0.01                         # no click from a hard edge


def test_unknown_sfx_lists_names():
    with pytest.raises(ValueError) as e:
        sound.synth_sfx("boom")
    assert "blip" in str(e.value)


@pytest.fixture(scope="module")
def mixed(tmp_path_factory):
    ep = voiced_mini(tmp_path_factory.mktemp("mix"))
    video = render.render_episode(ep, "smoke")
    return ep, video, sound.mix(ep, video)


def test_vo_starts_at_scene_start_plus_lead_in(mixed):
    ep, _, _ = mixed
    tl, track = T.load(ep), sound.build_vo_track(ep)
    assert len(track) == round(T.total_duration(tl) * SR)
    for sid, start in T.scene_starts(tl).items():
        seg = np.abs(track[round(start * SR):])
        first = np.flatnonzero(seg > 1e-3)[0] / SR
        assert first == pytest.approx(T.LEAD_IN, abs=1 / 30)


def test_sfx_is_12_to_15_db_below_vo(mixed):
    ep, _, _ = mixed
    vo, fx = sound.build_vo_track(ep), sound.build_sfx_track(ep)
    gap = sound.active_rms_db(vo) - sound.active_rms_db(fx)
    assert 12 <= gap <= 15


def test_sfx_lands_on_its_cue(mixed):
    ep, _, _ = mixed
    fx = np.abs(sound.build_sfx_track(ep))
    assert np.flatnonzero(fx > 1e-4)[0] / SR == pytest.approx(0.2, abs=0.01)


def test_output_audio_is_aac_48k(mixed):
    a = ffprobe(mixed[2], "stream=codec_name,sample_rate,channels", "a:0")
    assert (a["codec_name"], a["sample_rate"], a["channels"]) == ("aac", "48000", 2)


def test_integrated_loudness_is_minus_16_plus_minus_1(mixed):
    assert sound.measure(mixed[2])["lufs"] == pytest.approx(-16, abs=1)


def test_true_peak_at_most_minus_2_dbtp(mixed):
    assert sound.measure(mixed[2])["true_peak"] <= -2.0


def test_second_loudnorm_pass_reports_linear_true(mixed):
    ep, _, out = mixed
    r = sound.mix_report(out)
    assert r["linear"] is True and r["passes"] == 2
    assert r["lufs"] == pytest.approx(-16, abs=1) and r["true_peak"] <= -2.0


def test_hiss_above_6khz_in_silence_below_minus_50_dbfs(mixed):
    ep, _, out = mixed
    assert sound.silence_hiss_db(ep, out) < -50


def test_hiss_check_catches_a_noisy_recording(tmp_path):
    ep = voiced_mini(tmp_path)
    x = np.random.default_rng(0).standard_normal((round(T.total_duration(T.load(ep)) * SR), 2)) * 0.02
    noisy = tmp_path / "noisy.wav"
    sound.write_stereo(noisy, x)
    assert sound.silence_hiss_db(ep, noisy) > -50


def test_audio_and_video_durations_match_within_one_frame(mixed):
    ep, video, out = mixed
    a, v = ffprobe(out, "stream=duration", "a:0"), ffprobe(out, "stream=duration", "v:0")
    assert abs(float(a["duration"]) - float(v["duration"])) <= 1 / 30
    assert ffmpeg.frame_count(out) == ffmpeg.frame_count(video)


def test_sources_json_marks_numpy_synth(mixed):
    rows = json.loads((mixed[0] / "sources.json").read_text(encoding="utf-8"))
    fx = [r for r in rows if r["kind"] == "sfx"]
    assert fx and all(r["source"] == "numpy_synth" and r["license"] for r in fx)
    assert [r["source"] for r in rows if r["kind"] == "voice"] == ["file"]


def test_command_lines_contain_no_banned_filters(tmp_path, monkeypatch):
    ep = voiced_mini(tmp_path, seconds=1.5)
    video = render.render_episode(ep, "smoke")
    seen, real = [], subprocess.Popen
    class Spy(real):
        def __init__(self, args, *a, **k):
            seen.append(" ".join(map(str, args)))
            super().__init__(args, *a, **k)
    monkeypatch.setattr(subprocess, "Popen", Spy)
    sound.mix(ep, video)
    assert any("loudnorm" in c for c in seen)
    for banned in ("silenceremove", "areverse", "-shortest", "adelay", "alac"):
        assert not any(banned in c for c in seen), banned


def test_mix_is_reused_and_never_overwritten(mixed):
    ep, video, out = mixed
    before = out.stat().st_mtime_ns
    assert sound.mix(ep, video) == out and out.stat().st_mtime_ns == before


def test_silent_stub_episode_still_mixes(tmp_path):
    ep = mini(tmp_path, audio=False)
    narration.synthesize(ep)
    out = sound.mix(ep, render.render_episode(ep, "smoke"))
    assert sound.mix_report(out)["normalized"] is False                   # clicks alone are not pushed to -16 LUFS
    assert sound.measure(out)["true_peak"] <= -2.0


def with_bgm(**kw):
    bgm = {"file": "bgm/track.wav", "license": "cc0", "source": "https://example.org/track", **kw}
    return lambda tl: tl["episode"].update(bgm={k: v for k, v in bgm.items() if v is not None})


def test_bgm_sits_under_the_voice_and_dips_on_the_rule(tmp_path):
    ep = voiced_mini(tmp_path, mutate=lambda tl: (with_bgm()(tl), scene(tl, "s06").update(beat="rule")))
    (ep / "bgm").mkdir()
    t = np.arange(SR * 2) / SR                                            # shorter than the episode: must loop
    wav.write_wav(ep / "bgm" / "track.wav", 0.5 * np.sin(2 * np.pi * 330 * t))
    assert validate(ep) == []
    tl, bgm = T.load(ep), sound.build_bgm_track(ep)
    assert len(bgm) == round(T.total_duration(tl) * SR)
    s06 = round(T.scene_starts(tl)["s06"] * SR)
    db = lambda x: 20 * np.log10(np.sqrt((x ** 2).mean()))
    normal, dipped = db(bgm[int(1.5 * SR):int(2.5 * SR)]), db(bgm[s06 + SR:s06 + 2 * SR])
    assert sound.active_rms_db(sound.build_vo_track(ep)) - normal >= 15
    assert 4 <= normal - dipped <= 8
    sound.mix(ep, render.render_episode(ep, "smoke"))
    row = next(r for r in json.loads((ep / "sources.json").read_text()) if r["kind"] == "bgm")
    assert row["license"] == "cc0" and row["source"].startswith("https://")


@pytest.mark.parametrize("change,word", [(dict(license="all-rights"), "cc0"), (dict(source=None), "source"),
                                         (dict(license="cc-by"), "attribution"), (dict(file="bgm/none.mp3"), "none.mp3")])
def test_bgm_without_a_usable_licence_is_rejected(tmp_path, change, word):
    ep = demo(tmp_path, with_bgm(**change))
    (ep / "bgm").mkdir()
    wav.write_wav(ep / "bgm" / "track.wav", np.zeros(SR))
    hits = [p for p in validate(ep, require_audio=False) if p.field.startswith("bgm")]
    assert hits and word in hits[0].message


def test_limiter_holds_the_ceiling_without_touching_quiet_parts():
    x = np.concatenate([np.full(SR, 0.1), [0.9], np.full(SR, 0.1)])
    y = sound.limit(x, 0.5)
    assert np.abs(y).max() <= 0.5 + 1e-9
    assert np.allclose(y[:SR // 2], 0.1) and np.allclose(y[-SR // 2:], 0.1)


def test_mix_main_needs_a_current_full_render(tmp_path, capsys):
    ep = voiced_mini(tmp_path, seconds=1.0)
    assert sound.mix_main([str(ep)]) == 1
    assert "render --mode full" in capsys.readouterr().out


def test_cli_chain_mix_then_subs(tmp_path, monkeypatch, capsys):
    ep = voiced_mini(tmp_path, seconds=1.0)
    monkeypatch.setitem(render.MODES["full"], "scale", 0.5)               # same path as delivery, faster
    monkeypatch.setattr(render, "MAX_WORKERS", 1)                         # worker processes would not see the patch
    manifest.mark_step(ep, "probe"); manifest.mark_step(ep, "smoke")
    assert render.render_main([str(ep), "--mode", "full"]) == 0
    assert sound.mix_main([str(ep), "--json"]) == 0
    assert subs.subs_main([str(ep)]) == 0
    steps = manifest.read(ep)["steps"]
    assert steps["mix"]["lufs"] == pytest.approx(-16, abs=1) and steps["subs"]["output"].endswith(".mp4")


def test_smoke_preview_of_mix_and_subs_is_not_recorded(tmp_path):
    ep = voiced_mini(tmp_path, seconds=1.0)
    assert sound.mix_main([str(ep), "--mode", "smoke"]) == 0
    assert subs.subs_main([str(ep), "--mode", "smoke"]) == 0
    assert manifest.read(ep)["steps"] == {}
    assert still.latest_video(ep).name.count("smoke") == 1


def test_noisy_recording_fails_the_mix(tmp_path):                # review I4: the pauses between scenes are digital silence
    ep = voiced_mini(tmp_path, noise=0.02)
    with pytest.raises(sound.SoundError, match="hiss"):
        sound.mix(ep, render.render_episode(ep, "smoke"))


def test_every_kind_of_voice_has_a_line_in_the_sources(tmp_path):
    for backend in BACKENDS:
        ep = mini(tmp_path / backend, mutate=lambda tl: tl["episode"]["voice"].update(backend=backend, name=""))
        row = json.loads(sound.write_sources(ep).read_text(encoding="utf-8"))[0]
        assert row["kind"] == "voice" and row["source"] == backend and row["license"]
