"""The local voice: what is sent to be spoken, what was heard back, and where each marker really is."""
import json
import re
import sys
import threading
from pathlib import Path

import numpy as np
import pytest

from codecraft.episode import subtitle_cues, timeline as T
from codecraft.validate import validate
from codecraft.voice import local, narration, transcript, wav
from helpers import mini, scene, speechy

REAL = json.loads((Path(__file__).parent / "fixtures" / "heard-rsi.json").read_text(encoding="utf-8"))


# ---- what is heard, on real takes of the RSI Short ----

@pytest.mark.parametrize("sid", ["s02", "s04", "s05", "s06"])
def test_markers_land_where_the_words_are_spoken(sid):
    r = REAL[sid]
    got = transcript.match(r["display_text"], r["words"])
    assert got["coverage"] >= 0.95
    assert {k: got["times"][k] for k in r["by_hand"]} == pytest.approx(r["by_hand"], abs=0.2)


def test_every_subtitle_break_gets_a_time_too():
    r = REAL["s04"]
    times = transcript.match(r["display_text"], r["words"])["times"]
    assert set(times) == set(T.anchors(r["display_text"])) and any(k[0] == "|" for k in times)
    in_order = [times[k] for k in T.anchors(r["display_text"])]
    assert in_order == sorted(in_order)


def test_a_misread_english_word_is_named():
    assert transcript.match(REAL["s02"]["display_text"], REAL["s02"]["words"])["misread"] == []
    r = REAL["s02-misread"]
    assert transcript.match(r["display_text"], r["words"])["misread"] == ["overbought"]


def test_a_skipped_sentence_leaves_its_marker_without_a_time():
    r = REAL["s04"]
    ends = np.cumsum([len(w[0]) for w in r["words"]])
    said = "".join(w[0] for w in r["words"])
    k, n = (int(np.searchsorted(ends, said.index(p), "right")) for p in ("ช่วงทั่ว", "แทบ"))
    got = transcript.match(r["display_text"], r["words"][:k] + r["words"][n:])
    assert "b" not in got["times"] and {"a", "v", "cut"} <= set(got["times"])
    assert got["coverage"] < 0.9


def test_nothing_heard():
    got = transcript.match("แต่ [#a]ราคา", [])
    assert got == {"times": {}, "coverage": 0.0, "misread": [], "dropped": []}


@pytest.mark.parametrize("script,heard,dropped", [      # the first two are from finished clips: 97% of the letters were heard, so they passed
    ("ใครๆ ก็บอกว่า RSI เกิน 70 ให้ขาย", "ใครๆ ก็บอกว่า RSI 70 ให้ขาย", ["เกิน"]),
    ("แต่ไม่ได้แปลว่า golden cross ใช้ไม่ได้นะครับ", "แต่ไม่แปลว่า golden cross ใช้ไม่ได้นะครับ", ["ได้"]),
    ("แบบนี้ยังไม่ผ่านเกณฑ์", "แบบนี้ยังผ่านเกณฑ์", ["ไม่"]),
    ("หุ้น ทองคำ และ Bitcoin รวม 8 ตัว", "หุ้น ทองคำ และ บิตคอย รวม 8 ตัว", []),        # an English word written in Thai letters
    ("แค่บังเอิญก็ได้ เฉลี่ยบวก 1.17%", "แค่บางเอินก็ได้ เฉลี่ยบวก 1.17%", []),             # spelt as it sounds
    ("มันเป็นเลข 0 ถึง 100", "มันเป็นเลข 0-100", []),              # the listener writes a range with a dash
])
def test_a_word_that_was_not_said_is_named(script, heard, dropped):
    words = [[w, i * 0.3, i * 0.3 + 0.3] for i, w in enumerate(re.findall(r"\S+\s*", heard))]
    got = transcript.match(script, words)["dropped"]
    assert len(got) == len(dropped) and all(f"[{d}]" in g for g, d in zip(got, dropped)), got


def test_a_range_heard_as_a_dash_is_not_a_lost_word():
    """Seen on a real take: the listener wrote "0 ถึง 100" as three words, " 0", "-", "100", and the scene was spoken twice more."""
    words = [["มันเป็นเลข", 0.0, 1.0], [" 0", 1.0, 1.2], ["-", 1.2, 1.4], ["100", 1.4, 1.8], [" ดูย้อนไป", 1.8, 2.5]]
    got = transcript.match("มันเป็นเลข 0 ถึง 100 |ดูย้อนไป", words)
    assert got["dropped"] == [] and got["coverage"] == 1.0 and list(got["times"].values()) == [pytest.approx(1.8, abs=0.1)]


