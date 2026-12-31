import json
import wave

import numpy as np
import pytest

from codecraft import scenes
from codecraft.drawing.theme import ILLUSTRATIVE
from codecraft.episode import manifest, shape, timeline as T
from codecraft.scenes import Scene
from codecraft.validate import validate, validate_main
from codecraft.workflow import steps
from helpers import demo, record_takes, scene, voiced_mini


def write_wav(path, seconds, sr=48000):
    path.parent.mkdir(parents=True, exist_ok=True)
    with wave.open(str(path), "wb") as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(sr)
        w.writeframes(np.zeros(int(seconds * sr), dtype=np.int16).tobytes())


def test_demo_fixture_is_valid(tmp_path):
    assert validate(demo(tmp_path), require_audio=False) == []


def mut(sid, fn):
    return lambda tl: fn(scene(tl, sid))


def _dup_marker(s):
    s["display_text"] = "หนึ่ง [#a] สอง [#a] สาม"


RULES = [
    # (rule, mutation, scene_id, field fragment, message fragment)
    ("duplicate_scene_id", lambda tl: scene(tl, "s02").update(id="s01"), "s01", "id", "more than once"),
    ("four_lines_before_the_question", lambda tl: scene(tl, "s01").update(template="AskHook", props={"lines": [{"text": "ก"}] * 4, "question": "จริงไหม"}),
     "s01", "props.lines", "3"),
    ("last_scene_not_endcard", lambda tl: tl["scenes"].pop(), "s05", "template", "EndCard"),
    ("unknown_template", mut("s01", lambda s: s.update(template="Titlehook")), "s01", "template", "TitleHook"),
    ("unknown_beat", mut("s01", lambda s: s.update(beat="intro")), "s01", "beat", "hook"),
    ("unknown_tone", mut("s04", lambda s: s["props"].update(tone="purple")), "s04", "props.tone", "accent"),
    ("chart_without_source_label", mut("s03", lambda s: s["props"].pop("source_label")), "s03", "props.source_label", "required"),
    ("sim_chart_with_non_illustrative_label", mut("s03", lambda s: s["props"].update(source_label="Backtest 2020")),
     "s03", "props.source_label", "Illustrative / ข้อมูลจำลอง"),
    ("metric_without_source_label", mut("s04", lambda s: s["props"].pop("source_label")), "s04", "props.source_label", "required"),
    ("endcard_title_lines_not_2", mut("s06", lambda s: s["props"].update(title_lines=["a"])), "s06", "props.title_lines", "2"),
    ("marker_used_but_not_defined", mut("s02", lambda s: s["props"]["steps"][1].update(at="#nope")),
     "s02", "props.steps[1].at", "#nope"),
    ("duplicate_marker", mut("s05", _dup_marker), "s05", "display_text", "#a"),
    ("missing_data_file", mut("s03", lambda s: s["props"].update(
        data={"file": "data/none.csv", "x": "date", "y": "equity"},
        source_label={"range": "2020", "assumptions": "fee 0.1%"})), "s03", "props.data.file", "data/none.csv"),
    ("file_chart_label_must_be_object", mut("s03", lambda s: s["props"].update(
        data={"file": "timeline.json", "x": "a", "y": "b"}, source_label="SET index")), "s03", "props.source_label", "range"),
    ("flow_step_activates_unknown_node", mut("s02", lambda s: s["props"]["steps"][0].update(activate="ghost")),
     "s02", "props.steps[0].activate", "ghost"),
    ("edge_to_unknown_node", mut("s02", lambda s: s["props"]["edges"].append(["data", "ghost"])),
     "s02", "props.edges[3]", "ghost"),
    ("emphasis_not_in_headline", mut("s01", lambda s: s["props"].update(emphasis="ไม่มี")), "s01", "props.emphasis", "headline"),
    ("missing_required_prop", mut("s05", lambda s: s["props"].pop("right")), "s05", "props.right", "required"),
    ("bad_time_value", mut("s01", lambda s: s["sfx"][0].update(at="soon")), "s01", "sfx[0].at", "soon"),
    ("time_outside_scene", mut("s01", lambda s: s["sfx"][0].update(at=99)), "s01", "sfx[0].at", "3.5"),
    ("unknown_sfx", mut("s01", lambda s: s["sfx"][0].update(name="boom")), "s01", "sfx[0].name", "click"),
    ("no_text_and_no_duration", mut("s01", lambda s: (s.pop("display_text"), s.pop("duration"))), "s01", "duration", "display_text"),
    ("unknown_format", lambda tl: tl["episode"].update(format="T-Q9"), "episode", "format", "T-Q1"),
    ("unknown_theme", lambda tl: tl["episode"].update(theme="neon"), "episode", "theme", "light_editorial"),
    ("unknown_backend", lambda tl: tl["episode"]["voice"].update(backend="elevenlabs"), "episode", "voice.backend", "gemini"),
]


