"""Evidence a machine can check: rerun the numbers, find the quoted passage."""
import hashlib
import http.server
import json
import threading
import time
import urllib.parse

import pytest

from codecraft.facts import evidence, report, rules
from codecraft.files import Unreadable
from helpers import demo

FILLER = "<p>" + "Background reading on model selection and validation. " * 20 + "</p>"
PAGES = {
    "/ok": ("text/html", "<html><head><style>p{color:red}</style><script>var x='hidden words';</script></head><body>" + FILLER +
            "<p>Overfitting is <i>the production</i> of an analysis that corresponds\n too&nbsp;closely<sup>[1]</sup> to a "
            "particular set of data.</p></body></html>"),
    "/tiny": ("text/html", "<html><body>Please enable JavaScript.</body></html>"),
    "/pdf": ("application/pdf", "%PDF-1.4 " + "x" * 900),
    # served as bytes, with the charset named only inside the page
    "/thai": ("text/html", ("<html><head><meta charset=\"tis-620\"></head><body>" + FILLER +
                            "<p>การลงทุนมีความเสี่ยง ผู้ลงทุนควรศึกษาข้อมูลก่อนตัดสินใจลงทุน</p></body></html>").encode("tis-620")),
    "/soft": ("text/html", "<html><body>" + FILLER + "<p>the pro\u00adduction of an ana\u200blysis that corresponds too "
                           "closely to a particular set of data\ufeff</p></body></html>"),
    "/long": ("text/html", "<html><body>" + "x" * 5_100_000 + "</body></html>"),
    "/wiki/การลงทุน": ("text/html", "<html><body>" + FILLER + "<p>the production of an analysis that corresponds too "
                                      "closely to a particular set of data</p></body></html>"),
}
THAI = "ผู้ลงทุนควรศึกษาข้อมูลก่อนตัดสินใจลงทุน"
REAL = "the production of an analysis that corresponds too closely to a particular set of data"
FAKE = "testing 200 rules guarantees a false discovery in 95 percent of markets"


@pytest.fixture
def web():
    hits = []

    class Handler(http.server.BaseHTTPRequestHandler):
        def do_GET(self):
            path = urllib.parse.unquote(self.path)
            hits.append(path)
            if path == "/slow":
                time.sleep(1.5)
            if path in PAGES:
                kind, body = PAGES[path]
                self.send_response(200)
                self.send_header("Content-Type", kind if isinstance(body, bytes) else kind + "; charset=utf-8")
                self.end_headers()
                self.wfile.write(body if isinstance(body, bytes) else body.encode())
            else:
                self.send_error(404 if path == "/gone" else 403)

        def log_message(self, *a):
            pass

    server = http.server.ThreadingHTTPServer(("127.0.0.1", 0), Handler)
    threading.Thread(target=server.serve_forever, daemon=True).start()
    server.hits, server.url = hits, f"http://127.0.0.1:{server.server_port}"
    yield server
    server.shutdown()


def scripted(tmp_path, writes="12.4", kept=12.4, extra=""):
    """An episode whose data/gen.py writes data/summary.json."""
    ep = demo(tmp_path)
    (ep / "data" / "gen.py").write_text(
        "import json, time\nfrom pathlib import Path\n" + extra +
        f"\nPath(__file__).parent.joinpath('summary.json').write_text(json.dumps({{'cost': {{'lost_pct': {writes}}}}}))\n")
    (ep / "data" / "summary.json").write_text(json.dumps({"cost": {"lost_pct": kept}}))
    return ep


def claims(ep, cid, **fields):
    f = json.loads((ep / "facts.json").read_text(encoding="utf-8"))
    next(c for c in f["claims"] if c["id"] == cid).update(fields)
    (ep / "facts.json").write_text(json.dumps(f, ensure_ascii=False), encoding="utf-8")
    return ep


def sourced(tmp_path, url, passage=REAL):
    return claims(demo(tmp_path), "c2", kind="sourced", evidence={"url": url, "passage": passage})


def tree(folder):
    return {p.name: hashlib.sha256(p.read_bytes()).hexdigest() for p in sorted(folder.iterdir())}


def test_rerun_with_the_same_numbers_is_clean(tmp_path):
    assert evidence.rerun(scripted(tmp_path, writes="12.4 + 1e-9"), "data/gen.py") == []


