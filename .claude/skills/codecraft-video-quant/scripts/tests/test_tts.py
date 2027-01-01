import base64
import io
import json
import shutil
import subprocess
import wave
from pathlib import Path

import numpy as np
import pytest

from codecraft.episode import manifest, takes, timeline as T
from codecraft.validate import validate
from codecraft.voice import gemini, narration, wav
from codecraft.workflow import steps
from helpers import demo, edit, mini, scene, voiced_mini, write_wav


def set_voice(**kw):
    return lambda tl: tl["episode"]["voice"].update(kw)


def wav_bytes(seconds=1.0, freq=200.0, sr=24000):
    t = np.arange(int(seconds * sr)) / sr
    buf = io.BytesIO()
    with wave.open(buf, "wb") as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(sr)
        w.writeframes((np.sin(2 * np.pi * freq * t) * 9000).astype(np.int16).tobytes())
    return buf.getvalue()


def test_cache_key_changes_with_each_input():
    base = T.cache_key("สวัสดี", "Kore", 1.0, "m1")
    assert base == T.cache_key("สวัสดี", "Kore", 1.0, "m1") and len(base) == 64
    assert len({base, T.cache_key("สวัสดีครับ", "Kore", 1.0, "m1"), T.cache_key("สวัสดี", "Puck", 1.0, "m1"),
                T.cache_key("สวัสดี", "Kore", 1.1, "m1"), T.cache_key("สวัสดี", "Kore", 1.0, "m2")}) == 5


def test_stub_generates_every_scene_and_validates(tmp_path):
    ep = demo(tmp_path)
    assert narration.synthesize(ep) == ["s01", "s02", "s03", "s04", "s05", "s06"]
    assert validate(ep) == []
    assert narration.synthesize(ep) == []                                     # nothing changed: nothing regenerated


def test_editing_one_scene_regenerates_only_that_scene(tmp_path):
    ep = demo(tmp_path)
    narration.synthesize(ep)
    before = {p.name: p.stat().st_mtime_ns for p in (ep / "audio_cache").glob("s*.wav")}
    edit(ep, lambda tl: scene(tl, "s02").update(display_text=scene(tl, "s02")["display_text"] + " เสมอ"))
    assert narration.synthesize(ep) == ["s02"]
    after = {p.name: p.stat().st_mtime_ns for p in (ep / "audio_cache").glob("s*.wav")}
    assert [n for n in before if before[n] != after[n]] == ["s02.wav"]


def test_pronunciation_map_applies_to_tts_text_not_display_text(tmp_path):
    ep = demo(tmp_path)
    (ep.parent / "pronunciation_map.json").write_text(json.dumps({"Backtest": "แบ็คเทสต์"}, ensure_ascii=False))
    tl = T.load(ep)
    s = next(x for x in tl["scenes"] if "Backtest" in x["display_text"])
    spoken = T.tts_text_for(s, T.load_pronunciation(ep))
    assert "แบ็คเทสต์" in spoken and "Backtest" not in spoken
    narration.synthesize(ep)
    assert "Backtest" in scene(T.load(ep), s["id"])["display_text"]      # what is shown is untouched


def test_changing_pronunciation_map_entry_regenerates_only_affected_scenes(tmp_path):
    ep = demo(tmp_path)
    narration.synthesize(ep)
    affected = [s["id"] for s in T.load(ep)["scenes"] if "slippage" in s["display_text"]]
    assert affected and len(affected) < 6
    (ep.parent / "pronunciation_map.json").write_text(json.dumps({"slippage": "สลิปเพจ"}, ensure_ascii=False))
    assert [p.field for p in validate(ep)] == ["tts_hash"] * len(affected)   # Review Focus 2
    assert narration.synthesize(ep) == affected


def test_f0_of_120hz_tone_is_male_range(tmp_path):
    write_wav(tmp_path / "m.wav", 1.5, freq=120.0)
    f0 = wav.f0_median(tmp_path / "m.wav")
    assert abs(f0 - 120) < 3 and wav.F0_RANGE["male"][0] <= f0 <= wav.F0_RANGE["male"][1]


