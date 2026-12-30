"""The channel's settled words: technical terms stay in English, and a term nobody settled stops the script."""
import json

import pytest

import cc
from codecraft.facts import decisions, glossary, reviewer, rules
from helpers import demo, scene as _s
from test_facts import checked, gate, reply, retime, send


def say(tmp_path, words, sid="s04"):
    ep = demo(tmp_path)
    retime(ep, lambda t: _s(t, sid).update(display_text=words))
    return ep


def words(ep, level="block"):
    return [f for f in rules.check(ep) if f.level == level and (":word:" in f.claim_id or ":term:" in f.claim_id)]


def settle(ep, **entry):
    (ep.parent / "glossary.json").write_text(json.dumps({"terms": [entry]}, ensure_ascii=False), encoding="utf-8")


def test_the_demo_uses_only_settled_words(tmp_path):
    assert words(demo(tmp_path)) == []


def test_a_translation_the_channel_does_not_use_blocks(tmp_path):
    (f,) = words(say(tmp_path, "ลองกฎเทรดไป 12 แบบ | แล้วเลือกตัวที่ดีที่สุด"))
    assert f.claim_id == "s04:word:กฎเทรด" and "กลยุทธ์" in f.message and "กลยุทธ์" in f.thai


def test_an_english_term_nobody_settled_blocks(tmp_path):
    (f,) = words(say(tmp_path, "ทดสอบแบบ walk-forward | อีกรอบหนึ่ง"))
    assert f.claim_id == "s04:term:walk-forward" and "glossary.json" in f.message and "คลังคำศัพท์" in f.thai


def test_a_term_is_matched_whole_and_whatever_its_capitals(tmp_path):
    assert words(say(tmp_path / "a", "ตั้ง Stop Loss ไว้ก่อน | แล้วดู Equity Curve")) == []
    (f,) = words(say(tmp_path / "b", "ตั้ง stop order ไว้ก่อน"))
    assert f.claim_id == "s04:term:order"


def test_names_and_single_letters_are_not_terms(tmp_path):
    assert words(say(tmp_path, "แผน A กับแผน B | ใน Data ชุดเดียวกัน")) == []


def test_the_project_settles_a_term_of_its_own(tmp_path):
    ep = say(tmp_path, "ทดสอบแบบ walk-forward | อีกรอบหนึ่ง")
    settle(ep, use="walk-forward", means="ทดสอบไล่ไปทีละช่วง", avoid=["เดินหน้าทดสอบ"])
    assert words(ep) == []
    retime(ep, lambda t: _s(t, "s04").update(display_text="ลองเดินหน้าทดสอบ | อีกรอบหนึ่ง"))
    assert [f.claim_id for f in words(ep)] == ["s04:word:เดินหน้าทดสอบ"]


def test_a_project_entry_replaces_the_channel_entry_for_the_same_word(tmp_path):
    ep = say(tmp_path, "ค่าคอมมิชชั่น | กับ slippage")
    assert [f.claim_id for f in words(ep)] == ["s04:word:ค่าคอมมิชชั่น"]
    settle(ep, use="fee")
    assert words(ep) == []


@gate
def test_settling_a_word_means_checking_again(tmp_path):
    ep = demo(tmp_path)
    assert checked(ep) == 0 and decisions.blockers(ep) == []
    settle(ep, use="slippage", avoid=["slippage"])
    assert [f.claim_id for f in decisions.blockers(ep)] == ["stale"]


@pytest.mark.parametrize("text", ['{"terms": [', '{"terms": "fee"}', '{"terms": [{"means": "no word"}]}', '{"terms": [{"use": "fee", "avoid": "x"}]}'])
def test_a_damaged_glossary_is_named(tmp_path, capsys, text):
    ep = demo(tmp_path)
    (ep.parent / "glossary.json").write_text(text, encoding="utf-8")
    assert checked(ep) == 2 and "glossary.json" in capsys.readouterr().out


def test_the_shipped_glossary_is_sound():
    g = glossary.read(glossary.SHIPPED)
    uses = [t["use"].lower() for t in g["terms"]]
    assert len(uses) == len(set(uses)) and all(t["use"] not in t.get("avoid", []) for t in g["terms"])
    assert {"backtest", "overfitting", "fee", "equity curve", "in-sample", "out-of-sample", "กลยุทธ์"} <= set(uses)
    assert "กฎเทรด" in next(t for t in g["terms"] if t["use"] == "กลยุทธ์")["avoid"]


LANG = {"scene": "s04", "words": "กฎที่ชนะ", "problem": "ฟังเป็นสำนวนแปล คนทั่วไปนึกถึงกฎหมาย", "suggest": "กลยุทธ์ที่ชนะ"}


def test_the_brief_asks_about_language_and_lists_the_settled_words(tmp_path):
    ep = demo(tmp_path)
    cc.main(["facts", str(ep), "brief"])
    text = (ep / "build" / "facts" / "brief.md").read_text(encoding="utf-8")
    assert '"language"' in text and "out-of-sample" in text and "กลยุทธ์" in text and "กฎเทรด" in text


def test_what_the_reviewer_says_about_language_reaches_the_user(tmp_path):
    ep = demo(tmp_path)
    cc.main(["facts", str(ep), "brief"])
    assert send(ep, tmp_path, {**reply(), "language": [LANG]}) == 0
    (f,) = [f for f in reviewer.check_review(ep) if "language" in f.claim_id]
    assert f.level == "judge" and f.claim_id == "s04:language:1"
    assert "กฎที่ชนะ" in f.thai and "สำนวนแปล" in f.thai and "กลยุทธ์ที่ชนะ" in f.thai
    assert "[ภาษา]" in (ep / "facts.md").read_text(encoding="utf-8")


def test_a_language_note_without_its_words_is_refused(tmp_path, capsys):
    ep = demo(tmp_path)
    cc.main(["facts", str(ep), "brief"])
    assert send(ep, tmp_path, {**reply(), "language": [{"scene": "s04", "problem": "?"}]}) == 2
    assert "language[0]" in capsys.readouterr().out


def test_a_wording_the_user_has_not_approved_is_not_called_settled(tmp_path):
    ep = demo(tmp_path)
    settle(ep, use="ค่าธรรมเนียมซื้อขาย", avoid=["ค่าธรรมเนียม"])
    message = words(ep)[0].message
    assert "proposed" in message and "settled word" not in message
    settle(ep, use="ค่าธรรมเนียมซื้อขาย", avoid=["ค่าธรรมเนียม"], approved="ผู้ใช้: ใช้คำนี้")
    assert "settled word" in words(ep)[0].message
