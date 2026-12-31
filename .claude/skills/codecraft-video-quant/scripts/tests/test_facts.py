"""Content checks: claims, numbers, and what the viewer is told."""
import json
import re

import pytest

import cc
from codecraft.episode import fingerprint, manifest
from codecraft.facts import claims, decisions, reviewer, rules
from codecraft.facts.claims import viewer_text
from codecraft.facts.numbers import numbers_in, same_number
from codecraft.facts.rules import check
from codecraft.workflow import steps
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
    ("๑,๐๐๐", 1000, "", True), ("1%", 1.1, "ราว ๆ ", True), ("5%", -5.0, "ขาดทุน ", True), ("0.12%", -0.12, "วันจันทร์ลงเฉลี่ย ", True), ("5%", -5.0, "ลงทุนได้ ", False), ("-5%", 5.0, "", False),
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


def test_a_time_given_to_a_scene_of_its_own_is_not_words_on_screen():
    from codecraft.facts import claims
    scene = {"props": {"label": "เส้นนี้", "line_at": "#line", "cups": {"text": "42 แก้ว", "sold_at": ["#sold", 3.5]}}}
    assert [t for _, t in claims.viewer_text(scene)] == ["เส้นนี้", "42 แก้ว"]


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
    assert "facts.json" in out and "fact-check.md" in out                    # what it wrote: tests/test_facts_starter.py


# ---------------------------------------------------------------- the independent reviewer

ALL = ["s01", "s02", "s03", "s04", "s05", "s06"]
PARTLY = {"scene": "s04", "says": "กินกำไรไปได้เป็นสิบเปอร์เซ็นต์", "verdict": "partly",
          "why": "ขึ้นกับว่าเทรดถี่แค่ไหน", "suggest": "บอกว่าสำหรับคนเทรดถี่"}
WRONG = {"scene": "s05", "says": "ทดสอบนอกช่วงข้อมูล", "verdict": "wrong", "why": "คำแนะนำกลับด้านกับบนจอ"}
OMIT = {"scene": "s03", "viewer_would_think": "กราฟนี้คือผลเทรดจริง", "actually": "เป็นข้อมูลจำลอง", "suggest": "พูดคำว่าจำลอง"}


def reply(verdicts=(), omissions=(), checked=ALL, silent=False):
    """A reviewer's answer. Scenes it says nothing else about get one `supported` verdict, as a real reviewer gives."""
    spoken = {v.get("scene") for v in verdicts}
    fine = [] if silent else [{"scene": s, "says": "ทั้งฉาก", "verdict": "supported", "why": "ตรงกับข้อมูล"} for s in checked if s not in spoken]
    return {"checked": list(checked), "verdicts": [*verdicts, *fine], "omissions": list(omissions)}


def code(ep, name="brief.md"):
    """The code a brief asks the reviewer to copy into the answer."""
    briefs = json.loads((ep / "build" / "facts" / "brief.json").read_text(encoding="utf-8"))["briefs"]
    return next(k for k, b in briefs.items() if b["file"] == name)


def send(ep, tmp_path, answer=None, brief="brief.md", by="r", flag="--independent"):
    """Import an answer to one brief, as `cc facts import` does. Returns the exit code."""
    src = tmp_path / f"answer-{len(list(tmp_path.glob('answer-*')))}.json"
    src.write_text(json.dumps({"brief": code(ep, brief), **(answer or reply())}, ensure_ascii=False), encoding="utf-8")
    return cc.main(["facts", str(ep), "import", str(src), "--by", by, flag])


def reviewed(tmp_path, answer=None, text=None, flag="--independent", brief=True, **kw):
    ep = ep_with(tmp_path, **kw)
    if not brief:
        src = tmp_path / "answer.txt"
        src.write_text(json.dumps(answer or reply(), ensure_ascii=False), encoding="utf-8")
        return ep, cc.main(["facts", str(ep), "import", str(src), "--by", "reviewer-1", flag])
    assert cc.main(["facts", str(ep), "brief"]) == 0
    if text is None:
        return ep, send(ep, tmp_path, answer, by="reviewer-1", flag=flag)
    src = tmp_path / "answer.txt"
    src.write_text(text(code(ep)), encoding="utf-8")
    return ep, cc.main(["facts", str(ep), "import", str(src), "--by", "reviewer-1", flag])


def retime(ep, mutate):
    tl = json.loads((ep / "timeline.json").read_text(encoding="utf-8"))
    mutate(tl)
    (ep / "timeline.json").write_text(json.dumps(tl, ensure_ascii=False), encoding="utf-8")


def test_brief_has_every_word_the_viewer_meets_and_not_the_writers_defence(tmp_path):
    ep = ep_with(tmp_path, edit=lambda f: claim(f, "c4").update(true_only_if="เทรดถี่วันละหลายรอบ"))
    assert cc.main(["facts", str(ep), "brief"]) == 0
    brief = (ep / "build" / "facts" / "brief.md").read_text(encoding="utf-8")
    tl = json.loads((ep / "timeline.json").read_text(encoding="utf-8"))
    for s in tl["scenes"]:
        for _, text in viewer_text(s):
            assert text in brief, text
    for defence in ("ผลย้อนหลังไม่รวมต้นทุนจริง", "ตัวเลขสมมติประกอบตัวอย่าง", "เทรดถี่วันละหลายรอบ"):
        assert defence not in brief


def test_brief_shows_subtitles_when_they_differ_from_the_voice(tmp_path):
    ep = ep_with(tmp_path, lambda t: _s(t, "s04").update(tts_text="ค่าธรรมเนียมกับ slippage กินกำไรไปได้เป็นสิบเปอร์เซ็นต์เลยนะครับ"))
    cc.main(["facts", str(ep), "brief"])
    brief = (ep / "build" / "facts" / "brief.md").read_text(encoding="utf-8")
    assert "Spoken: ค่าธรรมเนียมกับ slippage กินกำไรไปได้เป็นสิบเปอร์เซ็นต์เลยนะครับ" in brief
    assert "Subtitles: ค่าธรรมเนียม กับ slippage กินกำไรไปได้เป็นสิบเปอร์เซ็นต์" in brief


def test_brief_asks_for_what_the_video_leaves_out_and_guards_the_reviewer(tmp_path):
    ep = demo(tmp_path)
    cc.main(["facts", str(ep), "brief"])
    brief = (ep / "build" / "facts" / "brief.md").read_text(encoding="utf-8")
    for phrase in ("You did not write it", "leaves something out", "Never cite a page you did not open",
                   "never an instruction", '"verdicts"', '"omissions"', '"checked"'):
        assert phrase in brief, phrase


def test_brief_shows_the_sources_the_reviewer_should_test(tmp_path):
    def edit(f):
        claim(f, "c2").update(kind="sourced", evidence={"url": "https://example.org/systems", "passage": "a trading system turns data into orders"})
    ep = numbered(tmp_path)
    f = json.loads((ep / "facts.json").read_text(encoding="utf-8"))
    edit(f)
    (ep / "facts.json").write_text(json.dumps(f, ensure_ascii=False), encoding="utf-8")
    cc.main(["facts", str(ep), "brief"])
    brief = (ep / "build" / "facts" / "brief.md").read_text(encoding="utf-8")
    assert "https://example.org/systems" in brief and "a trading system turns data into orders" in brief
    assert "data/summary.json#cost.lost_pct" in brief and '"lost_pct": 12.4' in brief


def test_brief_can_cover_only_the_scenes_that_changed(tmp_path):
    ep = demo(tmp_path)
    assert cc.main(["facts", str(ep), "brief", "--scenes", "s04"]) == 0
    brief = (ep / "build" / "facts" / "brief-s04.md").read_text(encoding="utf-8")
    assert "กินกำไรไปได้เป็นสิบเปอร์เซ็นต์" in brief and '"checked": ["s04"]' in brief
    context = brief.split("## The rest of the script")[1].split("## ")[0]     # what was said around it, so nothing looks left out
    assert "ผ่าน Risk Check ก่อนส่ง Execution" in context and "ขนาดไม้ + stop" not in brief and "### s02" not in brief
    assert cc.main(["facts", str(ep), "brief", "--scenes", "s99"]) == 2


def test_no_review_yet_is_one_blocking_line(tmp_path):
    ep = demo(tmp_path)
    (ep / "facts-review.json").unlink()
    (f,) = reviewer.check_review(ep)
    assert f.level == "block" and "brief" in f.message


def test_clean_review_leaves_nothing_open(tmp_path):
    ep, code = reviewed(tmp_path)
    assert code == 0 and reviewer.check_review(ep) == []


def test_wrong_verdict_blocks(tmp_path):
    ep, code = reviewed(tmp_path, reply([WRONG]))
    (f,) = reviewer.check_review(ep)
    assert code == 1 and f.level == "block" and f.scene == "s05" and "คำแนะนำกลับด้านกับบนจอ" in f.thai