def test_f0_of_200hz_tone_is_female_range(tmp_path):
    write_wav(tmp_path / "f.wav", 1.5, freq=200.0)
    f0 = wav.f0_median(tmp_path / "f.wav")
    assert abs(f0 - 200) < 4 and wav.F0_RANGE["female"][0] <= f0 <= wav.F0_RANGE["female"][1]


def test_f0_of_silence_is_zero(tmp_path):
    write_wav(tmp_path / "s.wav", 1.0)
    assert wav.f0_median(tmp_path / "s.wav") == 0.0


def file_episode(tmp_path, freq=200.0, gender="female"):
    ep = demo(tmp_path, set_voice(backend="file", gender=gender))
    for i in range(1, 7):
        write_wav(ep / "vo_in" / f"s0{i}.wav", 1.2, sr=44100, freq=freq)
    return ep


def test_file_backend_copies_and_resamples_to_48k(tmp_path):
    ep = file_episode(tmp_path)
    assert len(narration.synthesize(ep)) == 6
    with wave.open(str(ep / "audio_cache" / "s01.wav")) as w:
        assert (w.getframerate(), w.getnchannels(), w.getsampwidth()) == (48000, 1, 2)
        assert abs(w.getnframes() / 48000 - 1.2) < 0.01
    assert {p.field for p in validate(ep)} == {"heard_at"} and narration.synthesize(ep) == []     # nobody has listened yet
    write_wav(ep / "vo_in" / "s03.wav", 2.0, sr=44100, freq=210.0)       # the narrator re-records one scene
    assert narration.synthesize(ep) == ["s03"]


def test_take_outside_gender_range_is_rejected(tmp_path):
    ep = file_episode(tmp_path, freq=120.0, gender="female")
    with pytest.raises(wav.TTSError) as e:
        narration.synthesize(ep)
    assert "s01" in str(e.value) and "120" in str(e.value) and "165" in str(e.value)
    assert not (ep / "audio_cache" / "s01.wav").exists()


def test_file_backend_missing_wav_names_scene(tmp_path):
    ep = file_episode(tmp_path)
    (ep / "vo_in" / "s04.wav").unlink()
    with pytest.raises(wav.TTSError) as e:
        narration.synthesize(ep)
    assert "s04" in str(e.value) and "vo_in/s04.wav" in str(e.value)


def test_the_silent_voice_never_replaces_a_real_one(tmp_path):
    """Going back to `stub` to try new words turned every finished scene into silence, the unedited ones too."""
    ep = file_episode(tmp_path)
    narration.synthesize(ep)
    real = (ep / "audio_cache" / "s02.wav").read_bytes()
    edit(ep, set_voice(backend="stub"))
    with pytest.raises(wav.TTSError) as e:
        narration.synthesize(ep)
    assert "s02" in str(e.value) and "--no-audio" in str(e.value) and (ep / "audio_cache" / "s02.wav").read_bytes() == real
    (ep / "audio_cache" / "s02.wav").rename(ep / "s02-kept.wav")              # a scene with no recording is still drafted
    assert narration.synthesize(ep, ["s02"]) == ["s02"]


def test_scenes_and_retakes_asked_for_together_are_both_done():
    """`--scenes s01 --retake s03` used to speak s01 only: the retake was dropped without a word."""
    assert narration._chosen("s01", "s03", ["s01", "s02", "s03"], "local") == (["s01", "s03"], ["s03"])
    assert narration._chosen(None, "s03", ["s01", "s03"], "local") == (["s03"], ["s03"])
    assert narration._chosen("s01", None, ["s01", "s03"], "local") == (["s01"], None)


