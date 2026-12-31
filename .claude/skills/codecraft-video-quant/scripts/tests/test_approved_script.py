"""The yes to a script is kept with its words: the scenes are laid out from them, and a word that changes afterwards is reported."""
import json

import pytest

from codecraft.episode import manifest, timeline as T
from codecraft.validate import validate
from codecraft.workflow import steps
from helpers import demo, edit, scene

HEAD = "| ฉาก | เสียงพูด | บนจอ |\n|---|---|---|\n"
ROWS = [("s01 · AskHook", "RSI เกิน 70 ให้ขาย \\|จริงไหมครับ", "คำถาม"), ("2", "ผมเอาราคาจริง 57 ปี มานับให้ดู", "กราฟ"), ("s03 · EndCard", "คราวหน้าลองถามกลับสักคำครับ", "การ์ดจบ")]


def new(tmp_path, monkeypatch, rows=ROWS):
    monkeypatch.chdir(tmp_path)
    steps.init_main(["videos/ep09-new"])
    ep = tmp_path / "videos" / "ep09-new"
    (ep / "script.md").write_text("# ชื่อ\n\n" + HEAD + "".join(f"| {a} | {b} | {c} |\n" for a, b, c in rows), encoding="utf-8")
    return ep


def differing(ep):
    return [(p.scene_id, p.message) for p in validate(ep, require_audio=False) if "approved" in p.message]


def test_the_yes_lays_out_the_scenes_of_a_new_episode(tmp_path, monkeypatch):
    ep = new(tmp_path, monkeypatch)
    before = T.load(ep)["episode"]
    steps.approve(ep, 2, "ผ่าน")
    tl = T.load(ep)
    assert [(s["id"], s["display_text"], s.get("template")) for s in tl["scenes"]] == [
        ("s01", "RSI เกิน 70 ให้ขาย |จริงไหมครับ", "AskHook"), ("s02", "ผมเอาราคาจริง 57 ปี มานับให้ดู", None), ("s03", "คราวหน้าลองถามกลับสักคำครับ", "EndCard")]
    assert tl["episode"] == before and all(set(s) <= {"id", "display_text", "template"} for s in tl["scenes"])


def test_a_timeline_emptied_of_its_placeholders_is_laid_out_too(tmp_path, monkeypatch):
    ep = new(tmp_path, monkeypatch)
    tl = json.loads((ep / "timeline.json").read_text(encoding="utf-8"))
    (ep / "timeline.json").write_text(json.dumps({**tl, "scenes": []}), encoding="utf-8")
    steps.approve(ep, 2, "ผ่าน")
    assert [s["id"] for s in T.load(ep)["scenes"]] == ["s01", "s02", "s03"] and "2" in manifest.read(ep)["approved_gates"]


def test_scenes_already_written_are_not_overwritten_and_a_new_row_goes_in_its_place(tmp_path, monkeypatch):
    ep = new(tmp_path, monkeypatch)
    steps.approve(ep, 2, "ผ่าน")
    edit(ep, lambda tl: scene(tl, "s02").update(template="ChartReveal", beat="mechanism", props={"title": "57 ปี"}, display_text="ผมเอาราคาจริง 57 ปี [#chart] มานับให้ดู"))
    written = scene(T.load(ep), "s02")
    rows = ROWS[:2] + [("s02b", "แล้วเทียบกับวันปกติ", "แท่ง")] + ROWS[2:]
    (ep / "script.md").write_text("# ชื่อ\n\n" + HEAD + "".join(f"| {a} | {b} | {c} |\n" for a, b, c in rows), encoding="utf-8")
    steps.approve(ep, 2, "ผ่าน รอบสอง")
    tl = T.load(ep)
    assert [s["id"] for s in tl["scenes"]] == ["s01", "s02", "s02b", "s03"] and scene(tl, "s02") == written


def test_the_words_said_yes_to_are_kept_in_the_record(tmp_path, monkeypatch):
    ep = new(tmp_path, monkeypatch)
    steps.approve(ep, 2, "ผ่าน")
    assert manifest.read(ep)["script_approved"] == [["s01", "RSI เกิน 70 ให้ขาย จริงไหมครับ"], ["s02", "ผมเอาราคาจริง 57 ปี มานับให้ดู"], ["s03", "คราวหน้าลองถามกลับสักคำครับ"]]
    assert differing(ep) == []