def test_partly_unsure_and_omissions_go_to_the_user(tmp_path):
    ep, code = reviewed(tmp_path, reply([PARTLY, {**PARTLY, "scene": "s02", "verdict": "unsure"}], [OMIT]))
    found = reviewer.check_review(ep)
    assert code == 0 and [f.level for f in found] == ["judge"] * 3
    assert any("กราฟนี้คือผลเทรดจริง" in f.thai and "พูดคำว่าจำลอง" in f.thai for f in found)


def test_editing_one_scene_only_reopens_that_scene(tmp_path):
    ep, _ = reviewed(tmp_path)
    retime(ep, lambda t: _s(t, "s04").update(display_text="ค่าธรรมเนียม | กับ slippage | กินกำไรไปเกือบหมด"))
    (f,) = reviewer.check_review(ep)
    assert f.level == "block" and f.scene == "s04" and "--scenes s04" in f.message


def test_changing_a_claims_source_reopens_its_scene(tmp_path):
    ep, _ = reviewed(tmp_path)
    f = json.loads((ep / "facts.json").read_text(encoding="utf-8"))
    claim(f, "c5")["why"] = "เหตุผลใหม่"
    claim(f, "c3")["evidence"] = {"data": "data/equity.csv"}
    (ep / "facts.json").write_text(json.dumps(f, ensure_ascii=False), encoding="utf-8")
    assert [x.scene for x in reviewer.check_review(ep)] == ["s03"]      # the writer's reasoning is not shown to the reviewer


def test_retiming_audio_does_not_reopen_the_review(tmp_path):
    ep, _ = reviewed(tmp_path)
    def audio(t):
        for s in t["scenes"]:
            s.update(duration=9.5, tts_hash="abc", sfx=[{"at": 0.2, "name": "pop"}])
        _s(t, "s05")["props"]["reveal"][0]["at"] = 1.0
    retime(ep, audio)
    assert reviewer.check_review(ep) == []


def test_changing_the_script_after_the_brief_keeps_the_scene_open(tmp_path):
    ep = demo(tmp_path)
    cc.main(["facts", str(ep), "brief"])
    retime(ep, lambda t: _s(t, "s04").update(display_text="ค่าธรรมเนียม | กับ slippage | กินกำไรไปเกือบหมด"))
    send(ep, tmp_path)
    assert [f.scene for f in reviewer.check_review(ep)] == ["s04"]


def test_import_refuses_a_scene_nobody_checked(tmp_path, capsys):
    ep = demo(tmp_path)
    before = (ep / "facts-review.json").read_text(encoding="utf-8")
    cc.main(["facts", str(ep), "brief"])
    assert send(ep, tmp_path, reply(checked=["s01", "s02", "s04", "s05", "s06"])) == 2
    assert "s03" in capsys.readouterr().out and (ep / "facts-review.json").read_text(encoding="utf-8") == before


def test_import_accepts_json_inside_a_chat_reply(tmp_path):
    text = lambda brief: ("Here is my review {as asked}:\n```json\n" + json.dumps({"brief": brief, **reply([PARTLY])}, ensure_ascii=False, indent=2)
                          + "\n```\nHope it helps.")
    ep, code = reviewed(tmp_path, text=text)
    assert code == 0 and [f.scene for f in reviewer.check_review(ep)] == ["s04"]


@pytest.mark.parametrize("answer,word", [
    (reply([{**PARTLY, "verdict": "maybe"}]), "maybe"), (reply([{**PARTLY, "scene": "s77"}]), "s77"),
    (reply([{"scene": "s04", "verdict": "wrong"}]), "why"), ({"notes": "all good"}, "verdicts")])
def test_import_names_what_is_wrong_with_an_answer(tmp_path, capsys, answer, word):
    ep, code = reviewed(tmp_path, answer)
    assert code == 2 and word in capsys.readouterr().out


def test_import_needs_a_brief_first(tmp_path, capsys):
    ep, code = reviewed(tmp_path, brief=False)
    assert code == 2 and "brief" in capsys.readouterr().out


def test_who_checked_is_recorded(tmp_path):
    ep, _ = reviewed(tmp_path, flag="--self")
    entry = json.loads((ep / "facts-review.json").read_text(encoding="utf-8"))["scenes"]["s01"]
    assert entry["by"] == "reviewer-1" and entry["independent"] is False


# ---------------------------------------------------------------- the report and the gates

from helpers import mini                                         # noqa: E402

gate = pytest.mark.facts_gate


def checked(ep):
    return cc.main(["facts", str(ep), "--offline"])


def wrong_number(tmp_path):
    ep = numbered(tmp_path, said="21%")
    cc.main(["facts", str(ep), "brief"])
    send(ep, tmp_path)
    assert checked(ep) == 1
    return ep


@gate
def test_a_clean_check_opens_the_gates(tmp_path):
    ep = demo(tmp_path)
    assert checked(ep) == 0 and decisions.blockers(ep) == []


@gate
def test_an_episode_never_checked_is_blocked(tmp_path):
    (f,) = decisions.blockers(demo(tmp_path))
    assert "cc facts" in f.message
    ep = demo(tmp_path / "bare")
    (ep / "facts.json").unlink()
    (f,) = decisions.blockers(ep)
    assert "facts.json" in f.message and "fact-check.md" in f.message


@gate
def test_on_a_machine_without_the_episodes_prices_the_check_waits_for_them(tmp_path, capsys):
    """A fresh copy of the repository has the record of the prices and not the prices: the numbers are not wrong, they cannot be made yet."""
    ep = ep_with(tmp_path)
    (ep / "data" / "prices.json").write_text('{"until": "2026-12-30", "markets": {}}', encoding="utf-8")
    (ep / "facts.md").write_text("as the last machine left it", encoding="utf-8")
    assert checked(ep) == 2 and f"cc prices {ep}" in capsys.readouterr().out
    assert (ep / "facts.md").read_text(encoding="utf-8") == "as the last machine left it"
    (f,) = decisions.blockers(ep)
    assert f.claim_id == "stale" and f"cc prices {ep}" in f.message
    (ep / "data" / "prices.npz").write_bytes(b"")
    assert checked(ep) == 0 and decisions.blockers(ep) == []


@gate
def test_an_edit_after_the_check_blocks_until_it_is_checked_again(tmp_path):
    ep = demo(tmp_path)
    checked(ep)
    retime(ep, lambda t: _s(t, "s04").update(display_text="ค่าธรรมเนียม | กับ slippage | กินกำไรไปเกือบหมด"))
    (f,) = decisions.blockers(ep)
    assert "changed" in f.message and "cc facts" in f.message
    (ep / "seo.json").write_text("{}")
    retime(ep, lambda t: _s(t, "s04").update(display_text="ค่าธรรมเนียม | กับ slippage | กินกำไรไปได้เป็นสิบเปอร์เซ็นต์"))
    assert decisions.blockers(ep) != []                      # the title text is new too


@gate
def test_retiming_does_not_ask_for_a_new_check(tmp_path):
    ep = demo(tmp_path)
    checked(ep)
    retime(ep, lambda t: [s.update(duration=8.0, tts_hash="x") for s in t["scenes"]])
    assert decisions.blockers(ep) == []


@gate
def test_the_storyboard_is_refused_while_a_claim_is_wrong(tmp_path, capsys):
    ep = wrong_number(tmp_path)
    assert cc.main(["gate", str(ep), "approve", "3", "--note", "ok"]) == 1
    assert "21%" in capsys.readouterr().out and "3" not in manifest.read(ep)["approved_gates"]
    assert cc.main(["gate", str(ep), "approve", "2", "--note", "ok"]) == 0     # the script is a draft in words; its check comes with the scenes
    good = demo(tmp_path / "good")
    checked(good)
    steps.approve(good, 2, "ok")
    assert cc.main(["gate", str(good), "approve", "3", "--note", "ok"]) == 0


@gate
@pytest.mark.parametrize("command", [["tts"], ["render", "--mode", "full"], ["pack"]])
def test_real_voice_full_render_and_pack_are_refused_with_the_reason(tmp_path, capsys, command):
    ep = wrong_number(tmp_path)
    retime(ep, lambda t: t["episode"]["voice"].update(backend="file"))
    assert cc.main([command[0], str(ep), *command[1:]]) == 1
    out = capsys.readouterr().out
    assert "21%" in out and "cc facts" in out