@pytest.mark.parametrize("rule,mutation,sid,field,fragment", RULES, ids=[r[0] for r in RULES])
def test_rejects(tmp_path, rule, mutation, sid, field, fragment):
    problems = validate(demo(tmp_path, mutation), require_audio=False)
    hits = [p for p in problems if p.scene_id == sid and p.field == field]
    assert hits, [str(p) for p in problems]
    assert fragment in hits[0].message


def _with_audio(tmp_path, wav_seconds=2.0, mutate=None):
    """Demo with a WAV, matching duration and fresh tts_hash on every scene."""
    def prep(tl):
        for s in tl["scenes"]:
            s["duration"] = T.snap_up(T.LEAD_IN + wav_seconds + T.HOLD, 30)
            s["tts_hash"] = T.expected_tts_hash(s, tl["episode"], {})
        if mutate:
            mutate(tl)
    ep = demo(tmp_path, prep)
    for i in range(1, 7):
        write_wav(ep / "audio_cache" / f"s0{i}.wav", wav_seconds)
    record_takes(ep)
    return ep


def test_valid_with_audio(tmp_path):
    assert validate(_with_audio(tmp_path)) == []


def test_rejects_missing_wav(tmp_path):
    ep = _with_audio(tmp_path)
    (ep / "audio_cache" / "s03.wav").unlink()
    (p,) = validate(ep)
    assert (p.scene_id, p.field) == ("s03", "audio") and "cc tts" in p.message


def test_rejects_duration_differs_from_wav_by_more_than_1_frame(tmp_path):
    ep = _with_audio(tmp_path, mutate=mut("s02", lambda s: s.update(duration=s["duration"] + 0.5)))
    (p,) = validate(ep)
    assert (p.scene_id, p.field) == ("s02", "duration") and "cc tts" in p.message


def test_rejects_tts_hash_stale_after_text_edit(tmp_path):      # Review Focus 2
    ep = _with_audio(tmp_path, mutate=mut("s04", lambda s: s.update(display_text=s["display_text"] + " มาก")))
    (p,) = validate(ep)
    assert (p.scene_id, p.field) == ("s04", "tts_hash") and "cc tts" in p.message


def test_validate_main_exit_codes_and_json(tmp_path, capsys):
    ok = demo(tmp_path / "a")
    assert validate_main([str(ok), "--no-audio"]) == 0
    bad = demo(tmp_path / "b", mut("s06", lambda s: s["props"].update(title_lines=["a"])))
    assert validate_main([str(bad), "--no-audio", "--json"]) == 1
    out = json.loads(capsys.readouterr().out.strip().splitlines()[-1])
    assert out["ok"] is False and out["problems"][0]["scene_id"] == "s06"


def test_gate_approve_only_stop_gates(tmp_path):
    ep = demo(tmp_path)
    steps.approve(ep, 2, "storyboard ok")
    assert manifest.read(ep)["approved_gates"]["2"]["note"] == "storyboard ok"
    with pytest.raises(ValueError):
        steps.approve(ep, 4, "nope")


def test_init_creates_valid_episode_and_refuses_to_overwrite(tmp_path):
    ep = tmp_path / "videos" / "ep01-test"
    assert steps.init_main([str(ep)]) == 0
    assert validate(ep, require_audio=False) == []
    assert (ep / "manifest.json").is_file() and (ep / "audio_cache").is_dir()
    assert steps.init_main([str(ep)]) == 2


def test_status_lists_episodes_and_next_step(tmp_path, capsys, monkeypatch):
    ep = demo(tmp_path)
    monkeypatch.chdir(tmp_path)
    assert steps.status_main([]) == 0
    assert "ep00-demo" in capsys.readouterr().out
    assert steps.status_main([str(ep)]) == 0
    out = capsys.readouterr().out
    assert "next:" in out and "Step 2" in out
    steps.approve(ep, 2, "ok"); steps.approve(ep, 3, "ok")
    steps.status_main([str(ep)])
    out = capsys.readouterr().out
    assert "Step 4" in out and "cc tts" in out


