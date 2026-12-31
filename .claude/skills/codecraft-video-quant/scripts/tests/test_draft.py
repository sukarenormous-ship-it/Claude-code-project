"""Before a script has its yes, `cc status <episode>` says how long it will run and what in it is not settled."""
import json
from pathlib import Path

import pytest

from codecraft.facts import glossary
from codecraft.voice import transcript
from codecraft.workflow import draft, steps
from helpers import demo

CLIPS = json.loads((Path(__file__).parent / "fixtures" / "voice_lengths.json").read_text(encoding="utf-8"))["clips"]
HEAD = "| ฉาก | เสียงพูด | บนจอ |\n|---|---|---|\n"


def write(ep, rows, before=""):
    (ep / "script.md").write_text(f"# ชื่อตอน\n\n{before}{HEAD}" + "".join(f"| {i} | {say} | {show} |\n" for i, say, show in rows), encoding="utf-8")
    return ep


@pytest.mark.parametrize("clip", CLIPS)
def test_the_estimate_is_within_5_percent_of_the_real_voice_over_a_whole_clip(clip):
    real = sum(seconds for _, seconds in CLIPS[clip])
    assert abs(sum(transcript.seconds(words) for words, _ in CLIPS[clip]) - real) / real <= 0.05


def test_a_number_counts_as_it_is_said_and_a_pause_mark_counts_for_nothing():
    assert transcript.seconds("RSI 70") == transcript.seconds("RSI เจ็ดสิบ") == pytest.approx(len("RSI เจ็ดสิบ") / transcript.PACE)
    assert transcript.seconds("ราคาขึ้น |แล้วลง") == transcript.seconds("ราคาขึ้น แล้วลง") and transcript.seconds("") == 0


def test_each_scene_and_the_whole_script_get_a_length(tmp_path):
    ep = write(demo(tmp_path), [("s01", "ก" * 138, "ภาพ"), ("s02", "ข" * 69, "ภาพ")])
    lines = draft.report(ep)
    assert lines[0] == "script.md: 2 scenes, about 16 s at the channel voice's pace (aim: under 170 s)"   # 10 + 5 + 0.55 a scene
    assert lines[1] == "  s01 11 s · s02 6 s" and len(lines) == 2


def test_a_script_over_the_ceiling_says_by_how_much(tmp_path):
    over = write(demo(tmp_path), [(i, "ก" * 138, "ภาพ") for i in range(1, 18)])           # 17 scenes of 10.55 s: 179.35 s
    assert "  ! about 9 s over 170 s: cut what is said twice, then see whether it is two clips or one with less in it (references/narrative.md, \"One clip, or several?\")" in draft.report(over)
    (over / "script.md").unlink()
    under = write(over, [(i, "ก" * 138, "ภาพ") for i in range(1, 17)])                    # 16 scenes: 168.8 s
    assert not [line for line in draft.report(under) if "over 170" in line]


def test_a_long_form_script_has_its_own_ceiling(tmp_path):
    ep = write(demo(tmp_path, lambda tl: tl["episode"].update(format="T-Q2")), [(i, "ก" * 138, "ภาพ") for i in range(1, 18)])
    assert draft.report(ep)[0] == "script.md: 17 scenes, about 179 s at the channel voice's pace (aim: under 360 s)" and not [x for x in draft.report(ep) if "over" in x]


def test_a_word_the_glossary_holds_is_not_warned_about(tmp_path):
    ep = write(demo(tmp_path), [("s01", "backtest หัก fee กับ slippage แล้ว", "Max Drawdown")])
    assert len(draft.report(ep)) == 2


def test_a_term_nobody_settled_is_named_with_its_scenes(tmp_path):
    ep = write(demo(tmp_path), [("s01", "ดู MACD ก่อน", "MACD"), ("s02", "backtest", "ภาพ"), ("s03", "MACD กับ histogram", "ภาพ")])
    assert "  ! not settled in the glossary: MACD (s01, s03), histogram (s03). Each needs the user's choice before step 3 (references/narrative.md, \"Words the channel uses\")" in draft.report(ep)


def test_a_word_the_channel_does_not_use_is_named_with_the_one_it_uses(tmp_path):
    ep = write(demo(tmp_path), [("s01", "หักค่าคอมมิชชั่นแล้ว", "ภาพ")])
    assert "  ! the channel says «fee», not «ค่าคอมมิชชั่น» (s01)" in draft.report(ep)


def test_a_project_word_counts_as_settled(tmp_path):
    ep = write(demo(tmp_path), [("s01", "ดู MACD ก่อน", "ภาพ")])
    glossary.project_file(ep).write_text(json.dumps({"terms": [{"use": "MACD"}]}), encoding="utf-8")
    assert len(draft.report(ep)) == 2


def test_lines_still_from_memory_are_counted_and_shown(tmp_path):
    ep = write(demo(tmp_path), [("s01", "คำ", "ภาพ")], before="## รู้อะไรบ้าง\n- ก [จำได้]\n- ข [แหล่ง: https://example.org]\n- ค [จำได้]\n\n")
    lines = draft.report(ep)
    assert lines[-3:] == ["  ! 2 lines of `รู้อะไรบ้าง` are still `[จำได้]`: nothing in the script may rest on such a line", "      - ก [จำได้]", "      - ค [จำได้]"]


def test_a_place_left_for_a_number_is_named_and_gets_no_yes(tmp_path):
    """A script written while no price could be fetched: `[รอเลข]` must not reach the voice."""
    ep = write(demo(tmp_path), [("s01", "คำ", "ภาพ"), ("s02", "ขึ้น [รอเลข]%", "ภาพ"), ("s03", "คำ", "แท่ง [รอเลข]")])
    assert "  ! still `[รอเลข]` in s02, s03: put the real number in before the user is asked for a yes" in draft.report(ep)
    with pytest.raises(steps.Refused, match=r"s02, s03"):
        steps.approve(ep, 2, "ok")


def test_a_table_that_cannot_be_read_is_said_so_and_nothing_is_estimated(tmp_path):
    ep = demo(tmp_path)
    (ep / "script.md").write_text("| ฉาก | บนจอ | เสียงพูด |\n|---|---|---|\n| 1 | ภาพ | คำ |\n", encoding="utf-8")
    lines = draft.report(ep)
    assert len(lines) == 1 and lines[0].startswith("script.md: ! the table of scenes begins `| ฉาก | บนจอ | เสียงพูด |`")


def test_a_script_with_no_table_yet_says_what_the_table_looks_like(tmp_path):
    ep = demo(tmp_path)
    (ep / "script.md").write_text("# ชื่อ\n\n## รู้อะไรบ้าง\n- ก [จำได้]\n", encoding="utf-8")
    lines = draft.report(ep)
    assert lines[0] == "script.md: no table of scenes yet (its first row: `| ฉาก | เสียงพูด | บนจอ |`)" and "1 line of" in lines[1]


def test_status_says_it_until_the_script_has_its_yes(tmp_path, capsys):
    ep = write(demo(tmp_path), [("s01", "ก" * 138, "ภาพ")])
    steps.status_main([str(ep)])
    assert "script.md: 1 scene, about 11 s" in capsys.readouterr().out
    steps.approve(ep, 2, "ผ่าน")
    steps.status_main([str(ep)])
    assert "script.md:" not in capsys.readouterr().out


def test_status_of_an_episode_with_no_script_says_nothing_of_one(tmp_path, capsys):
    ep = demo(tmp_path)
    (ep / "script.md").unlink()
    steps.status_main([str(ep)])
    assert "script.md:" not in capsys.readouterr().out