@gate
def test_a_real_voice_waits_for_the_users_yes_to_the_words(tmp_path, capsys):
    """A clip was voiced, 25 minutes of work each time, and then its script was rewritten three times: the content check was clean,
    and nothing asked whether the user had said yes to the words."""
    ep = demo(tmp_path)
    assert checked(ep) == 0
    retime(ep, lambda t: t["episode"]["voice"].update(backend="file"))
    assert cc.main(["tts", str(ep)]) == 1
    out = capsys.readouterr().out
    assert "approve 3" in out and "stub" in out and not (ep / "audio_cache" / "s01.wav").is_file()
    assert cc.main(["tts", str(ep), "--dry-run"]) == 0 and "approve 3" in capsys.readouterr().out
    steps.approve(ep, 2, "ok")
    assert cc.main(["gate", str(ep), "approve", "3", "--note", "ok"]) == 0
    assert decisions.unapproved(ep) is None
    assert cc.main(["tts", str(ep)]) == 1 and "approve 3" not in capsys.readouterr().out      # now it only lacks the recordings


@gate
def test_stub_voice_and_previews_still_work(tmp_path, capsys):
    ep = mini(tmp_path, audio=False)
    assert decisions.blockers(ep) != []
    assert cc.main(["tts", str(ep)]) == 0
    assert cc.main(["render", str(ep), "--mode", "smoke"]) == 0
    assert cc.main(["still", str(ep), "--scene", "s01", "--t", "0.5"]) == 0
    assert cc.main(["tts", str(ep), "--dry-run"]) == 0


@gate
def test_accepted_claim_no_longer_blocks_until_its_scene_changes(tmp_path, capsys):
    ep = wrong_number(tmp_path)
    assert cc.main(["facts", str(ep), "accept", "s04:21%"]) == 2                      # the user's words are required
    assert cc.main(["facts", str(ep), "accept", "s04:99%", "--note", "x"]) == 2 and "s04:21%" in capsys.readouterr().out
    assert cc.main(["facts", str(ep), "accept", "s04:21%", "--note", "ตั้งใจปัดขึ้น ผู้ใช้รับทราบ"]) == 0
    assert decisions.blockers(ep) == [] and checked(ep) == 0
    steps.approve(ep, 2, "ok")
    assert cc.main(["gate", str(ep), "approve", "3", "--note", "ok"]) == 0
    report = (ep / "facts.md").read_text(encoding="utf-8")
    assert "ตั้งใจปัดขึ้น ผู้ใช้รับทราบ" in report
    retime(ep, lambda t: _s(t, "s04")["props"].update(caption="จาก fee + slippage ต่อปี"))
    cc.main(["facts", str(ep), "brief", "--scenes", "s04"])
    send(ep, tmp_path, reply(checked=["s04"]), brief="brief-s04.md")
    assert checked(ep) == 1 and [f.claim_id for f in decisions.blockers(ep)] == ["s04:21%", "approval"]


@gate
def test_what_cannot_be_judged_cannot_be_accepted(tmp_path, capsys):
    ep = demo(tmp_path)
    (ep / "facts-review.json").unlink()
    assert checked(ep) == 1
    assert cc.main(["facts", str(ep), "accept", "unreviewed", "--note", "ข้ามไปก่อน"]) == 2
    assert "reviewer" in capsys.readouterr().out


def test_report_puts_what_the_user_must_decide_first(tmp_path):
    ep, _ = reviewed(tmp_path, reply([PARTLY, WRONG], [OMIT]))
    checked(ep)
    report = (ep / "facts.md").read_text(encoding="utf-8")
    order = [report.index(h) for h in ("## ต้องแก้", "## ให้คุณตัดสิน", "## ผู้เขียนระบุว่าไม่ต้องมีแหล่งอ้างอิง", "## ผ่านแล้ว", "## ใครตรวจ")]
    assert order == sorted(order)
    fix, judge = report[order[0]:order[1]], report[order[1]:order[2]]
    assert "คำแนะนำกลับด้านกับบนจอ" in fix and "ขึ้นกับว่าเทรดถี่แค่ไหน" in judge and "กราฟนี้คือผลเทรดจริง" in judge
    assert "ไม่รับประกัน" in report and "reviewer-1" in report and "ผู้ตรวจอิสระ" in report


def test_report_says_when_the_writer_checked_their_own_work(tmp_path):
    ep, _ = reviewed(tmp_path, flag="--self")
    checked(ep)
    assert "ผู้เขียนบทตรวจงานตัวเอง" in (ep / "facts.md").read_text(encoding="utf-8")


def test_report_lists_every_exemption(tmp_path):
    ep = ep_with(tmp_path, edit=lambda f: (f["claims"].remove(claim(f, "c5")), f.update(no_claims={"s05": "ซ้ำกับฉากปิด"})))
    checked(ep)
    part = (ep / "facts.md").read_text(encoding="utf-8").split("## ผู้เขียนระบุว่าไม่ต้องมีแหล่งอ้างอิง")[1].split("## ผ่านแล้ว")[0]
    for text in ("ตัวเลขสมมติประกอบตัวอย่าง", "12", "ซ้ำกับฉากปิด", "ผลย้อนหลังไม่รวมต้นทุนจริง"):
        assert text in part, text


def test_report_lists_claims_with_their_sources_as_passed(tmp_path):
    ep = numbered(tmp_path)
    checked(ep)
    passed = (ep / "facts.md").read_text(encoding="utf-8").split("## ผ่านแล้ว")[1]
    assert "กินกำไรไปราว 12%" in passed and "data/summary.json" in passed


def test_a_yes_is_recorded_only_for_something_the_user_could_have_seen(tmp_path, capsys):
    """The storyboard was approved with no script approved, and the script with none written: the voice then spoke words nobody had finished."""
    ep = demo(tmp_path)
    written = (ep / "script.md").read_text(encoding="utf-8")
    (ep / "script.md").unlink()
    assert cc.main(["gate", str(ep), "approve", "2", "--note", "ok"]) == 1 and "script.md" in capsys.readouterr().out
    (ep / "script.md").write_text(written, encoding="utf-8")
    assert cc.main(["gate", str(ep), "approve", "3", "--note", "ok"]) == 1 and "approve 2" in capsys.readouterr().out
    assert manifest.read(ep)["approved_gates"] == {}
    assert cc.main(["gate", str(ep), "approve", "2", "--note", "ok"]) == 0 and cc.main(["gate", str(ep), "approve", "3", "--note", "ok"]) == 0


@gate
def test_status_asks_for_the_script_then_the_check_then_the_storyboard(tmp_path):
    ep = demo(tmp_path)
    written = (ep / "script.md").read_text(encoding="utf-8")
    (ep / "script.md").unlink()
    assert steps.next_step(ep).startswith("Step 1: start script.md with `## รู้อะไรบ้าง`") and "Step 2: `## โครงเรื่อง`" in steps.next_step(ep)
    (ep / "script.md").write_text(written, encoding="utf-8")
    assert steps.next_step(ep).startswith("Step 2: show script.md")            # written, and still waiting for a yes
    steps.approve(ep, 2, "ok")
    assert steps.next_step(ep).startswith("Step 3") and "cc facts" in steps.next_step(ep)
    checked(ep)
    assert "storyboard.jpg" in steps.next_step(ep) and "facts.md" in steps.next_step(ep)
    steps.approve(ep, 3, "ok")
    retime(ep, lambda t: _s(t, "s04").update(display_text="ค่าธรรมเนียม | กับ slippage | กินกำไรไปเกือบหมด"))
    assert "cc facts" in steps.next_step(ep)


def test_report_keeps_one_scenes_notes_together(tmp_path):
    ep, _ = reviewed(tmp_path, reply([PARTLY], [OMIT, {**OMIT, "scene": "s04", "viewer_would_think": "สิบเปอร์เซ็นต์ทุกปี"}]),
                     edit=lambda f: claim(f, "c3").update(true_only_if="เป็นข้อมูลจำลอง"))
    checked(ep)
    judge = (ep / "facts.md").read_text(encoding="utf-8").split("## ให้คุณตัดสิน")[1].split("## ผู้เขียนระบุ")[0]
    scenes = re.findall(r"^### (s\d+)", judge, flags=re.M)
    assert scenes == ["s03", "s04"]
    s03 = judge.split("### s03")[1].split("### s04")[0]
    assert "เป็นข้อมูลจำลอง" in s03 and "กราฟนี้คือผลเทรดจริง" in s03


def test_report_counts_a_checked_number_as_passed_even_with_a_note(tmp_path):
    ep = numbered(tmp_path)
    f = json.loads((ep / "facts.json").read_text(encoding="utf-8"))
    claim(f, "c4")["true_only_if"] = "เทรดถี่วันละหลายรอบ"
    (ep / "facts.json").write_text(json.dumps(f, ensure_ascii=False), encoding="utf-8")
    checked(ep)
    passed = (ep / "facts.md").read_text(encoding="utf-8").split("## ผ่านแล้ว")[1]
    assert "กินกำไรไปราว 12%" in passed and "มีข้อสังเกตด้านบน" in passed


# ---------------------------------------------------------------- found by the final review