def test_status_asks_for_a_real_voice_once_the_storyboard_is_approved(tmp_path):
    ep = demo(tmp_path)                                  # the storyboard was drawn with the silent stand-in voice
    tl = T.load(ep)
    tl["episode"]["voice"]["backend"] = "stub"
    T.save(ep, tl)
    steps.approve(ep, 2, "ok"); steps.approve(ep, 3, "ok")
    assert steps.next_step(ep).startswith("Step 4") and "voice.backend" in steps.next_step(ep)


def test_words_too_wide_for_a_subtitle_are_caught_before_tts(tmp_path):
    # fixing this after `cc tts` would change the narration and cost a new take
    word = "ข้อความไทยยาวมากที่ไม่มีเว้นวรรคเลยแม้แต่ที่เดียวในประโยคนี้ทั้งหมด"
    ep = demo(tmp_path, mut("s02", lambda s: s.update(display_text="สั้น " + word)))
    hits = [p for p in validate(ep, require_audio=False) if p.scene_id == "s02"]
    assert any(p.field == "display_text" and word in p.message for p in hits)


def test_status_prints_gate_commands_that_work_as_written(tmp_path):
    import re
    ep = demo(tmp_path)
    for gate in ("2", "3"):
        hint = steps.next_step(ep)
        args = re.search(r"`cc gate (.+?) --note", hint).group(1).split()
        assert args == [str(ep), "approve", gate]
        assert steps.gate_main([*args, "--note", "ok"]) == 0


def test_simulated_results_kept_in_a_file_may_be_labelled_illustrative(tmp_path):
    def use(label):
        def m(tl):
            next(s for s in tl["scenes"] if s["id"] == "s03")["props"].update(
                data={"file": "data/equity.csv", "x": "date", "y": "equity"}, source_label=label)
        return m
    assert validate(demo(tmp_path / "a", use(ILLUSTRATIVE)), require_audio=False) == []
    assert validate(demo(tmp_path / "b", use({"source": ILLUSTRATIVE, "range": "500 วัน"})), require_audio=False) == []
    assert validate(demo(tmp_path / "c", use("SET index")), require_audio=False) != []


def test_init_slug_leaves_out_the_episode_number(tmp_path):
    ep = tmp_path / "videos" / "ep07-kelly-sizing"
    assert steps.init_main([str(ep)]) == 0
    e = T.load(ep)["episode"]
    assert (e["id"], e["slug"]) == ("ep07", "kelly-sizing")


def test_status_times_lists_scene_starts_and_markers(tmp_path, capsys):
    ep = demo(tmp_path)
    assert steps.status_main([str(ep), "--times"]) == 0
    out = capsys.readouterr().out
    tl = T.load(ep)
    s02 = next(s for s in tl["scenes"] if s["id"] == "s02")
    name, t = next(iter(T.marker_times(s02).items()))
    assert f"#{name} {t:.2f}" in out and f"{T.scene_starts(tl)['s03']:.2f}" in out


def _s(tl, sid): return next(s for s in tl["scenes"] if s["id"] == sid)