# ---- what is sent to be spoken ----

@pytest.mark.parametrize("written,said", [
    ("เกิน 70 เฉลี่ย 0.78%", "เกินเจ็ดสิบ เฉลี่ยศูนย์จุดเจ็ดแปดเปอร์เซ็นต์"),
    ("สุ่ม 100 รอบ", "สุ่มหนึ่งร้อยรอบ"),
    ("แต่ใน 100 คนที่ไม่ดู RSI ก็มีประมาณ 17 คน", "แต่ในหนึ่งร้อยคนที่ไม่ดู RSI ก็มีประมาณสิบเจ็ดคน"),       # a pause before คน sounded read out
    ("มีเช็ค 10 ใบ ถามกลับ 3 ข้อ ได้ 5 ล้านบาท", "มีเช็คสิบใบ ถามกลับสามข้อ ได้ห้าล้านบาท"),
    ("ขึ้น 25 จาก 28 ครั้ง ผ่าน 3 ใน 80 แบบ", "ขึ้นยี่สิบห้าจากยี่สิบแปดครั้ง ผ่านสามในแปดสิบแบบ"),
    ("หลังหลุด 30 แล้วซื้อ", "หลังหลุดสามสิบ แล้วซื้อ"),                      # not something counted: the breath stays
    ("S&P 500 ตั้งแต่ปี 1970", "S&P 500 ตั้งแต่ปีหนึ่งพันเก้าร้อยเจ็ดสิบ"),      # digits came out "เจ็ดสุบ"; a name stays
    ("RSI 70 ถึง 30 แล้วดูเส้น MA 200", "RSI เจ็ดสิบถึงสามสิบ แล้วดูเส้น MA สองร้อย"),     # only a name with & keeps its digits: "RSI 70" was left for the voice to guess
    ("ปี 2008 ลงแรง", "ปีสองพันแปด ลงแรง"),
    ("เลข 0 ถึง 100 เห็น 70 ปุ๊บต้องขาย", "เลขศูนย์ถึงหนึ่งร้อย เห็นเจ็ดสิบปุ๊บต้องขาย"),       # said in one breath
])
def test_numbers_are_spelled_out_for_the_voice(written, said):
    assert transcript.spoken(written) == said


# ---- cc tts with the local voice; the two model calls are replaced ----

@pytest.fixture
def studio(tmp_path, monkeypatch):
    """An episode on the local voice. `script[sid]` lists what each take sounds like: a pitch, and the words heard."""
    ep = mini(tmp_path, audio=False, mutate=lambda tl: tl["episode"]["voice"].update(backend="local", gender="male"))
    calls = {"said": [], "script": {}}

    def speak(jobs):
        for j in jobs:
            calls["said"].append((Path(j["out"]).name, j["text"]))
            takes = calls["script"].get(j["id"], [{}])
            n = sum(1 for name, _ in calls["said"] if name.startswith(j["key"][:12]))
            j["take"] = takes[min(n, len(takes)) - 1]
            wav.write_wav(Path(j["out"]), speechy(2.5, f0=j["take"].get("f0", 120.0)))
            calls[Path(j["out"]).name] = (j["id"], j["take"])

    def listen(wavs):
        out = {}
        for w in wavs:
            sid, take = calls.get(Path(w).name) or (Path(w).stem, {})
            text = take.get("heard", T.strip_markers(scene(T.load(ep), sid)["display_text"]).replace("|", ""))
            step = 2.4 / len(text)
            out[str(w)] = [[c, round(i * step, 3), round((i + 1) * step, 3)] for i, c in enumerate(text)]
        return out
    monkeypatch.setattr(local, "speak", speak)
    monkeypatch.setattr(local, "listen", listen)
    monkeypatch.setattr(local, "ready", lambda: True)
    return ep, calls


def test_local_voice_speaks_listens_and_times_the_markers(studio):
    ep, calls = studio
    assert narration.synthesize(ep) == ["s01", "s06"]
    tl = T.load(ep)
    for s in tl["scenes"]:
        assert set(s["heard_at"]) == set(T.anchors(s["display_text"]))
    assert validate(ep) == []
    assert narration.synthesize(ep) == [] and len(calls["said"]) == 2         # nothing changed: nothing is spoken again