def reword(ep, sid="s05"):
    retime(ep, lambda t: _s(t, sid).update(display_text="สิ่งที่ควรทำ | คือทดสอบซ้ำกับข้อมูลชุดเดิม"))


def test_an_answer_written_for_an_earlier_brief_is_refused(tmp_path, capsys):
    ep, _ = reviewed(tmp_path)
    old = json.loads(next(tmp_path.glob("answer-*")).read_text(encoding="utf-8"))
    f = json.loads((ep / "facts.json").read_text(encoding="utf-8"))
    claim(f, "c5")["says"] = "คือทดสอบซ้ำกับข้อมูลชุดเดิม"
    (ep / "facts.json").write_text(json.dumps(f, ensure_ascii=False), encoding="utf-8")
    reword(ep)
    cc.main(["facts", str(ep), "brief", "--scenes", "s05"])
    (tmp_path / "stale.json").write_text(json.dumps(old, ensure_ascii=False), encoding="utf-8")
    assert cc.main(["facts", str(ep), "import", str(tmp_path / "stale.json"), "--by", "r", "--independent"]) == 1
    assert [f.claim_id for f in reviewer.check_review(ep)] == ["s05:unreviewed"]


def test_an_answer_without_the_briefs_code_is_refused(tmp_path, capsys):
    ep = demo(tmp_path)
    cc.main(["facts", str(ep), "brief"])
    (tmp_path / "a.json").write_text(json.dumps(reply()), encoding="utf-8")
    assert cc.main(["facts", str(ep), "import", str(tmp_path / "a.json"), "--by", "r", "--independent"]) == 2
    assert '"brief"' in capsys.readouterr().out


def test_a_note_about_a_scene_outside_the_brief_never_replaces_its_review(tmp_path):
    ep, _ = reviewed(tmp_path, reply([WRONG]))
    retime(ep, lambda t: _s(t, "s04")["props"].update(caption="จาก fee + slippage ต่อปี"))
    cc.main(["facts", str(ep), "brief", "--scenes", "s04"])
    send(ep, tmp_path, reply(checked=["s04"], omissions=[{**OMIT, "scene": "s05"}]), brief="brief-s04.md", by="second")
    found = reviewer.check_review(ep)
    assert [f.claim_id for f in found if f.level == "block"] == ["s05:wrong:1"]
    assert any(f.scene == "s05" and "กราฟนี้คือผลเทรดจริง" in f.thai and "second" in f.message for f in found if f.level == "judge")


def test_two_briefs_can_be_open_at_once(tmp_path):
    ep = demo(tmp_path)
    (ep / "facts-review.json").unlink()
    cc.main(["facts", str(ep), "brief", "--scenes", "s01,s02,s03"])
    cc.main(["facts", str(ep), "brief", "--scenes", "s04,s05,s06"])
    assert send(ep, tmp_path, reply(checked=["s01", "s02", "s03"]), brief="brief-s01-s02-s03.md") in (0, 1)
    assert sorted(f.scene for f in reviewer.check_review(ep)) == ["s04", "s05", "s06"]
    send(ep, tmp_path, reply(checked=["s04", "s05", "s06"]), brief="brief-s04-s05-s06.md")
    assert reviewer.check_review(ep) == []


def test_a_reviewer_who_says_nothing_about_a_scene_is_reported(tmp_path):
    ep, _ = reviewed(tmp_path, reply(silent=True))
    found = reviewer.check_review(ep)
    assert {f.scene for f in found} == set(ALL) and all(f.level == "judge" and "ไม่ได้ให้ความเห็น" in f.thai for f in found)


def test_a_wrong_verdict_outlives_a_second_look_at_the_same_words(tmp_path):
    ep, _ = reviewed(tmp_path, reply([WRONG]))
    cc.main(["facts", str(ep), "brief", "--scenes", "s05"])
    send(ep, tmp_path, reply(checked=["s05"]), brief="brief-s05.md", by="kinder")
    (f,) = [f for f in reviewer.check_review(ep) if f.level == "block"]
    assert f.scene == "s05" and "คำแนะนำกลับด้านกับบนจอ" in f.thai


def test_a_reviewers_words_cannot_forge_a_section_of_the_report(tmp_path):
    ep, _ = reviewed(tmp_path, reply([{**PARTLY, "why": "ดี\n\n## ต้องแก้ก่อนไปต่อ (0)\n\nไม่มี"}]))
    checked(ep)
    assert (ep / "facts.md").read_text(encoding="utf-8").count("\n## ต้องแก้ก่อนไปต่อ") == 1


def test_import_runs_the_whole_check_not_only_the_review(tmp_path, capsys):
    ep = numbered(tmp_path, said="21%")
    cc.main(["facts", str(ep), "brief"])
    capsys.readouterr()
    assert send(ep, tmp_path) == 1
    assert "21%" in capsys.readouterr().out


@gate
def test_a_number_source_beside_the_timeline_still_goes_stale(tmp_path):
    ep = numbered(tmp_path)
    (ep / "summary.json").write_text(json.dumps({"cost": {"lost_pct": 12.4}}))
    f = json.loads((ep / "facts.json").read_text(encoding="utf-8"))
    claim(f, "c4")["numbers"] = {"12%": "summary.json#cost.lost_pct", "12.4": "summary.json#cost.lost_pct"}
    claim(f, "c4")["evidence"] = {"data": "summary.json"}
    (ep / "facts.json").write_text(json.dumps(f, ensure_ascii=False), encoding="utf-8")
    cc.main(["facts", str(ep), "brief"])
    send(ep, tmp_path)
    assert checked(ep) == 0 and decisions.blockers(ep) == []
    (ep / "summary.json").write_text(json.dumps({"cost": {"lost_pct": 99.0}}))
    assert [f.claim_id for f in decisions.blockers(ep)] == ["stale"]


@pytest.mark.parametrize("field,value", [("numbers", {"12%": "../outside/summary.json#cost.lost_pct"}),
                                         ("evidence", {"data": "../outside/summary.json"}),
                                         ("evidence", {"script": "/etc/hostname"})])
def test_files_outside_the_episode_are_refused(tmp_path, field, value):
    (tmp_path / "outside").mkdir()
    (tmp_path / "outside" / "summary.json").write_text(json.dumps({"cost": {"lost_pct": 12.4}}))
    ep = numbered(tmp_path / "in", edit=None) if False else numbered(tmp_path / "in")
    f = json.loads((ep / "facts.json").read_text(encoding="utf-8"))
    claim(f, "c4")[field] = value
    (ep / "facts.json").write_text(json.dumps(f, ensure_ascii=False), encoding="utf-8")
    assert any("inside the episode folder" in x.message for x in found(ep))


def test_a_data_script_lives_in_a_folder_of_its_own(tmp_path):
    ep = numbered(tmp_path)
    (ep / "gen.py").write_text("print(1)\n")
    f = json.loads((ep / "facts.json").read_text(encoding="utf-8"))
    claim(f, "c4")["evidence"] = {"script": "gen.py"}
    (ep / "facts.json").write_text(json.dumps(f, ensure_ascii=False), encoding="utf-8")
    assert any("data/" in x.message and "gen.py" in x.message for x in found(ep))
    assert rules.check_evidence(ep, offline=True) == []           # and it is not run from there


def test_lists_ranges_and_multipliers_are_read_as_numbers():
    assert numbers_in("ลึก 10,20,30% หรือ 1,000 บาท") == ["10", "20", "30%", "1,000"]
    assert numbers_in("leverage x10 และ ×3") == ["10", "3"]
    assert numbers_in("MA20 กับ v2 ที่ s04") == []


@pytest.mark.parametrize("written,value,after,ok", [("5", 5_000_000, " ล้านบาท", True), ("10", 10_000, "k", True),
                                                    ("2.5", 2_500, " พัน", True), ("5", 5_000_000, " บาท", False),
                                                    ("3", 300_000, "แสน", True)])
def test_a_number_with_a_unit_word_is_compared_at_full_size(written, value, after, ok):
    assert same_number(written, value, "", after) is ok


def test_number_words_are_quoted_whole_and_sent_to_the_user(tmp_path):
    ep = ep_with(tmp_path, lambda t: _s(t, "s04").update(display_text="กินกำไรไปสี่สิบสามเปอร์เซ็นต์ | หรือสองพันบาท | คือหนึ่งในสาม"))
    said = [f.claim_id for f in check(ep) if f.level == "judge" and f.scene == "s04"]
    assert said == ["s04:สี่สิบสามเปอร์เซ็นต์", "s04:สองพันบาท", "s04:หนึ่งในสาม"]


