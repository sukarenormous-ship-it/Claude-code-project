"""Evidence a machine can check: rerun the numbers, find the quoted passage."""
import hashlib
import http.server
import json
import threading
import time

import pytest

from codecraft import evidence, facts
from helpers import demo

FILLER = "<p>" + "Background reading on model selection and validation. " * 20 + "</p>"
PAGES = {
    "/ok": ("text/html", "<html><head><style>p{color:red}</style><script>var x='hidden words';</script></head><body>" + FILLER +
            "<p>Overfitting is <i>the production</i> of an analysis that corresponds\n too&nbsp;closely<sup>[1]</sup> to a "
            "particular set of data.</p></body></html>"),
    "/tiny": ("text/html", "<html><body>Please enable JavaScript.</body></html>"),
    "/pdf": ("application/pdf", "%PDF-1.4 " + "x" * 900),
}
REAL = "the production of an analysis that corresponds too closely to a particular set of data"
FAKE = "testing 200 rules guarantees a false discovery in 95 percent of markets"


@pytest.fixture
def web():
    hits = []

    class Handler(http.server.BaseHTTPRequestHandler):
        def do_GET(self):
            hits.append(self.path)
            if self.path == "/slow":
                time.sleep(1.5)
            if self.path in PAGES:
                kind, body = PAGES[self.path]
                self.send_response(200)
                self.send_header("Content-Type", kind + "; charset=utf-8")
                self.end_headers()
                self.wfile.write(body.encode())
            else:
                self.send_error(403)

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


def test_rerun_reports_changed_numbers(tmp_path):
    (diff,) = evidence.rerun(scripted(tmp_path, writes="13.9"), "data/gen.py")
    assert "summary.json" in diff and "cost.lost_pct" in diff and "12.4" in diff and "13.9" in diff


def test_rerun_reports_a_changed_csv_cell(tmp_path):
    ep = scripted(tmp_path, extra="Path(__file__).parent.joinpath('curve.csv').write_text('day,equity\\n0,100\\n1,101.5\\n')")
    (ep / "data" / "curve.csv").write_text("day,equity\n0,100.0\n1,103\n")
    (diff,) = evidence.rerun(ep, "data/gen.py")
    assert "curve.csv" in diff and "equity" in diff and "103" in diff and "101.5" in diff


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
    (f,) = facts.check_evidence(ep, offline=True)
    assert "data/gen.py" in f.message and "13.9" in f.message


def test_rerun_is_remembered_until_the_data_changes(tmp_path, monkeypatch):
    ep = claims(scripted(tmp_path), "c4", evidence={"script": "data/gen.py"}, kind="computed")
    calls, real = [], evidence.rerun
    monkeypatch.setattr(evidence, "rerun", lambda *a, **k: calls.append(a) or real(*a, **k))
    facts.check_evidence(ep), facts.check_evidence(ep)
    assert len(calls) == 1
    (ep / "data" / "summary.json").write_text(json.dumps({"cost": {"lost_pct": 50}}))
    assert any("50" in f.message for f in facts.check_evidence(ep)) and len(calls) == 2


def test_passage_found_across_tags_and_spacing(web):
    assert evidence.find_passage(web.url + "/ok", REAL) == "found"
    assert evidence.find_passage(web.url + "/ok", "The production of an  analysis that CORRESPONDS too closely") == "found"


def test_words_hidden_in_scripts_do_not_count(web):
    assert evidence.find_passage(web.url + "/ok", "var x = hidden words hidden words") == "absent"


def test_invented_passage_is_absent_and_blocks(tmp_path, web):
    assert evidence.find_passage(web.url + "/ok", FAKE) == "absent"
    (f,) = [f for f in facts.check_evidence(sourced(tmp_path, web.url + "/ok", FAKE)) if f.level == "block"]
    assert f.claim_id == "c2:passage" and "does not contain" in f.message


@pytest.mark.parametrize("path", ["/forbidden", "/slow", "/pdf", "/tiny"])
def test_blocked_site_is_unreachable_not_absent(tmp_path, web, path):
    assert evidence.find_passage(web.url + path, REAL, timeout=0.5) == "unreachable"


def test_unreachable_page_goes_to_the_user_as_not_confirmed(tmp_path, web):
    found = facts.check_evidence(sourced(tmp_path, web.url + "/forbidden"))
    assert not [f for f in found if f.level == "block"]
    assert any(f.claim_id == "c2" and "not confirmed" in f.message for f in found if f.level == "judge")


def test_nothing_is_opened_when_offline(tmp_path, web):
    found = facts.check_evidence(sourced(tmp_path, web.url + "/ok"), offline=True)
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
    facts.check_evidence(ep), facts.check_evidence(ep)
    assert web.hits == ["/ok"]
    facts.check_evidence(ep, refetch=True)
    assert web.hits == ["/ok", "/ok"]


def test_a_page_that_could_not_be_opened_is_tried_again_next_run(tmp_path, web):
    ep = sourced(tmp_path, web.url + "/forbidden")
    facts.check_evidence(ep), facts.check_evidence(ep)
    assert web.hits == ["/forbidden", "/forbidden"]      # a refusal may be a busy moment; only real answers are kept