def test_a_script_that_does_not_write_the_file_is_not_blamed_for_missing_prices(tmp_path):
    ep = scripted(tmp_path, extra="open('prices.csv').read()")                                  # reads a file beside itself, so it only runs from its own folder
    (ep / "data" / "prices.csv").write_text("1\n", encoding="utf-8")
    with pytest.raises(evidence.Unwritten, match="does not write data/other.json"):
        evidence.rerun(ep, "data/gen.py", must_write=("data/other.json",))


def test_rerun_reports_changed_numbers(tmp_path):
    (diff,) = evidence.rerun(scripted(tmp_path, writes="13.9"), "data/gen.py")
    assert "summary.json" in diff and "cost.lost_pct" in diff and "12.4" in diff and "13.9" in diff


def test_rerun_reports_a_changed_csv_cell(tmp_path):
    ep = scripted(tmp_path, extra="Path(__file__).parent.joinpath('curve.csv').write_text('day,equity\\n0,100\\n1,101.5\\n')")
    (ep / "data" / "curve.csv").write_text("day,equity\n0,100.0\n1,103\n")
    (diff,) = evidence.rerun(ep, "data/gen.py")
    assert "curve.csv" in diff and "equity" in diff and "103" in diff and "101.5" in diff


def test_a_data_file_left_half_merged_is_named_and_not_called_a_changed_number(tmp_path, capsys):
    ep = claims(scripted(tmp_path), "c4", evidence={"script": "data/gen.py"}, kind="computed")
    (ep / "data" / "summary.json").write_text('{"cost": {},\n<<<<<<< HEAD\n')
    with pytest.raises(Unreadable, match=r"data/summary\.json is not valid JSON: line 2, column 1"):
        report.facts_main([str(ep), "--offline"])
    assert "report for the user" not in capsys.readouterr().out                # the page there is from an earlier check


def test_rerun_never_touches_the_episode(tmp_path):
    ep = scripted(tmp_path, writes="99", extra="Path(__file__).parent.joinpath('new.json').write_text('{}')")
    before = tree(ep / "data")
    evidence.rerun(ep, "data/gen.py")
    assert tree(ep / "data") == before


def test_rerun_stops_after_two_minutes(tmp_path):
    assert evidence.RERUN_SECONDS == 120
    with pytest.raises(evidence.EvidenceError, match="longer than"):
        evidence.rerun(scripted(tmp_path, extra="time.sleep(5)"), "data/gen.py", timeout=0.5)


def test_a_script_that_fails_is_reported_with_its_error(tmp_path):
    with pytest.raises(evidence.EvidenceError, match="ZeroDivisionError"):
        evidence.rerun(scripted(tmp_path, extra="1 / 0"), "data/gen.py")


def test_numbers_that_cannot_be_reproduced_block(tmp_path):
    ep = claims(scripted(tmp_path, writes="13.9"), "c4", evidence={"script": "data/gen.py"}, kind="computed")
    (f,) = rules.check_evidence(ep, offline=True)
    assert "data/gen.py" in f.message and "13.9" in f.message


def test_rerun_is_remembered_until_the_data_changes(tmp_path, monkeypatch):
    ep = claims(scripted(tmp_path), "c4", evidence={"script": "data/gen.py"}, kind="computed")
    calls, real = [], evidence.rerun
    monkeypatch.setattr(evidence, "rerun", lambda *a, **k: calls.append(a) or real(*a, **k))
    rules.check_evidence(ep), rules.check_evidence(ep)
    assert len(calls) == 1
    (ep / "data" / "summary.json").write_text(json.dumps({"cost": {"lost_pct": 50}}))
    assert any("50" in f.message for f in rules.check_evidence(ep)) and len(calls) == 2


def test_passage_found_across_tags_and_spacing(web):
    assert evidence.find_passage(web.url + "/ok", REAL) == "found"
    assert evidence.find_passage(web.url + "/ok", "The production of an  analysis that CORRESPONDS too closely") == "found"


def test_words_hidden_in_scripts_do_not_count(web):
    assert evidence.find_passage(web.url + "/ok", "var x = hidden words hidden words") == "absent"


def test_invented_passage_is_absent_and_blocks(tmp_path, web):
    assert evidence.find_passage(web.url + "/ok", FAKE) == "absent"
    (f,) = [f for f in rules.check_evidence(sourced(tmp_path, web.url + "/ok", FAKE)) if f.level == "block"]
    assert f.claim_id == "c2:passage" and "does not contain" in f.message