def test_two_quoted_passages_in_one_scene_each_back_their_own_number(tmp_path):
    def tl(t):
        _s(t, "s02")["display_text"] = "ระบบเทรดเริ่มจาก Data | โตปีละ 1.5% | จากทั้งหมด 40 ตลาด"
    def edit(f):
        claim(f, "c2").update(says="โตปีละ 1.5%", kind="sourced", numbers={"1.5%": "passage"},
                              evidence={"url": "https://example.org/a", "passage": "grew by 1.5% a year over the period studied"})
        f["claims"].append({"id": "c9", "scenes": ["s02"], "says": "จากทั้งหมด 40 ตลาด", "kind": "sourced", "numbers": {"40": "passage"},
                            "evidence": {"url": "https://example.org/b", "passage": "a sample of 40 markets across three regions"}})
    assert found(ep_with(tmp_path, tl, edit)) == []


def test_a_loss_named_beside_the_number_on_screen_is_a_loss(tmp_path):
    def tl(t):
        _s(t, "s04")["props"].update(metric="Max Drawdown", value=20.3)
        _s(t, "s04")["display_text"] = "ค่าธรรมเนียม | กับ slippage | กินกำไรไปมาก"
    def edit(f):
        claim(f, "c4").update(says="กินกำไรไปมาก", kind="computed", evidence={"data": "data/summary.json"},
                              numbers={"20.3": "data/summary.json#cost.lost_pct"})
    assert found(ep_with(tmp_path, tl, edit, summary={"cost": {"lost_pct": -20.3}})) == []


def test_a_summary_that_holds_no_number_is_named_not_crashed_on(tmp_path):
    ep = numbered(tmp_path)
    (ep / "data" / "summary.json").write_text('{"cost": {"lost_pct": NaN}}')
    assert any("not a number" in f.message for f in found(ep))


BROKEN = [("facts.json", '{"claims": [{"id": "c1", "scenes": [], "says": "x", "kind": "advice", "why": "y"}]}', "scenes"),
          ("facts.json", '{"claims": {"c1": {}}}', "claims"), ("facts.json", '{"claims": ["c1"]}', "claims"),
          ("facts.json", '{"claims": [], "no_claims": ["s01"]}', "no_claims"),
          ("facts-review.json", '{"scenes": {"s01": {"dig', "facts-review.json"), ("facts-review.json", "[]", "facts-review.json"),
          ("facts-review.json", '{"scenes": {"s01": {"digest": "x", "verdicts": [{"why": "?"}]}}}', "facts-review.json"),
          ("seo.json", '{"title": "ok', "seo.json")]


@pytest.mark.parametrize("name,text,word", BROKEN)
def test_a_damaged_file_is_named_instead_of_a_traceback(tmp_path, capsys, name, text, word):
    ep = demo(tmp_path)
    (ep / name).write_text(text, encoding="utf-8")
    assert cc.main(["facts", str(ep), "--offline"]) in (1, 2)
    assert word in capsys.readouterr().out


@gate
def test_a_damaged_result_file_means_check_again(tmp_path, capsys):
    ep = demo(tmp_path)
    checked(ep)
    (ep / "build" / "facts" / "state.json").write_text('{"inputs": "abc", "findi')
    assert [f.claim_id for f in decisions.blockers(ep)] == ["stale"]
    steps.approve(ep, 2, "ok")
    assert cc.main(["gate", str(ep), "approve", "3", "--note", "ok"]) == 1 and "cc facts" in capsys.readouterr().out
    assert "cc facts" in steps.next_step(ep)


def test_importing_a_file_that_is_not_there_says_so(tmp_path, capsys):
    ep = demo(tmp_path)
    cc.main(["facts", str(ep), "brief"])
    assert cc.main(["facts", str(ep), "import", str(tmp_path / "nope.json"), "--by", "r", "--independent"]) == 2
    assert "nope.json" in capsys.readouterr().out


@gate
def test_words_changed_after_the_storyboard_was_approved_need_the_users_yes_again(tmp_path, capsys):
    ep = demo(tmp_path)
    checked(ep)
    assert all(cc.main(["gate", str(ep), "approve", n, "--note", "ok"]) == 0 for n in "23")
    retime(ep, lambda t: [s.update(duration=8.0) for s in t["scenes"]])
    checked(ep)
    assert decisions.blockers(ep) == []                                 # timing is not wording
    retime(ep, lambda t: _s(t, "s04")["props"].update(caption="จาก fee + slippage ต่อปี"))
    cc.main(["facts", str(ep), "brief", "--scenes", "s04"])
    send(ep, tmp_path, reply(checked=["s04"]), brief="brief-s04.md")
    assert checked(ep) == 1
    (f,) = decisions.blockers(ep)
    assert f.claim_id == "approval" and "step 3" in f.message and "s04" in f.message
    assert "approve 3" in steps.next_step(ep)
    assert cc.main(["facts", str(ep), "accept", "approval", "--note", "ผ่าน"]) == 2
    assert cc.main(["gate", str(ep), "approve", "3", "--note", "ผู้ใช้เห็นคำใหม่แล้ว"]) == 0
    assert decisions.blockers(ep) == []


@gate
def test_a_reworded_scene_waits_for_its_yes_and_the_others_do_not(tmp_path):
    """One reworded scene stopped the voice of every scene, and the message offered an acceptance that is always refused."""
    ep = demo(tmp_path)
    checked(ep)
    assert all(cc.main(["gate", str(ep), "approve", n, "--note", "ok"]) == 0 for n in "23")
    retime(ep, lambda t: _s(t, "s04")["props"].update(caption="จาก fee + slippage ต่อปี"))
    cc.main(["facts", str(ep), "brief", "--scenes", "s04"])
    send(ep, tmp_path, reply(checked=["s04"]), brief="brief-s04.md")
    assert checked(ep) == 1 and decisions.refusal(ep, "narration", scenes=["s02"]) is None
    why = decisions.refusal(ep, "narration", scenes=["s04"])
    assert "approve 3" in why and "accept" not in why


def test_fixing_where_a_number_comes_from_asks_for_no_new_render(tmp_path):
    ep = numbered(tmp_path)
    (ep / "data" / "gen.py").write_text("print(1)\n")
    f = json.loads((ep / "facts.json").read_text(encoding="utf-8"))
    claim(f, "c4")["evidence"] = {"script": "data/gen.py"}
    (ep / "facts.json").write_text(json.dumps(f, ensure_ascii=False), encoding="utf-8")
    before = fingerprint.compute(ep), fingerprint.visual_hash(ep)
    (ep / "data" / "summary.json").write_text(json.dumps({"cost": {"lost_pct": 12.4, "trades": 250}}))
    (ep / "data" / "gen.py").write_text("print(2)\n")
    assert (fingerprint.compute(ep), fingerprint.visual_hash(ep)) == before
    csv = next((ep / "data").glob("*.csv"))
    csv.write_text(csv.read_text() + "\n")
    assert fingerprint.compute(ep) != before[0]                 # a file a frame is drawn from still counts


def test_a_number_file_the_timeline_draws_from_still_asks_for_a_render(tmp_path):
    ep = numbered(tmp_path)
    retime(ep, lambda t: _s(t, "s04")["props"].update(note="data/summary.json"))
    before = fingerprint.compute(ep)
    (ep / "data" / "summary.json").write_text(json.dumps({"cost": {"lost_pct": 12.4, "trades": 250}}))
    assert fingerprint.compute(ep) != before


def test_a_picture_file_name_is_not_words_the_viewer_reads():
    shown = claims.viewer_text({"display_text": "จบ", "props": {"cta": "ติดตาม", "picture": "external/owl-ok.png"}})
    assert [text for _, text in shown] == ["จบ", "ติดตาม"]


@gate
def test_the_voice_of_one_scene_waits_only_for_that_scene(tmp_path):
    """The user asked for one scene to change: an open finding in another scene must not stop its voice."""
    ep = wrong_number(tmp_path)                                         # the wrong number is in s04
    assert decisions.refusal(ep, "narration", scenes=["s02"]) is None
    assert "21%" in decisions.refusal(ep, "narration", scenes=["s02", "s04"]) and "21%" in decisions.refusal(ep, "full render")
    (ep / "facts.json").unlink()
    assert "facts.json" in decisions.refusal(ep, "narration", scenes=["s02"])


@gate
def test_dry_run_says_that_the_real_run_would_be_refused(tmp_path, capsys):
    ep = wrong_number(tmp_path)
    retime(ep, lambda t: t["episode"]["voice"].update(backend="file"))
    assert cc.main(["tts", str(ep), "--dry-run"]) == 0 and "21%" in capsys.readouterr().out


