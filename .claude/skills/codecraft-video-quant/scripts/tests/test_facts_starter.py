"""`cc facts` with no facts.json writes a starting one: each scene's words and every number the viewer meets there."""
import json

import cc
from codecraft.episode import timeline as T
from codecraft.facts.claims import starter, viewer_text
from codecraft.facts.numbers import number_key, numbers_in
from helpers import demo, edit, scene

SHEET = """# ชื่อ

## รู้อะไรบ้าง
- S&P 500 ทุกช่วง 20 วันทำการ ขึ้นเฉลี่ย 0.71% [ทำเอง: data/summary.json]
- Wilder ตีพิมพ์ปี 1978 [แหล่ง: https://example.org/rsi]
- ค่าตั้งต้น 14 วัน [แหล่ง: https://example.org/rsi]
- ค่าตั้งต้น 14 วัน คิดจากราคาปิด [แหล่ง: https://example.org/other]
- เกิดสัญญาณ 324 ครั้ง [จำได้]

## บท
"""


def fresh(tmp_path, texts=None):
    ep = demo(tmp_path)
    (ep / "facts.json").unlink()
    if texts:
        edit(ep, lambda tl: [scene(tl, sid).update(display_text=words) for sid, words in texts.items()])
    return ep


def test_every_number_of_every_scene_is_in_the_starting_list(tmp_path, capsys):
    ep = fresh(tmp_path)
    assert cc.main(["facts", str(ep)]) == 2                                  # written, and nothing is checked yet
    out = capsys.readouterr().out
    facts = json.loads((ep / "facts.json").read_text(encoding="utf-8"))
    by_scene = {c["scenes"][0]: c for c in facts["claims"]}
    for s in T.load(ep)["scenes"]:
        met = {number_key(n) for _, text in viewer_text(s) for n in numbers_in(text)}
        assert met == {number_key(n) for n in by_scene[s["id"]]["numbers"]}
        assert by_scene[s["id"]]["says"] == T.spoken_text(s["display_text"])
    assert any(by_scene[sid]["numbers"] for sid in by_scene)                 # the demo does show numbers
    assert [c["id"] for c in facts["claims"]] == ["c01", "c02", "c03", "c04", "c05", "c06"]
    assert f"wrote {ep / 'facts.json'}" in out and "6 claims to finish" in out and "references/fact-check.md" in out


def test_the_starting_list_cannot_pass_as_it_stands(tmp_path, capsys):
    ep = fresh(tmp_path)
    cc.main(["facts", str(ep)])
    capsys.readouterr()
    assert cc.main(["facts", str(ep), "--offline"]) == 1
    assert "kind: required" in capsys.readouterr().out


def test_a_list_that_is_there_is_never_written_over(tmp_path, capsys):
    ep = fresh(tmp_path)
    (ep / "facts.json").write_text("{not json", encoding="utf-8")
    assert cc.main(["facts", str(ep)]) == 2
    assert "not valid JSON" in capsys.readouterr().out and (ep / "facts.json").read_text(encoding="utf-8") == "{not json"


def test_a_number_on_one_marked_line_of_the_sheet_brings_that_lines_source(tmp_path):
    ep = fresh(tmp_path, {"s01": "ปกติก็ขึ้นเฉลี่ย 0.71% อยู่แล้ว", "s02": "เขาตีพิมพ์ไว้ตั้งแต่ปี 1978", "s03": "ค่าตั้งต้นคือ 14 วัน",
                          "s04": "เกิดสัญญาณ 324 ครั้ง", "s05": "ปี 1978 กับ 0.71%"})
    (ep / "script.md").write_text(SHEET, encoding="utf-8")
    c = {x["scenes"][0]: x for x in starter(ep)["claims"]}
    assert (c["s01"]["kind"], c["s01"]["evidence"]) == ("computed", {"data": "data/summary.json"})
    assert c["s01"]["numbers"]["0.71%"] == "data/summary.json#"              # the key is the writer's to find
    assert (c["s02"]["kind"], c["s02"]["evidence"]) == ("sourced", {"url": "https://example.org/rsi", "passage": ""})
    assert c["s02"]["numbers"]["1978"] == "passage"
    assert (c["s03"]["kind"], c["s03"]["evidence"], c["s03"]["numbers"]["14"]) == ("", {}, "")       # two pages say it: the writer chooses
    assert (c["s04"]["kind"], c["s04"]["numbers"]["324"]) == ("", "")                                 # from memory is no source
    assert (c["s05"]["kind"], c["s05"]["evidence"]) == ("", {})                                       # two kinds in one scene: two claims to write
    assert c["s05"]["numbers"] == {"0.71%": "data/summary.json#", "1978": ""}


def test_an_episode_with_no_sheet_gets_the_list_without_sources(tmp_path):
    ep = fresh(tmp_path)
    (ep / "script.md").unlink()
    assert all(c["kind"] == "" and c["evidence"] == {} and set(c["numbers"].values()) <= {""} for c in starter(ep)["claims"])
