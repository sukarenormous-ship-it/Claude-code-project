import hashlib
import json
import shutil

import numpy as np
import pytest
from PIL import Image

from codecraft.episode import manifest, timeline as T
from codecraft.video import render, sound, subs
from codecraft.voice import narration
from codecraft.workflow import pack, steps
from helpers import mini, scene, voiced_mini

SEO = {"title": "Backtest สวย ≠ กำไรจริง", "description": "ทำไม Backtest ถึงหลอกเรา", "tags": ["Backtest", "Quant"]}


def finish(ep):
    """Take an episode through every step, using half-size renders as the 'full' output."""
    clean = render.render_episode(ep, "smoke")
    mixed = sound.mix(ep, clean)
    subs.write_ass(ep)
    final = subs.burn(ep, mixed)
    for step, path in (("probe", clean), ("smoke", clean), ("full", clean), ("mix", mixed), ("subs", final),
                       ("qc", final), ("review", final)):
        manifest.mark_step(ep, step, output=str(path.relative_to(ep)))
    for g in (2, 3, 5):
        steps.approve(ep, g, "ok")
    (ep / "seo.json").write_text(json.dumps(SEO, ensure_ascii=False), encoding="utf-8")
    return ep


@pytest.fixture(scope="module")
def template(tmp_path_factory):
    return finish(voiced_mini(tmp_path_factory.mktemp("pack")))


@pytest.fixture
def ep(template, tmp_path):
    out = tmp_path / "videos" / "ep00-demo"
    shutil.copytree(template, out)
    return out


def edit_manifest(ep, fn):
    m = manifest.read(ep)
    fn(m)
    manifest.write(ep, m)


def refused(ep, *words):
    with pytest.raises(pack.PackRefused) as e:
        pack.run(ep)
    assert all(w in str(e.value) for w in words), str(e.value)
    assert not list((ep / "deliver").glob("*")) if (ep / "deliver").exists() else True


def test_refuses_when_qc_not_passed(ep):
    edit_manifest(ep, lambda m: m["steps"].pop("qc"))
    refused(ep, "cc qc")


def test_refuses_when_timeline_changed_after_qc(ep):
    tl = T.load(ep)
    scene(tl, "s06")["props"]["cta"] = "แก้หลัง QC"
    T.save(ep, tl)
    refused(ep, "cc qc")


def test_refuses_stub_audio(tmp_path):
    ep = mini(tmp_path, audio=False)
    narration.synthesize(ep)
    refused(finish(ep), "stub")


@pytest.mark.parametrize("gate", ["2", "3", "5"])
def test_refuses_when_step_2_3_or_5_unapproved(ep, gate):
    edit_manifest(ep, lambda m: m["approved_gates"].pop(gate))
    refused(ep, f"Step {gate}")


def test_approval_of_an_earlier_cut_does_not_count(ep):
    # the user approved one version; the video then changed and went through every step again
    edit_manifest(ep, lambda m: m["approved_gates"]["5"].update(fingerprint="0" * 64))
    refused(ep, "Step 5")
    assert "Step 5" in steps.next_step(ep)


def test_refuses_without_seo_text(ep):
    (ep / "seo.json").unlink()
    refused(ep, "seo.json", "title", "description", "tags")
    (ep / "seo.json").write_text(json.dumps({**SEO, "tags": []}))
    refused(ep, "tags")


def test_second_pack_writes_v2_and_keeps_v1(ep):
    d = pack.run(ep)
    slug = T.load(ep)["episode"]["slug"]
    names = {f"{slug}-v1{x}" for x in (".mp4", "-clean.mp4", "-thumb.jpg", "-seo.txt", "-log.json")}
    assert {p.name for p in d.iterdir()} == names
    before = {p.name: p.stat().st_mtime_ns for p in d.iterdir()}
    pack.run(ep)
    assert {p.name for p in d.iterdir()} == names | {n.replace("-v1", "-v2") for n in names}
    assert all((d / n).stat().st_mtime_ns == t for n, t in before.items())


def test_no_file_named_final(ep):
    assert not [p for p in pack.run(ep).iterdir() if "final" in p.name.lower()]