def test_a_new_speaker_says_every_scene_again(studio, tmp_path, monkeypatch):
    """Otherwise a clip keeps the old speaker in every scene whose words did not change."""
    ep, calls = studio
    monkeypatch.setattr(T, "VOICES_DIR", tmp_path / "voices")
    (tmp_path / "voices").mkdir()
    (tmp_path / "voices" / "male.wav").write_bytes(b"one speaker")
    narration.synthesize(ep)
    (tmp_path / "voices" / "male.wav").write_bytes(b"another speaker")
    assert narration.synthesize(ep) == ["s01", "s06"] and len(calls["said"]) == 4


def test_a_bad_take_is_spoken_again_and_the_good_one_kept(studio):
    ep, calls = studio
    calls["script"]["s01"] = [{"f0": 230.0}, {"heard": "คนละเรื่องกันเลย"}, {}]
    narration.synthesize(ep)
    assert [n.split("-")[-1] for n, _ in calls["said"] if calls[n][0] == "s01"] == ["1.wav", "2.wav", "3.wav"]
    assert wav.f0_median(ep / "audio_cache" / "s01.wav") == pytest.approx(120, abs=5)
    assert validate(ep) == []


def test_three_bad_takes_name_the_scene_and_keep_the_others(studio):
    ep, calls = studio
    calls["script"]["s01"] = [{"heard": "คนละเรื่องกันเลย"}]
    with pytest.raises(wav.TTSError, match="s01.*3 takes"):
        narration.synthesize(ep)
    assert not (ep / "audio_cache" / "s01.wav").exists() and (ep / "audio_cache" / "s06.wav").exists()


def test_an_interrupted_run_does_not_speak_finished_takes_again(studio):
    ep, calls = studio
    narration.synthesize(ep)
    (ep / "audio_cache" / "s01.wav").unlink()
    assert narration.synthesize(ep) == ["s01"] and len(calls["said"]) == 2


def test_retake_speaks_a_new_take(studio):
    ep, calls = studio
    narration.synthesize(ep)
    narration.synthesize(ep, only=["s01"], retake=["s01"])
    assert [n.split("-")[-1] for n, _ in calls["said"] if calls[n][0] == "s01"] == ["1.wav", "2.wav"]


def test_missing_local_voice_says_how_to_get_it(studio, monkeypatch):
    ep, _ = studio
    monkeypatch.setattr(local, "ready", lambda: False)
    with pytest.raises(narration.NeedsApproval, match="cc voice setup"):
        narration.synthesize(ep)


# ---- a recorded voice, and the gate ----

def recorded(tmp_path):
    ep = mini(tmp_path, audio=False, mutate=lambda tl: tl["episode"]["voice"].update(backend="file", gender="male"))
    (ep / "vo_in").mkdir()
    for sid in ("s01", "s06"):
        wav.write_wav(ep / "vo_in" / f"{sid}.wav", speechy(2.5, f0=120.0))
    return ep


def test_a_marker_that_was_not_heard_stops_the_deliverable(tmp_path):
    ep = recorded(tmp_path)
    tl = T.load(ep)
    scene(tl, "s01")["display_text"] = "[#now]" + scene(tl, "s01")["display_text"]
    T.save(ep, tl)
    narration.synthesize(ep)                                                  # no listening tools on this machine
    why = [p for p in validate(ep) if p.field == "heard_at"]
    assert [p.scene_id for p in why] == ["s01"] and "now" in why[0].message
    assert not [p for p in validate(ep, require_audio=False) if p.field == "heard_at"]      # a draft may guess
    tl = T.load(ep)
    scene(tl, "s01")["heard_at"] = {"now": 0.2}                         # by hand, by ear
    T.save(ep, tl)
    assert validate(ep) == []


def test_a_silent_stub_needs_no_heard_times(tmp_path):
    ep = mini(tmp_path)
    tl = T.load(ep)
    scene(tl, "s01")["display_text"] = "[#now]" + scene(tl, "s01")["display_text"]
    T.save(ep, tl)
    narration.synthesize(ep)
    assert validate(ep) == []


def test_a_marker_added_later_is_timed_without_listening_again(studio, monkeypatch):
    ep, calls = studio
    narration.synthesize(ep)
    tl = T.load(ep)
    s = scene(tl, "s01")
    first = T.cue_parts(s["display_text"])[1]
    s["display_text"] = s["display_text"].replace(first, "[#new]" + first, 1)
    T.save(ep, tl)
    monkeypatch.setattr(local, "listen", lambda wavs: pytest.fail("listened again"))
    assert narration.synthesize(ep) == []
    assert "new" in scene(T.load(ep), "s01")["heard_at"] and len(calls["said"]) == 2


