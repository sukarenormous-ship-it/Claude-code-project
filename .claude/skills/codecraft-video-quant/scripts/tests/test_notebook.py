"""The channel's notebook in `cc status` and at the start of a session, and episodes that are closed."""
import json
import os
import shutil
import subprocess

import pytest

from codecraft.episode import manifest
from codecraft.paths import SKILL_DIR
from codecraft.workflow import notebook, steps
from helpers import demo

PAGE = """# สมุดงานของช่อง

ปรับล่าสุด: {when} UTC

## ตอนนี้
- ปรับเครื่องมือ ก้อน 1

## รอเจ้าของช่อง
- คลิป quant คืออะไร: ภาพผ่านไหม

## ทำต่อ
- ก้อน 2

## พักไว้
- คลิปหุ้นไทยวันจันทร์
- divergence

## ตัดสินแล้ว
- 2026-12-30 Short ไม่เกิน 3 นาที
"""


@pytest.fixture
def channel(tmp_path, monkeypatch):
    """One episode under videos/, made on 2026-12-30, and the folder commands are run from."""
    ep = demo(tmp_path)
    manifest.write(ep, {"created": "2026-12-30T10:00:00+00:00", "approved_gates": {}, "steps": {}})
    monkeypatch.chdir(tmp_path)
    return ep


def page(ep, text=PAGE, when="2026-12-31 08:00"):
    (ep.parent / notebook.NAME).write_text(text.format(when=when), encoding="utf-8")


def said(capsys, *args):
    capsys.readouterr()
    code = steps.status_main(list(args))
    return code, capsys.readouterr().out


def test_status_opens_with_what_is_going_on_what_waits_and_what_is_next(channel, capsys):
    page(channel)
    code, out = said(capsys)
    assert code == 0 and out.index("ปรับเครื่องมือ ก้อน 1") < out.index("ภาพผ่านไหม") < out.index("ก้อน 2") < out.index("ep00-demo")


def test_the_rest_of_the_notebook_is_only_counted(channel, capsys):
    page(channel)
    out = said(capsys)[1]
    assert "divergence" not in out and "3 นาที" not in out and "also there: พักไว้ 2 · ตัดสินแล้ว 1\n" in out


def test_without_a_notebook_status_still_works_and_says_where_one_goes(channel, capsys):
    code, out = said(capsys)
    assert code == 0 and "NOTEBOOK.md" in out and "ep00-demo" in out


def test_a_part_with_nothing_in_it_is_not_printed(channel, capsys):
    page(channel, PAGE.replace("- คลิป quant คืออะไร: ภาพผ่านไหม\n", ""))
    assert "รอเจ้าของช่อง" not in said(capsys)[1]


def test_an_approval_newer_than_the_notebook_is_named(channel, capsys):
    page(channel, when="2026-12-30 12:00")
    assert "older than" not in said(capsys)[1]
    steps.approve(channel, 2, "ผ่าน")
    out = said(capsys)[1]
    assert "older than" in out and "ep00-demo" in out and "step 2 approved" in out


def test_only_the_newest_three_are_named_and_the_rest_counted(channel, capsys):
    page(channel, when="2026-12-30 12:00")
    day = "2026-12-30T{}:00+00:00"
    m = {"created": day.format("10:00"), "steps": {}, "approved_gates": {"2": {"note": "", "at": day.format("12:00")}, "3": {"note": "", "at": day.format("12:01")}}}
    manifest.write(channel, m)
    assert "step 3 approved (2026-12-30 12:01). " in said(capsys)[1] and "step 2" not in said(capsys)[1]      # the same minute is not older
    m["approved_gates"] |= {"3": {"note": "", "at": day.format("13:00")}, "5": {"note": "", "at": day.format("14:00")}}
    m |= {"created": day.format("12:30"), "closed": {"note": "พัก", "at": day.format("15:00")}}
    manifest.write(channel, m)
    out = said(capsys)[1]
    assert "step 3 approved (2026-12-30 13:00), ep00-demo step 5 approved (2026-12-30 14:00), ep00-demo closed (2026-12-30 15:00) and 1 more. " in out
    m["created"] = day.format("10:00")
    manifest.write(channel, m)
    assert "more" not in said(capsys)[1]


def test_checking_a_clip_again_does_not_make_the_notebook_old(channel, capsys):
    page(channel, when="2026-12-30 12:00")
    manifest.mark_step(channel, "probe")
    assert "older than" not in said(capsys)[1]


def test_a_notebook_without_its_date_says_so(channel, capsys):
    page(channel, PAGE.replace("ปรับล่าสุด: {when} UTC\n", ""))
    assert "ปรับล่าสุด" in said(capsys)[1]


def test_a_notebook_longer_than_a_page_says_so(channel, capsys):
    spare = notebook.MAX_LINES - len(PAGE.splitlines())
    page(channel, PAGE + "".join(f"- เรื่องที่ {i}\n" for i in range(spare + 1)))
    assert "a page" in said(capsys)[1]
    page(channel, PAGE + "".join(f"- เรื่องที่ {i}\n" for i in range(spare)))
    assert "a page" not in said(capsys)[1]