BAD_SHAPES = {                                                   # review I9: each once gave a traceback
    "no_scenes": (lambda tl: tl.pop("scenes"), "scenes"),
    "scenes_object": (lambda tl: tl.update(scenes={"s01": {}}), "scenes"),
    "blank_text": (lambda tl: _s(tl, "s01").update(display_text="  "), "display_text"),
    "no_id": (lambda tl: tl["scenes"][1].pop("id"), "id"),
    "nodes_string": (lambda tl: _s(tl, "s02")["props"].update(nodes="Data, Signal"), "nodes"),
    "steps_string": (lambda tl: _s(tl, "s02")["props"].update(steps="Data"), "steps"),
    "sfx_string": (lambda tl: _s(tl, "s02").update(sfx="click"), "sfx"),
    "sfx_without_at": (lambda tl: _s(tl, "s02").update(sfx=[{"name": "click"}]), "at"),
    "left_string": (lambda tl: _s(tl, "s05")["props"].update(left="DO"), "left"),
    "duration_string": (lambda tl: _s(tl, "s01").update(duration="7.0"), "duration"),
    "text_list": (lambda tl: _s(tl, "s01").update(display_text=["a", "b"]), "display_text"),
    "text_newline": (lambda tl: _s(tl, "s01").update(display_text="บรรทัดหนึ่ง\nบรรทัดสอง"), "display_text"),
    "value_string": (lambda tl: _s(tl, "s04")["props"].update(value="1.8"), "value"),
    "badge_string": (lambda tl: _s(tl, "s02")["props"]["steps"][0].update(badge="slippage"), "badge"),
    "badge_no_text": (lambda tl: _s(tl, "s02")["props"]["steps"][0].update(badge={"tone": "warn"}), "text"),
    "annotation_no_text": (lambda tl: _s(tl, "s03")["props"].update(annotations=[{"at": 1, "x": 0.5}]), "text"),
    "annotation_date": (lambda tl: _s(tl, "s03")["props"].update(annotations=[{"at": 1, "x": "2020-03", "text": "a"}]), "x"),
    "label_number": (lambda tl: _s(tl, "s02")["props"]["nodes"][0].update(label=2024), "label"),
    "emoji": (lambda tl: _s(tl, "s06")["props"].update(cta="ติดตาม 🚀"), "cta"),
    "side_case": (lambda tl: _s(tl, "s05")["props"].update(reveal=[{"at": 0.4, "side": "Left"}]), "side"),
    "items_at_count": (lambda tl: _s(tl, "s05")["props"].update(reveal=[{"at": 0.4, "side": "left", "items_at": [0.5]}]), "one time per item"),
    "items_at_marker": (lambda tl: _s(tl, "s05")["props"].update(reveal=[
        {"at": 0.4, "side": "left", "items_at": ["#nope"] * len(_s(tl, "s05")["props"]["left"]["items"])}]), "nope"),
    "metric_label_keys": (lambda tl: _s(tl, "s04")["props"].update(source_label={"period": "2020", "note": "x"}), "source_label"),
    "misspelt_prop": (lambda tl: _s(tl, "s04")["props"].update(captoin="x"), "captoin"),
    "bad_marker_dash": (lambda tl: _s(tl, "s01").update(display_text="กำไรสวย [#risk-check] เทรดจริง"), "display_text"),
    "bad_marker_thai": (lambda tl: _s(tl, "s01").update(display_text="กำไรสวย [#ความเสี่ยง] เทรดจริง"), "display_text"),
    "marker_in_tts": (lambda tl: _s(tl, "s01").update(tts_text="กำไรสวย [#risk] เทรดจริง"), "tts_text"),
    "chart_column": (lambda tl: _s(tl, "s03")["props"].update(source_label={"source": "x", "range": "y"},
                     data={"file": "data/equity.csv", "x": "nope", "y": "equity"}), "data"),
}


@pytest.mark.parametrize("name", BAD_SHAPES)
def test_plausible_mistake_is_named_not_a_traceback(tmp_path, name, capsys):
    mutate, word = BAD_SHAPES[name]
    ep = demo(tmp_path, mutate)
    assert validate_main([str(ep), "--no-audio"]) == 1
    out = capsys.readouterr().out
    assert any(word in line.split(": ")[0] or word in line for line in out.splitlines()[:-1]), out


def test_silent_scene_must_last_whole_frames(tmp_path):
    def silent(tl):
        s = _s(tl, "s04")
        s.pop("display_text"), s.update(duration=2.516)
    (p,) = validate(demo(tmp_path, silent), require_audio=False)
    assert p.field == "duration" and "2.533" in p.message


@pytest.mark.parametrize("heard,words", [({"nope": 1.0}, "nope"), ({"risk": 99.0}, "risk"), ({"signal": 2.0, "risk": 1.0}, "order")])
def test_heard_times_must_fit_the_scene(tmp_path, heard, words):
    ep = voiced_mini(tmp_path)
    tl = T.load(ep)
    s = next(s for s in tl["scenes"] if s.get("display_text"))
    s["display_text"] = "เริ่ม [#signal] สัญญาณ [#risk] เสี่ยง"
    s["heard_at"] = heard
    T.save(ep, tl)
    assert any(p.field == "heard_at" and words in p.message for p in validate(ep))


class Meter(Scene):
    """A template no other file knows about."""
    PROPS = {"level!": shape.NUMBER, "note": shape.TEXT}
    REQUIRED = ("note",)

    @classmethod
    def problems(cls, props, ep_dir):
        if props["level"] > 100:
            yield "props.level", f"is {props['level']}; the most is 100"