@pytest.mark.parametrize("path", ["/forbidden", "/slow", "/pdf", "/tiny"])
def test_blocked_site_is_unreachable_not_absent(tmp_path, web, path):
    assert evidence.find_passage(web.url + path, REAL, timeout=0.5) == "unreachable"


def test_unreachable_page_goes_to_the_user_as_not_confirmed(tmp_path, web):
    found = rules.check_evidence(sourced(tmp_path, web.url + "/forbidden"))
    assert not [f for f in found if f.level == "block"]
    assert any(f.claim_id == "c2" and "not confirmed" in f.message for f in found if f.level == "judge")


def test_nothing_is_opened_when_offline(tmp_path, web):
    found = rules.check_evidence(sourced(tmp_path, web.url + "/ok"), offline=True)
    assert web.hits == [] and any(f.claim_id == "c2" and f.level == "judge" for f in found)


def test_short_passage_is_rejected(web):
    with pytest.raises(ValueError, match="at least"):
        evidence.find_passage(web.url + "/ok", "too closely")


def test_only_web_addresses_are_opened(tmp_path):
    secret = tmp_path / "secret.txt"
    secret.write_text(REAL * 20)
    assert evidence.find_passage(secret.as_uri(), REAL) == "unreachable"


def test_pages_are_opened_once(tmp_path, web):
    ep = sourced(tmp_path, web.url + "/ok")
    rules.check_evidence(ep), rules.check_evidence(ep)
    assert web.hits == ["/ok"]
    rules.check_evidence(ep, refetch=True)
    assert web.hits == ["/ok", "/ok"]


@pytest.mark.parametrize("page,states", [("/ok", ["absent"]), ("/forbidden", ["unreachable", "unreachable"])])
def test_a_page_quoted_by_several_claims_is_opened_once_a_run(tmp_path, web, page, states):
    """One page was downloaded six times in a row for six claims, and the site began to turn the tool away."""
    ep = claims(sourced(tmp_path, web.url + page), "c3", kind="sourced", evidence={"url": web.url + page, "passage": FAKE})
    found = rules.check_evidence(ep)
    assert web.hits == [page] and len(found) == len(states)


def test_a_page_that_could_not_be_opened_is_tried_again_next_run(tmp_path, web):
    ep = sourced(tmp_path, web.url + "/forbidden")
    rules.check_evidence(ep), rules.check_evidence(ep)
    assert web.hits == ["/forbidden", "/forbidden"]      # a refusal may be a busy moment; only real answers are kept


# ---------------------------------------------------------------- found by the final review

def page_of(ep):
    return (ep / "facts.md").read_text(encoding="utf-8")


def test_report_does_not_vouch_for_a_source_nobody_opened(tmp_path, web):
    ep = sourced(tmp_path, web.url + "/forbidden", FAKE)
    assert report.run(ep) is not None
    page = page_of(ep)
    assert "ระบบเทรดเริ่มจาก Data" not in page.split("## ผ่านแล้ว")[1]
    assert "ยังไม่ได้ยืนยันแหล่งอ้างอิง 1" in page.split("## ต้องแก้")[0]


def test_report_says_found_only_for_a_page_that_was_read(tmp_path, web):
    ep = sourced(tmp_path, web.url + "/ok")
    report.run(ep)
    assert "พบข้อความที่อ้างในหน้านี้" in page_of(ep).split("## ผ่านแล้ว")[1]


def test_offline_is_not_reported_as_a_page_that_refused(tmp_path, web):
    (f,) = [f for f in rules.check_evidence(sourced(tmp_path, web.url + "/ok"), offline=True)]
    assert "ยังไม่ได้เปิด" in f.thai and "เปิดหน้านี้ไม่ได้" not in f.thai


def test_a_page_that_does_not_exist_is_named_as_such(tmp_path, web):
    assert evidence.find_passage(web.url + "/gone", REAL) == "missing"
    (f,) = rules.check_evidence(sourced(tmp_path, web.url + "/gone"))
    assert f.level == "judge" and "404" in f.message and "ไม่พบหน้านี้" in f.thai