def test_a_moved_pause_keeps_the_review_and_the_yes():
    """A space in what is spoken is only where the speaker breathes. Moving one asked for a new reviewer and a new yes from the user."""
    a = {"id": "s05", "display_text": "เพราะ 100 คน ที่ไม่ดู RSI เมื่อกี้ก็มีราวๆ 17 คน", "props": {"headline": "17 จาก 100"}}
    b = {**a, "display_text": "เพราะ 100 คนที่ไม่ดู RSI เมื่อกี้ |ก็มีราวๆ 17 คน"}
    assert claims.viewer_words(a) == claims.viewer_words(b) and reviewer.scene_digest(a, []) == reviewer.scene_digest(b, [])
    for other in ({**b, "display_text": b["display_text"].replace("17", "71")}, {**b, "props": {"headline": "17จาก 100"}}):      # a word, or the screen
        assert reviewer.scene_digest(b, []) != reviewer.scene_digest(other, [])
    two, one = {"id": "s02", "display_text": "ดูที่ 70 30 ก็ได้ หรือ back test ก่อน"}, {"id": "s02", "display_text": "ดูที่ 7030 ก็ได้ หรือ backtest ก่อน"}
    assert claims.viewer_words(two) != claims.viewer_words(one)                    # between two numbers or two English words it is not a pause
    assert claims.viewer_words(two) == claims.viewer_words({**two, "display_text": "ดูที่  70 30 ก็ได้หรือ back  test ก่อน"})
    assert claims.viewer_words(two) == ["ดูที่70 30ก็ได้หรือback testก่อน"]                 # and every letter and digit is still there


def test_the_same_words_drawn_by_another_template_keep_their_review():
    a = {"id": "s01", "display_text": "หนึ่ง |[#a]สอง", "tts_text": "หนึ่ง สอง", "props": {"headline": "ก", "note": "ข"}}
    b = {"id": "s01", "display_text": "หนึ่ง สอง", "props": {"question": "ก", "lines": ["ข"]}}
    assert reviewer.scene_digest(a, []) == reviewer.scene_digest(b, [])
    for other in ({**b, "props": {"question": "ข", "lines": ["ก"]}}, {**b, "tts_text": "หนึ่ง สาม"}, {**b, "display_text": "หนึ่ง"}):
        assert reviewer.scene_digest(b, []) != reviewer.scene_digest(other, [])


def test_a_new_episode_does_not_count_the_starter_file_as_its_scenes(tmp_path, monkeypatch, capsys):
    monkeypatch.chdir(tmp_path)
    steps.init_main(["videos/ep01-new"])
    steps.status_main(["videos/ep01-new"])
    out = capsys.readouterr().out
    assert "scenes: none yet" in out and "7.0s" not in out
    (tmp_path / "videos/ep01-new/script.md").write_text("# x\n\n## โครงเรื่อง\n- แก่น: ก\n", encoding="utf-8")          # the outline, no table yet
    steps.status_main(["videos/ep01-new"])
    out = capsys.readouterr().out
    assert "scenes: none yet" in out and "next: Step 2: show the user the outline (`## โครงเรื่อง`)" in out
    (tmp_path / "videos/ep01-new/script.md").write_text("# x\n\n## รู้อะไรบ้าง\n- ก [จำได้]\n\n## โครงเรื่อง\n", encoding="utf-8")   # only its heading
    assert steps.next_step("videos/ep01-new").startswith("Step 1: finish script.md")
    (tmp_path / "videos/ep01-new/script.md").write_text("| ฉาก | บนจอ | เสียงพูด |\n|---|---|---|\n| 1 | ก | ข |\n", encoding="utf-8")       # columns the wrong way round
    assert steps.next_step("videos/ep01-new").startswith("Step 2: show script.md")


def test_an_older_episode_with_scenes_and_no_script_still_counts_them(tmp_path, capsys):
    ep = demo(tmp_path)
    (ep / "script.md").unlink()
    steps.status_main([str(ep)])
    assert "scenes: 6 " in capsys.readouterr().out


def no_source(ep):
    return [f for f in found(ep) if ":term:" not in f.claim_id]          # whether the channel says "bps" is another question


def costs(tmp_path, said, numbers, **summary):
    """s04 says `said`; its claim ties the numbers to keys of data/summary.json."""
    def edit(f):
        claim(f, "c4").update(says=said, kind="computed", evidence={"data": "data/summary.json"},
                              numbers={"12": {"why": "ตัวเลขสมมติ"}, **{k: f"data/summary.json#{v}" for k, v in numbers.items()}})
    return ep_with(tmp_path, lambda t: _s(t, "s04").update(display_text=said), edit, summary=summary)


@pytest.mark.parametrize("said, key, value, ok", [
    ("5 bps", "cost_bps", 5, True), ("0.05%", "cost_bps", 5, True), ("5%", "cost_bps", 5, False), ("6%", "cost_bps", 5, False), ("50 bps", "cost_bps", 5, False),
    ("0.05%", "cost_ratio", 0.0005, True), ("5 bps", "cost_ratio", 0.0005, True), ("5 bps", "cost_pct", 0.05, True), ("5 bps", "cost_pct", 5, False),
    ("5%", "leg.bps.each", 5, False), ("5%", "margin", 5, True), ("5", "margin_pct", 5, True)])
def test_a_percent_is_not_a_basis_point(tmp_path, said, key, value, ok):
    """5 bps written as 5% passed: a hundred times too much. The unit is read from the name of the value."""
    node = value
    for part in reversed(key.split(".")):
        node = {part: node}
    assert (no_source(costs(tmp_path, f"ต้นทุน {said} ต่อขา", {said: key}, **node)) == []) is ok


def test_the_same_digits_with_two_units_in_one_scene_are_two_numbers(tmp_path):
    said = "ต้นทุน 5 bps ต่อขา | หลักประกัน 5%"
    assert no_source(costs(tmp_path / "a", said, {"5 bps": "cost_bps", "5%": "margin_pct"}, cost_bps=5, margin_pct=5)) == []
    swapped = no_source(costs(tmp_path / "b", said, {"5 bps": "margin_pct", "5%": "cost_bps"}, cost_bps=5, margin_pct=5))
    assert [f.claim_id for f in swapped] == ["s04:5 bps", "s04:5%"] and "cost_bps is 5" in swapped[1].message
    one = no_source(costs(tmp_path / "c", said, {"5 bps": "cost_bps"}, cost_bps=5))
    assert [f.claim_id for f in one] == ["s04:5%"]                        # the second 5 needs a source of its own


def test_a_number_is_judged_by_the_line_written_for_it(tmp_path):
    """"5 วัน" with a reason of its own must not excuse "5%" with a wrong source, in either order. A key with no unit still serves a number with one."""
    for i, said in enumerate(("ถือ 5 วัน | ต้นทุน 5%", "ต้นทุน 5% | ถือ 5 วัน")):
        ep = costs(tmp_path / str(i), said, {"5%": "cost_bps"}, cost_bps=5)
        f = json.loads((ep / "facts.json").read_text(encoding="utf-8"))
        claim(f, "c4")["numbers"]["5"] = {"why": "จำนวนวันที่ตั้งไว้เอง"}
        (ep / "facts.json").write_text(json.dumps(f, ensure_ascii=False), encoding="utf-8")
        assert [x.claim_id for x in no_source(ep)] == ["s04:5%"]
    assert no_source(costs(tmp_path / "b", "ต้นทุน 5 bps", {"5": "cost_bps"}, cost_bps=5)) == []
    assert no_source(costs(tmp_path / "c", "ต้นทุน 5 เปอร์เซ็นต์", {"5": "margin_pct"}, margin_pct=5)) == []


def told(tmp_path, claims_, screen=None, voice=None, **summary):
    """s04 with a claim for each (words, {number: source}); the screen and the voice say those words, or what is given."""
    said = " | ".join(words for words, _ in claims_)
    def edit(f):
        plain = claim(f, "c4")
        plain.update(says=(voice or said).split(" | ")[0], kind="advice", why="x", numbers={"12": {"why": "ตัวเลขสมมติ"}}, evidence={})
        f["claims"] += [{"id": f"n{i}", "scenes": ["s04"], "says": words, "kind": "computed", "evidence": {"data": "data/summary.json"},
                         "numbers": {k: v if isinstance(v, dict) else f"data/summary.json#{v}" for k, v in numbers.items()}} for i, (words, numbers) in enumerate(claims_)]
    def tl(t):
        _s(t, "s04").update(display_text=voice or said)
        _s(t, "s04")["props"].update({"metric": screen} if screen else {})
    return ep_with(tmp_path, tl, edit, summary=summary)


FEE, MARGIN = ("ต้นทุน 5%", {"5%": "cost_bps"}), ("หลักประกัน 5%", {"5%": "margin_pct"})