def test_silent_takes_stay_out_of_git_and_real_ones_go_in(tmp_path):
    """Every scene's silence showed up as a new file to commit after a storyboard was drawn."""
    ep = demo(tmp_path)
    shutil.copy(Path(__file__).parents[5] / "videos" / ".gitignore", ep.parent / ".gitignore")
    git = lambda *a: subprocess.run(["git", "-C", str(tmp_path), *a], capture_output=True, text=True, check=True).stdout
    git("init", "-q")
    offered = lambda: {Path(p).name for p in git("status", "--porcelain", "-uall").replace("?? ", "").split() if "audio_cache" in p}
    narration.synthesize(ep)
    assert (ep / "audio_cache" / "s01.wav").is_file() and offered() == set()
    (ep / "vo_in").mkdir()
    write_wav(ep / "vo_in" / "s02.wav", 2.0, freq=200.0)
    edit(ep, set_voice(backend="file"))
    narration.synthesize(ep, ["s02"])
    assert offered() == {"s02.wav"}                                       # five are still silent


def test_a_run_that_stops_part_way_still_leaves_its_real_takes_to_be_kept(tmp_path):
    ep = demo(tmp_path)
    narration.synthesize(ep)
    (ep / "vo_in").mkdir()
    write_wav(ep / "vo_in" / "s01.wav", 2.0, freq=200.0)
    edit(ep, set_voice(backend="file"))
    with pytest.raises(wav.TTSError, match="s02"):                        # never recorded
        narration.synthesize(ep, ["s01", "s02"])
    ignored = (ep / "audio_cache" / ".gitignore").read_text(encoding="utf-8").splitlines()
    assert "s01.wav" not in ignored and "s02.wav" in ignored


def test_stub_backend_marks_manifest(tmp_path):
    ep = demo(tmp_path)
    narration.synthesize(ep)
    assert manifest.read(ep)["tts_backend"] == "stub"


def test_duration_is_frame_snapped(tmp_path):
    ep = demo(tmp_path)
    narration.synthesize(ep)
    for s in T.load(ep)["scenes"]:
        frames = s["duration"] * 30
        assert abs(frames - round(frames)) < 1e-6
        with wave.open(str(ep / "audio_cache" / f"{s['id']}.wav")) as w:
            voiced = w.getnframes() / w.getframerate()
        assert 0 <= s["duration"] - (T.LEAD_IN + voiced + T.HOLD) < 1 / 30 + 1e-6


class FakeResponse:
    def __init__(self, payload): self.payload = payload
    def read(self): return json.dumps(self.payload).encode()
    def __enter__(self): return self
    def __exit__(self, *a): return False


def fake_gemini(calls, freq=200.0):
    def urlopen(req, timeout=None):
        calls.append({"url": req.full_url, "headers": {k.lower(): v for k, v in req.header_items()},
                      "body": json.loads(req.data.decode())})
        audio = base64.b64encode(wav_bytes(1.0, freq)).decode()
        return FakeResponse({"steps": [{"type": "model_output", "content": [{"type": "audio", "data": audio}]}]})
    return urlopen


GEMINI = dict(backend="gemini", model="gemini-3.8-flash-tts", name="Kore", speed=1.0, gender="female")


def test_gemini_backend_request_shape(tmp_path, monkeypatch):
    ep = demo(tmp_path, set_voice(**GEMINI))
    calls = []
    monkeypatch.setenv("GEMINI_API_KEY", "test-key")
    monkeypatch.setattr(gemini.urllib.request, "urlopen", fake_gemini(calls))
    assert narration.synthesize(ep, only=["s01"], confirm_paid=True) == ["s01"]
    (call,) = calls
    assert call["url"] == "https://generativelanguage.googleapis.com/v1beta/interactions"
    assert call["headers"]["x-goog-api-key"] == "test-key"
    body = call["body"]
    assert body["model"] == "gemini-3.8-flash-tts"
    assert body["response_format"] == {"type": "audio"}
    assert body["generation_config"] == {"speech_config": [{"voice": "Kore"}]}
    item = body["input"][0]["content"][0]
    assert body["input"][0]["type"] == "user_input" and item["type"] == "text"
    assert item["text"] == T.tts_text_for(scene(T.load(ep), "s01"), {})
    with wave.open(str(ep / "audio_cache" / "s01.wav")) as w:
        assert w.getframerate() == 48000
    assert "test-key" not in (ep / "manifest.json").read_text() + (ep / "timeline.json").read_text()