@pytest.mark.parametrize("path,passage", [("/thai", THAI), ("/soft", REAL), ("/wiki/การลงทุน", REAL)])
def test_real_quotes_are_found_whatever_the_encoding(web, path, passage):
    assert evidence.find_passage(web.url + path, passage) == "found"


def test_a_page_cut_off_by_the_size_limit_is_not_called_absent(web):
    assert evidence.find_passage(web.url + "/long", REAL) == "unreachable"


def test_absent_explains_what_the_tool_cannot_see(tmp_path, web):
    (f,) = rules.check_evidence(sourced(tmp_path, web.url + "/ok", FAKE))
    assert "JavaScript" in f.message and "accept" in f.message


def test_a_script_that_writes_nothing_proves_nothing(tmp_path):
    ep = scripted(tmp_path)
    (ep / "data" / "gen.py").write_text("print('all good')\n")
    claims(ep, "c4", kind="computed", evidence={"script": "data/gen.py"}, numbers={"12": "data/summary.json#cost.lost_pct"})
    (f,) = rules.check_evidence(ep, offline=True)
    assert f.level == "block" and "does not write data/summary.json" in f.message and "ไม่ได้เขียน" in f.thai


def test_a_script_run_from_the_episode_folder_is_compared_too(tmp_path):
    ep = scripted(tmp_path)
    (ep / "data" / "gen.py").write_text("import json, random\njson.dump({'cost': {'lost_pct': random.random()}}, "
                                        "open('data/summary.json', 'w'))\n")
    claims(ep, "c4", kind="computed", evidence={"script": "data/gen.py"}, numbers={"12": "data/summary.json#cost.lost_pct"})
    (f,) = rules.check_evidence(ep, offline=True)
    assert "cost.lost_pct" in f.message and "12.4" in f.message


def test_not_a_number_equals_itself(tmp_path):
    ep = scripted(tmp_path, writes="float('nan')")
    (ep / "data" / "summary.json").write_text('{"cost": {"lost_pct": NaN}}')
    assert evidence.rerun(ep, "data/gen.py") == []


def test_a_script_failure_is_tried_again_and_worded_as_a_failure(tmp_path, monkeypatch):
    ep = claims(scripted(tmp_path), "c4", evidence={"script": "data/gen.py"}, kind="computed")
    answers = [evidence.EvidenceError("data/gen.py failed when run again: ModuleNotFoundError"), []]
    def fake(*a, **k):
        x = answers.pop(0)
        if isinstance(x, Exception):
            raise x
        return x
    monkeypatch.setattr(evidence, "rerun", fake)
    (f,) = rules.check_evidence(ep, offline=True)
    assert "ModuleNotFoundError" in f.message and "รันไม่สำเร็จ" in f.thai and "ไม่ตรง" not in f.thai
    assert rules.check_evidence(ep, offline=True) == []


def test_a_broken_memory_file_is_started_again(tmp_path, web):
    ep = sourced(tmp_path, web.url + "/ok")
    (ep / "build" / "facts").mkdir(parents=True)
    (ep / "build" / "facts" / "evidence.json").write_text('{"page:')
    assert rules.check_evidence(ep) == []


# ---- reading a page before there is anything to check ----

def test_a_page_is_kept_as_text_a_passage_can_be_copied_from(web, tmp_path, capsys):
    from codecraft.facts.report import facts_main

    assert facts_main([str(tmp_path), "page", web.url + "/ok"]) == 0
    said = capsys.readouterr().out
    kept = next((tmp_path / "build" / "facts" / "pages").glob("*.txt"))
    assert str(kept) in said
    text = kept.read_text(encoding="utf-8")
    assert text.startswith(web.url + "/ok\n") and "<" not in text and "hidden words" not in text
    line = next(x for x in text.splitlines() if "corresponds too closely" in x)
    assert evidence.find_passage(web.url + "/ok", line) == "found"      # what is copied from the file is what the check looks for


def test_a_page_that_cannot_be_read_leaves_no_file(web, tmp_path, capsys):
    from codecraft.facts.report import facts_main

    assert facts_main([str(tmp_path), "page", web.url + "/gone"]) == 1
    assert "no such page" in capsys.readouterr().out
    assert not (tmp_path / "build").exists()
    assert facts_main([str(tmp_path), "page"]) == 2
    assert "usage: cc facts <episode_dir> page <url>" in capsys.readouterr().out