def test_a_marker_that_moves_gets_the_time_of_its_new_word(studio):
    """It kept the time of the old word without a sign, and the picture came 0.7 s before the voice."""
    ep, _ = studio
    def place(before):
        tl = T.load(ep)
        s = scene(tl, "s01")
        s["display_text"] = s["display_text"].replace("[#here]", "").replace(before, "[#here]" + before, 1)
        T.save(ep, tl)
        narration.synthesize(ep)
        return scene(T.load(ep), "s01")["heard_at"]["here"]
    parts = T.cue_parts(scene(T.load(ep), "s01")["display_text"])
    assert place(parts[1]) < place(parts[-1]) - 0.3


def test_a_time_set_by_hand_stays_where_the_word_was_not_heard(tmp_path, monkeypatch):
    ep = mini(tmp_path, mutate=lambda tl: tl["episode"]["voice"].update(backend="file"))
    tl = T.load(ep)
    s = scene(tl, "s01")
    s["display_text"], s["heard_at"] = "[#now]" + s["display_text"], {"now": 0.31}
    T.save(ep, tl)
    monkeypatch.setattr(local, "ready", lambda: True)
    monkeypatch.setattr(local, "listen", lambda wavs: {str(w): [] for w in wavs})
    narration._time_markers(ep, None)
    assert scene(T.load(ep), "s01")["heard_at"] == {"now": 0.31}


def test_subtitles_start_when_the_words_are_heard():
    r = REAL["s04"]
    times = transcript.match(r["display_text"], r["words"])["times"]
    s = {"id": "s04", "display_text": r["display_text"], "duration": 10.3,
         "heard_at": {k: round(v + T.LEAD_IN, 2) for k, v in times.items()}}
    starts = {w: a for a, _, w in subtitle_cues.word_times(s)}
    assert starts["แทบไม่ต่างกัน"] == pytest.approx(r["by_hand"]["v"] + T.LEAD_IN, abs=0.2)


def test_a_misread_english_word_is_a_last_resort_and_is_reported(studio, capsys):
    ep, calls = studio
    tl = T.load(ep)
    scene(tl, "s01")["display_text"] = "เกิน 70 เรียก backtest |คือราคาขึ้นมาแรงมาก"
    T.save(ep, tl)
    calls["script"]["s01"] = [{"heard": "เกิน 70 เรียก Baptist คือราคาขึ้นมาแรงมาก"}]
    assert narration.tts_main([str(ep)]) == 0
    out = capsys.readouterr().out
    assert "CHECK s01: backtest" in out and "--retake s01" in out
    assert sum(calls[n][0] == "s01" for n, _ in calls["said"]) == 3
    narration.tts_main([str(ep), "--scenes", "s06"])
    assert "CHECK s01" not in capsys.readouterr().out                      # work on another scene does not bring it up again


def test_a_take_that_drops_a_word_is_spoken_again(studio, capsys):
    ep, calls = studio
    tl = T.load(ep)
    line = "แบบนี้ยังไม่ผ่านเกณฑ์ |เพราะคนที่ไม่ดูก็ทำได้เท่ากัน |ต้องลองกับข้อมูลใหม่ก่อน"
    scene(tl, "s01")["display_text"] = line
    T.save(ep, tl)
    lost = line.replace("ยังไม่ผ่าน", "ยังผ่าน", 1).replace("|", "")
    calls["script"]["s01"] = [{"heard": lost}, {"heard": line.replace("|", "")}]
    assert narration.tts_main([str(ep)]) == 0
    assert "CHECK s01" not in capsys.readouterr().out                      # the second take said everything
    assert sum(calls[n][0] == "s01" for n, _ in calls["said"]) == 2


LINE = "เกิน 70 เรียก overbought |[#up]คือราคาขึ้นมาแรงมาก"


def test_a_word_from_the_bank_replaces_the_one_the_voice_said(studio, capsys):
    ep, calls = studio
    tl = T.load(ep)
    scene(tl, "s01")["display_text"] = LINE
    T.save(ep, tl)
    calls["script"]["s01"] = [{"heard": "เกิน 70 เรียก Over over overboard คือราคาขึ้นมาแรงมาก"}]
    assert narration.tts_main([str(ep)]) == 0
    assert "CHECK s01" not in capsys.readouterr().out
    assert sum(calls[n][0] == "s01" for n, _ in calls["said"]) == 1                  # good at once: nothing to say again
    kept, _ = wav.read_wav(ep / "audio_cache" / "s01.wav")
    take, _ = wav.read_wav(next((ep / "audio_cache" / "takes").glob("*-1.wav")))
    grew = (len(kept) - len(take)) / wav.SR
    assert abs(grew) > 0.05                                                          # the recording is not as long as what was said
    before = transcript.match(LINE, local.listen([next(n for n in calls if str(n).endswith("-1.wav") and calls[n][0] == "s01")]).popitem()[1])
    assert scene(T.load(ep), "s01")["heard_at"]["up"] == pytest.approx(before["times"]["up"] + T.LEAD_IN + grew, abs=0.06)
    assert validate(ep) == []


