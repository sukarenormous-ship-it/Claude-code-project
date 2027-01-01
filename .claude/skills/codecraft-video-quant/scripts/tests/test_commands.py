"""What every command has in common: how it answers an episode it cannot read, and a timeline with problems in it."""

import pytest

import cc
from helpers import demo, mini

UNREADABLE = {"missing": None, "not JSON": '{"episode": {', "no scenes": '{"schema_version": 1}', "a scene that is a word": '{"episode": {"slug": "x"}, "scenes": ["s01"]}',
              "a scene with no id": '{"episode": {"slug": "x"}, "scenes": [{}]}', "an empty list of scenes": '{"episode": {"slug": "x"}, "scenes": []}'}
READERS = [["status"], ["validate"], ["tts"], ["probe"], ["still", "--at", "1"], ["render", "--mode", "smoke"], ["render", "--mode", "full"], ["mix"], ["subs"],
           ["facts"], ["qc"], ["review"], ["pack"]]


def run(argv):
    try:
        return cc.main(argv)
    except SystemExit as e:
        return e.code


@pytest.mark.parametrize("what", UNREADABLE)
@pytest.mark.parametrize("command", READERS, ids=" ".join)
def test_a_timeline_that_cannot_be_read_stops_every_command_with_a_message(tmp_path, capsys, command, what):
    ep = tmp_path / "videos" / "ep"
    ep.mkdir(parents=True)
    if UNREADABLE[what] is not None:
        (ep / "timeline.json").write_text(UNREADABLE[what], encoding="utf-8")
    assert run([command[0], str(ep), *command[1:]]) in (1, 2)                          # and no traceback: any other exception fails here
    got = capsys.readouterr()
    assert (got.out + got.err).strip()
    if what in ("missing", "not JSON"):
        assert "timeline.json" in got.out + got.err
    assert sorted(p.name for p in ep.iterdir()) == (["timeline.json"] if UNREADABLE[what] is not None else [])


@pytest.mark.parametrize("command,not_done", [(["probe"], "probe not run"), (["render", "--mode", "smoke"], "nothing rendered"), (["mix"], "nothing mixed"),
                                              (["subs"], "no subtitles made"), (["tts"], "no audio made")], ids=lambda v: v if isinstance(v, str) else v[0])
def test_a_timeline_with_problems_is_refused_in_the_same_words_everywhere(tmp_path, capsys, command, not_done):
    ep = mini(tmp_path, mutate=lambda tl: tl["episode"].update(theme="pink"))
    assert run([command[0], str(ep), *command[1:]]) == 1
    first, *rest = capsys.readouterr().out.splitlines()
    assert first == f"timeline has 1 problem(s); {not_done}:"
    assert rest and all(line.startswith("  [") for line in rest)


HALF_MERGED = '{"approved_gates": {},\n<<<<<<< HEAD\n'
READ_BY = {"manifest.json": [c for c in READERS if c[0] not in ("still", "pack") and "full" not in c] + [["gate", "reopen"]],
           "../pronunciation_map.json": [["validate"], ["tts"], ["probe"], ["render", "--mode", "smoke"], ["mix"], ["subs"]],
           "data/prices.json": [["prices"]]}


@pytest.mark.parametrize("name,command", [(n, c) for n, cs in READ_BY.items() for c in cs], ids=lambda v: v if isinstance(v, str) else v[0])
def test_a_file_left_half_merged_is_named_with_the_line(tmp_path, capsys, name, command):
    ep = demo(tmp_path)
    (ep / name).parent.mkdir(exist_ok=True)
    (ep / name).write_text(HALF_MERGED, encoding="utf-8")
    assert run([command[0], str(ep), *command[1:]]) == 2
    assert f"{name.split('/')[-1]} is not valid JSON: line 2, column 1" in capsys.readouterr().err
    assert (ep / name).read_text(encoding="utf-8") == HALF_MERGED                        # what was in it is not lost


def test_prices_for_an_episode_that_does_not_exist_are_not_fetched(tmp_path, capsys):
    assert run(["prices", str(tmp_path / "ep99-typo")]) == 2
    assert "cc init" in capsys.readouterr().out and not (tmp_path / "ep99-typo").exists()
