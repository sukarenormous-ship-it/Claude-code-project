"""Content checks: claims, numbers, and what the viewer is told."""
import json

import pytest

import cc
from codecraft import facts
from codecraft.facts import check, numbers_in, same_number, viewer_text
from helpers import demo, scene as _s


def ep_with(tmp_path, timeline=None, edit=None, seo=None, summary=None):
    ep = demo(tmp_path, timeline)
    if edit:
        f = json.loads((ep / "facts.json").read_text(encoding="utf-8"))
        edit(f)
        (ep / "facts.json").write_text(json.dumps(f, ensure_ascii=False), encoding="utf-8")
    if seo:
        (ep / "seo.json").write_text(json.dumps(seo, ensure_ascii=False), encoding="utf-8")
    if summary:
        (ep / "data" / "summary.json").write_text(json.dumps(summary), encoding="utf-8")
    return ep


def claim(f, cid):
    return next(c for c in f["claims"] if c["id"] == cid)


def numbered(tmp_path, said="12%", shown=12.4, real=12.4, **kw):
    """s04 says and shows a number that the claim ties to data/summary.json."""
    def tl(t):
        _s(t, "s04")["display_text"] = f"ค่าธรรมเนียม | กับ slippage | กินกำไรไปราว {said}"
        _s(t, "s04")["props"]["value"] = shown
    def edit(f):
        ref = "data/summary.json#cost.lost_pct"
        claim(f, "c4").update(says=f"กินกำไรไปราว {said}", kind="computed", evidence={"data": "data/summary.json"},
                              numbers={said: ref, str(shown): ref})
    return ep_with(tmp_path, tl, edit, summary={"cost": {"lost_pct": real}}, **kw)


def found(ep, level="block"):
    return [f for f in check(ep) if f.level == level]


@pytest.mark.parametrize("written,value,before,ok", [
    ("34%", 34.4, "", True), ("43%", 34.4, "", False), ("34.4", 34.4, "", True), ("1,000", 1000, "", True),
    ("๑,๐๐๐", 1000, "", True), ("1%", 1.1, "ราว ๆ ", True), ("5%", -5.0, "ขาดทุน ", True), ("-5%", 5.0, "", False),
    ("1,000", 1030, "ประมาณ ", True), ("1,000", 1030, "", False),
    ("1%", -0.6, "เหลือ ", False), ("35%", 34.5, "", True), ("20%", -20.3, "Max Drawdown ", True)])
def test_same_number(written, value, before, ok):
    assert same_number(written, value, before) is ok


def test_numbers_are_found_inside_thai_text_but_not_inside_names():
    assert numbers_in("กำไร34% จาก ๑,๐๐๐ ตลาด, ช่วง 2018-2024 แบบ T-Q1 ที่ s01") == ["34%", "1,000", "2018", "2024"]


def test_viewer_text_is_what_is_heard_and_shown_not_plumbing(tmp_path):
    tl = json.loads((demo(tmp_path) / "timeline.json").read_text(encoding="utf-8"))
    flow = dict(viewer_text(_s(tl, "s02")))
    words = " ".join(flow.values())
    assert flow["display_text"] == "ระบบเทรดเริ่มจาก Data แล้วกลายเป็น Signal ผ่าน Risk Check ก่อนส่ง Execution"
    assert "ขนาดไม้ + stop" in words and "column" not in words and "#signal" not in words
    assert ("props.value", "12") in viewer_text(_s(tl, "s04"))


def test_demo_episode_has_no_blocking_finding(tmp_path, capsys):
    ep = demo(tmp_path)
    assert found(ep) == []
    assert cc.main(["facts", str(ep), "--offline"]) == 0


def test_wrong_number_in_speech_blocks(tmp_path):
    (f,) = found(numbered(tmp_path, said="21%"))
    assert f.scene == "s04" and "21%" in f.message and "12.4" in f.message


def test_on_screen_value_is_checked_too(tmp_path):
    (f,) = found(numbered(tmp_path, shown=21))
    assert "props.value" in f.message and "21" in f.message
    assert found(numbered(tmp_path / "ok")) == []


def test_number_without_a_claim_blocks(tmp_path):
    ep = ep_with(tmp_path, lambda t: _s(t, "s02").update(display_text="ลองกฎ 200 แบบ | [#signal] Signal | [#risk] Risk | [#exec] ส่ง"),
                 lambda f: claim(f, "c2").update(says="ลองกฎ 200 แบบ"))
    (f,) = found(ep)
    assert f.scene == "s02" and "200" in f.message and "numbers" in f.message


def test_scene_with_no_claim_and_no_reason_blocks(tmp_path):
    ep = ep_with(tmp_path, edit=lambda f: f["claims"].remove(claim(f, "c5")))
    (f,) = found(ep)
    assert f.scene == "s05"
    assert found(ep_with(tmp_path / "ok", edit=lambda f: (f["claims"].remove(claim(f, "c5")),
                                                          f.update(no_claims={"s05": "คำแนะนำซ้ำกับ s06"})))) == []