def test_a_closed_episode_says_why_and_asks_for_nothing(channel, capsys):
    capsys.readouterr()
    assert steps.gate_main([str(channel), "close", "--note", "แทนด้วยตอนใหม่ เก็บไว้อ้างอิง"]) == 0
    assert capsys.readouterr().out.startswith("closed. next: closed: แทนด้วยตอนใหม่")
    listed, one = said(capsys)[1], said(capsys, str(channel))[1]
    assert "closed: แทนด้วยตอนใหม่ เก็บไว้อ้างอิง" in listed and "closed: แทนด้วยตอนใหม่" in one
    assert "Step 2" not in listed and "Step 2" not in one


def test_a_closed_episode_takes_one_short_line_in_the_list(channel, capsys):
    steps.gate_main([str(channel), "close", "--note", "แทนด้วยตอนใหม่ " + "เหตุผลยาว " * 30])
    listed, one = said(capsys)[1], said(capsys, str(channel))[1]
    line, = [line for line in listed.splitlines() if "ep00-demo" in line]
    assert line.startswith("  videos/ep00-demo  -- closed: แทนด้วยตอนใหม่ เหตุผลยาว") and len(line) < 130
    assert ("เหตุผลยาว " * 30).strip() in one and "reopen" in one


def test_a_long_reason_without_a_space_still_shows_how_it_begins(channel, capsys):
    steps.gate_main([str(channel), "close", "--note", "แทนด้วยตอนใหม่ที่ทำตั้งแต่ต้น" * 10])
    line, = [line for line in said(capsys)[1].splitlines() if "ep00-demo" in line]
    assert "closed: แทนด้วยตอนใหม่ที่ทำตั้งแต่ต้นแทนด้วย" in line and line.endswith(" …") and len(line) < 130


def test_an_episode_that_cannot_be_read_does_not_hide_the_others(channel, capsys):
    page(channel)
    for name, file in (("ep01-timeline", "timeline.json"), ("ep02-manifest", "manifest.json"), ("ep03-prices", "data/prices.json")):
        ep = shutil.copytree(channel, channel.parent / name)
        (ep / file).parent.mkdir(exist_ok=True)
        (ep / file).write_text('{"a": 1,\n<<<<<<< HEAD\n', encoding="utf-8")
    code, out = said(capsys)
    assert code == 0 and "ก้อน 2" in out and "scene templates" in out
    for name, file in (("ep01-timeline", "timeline.json"), ("ep02-manifest", "manifest.json"), ("ep03-prices", "data/prices.json")):
        assert f"  videos/{name}  -- next: videos/{name}/{file} is not valid JSON: line 2, column 1" in out
    assert "  videos/ep00-demo  -- next: Step 2" in out


def test_an_episode_without_any_record_can_be_closed(channel, capsys):
    (channel / "manifest.json").unlink()
    assert steps.gate_main([str(channel), "close", "--note", "ตอนเก่า"]) == 0
    assert "closed: ตอนเก่า" in said(capsys)[1]


def test_a_closed_episode_can_be_opened_again(channel, capsys):
    steps.gate_main([str(channel), "close", "--note", "พัก"])
    capsys.readouterr()
    assert steps.gate_main([str(channel), "reopen"]) == 0
    assert capsys.readouterr().out.startswith("open again. next: Step 2")
    assert "closed" not in said(capsys)[1] and "Step 2" in said(capsys)[1]


def test_an_approval_still_needs_its_step(channel, capsys):
    assert steps.gate_main([str(channel), "approve", "--note", "ผ่าน"]) == 2
    assert steps.gate_main([str(channel), "close", "2", "--note", "พัก"]) == 2
    assert steps.gate_main([str(channel), "close"]) == 2
    assert steps.gate_main([str(channel), "approve", "2"]) == 2


CHANNEL = SKILL_DIR.parents[2]          # the repository, when the skill is in its .claude/skills


@pytest.mark.skipif(not (CHANNEL / "videos" / notebook.NAME).is_file(), reason="the skill is on its own here, not in the channel's repository")
def test_a_new_session_opens_with_the_notebook(tmp_path):
    (hook,) = [h for start in json.loads((CHANNEL / ".claude" / "settings.json").read_text(encoding="utf-8"))["hooks"]["SessionStart"] for h in start["hooks"]]

    def opened_in(folder):
        return subprocess.run(["sh", "-c", hook["command"]], cwd=tmp_path, env={**os.environ, "CLAUDE_PROJECT_DIR": str(folder)}, capture_output=True,
                              text=True, timeout=hook["timeout"])
    here, no_channel = opened_in(CHANNEL), opened_in(tmp_path)
    assert here.returncode == 0 and here.stdout.startswith(f"notebook (videos/{notebook.NAME}") and "\nepisodes under videos/:\n" in here.stdout
    assert no_channel.returncode == 0 and "cc.py" in no_channel.stdout and not no_channel.stderr          # said to the session, and it still starts