def test_gemini_take_is_kept_so_reverting_text_costs_nothing(tmp_path, monkeypatch):
    ep = demo(tmp_path, set_voice(**GEMINI))
    calls = []
    monkeypatch.setenv("GEMINI_API_KEY", "test-key")
    monkeypatch.setattr(gemini.urllib.request, "urlopen", fake_gemini(calls))
    original = scene(T.load(ep), "s01")["display_text"]
    narration.synthesize(ep, only=["s01"], confirm_paid=True)
    edit(ep, lambda tl: scene(tl, "s01").update(display_text=original + " จริงไหม"))
    narration.synthesize(ep, only=["s01"], confirm_paid=True)
    edit(ep, lambda tl: scene(tl, "s01").update(display_text=original))
    assert narration.synthesize(ep, only=["s01"]) == ["s01"]                   # no --confirm-paid needed: no API call
    assert len(calls) == 2


def test_gemini_speed_becomes_a_style_annotation(tmp_path, monkeypatch):
    ep = demo(tmp_path, set_voice(**{**GEMINI, "speed": 1.15, "style": "calm"}))
    calls = []
    monkeypatch.setenv("GEMINI_API_KEY", "k")
    monkeypatch.setattr(gemini.urllib.request, "urlopen", fake_gemini(calls))
    narration.synthesize(ep, only=["s01"], confirm_paid=True)
    (ann,) = calls[0]["body"]["input"][0]["content"][0]["annotations"]
    assert ann["type"] == "speech_metadata" and "calm" in ann["style"] and "faster" in ann["style"]


def test_gemini_http_error_names_scene_and_status(tmp_path, monkeypatch):
    import urllib.error
    ep = demo(tmp_path, set_voice(**GEMINI))
    def boom(req, timeout=None):
        raise urllib.error.HTTPError(req.full_url, 400, "Bad Request", {}, io.BytesIO(b'{"error":"invalid_request"}'))
    monkeypatch.setenv("GEMINI_API_KEY", "k")
    monkeypatch.setattr(gemini.urllib.request, "urlopen", boom)
    with pytest.raises(wav.TTSError) as e:
        narration.synthesize(ep, only=["s01"], confirm_paid=True)
    assert "s01" in str(e.value) and "400" in str(e.value) and "invalid_request" in str(e.value)


def test_dry_run_shows_the_words_as_the_local_voice_gets_them(tmp_path, capsys):
    """"RSI 70" went to the voice as digits, and nothing showed it before the take was spoken."""
    ep = demo(tmp_path, lambda tl: (set_voice(backend="local")(tl), scene(tl, "s01").update(display_text="เกิน 70 ต้องขาย")))
    assert narration.tts_main([str(ep), "--dry-run", "--scenes", "s01"]) == 0
    assert "เกินเจ็ดสิบ" in capsys.readouterr().out


def test_dry_run_lists_scenes_and_char_count_without_calling_backend(tmp_path, monkeypatch, capsys):
    ep = demo(tmp_path, set_voice(**GEMINI))
    monkeypatch.setattr(gemini.urllib.request, "urlopen", lambda *a, **k: pytest.fail("backend called"))
    assert narration.tts_main([str(ep), "--dry-run"]) == 0
    out = capsys.readouterr().out
    total = sum(len(T.tts_text_for(s, {})) for s in T.load(ep)["scenes"])
    assert all(f"s0{i}" in out for i in range(1, 7)) and str(total) in out and "paid" in out.lower()
    assert not (ep / "audio_cache").exists()


def test_gemini_without_confirm_paid_exits_2(tmp_path, monkeypatch, capsys):
    ep = demo(tmp_path, set_voice(**GEMINI))
    monkeypatch.setenv("GEMINI_API_KEY", "k")
    monkeypatch.setattr(gemini.urllib.request, "urlopen", lambda *a, **k: pytest.fail("backend called"))
    assert narration.tts_main([str(ep)]) == 2
    out = capsys.readouterr().out
    assert "--confirm-paid" in out and "--dry-run" in out