@pytest.mark.parametrize("evidence", [None, {"url": "https://example.org/a"}, {"url": "ftp://example.org/a", "passage": "x" * 30},
                                      {"url": "https://example.org/a", "passage": "too short"}])
def test_sourced_claim_needs_url_and_passage(tmp_path, evidence):
    def edit(f):
        claim(f, "c2").update(kind="sourced")
        if evidence:
            claim(f, "c2")["evidence"] = evidence
    (f,) = found(ep_with(tmp_path, edit=edit))
    assert f.claim_id == "c2" and "passage" in f.message


def test_claim_words_must_be_in_the_scene(tmp_path):
    (f,) = found(ep_with(tmp_path, edit=lambda f: claim(f, "c5").update(says="ทดสอบนอกช่วงข้อมูลอย่างน้อยสามครั้ง")))
    assert f.claim_id == "c5" and "s05" in f.message


def test_condition_the_viewer_never_hears_goes_to_the_user(tmp_path):
    ep = ep_with(tmp_path, edit=lambda f: claim(f, "c4").update(true_only_if="เทรดถี่วันละหลายรอบ"))
    assert found(ep) == []
    assert any(f.claim_id == "c4" and "เทรดถี่วันละหลายรอบ" in f.thai for f in found(ep, "judge"))


def test_condition_words_must_be_in_the_scene_named(tmp_path):
    told = lambda words: lambda f: claim(f, "c4").update(true_only_if="เทรดถี่", viewer_is_told={"scene": "s04", "words": words})
    (f,) = found(ep_with(tmp_path, edit=told("สำหรับคนเทรดถี่")))
    assert f.claim_id == "c4" and "s04" in f.message and "สำหรับคนเทรดถี่" in f.message
    ok = ep_with(tmp_path / "ok", edit=told("จาก fee + slippage"))
    assert found(ok) == [] and not any(f.claim_id == "c4" for f in found(ok, "judge"))


@pytest.mark.parametrize("word", ["ครึ่ง", "เท่าตัว", "สองเท่า", "การันตี", "แน่นอน", "ทุกครั้ง", "ไม่มีทางขาดทุน"])
def test_amount_and_absolute_words_go_to_the_user(tmp_path, word):
    ep = ep_with(tmp_path, lambda t: _s(t, "s01").update(display_text=f"Backtest กำไรสวย | ไม่ได้แปลว่า | เทรดจริงจะกำไร | {word}"))
    assert found(ep) == []
    assert any(f.scene == "s01" and word in f.message for f in found(ep, "judge"))


def test_ordinary_words_are_not_flagged(tmp_path):
    ep = ep_with(tmp_path, lambda t: _s(t, "s01").update(display_text="Backtest กำไรสวย | ไม่ได้แปลว่า | เทรดจริงจะกำไร | สวยเท่าไหร่ก็นำเสนอ"))
    assert not any(f.scene == "s01" for f in found(ep, "judge"))


def test_title_and_description_numbers_need_a_claim(tmp_path):
    seo = lambda title: {"title": title, "description": "ต้นทุนที่มองไม่เห็น", "tags": ["backtest"]}
    (f,) = found(numbered(tmp_path, seo=seo("Backtest หลอกคุณ กำไรหาย 43%")))
    assert f.scene == "seo.json" and "43%" in f.message
    assert found(numbered(tmp_path / "ok", seo=seo("กำไรหายราว 12% เพราะต้นทุน"))) == []


def test_misspelt_key_is_named(tmp_path):
    (f,) = found(ep_with(tmp_path, edit=lambda f: claim(f, "c1").update(sayz="x")))
    assert "sayz" in f.message


@pytest.mark.parametrize("edit,word", [
    (lambda f: claim(f, "c1").update(scenes=["s01", "s99"]), "s99"),
    (lambda f: claim(f, "c2").update(id="c1"), "c1"),
    (lambda f: claim(f, "c3").update(kind="proven"), "proven"),
    (lambda f: claim(f, "c3").update(evidence={"script": "data/nope.py"}), "nope.py"),
    (lambda f: claim(f, "c5").pop("why"), "why"),
    (lambda f: claim(f, "c4").update(numbers={"12": "data/summary.json#nope"}), "summary.json"),
])
def test_other_slips_are_named(tmp_path, edit, word):
    assert any(word in f.message for f in found(ep_with(tmp_path, edit=edit)))


def test_missing_facts_file_says_how_to_start(tmp_path, capsys):
    ep = demo(tmp_path)
    (ep / "facts.json").unlink()
    assert cc.main(["facts", str(ep)]) == 2
    out = capsys.readouterr().out
    assert "facts.json" in out and "s04" in out and "12" in out and "fact-check.md" in out
