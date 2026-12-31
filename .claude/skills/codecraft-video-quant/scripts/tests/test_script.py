"""script.md is read the same way by every command that needs it."""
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
    assert [(r.id, r.template) for r in rows] == [("s01", "AskHook"), ("s02", None), ("14b", None)]
    assert rows[1].say == "RSI คือตัวเลข" and rows[1].show == "เกจ 0 ถึง 100"


def test_a_pause_mark_inside_the_words_does_not_split_the_cell():
    assert script.scenes(TEXT)[0].say == "หลายคนเคยได้ยิน |RSI เกิน 70 ให้ขาย" and script.scenes(TEXT)[0].show == "RSI > 70 = ขาย?"


def test_a_script_with_no_table_has_no_scenes():
    assert script.scenes("# ชื่อ\n\n## รู้อะไรบ้าง\n- อะไรสักอย่าง\n") == [] and script.title("ไม่มีหัวเรื่อง") == ""


def test_a_table_that_is_not_about_scenes_is_passed_over():
    text = "## รู้อะไรบ้าง\n\n| ค่า | ความหมาย |\n|---|---|\n| 70 | overbought |\n\n| ฉาก | เสียงพูด | บนจอ |\n|---|---|---|\n| 1 | ก | ข |\n"
    assert [r.id for r in script.scenes(text)] == ["1"]