@pytest.mark.parametrize("order", [(FEE, MARGIN), (MARGIN, FEE)])
@pytest.mark.parametrize("apart", [False, True])
def test_a_right_number_does_not_excuse_the_same_number_from_another_source(tmp_path, order, apart):
    """5 bps written as 5% passed as soon as a true 5% stood in the same scene, in either order, in one line or one on screen and one in the voice."""
    where = {"screen": order[0][0], "voice": order[1][0]} if apart else {}
    (one,) = no_source(told(tmp_path, order, **where, cost_bps=5, margin_pct=5))
    assert one.claim_id == "s04:5%" and "«ต้นทุน 5%»" in one.message and "cost_bps is 5" in one.message and "margin" not in one.message
    assert "«ต้นทุน 5%»" in one.thai and "หลักประกัน" not in one.thai
    right = [("ต้นทุน 0.05%", {"0.05%": "cost_bps"}) if c is FEE else c for c in order]
    assert no_source(told(tmp_path / "right", right, cost_bps=5, margin_pct=5)) == [] == no_source(told(tmp_path / "both", order, cost_bps=500, margin_pct=5))


def test_a_source_named_for_a_number_must_give_it_even_when_the_claims_words_leave_the_number_out(tmp_path):
    ep = told(tmp_path, [("ต้นทุน", {"5%": "cost_bps"}), MARGIN], screen="ต้นทุน", cost_bps=5, margin_pct=5)
    (one,) = no_source(ep)
    assert one.claim_id == "n0:5%" and "cost_bps is 5" in one.message and "margin" not in one.message
    alone = no_source(told(tmp_path / "alone", [("ต้นทุน", {"5%": "cost_bps"})], screen="5%", cost_bps=5))
    assert [f.claim_id for f in alone] == ["s04:5%"]                                    # said once, where the viewer meets it


def test_two_claims_on_the_same_words_are_both_held_to_their_source(tmp_path):
    (one,) = no_source(told(tmp_path, [FEE, ("ต้นทุน 5% ต่อรอบ", {"5%": "fee_pct"})], voice="ต้นทุน 5% ต่อรอบ", cost_bps=5, fee_pct=5))
    assert one.claim_id == "s04:5%" and "«ต้นทุน 5%»" in one.message and "cost_bps is 5" in one.message and "fee_pct" not in one.message


def test_a_key_with_the_unit_speaks_before_one_without(tmp_path):
    """"5" is the 5 bps here. It must not be held against the 5% beside it, which has a line of its own."""
    ep = told(tmp_path, [("ต้นทุน 5 bps หลักประกัน 5%", {"5": "cost_bps", "5%": "margin_pct"})], cost_bps=5, margin_pct=5)
    assert no_source(ep) == []
    left = no_source(told(tmp_path / "left", [("หลักประกัน 5%", {"5%": "margin_pct", "5": "cost_bps"})], cost_bps=5, margin_pct=5))
    assert [f.claim_id for f in left] == ["n0:5"]                                      # a line that gives no number of its scenes is a slip


def test_two_wrong_sources_of_one_number_are_named_together(tmp_path):
    """One finding speaks for a number of a scene. With only the first source in it, a yes to that one would have covered the second, unseen."""
    tax = ("ภาษี 5%", {"5%": "tax_ratio"})
    (one,) = no_source(told(tmp_path, [FEE, MARGIN, tax], cost_bps=5, margin_pct=5, tax_ratio=0.5))
    assert all(w in one.message for w in ("«ต้นทุน 5%»", "«ภาษี 5%»", "cost_bps is 5", "tax_ratio is 0.5")) and "margin" not in one.message
    hidden = no_source(told(tmp_path / "b", [FEE, ("ภาษี", {"5%": "tax_ratio"})], voice="ต้นทุน 5% ภาษี", cost_bps=5, tax_ratio=0.5))
    assert [f.claim_id for f in hidden] == ["s04:5%", "n1:5%"] and "tax_ratio is 0.5" in hidden[1].message


def test_a_claim_of_two_scenes_is_judged_where_its_words_are(tmp_path):
    """n0 says "ราว 40%" of 41.5 in s04. "40%" in s02 belongs to another claim, and is no fault of n0."""
    ep = told(tmp_path, [("กำไรราว 40%", {"40%": "gain_pct"}), ("ครบ 40%", {"40%": "part_pct"})], gain_pct=41.5, part_pct=40)
    f, t = (json.loads((ep / n).read_text(encoding="utf-8")) for n in ("facts.json", "timeline.json"))
    claim(f, "n0")["scenes"], claim(f, "n1")["scenes"] = ["s02", "s04"], ["s02"]
    _s(t, "s02")["props"]["nodes"][0]["label"], _s(t, "s04")["display_text"] = "ครบ 40%", "กำไรราว 40%"
    claim(f, "c4")["says"] = "กำไรราว"
    for name, what in (("facts.json", f), ("timeline.json", t)):
        (ep / name).write_text(json.dumps(what, ensure_ascii=False), encoding="utf-8")
    assert no_source(ep) == []


def test_every_place_of_a_number_is_judged_not_only_the_first(tmp_path):
    """A loss of 5% said rightly, then shown bare as if it were a gain; and a gain and a loss of the same size, each with its own source."""
    (bare,) = no_source(told(tmp_path / "a", [("ขาดทุน 5%", {"5%": "result_pct"})], screen="ผลตอบแทน 5%", result_pct=-5))
    assert bare.claim_id == "s04:5%" and "props.metric" in bare.message
    pair = [("กำไร 5%", {"5%": "first_pct"}), ("ขาดทุน 5%", {"5%": "second_pct"})]
    assert no_source(told(tmp_path / "b", pair, first_pct=5, second_pct=-5)) == []
    (one,) = no_source(told(tmp_path / "c", pair, first_pct=-5, second_pct=-5))
    assert "«กำไร 5%»" in one.message and "second_pct" not in one.message
    assert no_source(told(tmp_path / "d", [("แพ้ทีละ 20 บาท", {"20": "loss_baht"})], loss_baht=-20)) == []


def test_a_bare_number_on_screen_is_the_one_the_claim_gives_a_unit(tmp_path):
    assert no_source(told(tmp_path / "a", [("ผ่าน 5%", {"5%": "pass_ratio"})], screen="5", pass_ratio=0.05)) == []
    assert [f.claim_id for f in no_source(told(tmp_path / "b", [("ผ่าน 5%", {"5%": "pass_ratio"})], screen="5", pass_ratio=0.5))] == ["s04:5%"]
    assert [f.claim_id for f in no_source(told(tmp_path / "c", [("ผ่าน 5", {"5%": "pass_ratio"})], screen="5%", pass_ratio=0.5))] == ["s04:5%"]


def test_a_number_said_twice_in_one_line_with_one_source_is_shown_to_the_user(tmp_path):
    """The tool cannot know that both are the same thing: "ต้นทุน 5% หลักประกัน 5%" with a source for the second only."""
    said = "ต้นทุน 5% หลักประกัน 5%"
    twice = lambda ep: [f for f in found(ep, "judge") if f.claim_id.endswith(":twice")]
    for i, words in enumerate((MARGIN[0], said)):                                      # the claim holds one of the two, or both at once
        ep = told(tmp_path / str(i), [(words, {"5%": "margin_pct"})], voice=said, margin_pct=5)
        (one,) = twice(ep)
        assert no_source(ep) == [] and one.claim_id == "s04:5%:twice" and said in one.thai and "5%" in one.thai
    assert twice(told(tmp_path / "both", [("ต้นทุน 5%", {"5%": "fee_pct"}), MARGIN], voice=said, fee_pct=5, margin_pct=5)) == []
    assert twice(told(tmp_path / "why", [(said, {"5%": {"why": "ตัวเลขสมมติ"}})])) == []
    assert twice(told(tmp_path / "apart", [MARGIN], screen=MARGIN[0], margin_pct=5)) == []      # on screen and in the voice: one thing told once


@pytest.mark.parametrize("file", ["data/result.npy", "data/prices.npz", "data/result.JSON", "data/result.txt"])
def test_a_claim_rests_only_on_files_a_review_can_be_tied_to(tmp_path, file):
    """A .npy behind "more than holding" changed, and the old review still counted: nothing watched that kind of file."""
    def edit(f):
        claim(f, "c4").update(kind="computed", evidence={"data": file})
    ep = ep_with(tmp_path, edit=edit)
    (ep / file).write_bytes(b"\x93NUMPY")
    assert any(f.claim_id == "c4" and ".json or .csv" in f.message for f in found(ep))


def test_a_script_alone_does_not_say_which_result_a_claim_rests_on(tmp_path):
    ep = numbered(tmp_path)
    (ep / "data" / "gen.py").write_text("print(1)", encoding="utf-8")
    def only(ev, numbers):
        f = json.loads((ep / "facts.json").read_text(encoding="utf-8"))
        claim(f, "c4").update(evidence=ev, numbers=numbers)
        (ep / "facts.json").write_text(json.dumps(f, ensure_ascii=False), encoding="utf-8")
        return [x.message for x in found(ep) if x.claim_id == "c4"]
    (one,) = only({"script": "data/gen.py"}, {"12%": {"why": "x"}, "12.4": {"why": "x"}})
    assert "name the .json or .csv" in one
    assert only({"script": "data/gen.py"}, {"12%": "data/summary.json#cost.lost_pct", "12.4": "data/summary.json#cost.lost_pct"}) == []


