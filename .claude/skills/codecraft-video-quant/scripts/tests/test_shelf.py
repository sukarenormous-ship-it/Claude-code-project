"""What is already there is read from the folders, so nobody has to keep a list."""
import json

import numpy as np

from codecraft import scenes
from codecraft.facts import glossary
from codecraft.paths import ART_DIR, VOICES_DIR
from codecraft.signals import store
from codecraft.workflow import shelf, steps
from helpers import demo, write_wav

SCRIPT = "# MACD ตัดขึ้นซื้อ จริงไหม (Short)\n\n## รู้อะไรบ้าง\n- อะไร\n\n## โครงเรื่อง\nแก่น\n\n| ฉาก | เสียงพูด | บนจอ |\n|---|---|---|\n| 1 | ก | ข |\n| 2 | ค | ง |\n"


def full(tmp_path):
    ep = demo(tmp_path)
    (ep / "script.md").write_text(SCRIPT, encoding="utf-8")
    (ep / "data").mkdir(exist_ok=True)
    (ep / "data" / "gen_macd.py").write_text("", encoding="utf-8")
    (ep / "data" / "macd_summary.json").write_text("{}", encoding="utf-8")
    (ep / "data" / "prices.json").write_text(json.dumps({"until": "2026-12-23", "markets": {"A": {"to": "2026-12-22"}, "B": {"to": "2026-12-23"}}}), encoding="utf-8")
    (ep / "custom_scenes.py").write_text("class Board(Scene):\n    pass\n\n\nclass Hook(Board):\n    pass\n\n\nclass _Helper:\n    pass\n", encoding="utf-8")
    for wav in (ep / "audio_cache").glob("*"):
        wav.unlink()
    write_wav(ep / "audio_cache" / "s01.wav", 0.1)
    return ep


def test_an_episode_says_what_its_folder_holds(tmp_path):
    line = shelf.episode(full(tmp_path))
    assert line == ('"MACD ตัดขึ้นซื้อ จริงไหม (Short)" · script: what is known, outline, 2 scenes · data: macd_summary.json (gen_macd.py) · '
                    "prices: 2 markets to 2026-12-23 · own scenes: Board, Hook · voice kept: 1 scene")


def test_it_is_read_again_every_time(tmp_path):
    ep = full(tmp_path)
    (ep / "data" / "hist.json").write_text("{}", encoding="utf-8")
    (ep / "custom_scenes.py").unlink()
    line = shelf.episode(ep)
    assert "data: hist.json, macd_summary.json (gen_macd.py)" in line and "own scenes" not in line


def test_an_episode_with_only_a_starter_says_nothing(tmp_path, capsys, monkeypatch):
    monkeypatch.chdir(tmp_path)
    assert steps.init_main(["videos/ep09-new"]) == 0
    assert shelf.episode(tmp_path / "videos" / "ep09-new") == ""
    capsys.readouterr()
    steps.status_main([])
    assert "has:" not in capsys.readouterr().out


def test_status_puts_it_under_the_episode(tmp_path, capsys, monkeypatch):
    full(tmp_path)
    monkeypatch.chdir(tmp_path)
    steps.status_main([])
    out = capsys.readouterr().out
    assert out.index("ep00-demo  -- next:") < out.index('      has: "MACD ตัดขึ้นซื้อ') < out.index("the channel has")


def test_the_channels_own_things_are_the_files_that_are_there(tmp_path):
    lines = "\n".join(shelf.channel(tmp_path / "videos"))
    assert "pictures (`art:<name>`): " + ", ".join(sorted(p.stem for p in ART_DIR.glob("*.png"))) in lines
    assert "English words recorded for the voice: " + ", ".join(sorted(p.stem for p in VOICES_DIR.glob("*-words/*.wav"))) in lines
    assert "scene templates: " + ", ".join(scenes.TEMPLATES) in lines
    assert "markets of `cc prices`: " + ", ".join(json.loads(store.CHANNEL.read_text(encoding="utf-8"))) in lines
    assert "prices kept" not in lines


def test_prices_kept_on_this_machine_are_counted_with_their_oldest_day(tmp_path):
    kept = tmp_path / "videos" / ".prices"
    kept.mkdir(parents=True)
    for name, day in (("A", "2026-12-30"), ("B", "2026-12-20")):
        np.savez(kept / f"{name}.npz", complete_to=day)
    assert "prices kept on this machine: 2 markets, complete to 2026-12-20 or later" in "\n".join(shelf.channel(tmp_path / "videos"))


def test_a_new_episode_is_told_what_is_already_there(tmp_path, capsys, monkeypatch):
    full(tmp_path)
    monkeypatch.chdir(tmp_path)
    steps.init_main(["videos/ep09-new"])
    out = capsys.readouterr().out
    assert "the channel has" in out and 'videos/ep00-demo: "MACD ตัดขึ้นซื้อ' in out and "ep09-new:" not in out


def test_an_episode_with_nothing_of_its_own_has_nothing_new(tmp_path):
    assert shelf.new(demo(tmp_path)) == []


def test_what_an_episode_made_is_new_and_what_the_skill_already_has_is_not(tmp_path):
    ep = demo(tmp_path)
    (ep / "custom_scenes.py").write_text("class _Base:\n    pass\n\n\nclass CanSay(_Base):\n    pass\n\n\nclass MacdLines(_Base):\n    pass\n", encoding="utf-8")
    (ep / "external").mkdir()
    for name in ("owl-think.png", "ladder.png", "notes.txt"):
        (ep / "external" / name).write_bytes(b"x")
    (ep / "data" / "gen_macd.py").write_text('"""Only the rule."""\nfrom codecraft import signals as S\n', encoding="utf-8")
    (ep / "data" / "count_mondays.py").write_text('"""Written without codecraft.signals."""\nimport json\n', encoding="utf-8")
    settled = glossary.read(glossary.CHANNEL)["terms"][0]["use"]
    (ep.parent / "glossary.json").write_text(json.dumps({"terms": [{"use": "Zeta Line"}, {"use": settled}], "names": ["Ada Example"]}), encoding="utf-8")
    head, *lines = shelf.new(ep)
    assert head.startswith("new in this episode") and "second episode" in head and "references/registry.md" in head
    assert lines == ["  own scenes: MacdLines  (moved up: scripts/codecraft/scenes/, references/timeline-schema.md)",
                     "  pictures: external/ladder.png  (moved up: assets/art/)",
                     "  data scripts that count on their own, without `codecraft.signals`: count_mondays.py  (moved up: scripts/codecraft/signals/, references/test-a-belief.md)",
                     "  words settled for this project only: Zeta Line, Ada Example  (moved up: references/glossary.json, with the user's yes)"]