def test_clean_file_has_no_subtitle_pixels_and_no_vo(ep):
    d = pack.run(ep)
    slug = T.load(ep)["episode"]["slug"]
    final, clean = d / f"{slug}-v1.mp4", d / f"{slug}-v1-clean.mp4"
    def grab(v, t):
        import subprocess
        raw = subprocess.run(["ffmpeg", "-v", "error", "-ss", str(t), "-i", str(v), "-frames:v", "1", "-f", "rawvideo",
                              "-pix_fmt", "rgb24", "-"], capture_output=True, check=True).stdout
        return np.frombuffer(raw, np.uint8).reshape(960, 540, 3).astype(int)[760:]
    page = np.array([0xF8, 0xFA, 0xFC])
    dark = lambda im: (np.abs(im - page).max(axis=2) > 100).sum()
    assert dark(grab(final, 1.0)) > 300 and dark(grab(clean, 1.0)) == 0
    a = sound._decode(clean)
    assert np.abs(a[int(0.5 * 48000):int(2.8 * 48000)]).max() < 1e-3      # where the narration was
    assert np.abs(a[int(0.2 * 48000):int(0.3 * 48000)]).max() > 1e-3      # the effect is still there


def test_log_checksums_match_files(ep):
    d = pack.run(ep)
    log = json.loads(next(d.glob("*-log.json")).read_text(encoding="utf-8"))
    assert len(log["files"]) == 4
    for name, digest in log["files"].items():
        assert hashlib.sha256((d / name).read_bytes()).hexdigest() == digest
    assert log["fingerprint"] and set(log["approved_gates"]) == {"2", "3", "5"} and log["sources"]


def test_thumbnail_and_seo_text(ep):
    d = pack.run(ep)
    assert Image.open(next(d.glob("*-thumb.jpg"))).size == (1080, 1920)
    text = next(d.glob("*-seo.txt")).read_text(encoding="utf-8")
    assert SEO["title"] in text and SEO["description"] in text and "#Quant" in text


def test_music_credit_is_added_to_the_description():
    out = pack.seo_text(SEO, {"license": "cc-by", "attribution": "Song by A (CC BY 4.0)", "source": "https://x.org/a"})
    assert "Song by A (CC BY 4.0)" in out and "https://x.org/a" in out


def test_pack_main(ep, capsys):
    assert pack.pack_main([str(ep)]) == 0
    out = capsys.readouterr().out
    assert "publish" in out.lower() and "v1" in out
    assert steps.next_step(ep).startswith("Step 6 done")
    edit_manifest(ep, lambda m: m["approved_gates"].pop("5"))
    assert pack.pack_main([str(ep)]) == 1


def test_pack_says_what_the_episode_made_before_it_says_stop(ep, capsys, monkeypatch):
    pack.pack_main([str(ep)])
    assert "new in this episode" not in capsys.readouterr().out             # the demo made nothing of its own
    monkeypatch.setattr(pack.shelf, "new", lambda ep_dir: ["new in this episode: ...", "  own scenes: Wave"])
    assert pack.pack_main([str(ep)]) == 0
    out = capsys.readouterr().out
    assert out.index("-seo.txt") < out.index("new in this episode") < out.index("  own scenes: Wave") < out.index("Hand these to the user")
    assert pack.pack_main([str(ep), "--json"]) == 0
    assert json.loads(capsys.readouterr().out.strip().splitlines()[-1])["new"] == ["new in this episode: ...", "  own scenes: Wave"]


def test_tags_must_be_a_list(ep):
    (ep / "seo.json").write_text(json.dumps({**SEO, "tags": "#quant"}))
    refused(ep, "tags", "list")


def test_delivery_log_keeps_claims_verdicts_and_accepts(ep):
    (ep / "facts.json").write_text(json.dumps({"claims": [{"id": "c1", "scenes": ["s01"], "says": "x", "kind": "advice", "why": "y"}]}))
    (ep / "facts-review.json").write_text(json.dumps({"scenes": {"s01": {"by": "r", "independent": True, "verdicts": []}}}))
    edit_manifest(ep, lambda m: m.update(facts_accepted={"s01:5%": {"note": "ผู้ใช้รับทราบ"}}))
    log = json.loads(next(pack.run(ep).glob("*-v1-log.json")).read_text(encoding="utf-8"))["facts"]
    assert log["claims"][0]["id"] == "c1" and log["review"]["s01"]["by"] == "r" and log["accepted"]["s01:5%"]["note"] == "ผู้ใช้รับทราบ"