def test_gemini_without_api_key_exits_2_with_instructions(tmp_path, monkeypatch, capsys):
    ep = demo(tmp_path, set_voice(**GEMINI))
    monkeypatch.delenv("GEMINI_API_KEY", raising=False)
    assert narration.tts_main([str(ep), "--confirm-paid"]) == 2
    out = capsys.readouterr().out
    assert "GEMINI_API_KEY" in out and "environment" in out and "chat" in out


def test_tts_main_stub_runs_and_reports(tmp_path, capsys):
    ep = demo(tmp_path)
    assert narration.tts_main([str(ep), "--json"]) == 0
    result = json.loads(capsys.readouterr().out)
    assert result["generated"] == ["s01", "s02", "s03", "s04", "s05", "s06"] and result["backend"] == "stub"
    assert result["duration"] == T.total_duration(T.load(ep))


def test_partly_replaced_stub_audio_still_counts_as_stub(tmp_path):
    ep = demo(tmp_path)
    narration.synthesize(ep)
    edit(ep, set_voice(backend="file"))
    for i in range(1, 7):
        write_wav(ep / "vo_in" / f"s0{i}.wav", 1.2, freq=200.0)
    assert narration.synthesize(ep, only=["s02"]) == ["s02"]
    assert manifest.read(ep)["tts_backend"] == "stub"                    # five scenes are still silent
    assert narration.synthesize(ep) == ["s01", "s03", "s04", "s05", "s06"]
    assert manifest.read(ep)["tts_backend"] == "file"


def _swap_ids(ep):
    """What happens when a scene is inserted or moved and the ids are renumbered."""
    tl = T.load(ep)
    a, b = tl["scenes"]
    a["id"], b["id"] = b["id"], a["id"]
    T.save(ep, tl)


def test_renumbered_scenes_never_keep_each_others_audio(tmp_path):
    ep = mini(tmp_path, audio=False)
    narration.synthesize(ep)
    _swap_ids(ep)
    hits = [p for p in validate(ep) if p.field == "audio"]
    assert len(hits) == 2 and "cc tts" in hits[0].message
    assert sorted(narration.synthesize(ep)) == ["s01", "s06"]
    assert validate(ep) == [] and takes.plan(ep) == []


def test_says_when_new_words_get_the_old_recording(tmp_path, capsys):
    ep = voiced_mini(tmp_path)
    tl = T.load(ep)
    tl["scenes"][0]["display_text"] = "ประโยคใหม่ ทั้งหมด"
    T.save(ep, tl)
    assert narration.tts_main([str(ep)]) == 0
    out = capsys.readouterr().out
    assert "vo_in/s01.wav" in out and "same recording" in out and "vo_in/s06.wav" not in out


def test_validate_sees_a_replaced_recording_and_a_new_backend(tmp_path):         # review I1
    ep = voiced_mini(tmp_path)
    assert validate(ep) == []
    write_wav(ep / "vo_in" / "s01.wav", 2.5, freq=205.0)
    assert [p.scene_id for p in validate(ep)] == ["s01"]
    steps.approve(ep, 2, "ok"), steps.approve(ep, 3, "ok")
    assert "cc tts" in steps.next_step(ep)
    edit(ep, lambda tl: tl["episode"]["voice"].update(backend="stub"))
    assert [p.scene_id for p in validate(ep)] == ["s01", "s06"]


def _gemini_ep(tmp_path, monkeypatch, calls, freq=200.0, **voice):
    monkeypatch.setenv("GEMINI_API_KEY", "k")
    monkeypatch.setattr(gemini.urllib.request, "urlopen", fake_gemini(calls, freq))
    return demo(tmp_path, set_voice(**{**GEMINI, **voice}))


def test_rejected_paid_take_is_kept_and_reused(tmp_path, monkeypatch):           # review I2
    calls = []
    ep = _gemini_ep(tmp_path, monkeypatch, calls, freq=120.0)
    with pytest.raises(wav.TTSError, match="retake"):
        narration.synthesize(ep, only=["s01"], confirm_paid=True)
    edit(ep, lambda tl: tl["episode"]["voice"].update(gender="male"))
    assert not takes.plan(ep, only=["s01"])[0]["paid"]
    assert narration.synthesize(ep, only=["s01"]) == ["s01"] and len(calls) == 1


