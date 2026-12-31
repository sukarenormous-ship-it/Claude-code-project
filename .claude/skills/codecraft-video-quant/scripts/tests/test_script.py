"""script.md is read the same way by every command that needs it."""
import pytest

from codecraft.episode import script

TEXT = """# RSI เกิน 70 ต้องขาย จริงไหม (Short)

> หมายเหตุ

## รู้อะไรบ้าง

### คืออะไร
- RSI เป็นเลข 0 ถึง 100 [แหล่ง: https://example.org/rsi]

## โครงเรื่อง
แก่น: ตัวเลขสวยยังไม่พอ

## บท

| ฉาก · template | เสียงที่ได้ยิน | ภาพบนจอ | ตัวเลขมาจากไหน |
|---|---|---|---|
| s01 · AskHook | หลายคนเคยได้ยิน \\|RSI เกิน 70 ให้ขาย | RSI > 70 = ขาย? | |
| s02 | RSI คือตัวเลข | เกจ 0 ถึง 100 | data/x.json |
| 14b | ปิดท้าย | การ์ดจบ | |

## คำพูดที่เสนอแก้

| ฉาก | เดิม | เสนอ |
|---|---|---|
| ฉาก 7 | คำเดิม | คำใหม่ |
| 2 | เดิม | ใหม่ |
"""


def test_the_title_and_the_parts_by_their_headings():
    assert script.title(TEXT) == "RSI เกิน 70 ต้องขาย จริงไหม (Short)"
    parts = script.parts(TEXT)
    assert list(parts) == ["รู้อะไรบ้าง", "โครงเรื่อง", "บท", "คำพูดที่เสนอแก้"]
    assert "### คืออะไร" in parts[script.SHEET] and parts[script.OUTLINE].strip() == "แก่น: ตัวเลขสวยยังไม่พอ"


def test_the_scenes_are_the_rows_of_the_first_scene_table_only():
    rows = script.scenes(TEXT)
    assert [(r.id, r.template) for r in rows] == [("s01", "AskHook"), ("s02", None), ("s14b", None)]       # as the timeline names its scenes
    assert rows[1].say == "RSI คือตัวเลข" and rows[1].show == "เกจ 0 ถึง 100"


def test_a_pause_mark_inside_the_words_does_not_split_the_cell():
    assert script.scenes(TEXT)[0].say == "หลายคนเคยได้ยิน |RSI เกิน 70 ให้ขาย" and script.scenes(TEXT)[0].show == "RSI > 70 = ขาย?"


def test_a_script_with_no_table_has_no_scenes():
    assert script.scenes("# ชื่อ\n\n## รู้อะไรบ้าง\n- อะไรสักอย่าง\n") == [] and script.title("ไม่มีหัวเรื่อง") == ""


def test_a_table_that_is_not_about_scenes_is_passed_over():
    text = "## รู้อะไรบ้าง\n\n| ค่า | ความหมาย |\n|---|---|\n| 70 | overbought |\n\n| ฉาก | เสียงพูด | บนจอ |\n|---|---|---|\n| 1 | ก | ข |\n"
    assert [r.id for r in script.scenes(text)] == ["s01"]


def test_a_table_whose_columns_are_not_words_then_screen_is_refused_and_not_guessed():
    with pytest.raises(script.ScriptError) as e:
        script.scenes("| ฉาก | บนจอ | เสียงพูด |\n|---|---|---|\n| 1 | ภาพ | คำ |\n")
    assert "`| ฉาก | บนจอ | เสียงพูด |`" in str(e.value) and "| ฉาก | เสียงพูด | บนจอ |" in str(e.value)


def test_a_table_with_only_two_columns_is_refused():
    with pytest.raises(script.ScriptError):
        script.scenes("| ฉาก | เสียงพูด |\n|---|---|\n| 1 | คำ |\n")


def test_a_row_with_a_cell_missing_is_refused_by_its_name():
    with pytest.raises(script.ScriptError) as e:
        script.scenes("| ฉาก | เสียงพูด | บนจอ |\n|---|---|---|\n| 1 | ก | ข |\n| 2 | ค |\n")
    assert "row `2`" in str(e.value)


def test_a_scene_is_named_as_the_timeline_names_it():
    rows = script.scenes("| ฉาก | เสียงพูด | บนจอ |\n|---|---|---|\n| 1 | ก | ข |\n| 12 | ก | ข |\n| 3b | ก | ข |\n| s04 | ก | ข |\n| ฉาก 5 | ก | ข |\n")
    assert [r.id for r in rows] == ["s01", "s12", "s03b", "s04", "s05"]


def test_the_lines_still_from_memory_are_those_of_the_sheet():
    text = "## รู้อะไรบ้าง\n- Wilder คิด RSI ปี 1978 [จำได้]\n- RSI ใช้ 14 วัน [แหล่ง: https://example.org]\n- ไม่มีบรรทัด `[จำได้]` เหลืออยู่\n\n## บทเสร็จหรือยัง\n1. ไม่มีอะไรพิงบรรทัด [จำได้]: ใช่\n"
    assert script.from_memory(text) == ["- Wilder คิด RSI ปี 1978 [จำได้]"] and script.from_memory("# ไม่มีใบความรู้\n") == []
