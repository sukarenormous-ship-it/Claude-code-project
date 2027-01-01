"""Files that appear only when they are whole, and files that cannot be read as they should."""
import json

import pytest

from codecraft import files


def test_json_is_written_whole_with_thai_as_it_reads_and_its_folder_is_made(tmp_path):
    out = tmp_path / "build" / "deep" / "a.json"
    files.write_json(out, {"ชื่อ": "ฉาก"})
    assert out.read_text(encoding="utf-8") == '{\n  "ชื่อ": "ฉาก"\n}\n'
    files.write_json(out, [1], indent=None)
    assert out.read_text(encoding="utf-8") == "[1]\n"
    assert [p.name for p in out.parent.iterdir()] == ["a.json"]                        # no half-made file is left beside it


def test_a_write_that_fails_leaves_the_file_that_was_there(tmp_path, monkeypatch):
    out = tmp_path / "a.json"
    files.write_json(out, {"n": 1})
    with pytest.raises(TypeError):
        files.write_json(out, {"n": object()})
    def cut_off(part, final):
        raise KeyboardInterrupt
    monkeypatch.setattr(files, "publish", cut_off)
    with pytest.raises(KeyboardInterrupt):
        files.write_json(out, {"n": 2})
    assert json.loads(out.read_text()) == {"n": 1}


def test_a_half_made_file_is_named_so_the_fingerprint_skips_it(tmp_path):
    assert files.part_path(tmp_path / "s01.wav").name.endswith(".part")


@pytest.mark.parametrize("inside,why", [(b'{"a": 1,\n<<<<<<< HEAD\n', "is not valid JSON: line 2, column 1"), (b"", "is not valid JSON: line 1, column 1"),
                                        ("{\"a\": \"ฉาก\"}".encode("tis-620"), "is not valid JSON: it is not UTF-8 text"), (b"[1, 2]", "must hold one JSON object")])
def test_a_json_file_that_cannot_be_used_is_named_with_the_reason(tmp_path, inside, why):
    (tmp_path / "a.json").write_bytes(inside)
    with pytest.raises(files.Unreadable) as e:
        files.read_json(tmp_path / "a.json")
    assert str(e.value).startswith(f"{tmp_path / 'a.json'} {why}")


def test_a_json_file_of_any_shape_can_be_asked_for(tmp_path):
    files.write_json(tmp_path / "a.json", ["ฉาก"])
    assert files.read_json(tmp_path / "a.json", shape=object) == ["ฉาก"]