@pytest.mark.parametrize("props, wrong", [
    ({"level": 5, "note": "ok"}, {}),
    ({"level": 101, "note": "ok"}, {"props.level": "is 101; the most is 100"}),
    ({"level": 5}, {"props.note": "required for template Meter"}),
    ({"level": 5, "note": "ok", "nte": "x"}, {"props.nte": "is not a field here; did you mean 'note'?"})])
def test_a_new_template_brings_its_own_rules(tmp_path, monkeypatch, props, wrong):
    monkeypatch.setitem(scenes.TEMPLATES, "Meter", Meter)
    ep = demo(tmp_path, lambda tl: _s(tl, "s02").update(template="Meter", props=props))
    assert {p.field: p.message for p in validate(ep, require_audio=False) if p.scene_id == "s02"} == wrong


def test_a_cue_in_a_spoken_scene_hangs_on_a_word_not_on_a_typed_second(tmp_path):
    """Typed seconds do not move with the voice: this is how pictures once ran ahead of it."""
    ep = demo(tmp_path)
    tl = json.loads((ep / "timeline.json").read_text(encoding="utf-8"))
    spoken = next(s for s in tl["scenes"] if s["template"] == "FlowDiagram")
    spoken["props"]["steps"][1]["at"] = 1.4
    (ep / "timeline.json").write_text(json.dumps(tl, ensure_ascii=False), encoding="utf-8")
    found = [p for p in validate(ep, require_audio=False)]
    assert [(p.scene_id, p.field) for p in found] == [(spoken["id"], "props.steps[1].at")] and "[#" in found[0].message


def test_every_kind_of_cue_is_looked_at(tmp_path):
    s = {"props": {"title_at": "#a", "bars": [{"at": "#b"}], "items_at": ["#c", 2], "fill": {"from": 0.3, "to": "#d"}}, "sfx": [{"at": "#e"}]}
    assert [v for _, v in T.iter_times(s)] == ["#a", "#b", "#c", 2, 0.3, "#d", "#e"]


def test_an_episode_longer_than_its_format_aims_at_says_so(tmp_path, capsys):
    ep = demo(tmp_path)
    tl = json.loads((ep / "timeline.json").read_text(encoding="utf-8"))
    assert validate_main([str(ep), "--no-audio"]) == 0 and "over the" not in capsys.readouterr().out
    for s in tl["scenes"]:
        s["duration"] = 30.0
    (ep / "timeline.json").write_text(json.dumps(tl, ensure_ascii=False), encoding="utf-8")
    assert validate_main([str(ep), "--no-audio"]) == 0                      # the user may allow it, so it is said, not refused
    assert "over the 170 s" in capsys.readouterr().out


def test_status_does_not_restart_an_episode_whose_record_is_missing(tmp_path, capsys):
    """manifest.json holds the approvals. A copy of the project without it must not send the user back to the start."""
    ep = demo(tmp_path)
    (ep / "manifest.json").unlink(missing_ok=True)
    assert "manifest.json is missing" in steps.next_step(ep) and "ask" in steps.next_step(ep).lower()
    manifest.write(ep, {"approved_gates": {}, "steps": {}})
    assert steps.next_step(ep).startswith("Step 2")


@pytest.mark.facts_gate
def test_status_says_when_the_content_check_is_open(tmp_path, capsys):
    ep = demo(tmp_path)
    (ep / "facts.json").unlink()
    manifest.write(ep, {"approved_gates": {"2": {"note": "ok"}}, "steps": {}})        # the script has its yes: the check is owed now
    steps.status_main([str(ep)])
    assert "content check: 1 to fix" in capsys.readouterr().out


@pytest.mark.facts_gate
def test_a_script_not_yet_approved_is_not_told_it_failed_a_check_that_comes_later(tmp_path, capsys):
    ep = demo(tmp_path)
    (ep / "facts.json").unlink()
    manifest.write(ep, {"approved_gates": {}, "steps": {}})
    steps.status_main([str(ep)])
    out = capsys.readouterr().out
    assert "content check: comes at step 3" in out and "to fix" not in out


def test_old_heard_times_do_not_stop_reworded_narration(tmp_path):
    ep = voiced_mini(tmp_path)
    tl = T.load(ep)
    s = next(s for s in tl["scenes"] if s.get("display_text"))
    s["heard_at"], s["display_text"] = {"gone": 1.0}, "คำพูด [#new] ใหม่"
    T.save(ep, tl)
    assert validate(ep, require_audio=False) == []                       # `cc tts` hears the new take and writes new times
    assert any("cc tts" in p.message for p in validate(ep))
