import json
import subprocess

import pytest

from codecraft import manifest, qc, render, sound, subs, timeline as T, tts
from helpers import mini, scene, voiced_mini


@pytest.fixture(scope="module")
def ready(tmp_path_factory):
    """A real full-size episode, rendered, mixed and subtitled."""
    ep = voiced_mini(tmp_path_factory.mktemp("qc"), seconds=1.2)
    mixed = sound.mix(ep, render.render_episode(ep, "full"))
    subs.write_ass(ep)
    return ep, subs.burn(ep, mixed)


def broken(ready, name, *args):
    ep, good = ready
    out = good.with_name(f"broken-{name}" + (".mov" if name == "alac" else ".mp4"))
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(good), *args, str(out)], check=True)
    return {p.field for p in qc.run(ep, out)}


FAST = ["-c:v", "libx264", "-preset", "ultrafast", "-c:a", "copy"]


def test_passes_on_demo(ready):
    assert qc.run(*ready) == []


def test_wrong_fps(ready):
    assert "fps" in broken(ready, "fps", "-r", "24", *FAST)


def test_wrong_size_and_profile(ready):
    fields = broken(ready, "size", "-vf", "scale=540:960", *FAST)
    assert {"size", "video"} <= fields                                    # ultrafast is not High profile


def test_alac_audio(ready):
    assert "audio" in broken(ready, "alac", "-c:v", "copy", "-c:a", "alac")


def test_no_audio(ready):
    assert "audio" in broken(ready, "mute", "-c:v", "copy", "-an")


def test_too_loud(ready):
    fields = broken(ready, "loud", "-c:v", "copy", "-af", "volume=8dB", "-c:a", "aac")
    assert {"loudness", "true_peak"} <= fields


def test_black_segment(ready):
    fields = broken(ready, "black", "-vf", "drawbox=color=black:t=fill:enable='between(t,1,1.5)'", *FAST)
    assert "black" in fields


def test_duration_mismatch(ready):
    assert "duration" in broken(ready, "short", "-t", "3", *FAST)


def test_frozen_segment(tmp_path):
    ep = mini(tmp_path, wav_seconds=2.9)                                  # two scenes of 3.95 s
    out = tmp_path / "frozen.mp4"
    subprocess.run(["ffmpeg", "-v", "error", "-f", "lavfi", "-i", "color=0xF8FAFC:s=270x480:r=30:d=7.9", *FAST[:4],
                    str(out)], check=True)
    hits = [p for p in qc.run(ep, out) if p.field == "freeze"]
    assert hits and hits[0].scene_id == "s01"


def test_dark_theme_is_not_mistaken_for_black(tmp_path):
    ep = mini(tmp_path, mutate=lambda tl: tl["episode"].update(theme="dark_blueprint"))
    assert "black" not in {p.field for p in qc.run(ep, render.render_episode(ep, "smoke"))}


def test_asr_check_skipped_with_notice_when_whisper_missing(ready, monkeypatch):
    monkeypatch.setattr(qc, "_load_whisper", lambda: None)
    report = qc.inspect(*ready)
    assert any("faster-whisper" in n for n in report["notices"]) and report["problems"] == []


def test_asr_lists_words_that_differ(ready, monkeypatch):
    ep, video = ready
    heard = {s["id"]: T.spoken_text(s["display_text"]) for s in T.load(ep)["scenes"]}
    first = T.load(ep)["scenes"][0]
    word = T.cue_parts(first["display_text"])[0]
    heard["s01"] = heard["s01"].replace(word, "คำอื่น")
    monkeypatch.setattr(qc, "_load_whisper", lambda: lambda wav: heard[wav.stem])
    report = qc.inspect(ep, video)
    assert report["problems"] == []                                       # a hint for the ear, not a failure
    assert any("s01" in n and word in n for n in report["notices"])
    assert not any("s06" in n for n in report["notices"])


def test_stub_audio_is_a_notice_not_a_loudness_failure(tmp_path):
    ep = mini(tmp_path, audio=False)
    tts.synthesize(ep)
    video = sound.mix(ep, render.render_episode(ep, "smoke"))
    report = qc.inspect(ep, video)
    assert any("stub" in n for n in report["notices"])
    assert "loudness" not in {p.field for p in report["problems"]}


def test_qc_main(ready, capsys):
    ep, good = ready
    assert qc.qc_main([str(ep)]) == 1                                     # nothing recorded yet
    assert "cc subs" in capsys.readouterr().out
    manifest.mark_step(ep, "subs", output=str(good.relative_to(ep)))
    assert qc.qc_main([str(ep)]) == 0
    assert "PASS" in capsys.readouterr().out
    assert manifest.current_output(ep, "qc") == good
    assert json.loads((ep / "build" / "qc.json").read_text())["pass"] is True