def test_a_take_where_the_word_cannot_be_placed_is_spoken_again(studio):
    ep, calls = studio
    tl = T.load(ep)
    scene(tl, "s01")["display_text"] = LINE
    T.save(ep, tl)
    calls["script"]["s01"] = [{"heard": "เกิน 70 เรียด overbought คือราคาขึ้นมาแรงมาก"}, {}]
    narration.synthesize(ep)
    assert sum(calls[n][0] == "s01" for n, _ in calls["said"]) == 2


def test_a_recorded_voice_keeps_its_own_words(tmp_path):
    ep = recorded(tmp_path)
    tl = T.load(ep)
    scene(tl, "s01")["display_text"] = "เกิน 70 เรียก overbought |คือราคาขึ้นมาแรงมาก"
    T.save(ep, tl)
    narration.synthesize(ep)
    assert np.array_equal(*(wav.read_wav(ep / d / "s01.wav")[0] for d in ("audio_cache", "vo_in")))


def test_making_a_word_to_listen_to(tmp_path, monkeypatch, capsys):
    monkeypatch.setattr(local, "ready", lambda: True)
    monkeypatch.setattr(local, "speak", lambda jobs: wav.write_wav(Path(jobs[0]["out"]), speechy(3.0, f0=120.0)))
    monkeypatch.setattr(local, "listen", lambda wavs: {str(w): [["we call it", 0.0, 1.0], [" drawdown", 1.0, 1.6], [". Then", 1.7, 3.0]] for w in wavs})
    out = tmp_path / "drawdown.wav"
    assert local.voice_main(["word", "drawdown", "We call it drawdown. Then", str(out)]) == 0
    assert 0.4 < len(wav.read_wav(out)[0]) / wav.SR < 0.8 and "listen" in capsys.readouterr().out
    assert local.voice_main(["word", "drawdown", "A sentence without it.", str(out)]) == 2


def test_a_speed_is_refused_before_anything_is_spoken(studio):
    """A clip voiced at 1.1 keeps its takes. A new take at 1.1 would echo."""
    ep, calls = studio
    T.save(ep, (tl := T.load(ep), tl["episode"]["voice"].update(speed=1.1))[0])
    with pytest.raises(wav.TTSError, match="echo.*speed.*1.0"):
        narration.synthesize(ep)
    assert calls["said"] == []


def test_a_voice_set_up_before_a_new_part_was_added_asks_for_setup_again(tmp_path, monkeypatch):
    monkeypatch.setattr(local, "HOME", tmp_path)
    monkeypatch.setattr(local, "_python", lambda home=None: Path(sys.executable))
    (tmp_path / "ready.json").write_text(json.dumps({"packages": list(local.PACKAGES), "models": local.MODELS}))
    assert local.ready()
    (tmp_path / "ready.json").write_text(json.dumps({"packages": list(local.PACKAGES)[:-1], "models": local.MODELS}))
    assert not local.ready()


def test_a_voice_stopped_for_lack_of_memory_says_so(tmp_path, monkeypatch):
    """The system stops the biggest program without a word when memory runs out."""
    killed = tmp_path / "killed.py"
    killed.write_text("import os, signal\nos.kill(os.getpid(), signal.SIGKILL)\n")
    monkeypatch.setattr(local, "HOME", tmp_path)
    monkeypatch.setattr(local, "WORKER", killed)
    monkeypatch.setattr(local, "_python", lambda: sys.executable)
    with pytest.raises(local.VoiceError, match="lack of memory.*8 GB"):
        local._work("listen", [])