def test_one_changed_word_is_reported_with_its_scene_and_both_wordings(tmp_path, monkeypatch):
    ep = new(tmp_path, monkeypatch)
    steps.approve(ep, 2, "ผ่าน")
    edit(ep, lambda tl: scene(tl, "s02").update(display_text="ผมเอาราคาจริง 57 ปี มาลองให้ดู"))
    (sid, message), = differing(ep)
    assert sid == "s02" and "«ผมเอาราคาจริง 57 ปี มาลองให้ดู»" in message and "«ผมเอาราคาจริง 57 ปี มานับให้ดู»" in message
    assert "cc gate" in message and "approve 2" in message


def test_markers_breaks_and_a_row_told_in_two_scenes_are_the_same_words(tmp_path, monkeypatch):
    ep = new(tmp_path, monkeypatch)
    steps.approve(ep, 2, "ผ่าน")

    def split(tl):
        i = tl["scenes"].index(scene(tl, "s02"))
        tl["scenes"][i]["display_text"] = "ผมเอาราคาจริง [#years] 57 ปี"
        tl["scenes"].insert(i + 1, {"id": "s02b", "display_text": "มานับ | ให้ดู"})
    edit(ep, split)
    assert differing(ep) == []


def test_a_sentence_left_out_is_reported_where_it_should_have_been(tmp_path, monkeypatch):
    ep = new(tmp_path, monkeypatch)
    steps.approve(ep, 2, "ผ่าน")
    edit(ep, lambda tl: tl["scenes"].remove(scene(tl, "s02")))
    (sid, message), = differing(ep)
    assert sid == "s03" and "«ผมเอาราคาจริง 57 ปี มานับให้ดู»" in message


def test_words_added_after_the_last_sentence_are_reported_in_the_last_scene(tmp_path, monkeypatch):
    ep = new(tmp_path, monkeypatch)
    steps.approve(ep, 2, "ผ่าน")
    edit(ep, lambda tl: scene(tl, "s03").update(display_text="คราวหน้าลองถามกลับสักคำครับ | แล้วเจอกัน"))
    (sid, message), = differing(ep)
    assert sid == "s03" and "«คราวหน้าลองถามกลับสักคำครับ แล้วเจอกัน»" in message and "says «คราวหน้าลองถามกลับสักคำครับ»" in message.replace("approved says", "says")


def test_new_words_with_a_new_yes_are_the_approved_ones(tmp_path, monkeypatch):
    ep = new(tmp_path, monkeypatch)
    steps.approve(ep, 2, "ผ่าน")
    edit(ep, lambda tl: scene(tl, "s02").update(display_text="ผมเอาราคาจริง 57 ปี มาลองให้ดู"))
    (ep / "script.md").write_text((ep / "script.md").read_text(encoding="utf-8").replace("มานับให้ดู", "มาลองให้ดู"), encoding="utf-8")
    steps.approve(ep, 2, "แก้คำได้")
    assert differing(ep) == []


def test_an_episode_approved_before_words_were_kept_is_not_judged(tmp_path):
    ep = demo(tmp_path)
    manifest.write(ep, {"approved_gates": {"2": {"note": "ผ่าน", "at": "2026-12-30T00:00:00+00:00"}}, "steps": {}})
    assert differing(ep) == []


def test_a_table_that_cannot_be_read_gets_no_yes(tmp_path, monkeypatch):
    ep = new(tmp_path, monkeypatch)
    (ep / "script.md").write_text("| ฉาก | บนจอ | เสียงพูด |\n|---|---|---|\n| 1 | ภาพ | คำ |\n", encoding="utf-8")
    with pytest.raises(steps.Refused) as e:
        steps.approve(ep, 2, "ผ่าน")
    assert "the table of scenes begins" in str(e.value) and "2" not in manifest.read(ep)["approved_gates"]
    (ep / "script.md").write_text("# ชื่อ\n\nยังไม่มีตาราง\n", encoding="utf-8")
    with pytest.raises(steps.Refused) as e:
        steps.approve(ep, 2, "ผ่าน")
    assert "no table of scenes" in str(e.value) and json.loads((ep / "timeline.json").read_text(encoding="utf-8"))["scenes"][0]["template"] == "TitleHook"
