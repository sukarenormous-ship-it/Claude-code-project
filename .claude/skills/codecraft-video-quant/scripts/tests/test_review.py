import json
import re
import subprocess
from pathlib import Path

import pytest

from codecraft.episode import manifest, timeline as T
from codecraft.workflow import review
from helpers import demo

HERE = Path(__file__).parent


def fake_video(ep, seconds=8):
    out = ep / "build" / "demo-full-subbed-00000000.mp4"
    out.parent.mkdir(exist_ok=True)
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "lavfi", "-i", f"testsrc=s=270x480:r=30:d={seconds}",
                    "-f", "lavfi", "-i", f"sine=d={seconds}:r=48000", "-c:v", "libx264", "-preset", "ultrafast",
                    "-c:a", "aac", str(out)], check=True)
    return out


@pytest.fixture(scope="module")
def page(tmp_path_factory):
    ep = demo(tmp_path_factory.mktemp("rev"), lambda tl: tl["episode"].update(title="ทดสอบ </script><b>x"))
    return ep, review.build(ep, fake_video(ep))


def test_scene_map_matches_timeline(page):
    ep, html = page
    data = json.loads(re.search(r'<script id="scenes" type="application/json">(.*?)</script>',
                                html.read_text(encoding="utf-8"), re.S).group(1))
    tl = T.load(ep)
    starts = T.scene_starts(tl)
    assert [(d["id"], d["start"], d["end"]) for d in data] == \
        [(s["id"], starts[s["id"]], pytest.approx(starts[s["id"]] + s["duration"])) for s in tl["scenes"]]


def test_page_is_one_file_that_works_offline(page):
    ep, html = page
    src = html.read_text(encoding="utf-8")
    assert "data:video/mp4;base64," in src and not re.search(r'(src|href)="https?:', src)
    assert html == ep / "build" / "review.html" and html.stat().st_size < 5_000_000


def test_title_cannot_break_out_of_the_page(page):
    assert "</script><b>x" not in page[1].read_text(encoding="utf-8")


def test_capture_in_a_real_browser(page, tmp_path):
    r = subprocess.run(["node", str(HERE / "review_capture.mjs"), str(page[1]), str(tmp_path / "shot.png")],
                       capture_output=True, text=True)
    assert r.returncode == 0, r.stdout + r.stderr


def test_review_main_needs_passing_qc(tmp_path, capsys):
    ep = demo(tmp_path)
    assert review.review_main([str(ep)]) == 1
    assert "cc qc" in capsys.readouterr().out
    manifest.mark_step(ep, "qc", output=str(fake_video(ep, 1).relative_to(ep)))
    assert review.review_main([str(ep)]) == 0
    out = capsys.readouterr().out
    assert "review.html" in out and "gate" in out.lower()
    assert manifest.current_output(ep, "review") is not None