def test_undecodable_paid_audio_is_kept(tmp_path, monkeypatch):
    ep = _gemini_ep(tmp_path, monkeypatch, [])
    payload = {"steps": [{"type": "model_output", "content": [
        {"type": "audio", "data": base64.b64encode(b"not audio").decode()}]}]}
    monkeypatch.setattr(gemini.urllib.request, "urlopen", lambda req, timeout=None: FakeResponse(payload))
    with pytest.raises(wav.TTSError, match="s01"):
        narration.synthesize(ep, only=["s01"], confirm_paid=True)
    assert [p.read_bytes() for p in (ep / "audio_cache" / "takes").glob("*.raw")] == [b"not audio"]


def test_retake_buys_a_new_take_only_with_consent_and_keeps_the_old(tmp_path, monkeypatch, capsys):
    calls = []
    ep = _gemini_ep(tmp_path, monkeypatch, calls)
    narration.synthesize(ep, only=["s01"], confirm_paid=True)
    assert narration.tts_main([str(ep), "--retake", "s01"]) == 2 and len(calls) == 1
    assert narration.tts_main([str(ep), "--retake", "s01", "--confirm-paid"]) == 0 and len(calls) == 2
    assert len(list((ep / "audio_cache" / "takes").glob("*.wav"))) == 2
    assert takes.plan(ep, only=["s01"]) == []


def test_voice_style_is_part_of_the_take(tmp_path, monkeypatch):
    ep = _gemini_ep(tmp_path, monkeypatch, [])
    narration.synthesize(ep, only=["s01"], confirm_paid=True)
    edit(ep, lambda tl: tl["episode"]["voice"].update(style="calm"))
    assert [j["id"] for j in takes.plan(ep, only=["s01"])] == ["s01"]


def test_tts_repairs_a_hand_edited_duration(tmp_path, capsys):                   # review I6
    ep = demo(tmp_path)
    narration.synthesize(ep)
    right = scene(T.load(ep), "s02")["duration"]
    edit(ep, lambda tl: scene(tl, "s02").update(duration=2.0, props={**scene(tl, "s02")["props"]}))
    assert narration.tts_main([str(ep)]) == 0
    assert scene(T.load(ep), "s02")["duration"] == right and validate(ep) == []


def test_longer_narration_with_a_cue_that_did_not_fit_the_old_length_is_accepted(tmp_path):
    ep = demo(tmp_path)
    narration.synthesize(ep)
    def longer(tl):
        s = scene(tl, "s01")
        s["display_text"] = " | ".join(["กำไรสวยมากในอดีต"] * 8)
        s["sfx"] = [{"at": f"end-{s['duration'] + 1.0:g}", "name": "tick"}]
    edit(ep, longer)
    assert narration.tts_main([str(ep)]) == 0 and validate(ep) == []


def test_a_new_take_forgets_what_was_heard_in_the_old_one(tmp_path):
    ep = voiced_mini(tmp_path)
    tl = T.load(ep)
    s = next(s for s in tl["scenes"] if s.get("display_text"))
    s["heard_at"], s["tts_text"] = {}, T.spoken_text(s["display_text"]) + " อีกนิด"
    T.save(ep, tl)
    narration.synthesize(ep)
    assert "heard_at" not in next(x for x in T.load(ep)["scenes"] if x["id"] == s["id"])


@pytest.mark.parametrize("speed", [1.0, 1.1])
def test_the_silent_voice_keeps_the_pace_of_the_real_one(tmp_path, speed):
    """When it was faster, a picture that stands still too long passed at the storyboard and failed after the user had said yes to it."""
    ep = demo(tmp_path)
    edit(ep, set_voice(speed=speed))
    narration.synthesize(ep, only=["s02"])
    said = T.tts_text_for(scene(T.load(ep), "s02"), T.load_pronunciation(ep))
    with wave.open(str(ep / "audio_cache" / "s02.wav")) as w:
        assert w.getnframes() / w.getframerate() == pytest.approx(len(said) / (13 * speed), abs=0.05)