def test_the_words_of_the_reference_end_before_the_scene_begins(tmp_path, monkeypatch):
    """The model reads the reference's words and the scene's as one text. With nothing between them the last word of
    one ran into the first of the other: a scene opening with "คราวหน้า" was heard as "ข้าวหน้า"."""
    sent = []

    def work(task, payload):
        sent.extend(payload)
        for w in payload:
            wav.write_wav(Path(w["out"]), speechy(1.0))
    monkeypatch.setattr(local, "_work", work)
    local.speak([{"text": "คราวหน้าใครบอก", "out": str(tmp_path / "s01.wav"), "seed": 1, "gender": "male"}])
    assert sent[0]["ref_text"].strip() and sent[0]["ref_text"].endswith(" ") and (tmp_path / "s01.wav").is_file()


def test_two_voice_runs_take_turns(tmp_path, monkeypatch):
    """Each needs about 8 GB: at the same time, the system stopped one of them, three times."""
    log, worker = tmp_path / "log", tmp_path / "worker.py"
    worker.write_text(f"import sys, time\nlog = open({str(log)!r}, 'ab', buffering=0)\nlog.write(b'in ')\ntime.sleep(0.4)\nlog.write(b'out ')\n"
                      "open(sys.argv[4], 'w').write('{}')\n")
    monkeypatch.setattr(local, "HOME", tmp_path)
    monkeypatch.setattr(local, "WORKER", worker)
    monkeypatch.setattr(local, "_python", lambda: Path(sys.executable))
    runs = [threading.Thread(target=local._work, args=("listen", [])) for _ in range(2)]
    [r.start() for r in runs]
    [r.join() for r in runs]
    assert log.read_text().split() == ["in", "out", "in", "out"]


# ---- after `cc voice setup`: the kept sentence is said again and compared with the kept recording ----

def _duller(x):
    return np.convolve(x, np.ones(160) / 160, mode="same")


@pytest.fixture
def newly_set_up(tmp_path, monkeypatch):
    """A machine where the voice was just installed. Returns a function that decides how it sounds there."""
    kept = tmp_path / "reference" / "voice.wav"
    kept.parent.mkdir()
    wav.write_wav(kept, speechy(5.0, f0=130.0))
    kept.with_suffix(".json").write_text(json.dumps({"text": "ประโยคต้นแบบ", "seed": 1, "gender": "male"}), encoding="utf-8")
    asked = []

    def sounds(samples):
        monkeypatch.setattr(local, "speak", lambda jobs: (asked.extend(jobs), wav.write_wav(Path(jobs[0]["out"]), samples)))
    monkeypatch.setattr(local, "KEPT", kept)
    monkeypatch.setattr(local, "HOME", tmp_path / "home")
    monkeypatch.setattr(local, "setup", lambda: None)
    monkeypatch.setattr(local, "ready", lambda: True)
    sounds.asked = asked
    return sounds


def test_the_channels_voice_on_a_new_machine_passes(newly_set_up, capsys):
    newly_set_up(speechy(5.1, f0=132.0))
    assert local.voice_main(["setup"]) == 0
    out = capsys.readouterr().out
    assert "sounds like the kept recording" in out and str(local.HOME / "said-here.wav") in out
    assert [(j["text"], j["seed"], j["gender"]) for j in newly_set_up.asked] == [("ประโยคต้นแบบ", 1, "male")]


@pytest.mark.parametrize("samples, what", [
    (speechy(5.0, f0=165.0), ["pitch", "brightness"]), (speechy(3.5, f0=130.0), ["length"]),
    (_duller(speechy(5.0, f0=130.0)), ["brightness"])], ids=["higher", "faster", "duller"])
def test_another_voice_does_not_pass_and_the_difference_is_named(newly_set_up, capsys, samples, what):
    newly_set_up(samples)
    assert local.voice_main(["setup"]) == 1
    out = capsys.readouterr().out
    assert [w for w in ("pitch", "length", "brightness") if f"{w} " in out.split("differs")[1]] == what
    assert "listen" in out and str(local.KEPT) in out and str(local.HOME / "said-here.wav") in out


def test_a_channel_with_no_kept_recording_is_told_and_not_stopped(newly_set_up, capsys, tmp_path, monkeypatch):
    monkeypatch.setattr(local, "KEPT", tmp_path / "none.wav")
    newly_set_up(speechy(5.0, f0=165.0))
    assert local.voice_main(["setup"]) == 0
    assert "no kept recording" in capsys.readouterr().out and not newly_set_up.asked


def test_the_kept_recording_is_the_channels_voice_and_the_earlier_voice_is_not():
    earlier = local.VOICES_DIR / "earlier" / "male.wav"
    assert local.differences(local.KEPT, local.KEPT) == []
    assert any(d.startswith("pitch") for d in local.differences(earlier, local.KEPT))