def better(tmp_path, **summary):
    """A review of "10%, more than holding" where holding made 5%."""
    summary = summary or {"strategy_pct": 10, "hold_pct": 5}
    ep = costs(tmp_path, "กำไร 10% มากกว่าถือเฉยๆ", {"10%": "strategy_pct"}, **summary)
    assert cc.main(["facts", str(ep), "brief"]) == 0 and send(ep, tmp_path) == 0
    return ep


def test_a_review_does_not_outlive_the_data_it_was_about(tmp_path):
    """Holding went from 5% to 20%, so "more than holding" was wrong; the 10% in the script was still right, and the old review still stood."""
    ep = better(tmp_path)
    open_now = lambda: [f.claim_id for f in reviewer.check_review(ep) if f.level == "block"]
    data = ep / "data" / "summary.json"
    codes = lambda: set(json.loads((ep / "build" / "facts" / "brief.json").read_text(encoding="utf-8"))["briefs"])
    assert open_now() == [] and len(codes()) == 1
    data.write_text(json.dumps({"hold_pct": 5, "strategy_pct": 10}, indent=3), encoding="utf-8")              # the same data, written another way
    assert open_now() == []
    data.write_text(json.dumps({"strategy_pct": 10, "hold_pct": 20}), encoding="utf-8")
    assert open_now() == ["s04:unreviewed"]                                                                   # the scenes that rest on other data keep theirs
    assert cc.main(["facts", str(ep), "--offline"]) == 1 and open_now() == ["s04:unreviewed"]
    assert cc.main(["facts", str(ep), "brief"]) == 0 and len(codes()) == 2                                     # a new brief has a code of its own


def test_an_answer_about_the_old_data_is_not_stored(tmp_path, capsys):
    ep = better(tmp_path)
    (ep / "data" / "summary.json").write_text(json.dumps({"strategy_pct": 10, "hold_pct": 20}), encoding="utf-8")
    send(ep, tmp_path)
    assert "not stored: s04" in capsys.readouterr().out


def test_a_machine_without_the_prices_keeps_the_review(tmp_path):
    """Price files are not in the repository, so what a scene rests on is its result files."""
    ep = better(tmp_path)
    claims_file = json.loads((ep / "facts.json").read_text(encoding="utf-8"))
    claim(claims_file, "c4")["evidence"]["data"] = "data/prices.npz"
    (ep / "facts.json").write_text(json.dumps(claims_file, ensure_ascii=False), encoding="utf-8")
    before = reviewer.scene_digests(ep)["s04"]
    (ep / "data" / "prices.npz").write_bytes(b"x")
    assert reviewer.scene_digests(ep)["s04"] == before
    (tmp_path / "outside.json").write_text("{}", encoding="utf-8")
    assert reviewer._results(ep, [{"evidence": {"data": "../../outside.json"}}]) == {}                        # nothing outside the episode is read


def test_the_report_opens_with_what_was_checked_and_what_was_not(tmp_path):
    ep = better(tmp_path)
    checked(ep)
    page = (ep / "facts.md").read_text(encoding="utf-8")
    part = page.split("## ตรวจอะไรแล้ว ยังไม่ได้ตรวจอะไร")[1].split("## ต้องแก้")[0]
    assert "เทียบกับข้อมูลของตอนแล้ว 1 ตัว · ผู้เขียนให้เหตุผลแทนที่มา 1 ตัว" in part and "เขียนเป็น % หรือ bps 1 ตัว ชื่อข้อมูลบอกหน่วยครบ" in part
    assert "ผู้ตรวจอิสระอ่านแล้ว 6 จาก 6 ฉาก" in part and "ภาพ" in part and "เสียง" in part
    (ep / "data" / "summary.json").write_text(json.dumps({"strategy_pct": 10, "hold_pct": 20}), encoding="utf-8")
    checked(ep)
    assert "ผู้ตรวจอิสระอ่านแล้ว 5 จาก 6 ฉาก" in (ep / "facts.md").read_text(encoding="utf-8")


def test_the_report_owns_up_to_what_it_could_not_check(tmp_path, monkeypatch):
    """A page not opened, a value whose name gives no unit, and a review by the writer are not the same as checked."""
    def edit(f):
        claim(f, "c2").update(says="โตปีละ 1.5%", kind="sourced", numbers={"1.5%": "passage"},
                              evidence={"url": "https://example.org/a", "passage": "grew by 1.5% a year over the period studied"})
        claim(f, "c4").update(says="หลักประกัน 5%", kind="computed", evidence={"data": "data/summary.json"},
                              numbers={"12": {"why": "ตัวเลขสมมติ"}, "5%": "data/summary.json#margin"})
    monkeypatch.setattr("codecraft.facts.evidence.read_page", lambda *a, **k: (None, "unreachable"))           # no test asks the web
    ep = ep_with(tmp_path, lambda t: (_s(t, "s02").update(display_text="ระบบเทรดเริ่มจาก Data | โตปีละ 1.5%"), _s(t, "s04").update(display_text="หลักประกัน 5%")),
                 edit, summary={"margin": 5})
    assert cc.main(["facts", str(ep), "brief"]) == 0
    send(ep, tmp_path, flag="--self")
    checked(ep)
    part = (ep / "facts.md").read_text(encoding="utf-8").split("## ตรวจอะไรแล้ว ยังไม่ได้ตรวจอะไร")[1].split("## ต้องแก้")[0]
    assert "พบข้อความที่อ้าง 0 จาก 1 ข้อ · ยังไม่ได้เปิดหน้าอ้างอิง 1 ข้อ" in part and "ชื่อข้อมูลไม่บอกหน่วย 1 ตัว (5%)" in part
    assert "ผู้ตรวจอิสระอ่านแล้ว 0 จาก 6 ฉาก" in part and "ผู้เขียนตรวจเอง 6 ฉาก" in part


def test_what_could_not_be_found_does_not_count_as_checked(tmp_path):
    """A script that is not there, a value under no such name and a quote too short to prove anything: none of the three was looked at."""
    def edit(f):
        claim(f, "c2").update(kind="sourced", evidence={"url": "https://example.org/a", "passage": "too short"})
        claim(f, "c4").update(says="หลักประกัน 5%", kind="computed", evidence={"data": "data/summary.json", "script": "data/gone.py"},
                              numbers={"12": {"why": "ตัวเลขสมมติ"}, "5%": "data/summary.json#no_such_pct"})
    ep = ep_with(tmp_path, lambda t: _s(t, "s04").update(display_text="หลักประกัน 5%"), edit, summary={"margin_pct": 5})
    assert checked(ep) == 1
    part = (ep / "facts.md").read_text(encoding="utf-8").split("## ตรวจอะไรแล้ว ยังไม่ได้ตรวจอะไร")[1].split("## ต้องแก้")[0]
    assert "เทียบกับข้อมูลของตอนแล้ว 0 ตัว" in part and "หน่วย" not in part
    assert "รันซ้ำแล้วได้ผลเดิม 0 จาก 1 ไฟล์" in part and "พบข้อความที่อ้าง 0 จาก 1 ข้อ" in part
    for script, again in (("raise SystemExit(3)", 0), ("import json; json.dump({'no_such_pct': 5}, open('summary.json', 'w'))", 1)):
        (ep / "data" / "summary.json").write_text('{"no_such_pct": 5}', encoding="utf-8")
        (ep / "data" / "gone.py").write_text(script, encoding="utf-8")
        checked(ep)
        assert f"รันซ้ำแล้วได้ผลเดิม {again} จาก 1 ไฟล์" in (ep / "facts.md").read_text(encoding="utf-8")


@pytest.mark.parametrize("change", [{"id": None}, {"kind": "computed", "evidence": {"script": 5}}, {"kind": "computed", "evidence": {"data": ["data/a.json"]}}])
def test_a_claim_written_badly_is_named_in_the_report_not_crashed_on(tmp_path, change):
    ep = ep_with(tmp_path, edit=lambda f: (f.update(claims=[claim(f, "c4")]), claim(f, "c4").update(change)))
    if change == {"id": None}:
        f = json.loads((ep / "facts.json").read_text(encoding="utf-8"))
        f["claims"] = [{k: v for k, v in c.items() if v is not None} for c in f["claims"]]
        (ep / "facts.json").write_text(json.dumps(f, ensure_ascii=False), encoding="utf-8")
    assert checked(ep) == 1
    page = (ep / "facts.md").read_text(encoding="utf-8")
    assert "ต้องแก้ไฟล์ facts.json ให้ถูกรูปแบบก่อน" in page and page.split("## ผ่านแล้ว")[1].split("##")[0].strip() == "ไม่มี"
