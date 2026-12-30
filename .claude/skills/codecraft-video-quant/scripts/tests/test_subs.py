import hashlib
import subprocess

import numpy as np
import pytest
from PIL import Image

from codecraft.drawing import text
from codecraft.drawing.theme import FORMATS, rgb, tone
from codecraft.episode import manifest, subtitle_cues, timeline as T
from codecraft.video import ffmpeg, render, still, subs
from helpers import FIXTURE, demo, mini

TL = T.load(FIXTURE)
SPOKEN = [s for s in TL["scenes"] if s.get("display_text")]


def one(display, duration=6.0, sid="s02"):
    return {"id": sid, "display_text": display, "duration": duration}


@pytest.mark.parametrize("style,fmt", [("A", "T-Q1"), ("B", "T-Q2")])
@pytest.mark.parametrize("s", SPOKEN, ids=lambda s: s["id"])
def test_cues_tile_the_voiced_span_without_overlap(s, style, fmt):
    cues = subtitle_cues.cues_for_scene(s, FORMATS[fmt]["sub_max_w"], style)
    assert cues[0].start == pytest.approx(T.LEAD_IN) and cues[-1].end == pytest.approx(s["duration"] - T.HOLD)
    for a, b in zip(cues, cues[1:]):
        assert a.end == pytest.approx(b.start) and a.end > a.start
    for c in cues:
        assert c.words[0][0] == pytest.approx(c.start) and c.words[-1][1] == pytest.approx(c.end)
        assert all(w0[1] == pytest.approx(w1[0]) and w0[1] > w0[0] for w0, w1 in zip(c.words, c.words[1:]))
        assert " ".join(w[2] for w in c.words) == c.text


@pytest.mark.parametrize("style,limit", [("A", 790), ("B", 1200)])
def test_cue_never_wider_than_limit(style, limit):
    long = "เริ่มจาก ข้อมูลราคา แล้วสร้าง Signal ก่อนผ่าน Risk Check และค่อยส่งคำสั่ง ไปที่ตลาดจริง ทุกครั้งที่มีโอกาส"
    cues = subtitle_cues.cues_for_scene(one(long), limit, style)
    assert len(cues) > 1
    assert all(text.measure(c.text, subtitle_cues.FONT_PX[style], "bold")[0] <= limit for c in cues)
    assert " ".join(c.text for c in cues) == long


def test_overwide_part_fails_naming_scene_and_text():
    word = "ข้อความไทยยาวมากที่ไม่มีเว้นวรรคเลยแม้แต่ที่เดียวในประโยคนี้ทั้งหมด"
    with pytest.raises(subtitle_cues.SubsError) as e:
        subtitle_cues.cues_for_scene(one(f"สั้น {word}"), 790, "A")
    assert "s02" in str(e.value) and word in str(e.value) and "|" in str(e.value)


def test_shorts_cue_has_at_most_4_words():
    cues = subtitle_cues.cues_for_scene(one("ก ข ค ง จ ฉ ช ซ ฌ"), 790, "A")
    assert max(len(c.words) for c in cues) <= 4
    assert min(len(c.words) for c in cues) >= 2                          # 9 words: 3+3+3, never a lone leftover


def test_pipe_and_markers_absent_from_rendered_text(tmp_path):
    cues = subtitle_cues.cues_for_scene(one("เริ่ม|จาก [#signal]Signal | แล้ว [#risk]Risk"), 790, "A")
    assert " ".join(c.text for c in cues) == "เริ่ม จาก Signal แล้ว Risk"
    ass = subs.write_ass(demo(tmp_path)).read_text(encoding="utf-8")
    assert "|" not in ass and "[#" not in ass


def test_symbol_only_word_still_gets_time():
    cues = subtitle_cues.cues_for_scene(one("Backtest ≠ Live"), 790, "A")
    assert all(e > s for c in cues for s, e, _ in c.words)


def test_characters_ass_would_interpret_are_rejected():
    with pytest.raises(subtitle_cues.SubsError) as e:
        subtitle_cues.cues_for_scene(one("ใช้ {x} ในสูตร"), 790, "A")
    assert "s02" in str(e.value) and "{" in str(e.value)


def ass_colour(name):
    r, g, b = tone(T.make_ctx(TL, FIXTURE).theme, name)
    return f"&H{b:02X}{g:02X}{r:02X}&"


@pytest.mark.parametrize("colour", ["accent", "warn"])
def test_style_a_emits_per_word_highlight_in_chosen_tone(tmp_path, colour):
    ep = demo(tmp_path, lambda tl: tl["episode"].update(subtitle_highlight=colour))
    lines = [l for l in subs.write_ass(ep).read_text(encoding="utf-8").splitlines() if l.startswith("Dialogue")]
    tl = T.load(ep)
    n_words = sum(len(T.cue_parts(s["display_text"])) for s in tl["scenes"])
    assert len(lines) == n_words and all(l.count(ass_colour(colour)) == 1 for l in lines)


def test_style_b_emits_plain_bar(tmp_path):
    ep = demo(tmp_path, lambda tl: tl["episode"].update(subtitle_style="B"))
    ass = subs.write_ass(ep).read_text(encoding="utf-8")
    lines = [l for l in ass.splitlines() if l.startswith("Dialogue")]
    n = sum(len(subtitle_cues.cues_for_scene(s, 790, "B")) for s in T.load(ep)["scenes"])
    assert len(lines) == n and ass_colour("accent") not in ass.split("[Events]")[1]


def test_events_use_episode_time(tmp_path):
    ass = subs.write_ass(demo(tmp_path)).read_text(encoding="utf-8")
    first_s02 = T.scene_starts(TL)["s02"] + T.LEAD_IN                    # 3.5 + 0.35
    assert f"0:00:{first_s02:05.2f}" in ass


def test_manifest_records_the_subtitle_style(tmp_path):
    ep = demo(tmp_path)
    subs.write_ass(ep)
    assert manifest.read(ep)["subtitles"]["style"] == T.load(ep)["episode"]["subtitle_style"]


def with_tone_audio(video, seconds):
    out = video.with_name("mixed.mp4")
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(video), "-f", "lavfi", "-t", str(seconds), "-i",
                    "sine=frequency=300:sample_rate=48000", "-c:v", "copy", "-c:a", "aac", "-b:a", "256k", str(out)],
                   check=True)
    return out


def grab(video, t):
    v = subprocess.run(["ffmpeg", "-v", "error", "-ss", f"{t:.3f}", "-i", str(video), "-frames:v", "1", "-f",
                        "image2pipe", "-c:v", "png", "-"], capture_output=True, check=True).stdout
    import io
    return Image.open(io.BytesIO(v)).convert("RGB")


@pytest.fixture(scope="module")
def burned(tmp_path_factory):
    # an awkward folder name: ffmpeg filter arguments must survive it
    ep = mini(tmp_path_factory.mktemp("it's, a [test]; x"), wav_seconds=1.5)
    clean = render.render_episode(ep, "smoke")
    mixed = with_tone_audio(clean, T.total_duration(T.load(ep)))
    subs.write_ass(ep)
    return ep, mixed, subs.burn(ep, mixed)


def test_burn_changes_pixels_only_in_band(burned):
    ep, mixed, out = burned
    t = T.LEAD_IN + 0.5
    a, b = (np.asarray(grab(v, t), dtype=np.int16) for v in (mixed, out))
    diff = np.abs(a - b).max(axis=2)
    band_top = 960 - 200
    assert (diff[band_top:] > 60).sum() > 500                            # the subtitle is there
    assert (diff[:band_top] > 40).mean() < 0.001                         # nothing but encoder noise above it


def test_burned_width_matches_what_was_measured(burned):
    ep, mixed, out = burned
    s = T.load(ep)["scenes"][0]
    cue = subtitle_cues.cues_for_scene(s, 790, "A")[0]
    t = (cue.start + cue.end) / 2
    a, b = (np.asarray(grab(v, t), dtype=np.int16) for v in (mixed, out))
    xs = np.flatnonzero((np.abs(a - b).max(axis=2)[760:] > 60).any(axis=0))
    drawn = (xs[-1] - xs[0]) * 2                                         # smoke video is half size
    assert drawn == pytest.approx(text.measure(cue.text, subtitle_cues.FONT_PX["A"], "bold")[0], rel=0.05)


def test_highlight_colour_is_visible_in_the_burned_video(burned):
    ep, _, out = burned
    px = np.asarray(grab(out, T.LEAD_IN + 0.3), dtype=np.int16)[760:]
    accent = np.array(rgb(T.make_ctx(T.load(ep), ep).theme["accent"]))
    assert (np.abs(px - accent).max(axis=2) < 40).sum() > 50


def audio_md5(path):
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", str(path), "-map", "0:a", "-c", "copy", "-f", "adts", "-"],
                         capture_output=True, check=True).stdout
    return hashlib.md5(raw).hexdigest()


def test_burn_keeps_audio_stream_identical(burned):
    _, mixed, out = burned
    assert audio_md5(mixed) == audio_md5(out)


def test_burn_keeps_every_frame_and_the_original(burned):
    ep, mixed, out = burned
    assert out != mixed and mixed.is_file()
    assert ffmpeg.frame_count(out) == ffmpeg.frame_count(mixed) == round(T.total_duration(T.load(ep)) * 30)


def test_still_from_video_shows_subtitles(burned):
    ep, _, out = burned
    png = still.video_still(ep, T.LEAD_IN + 0.5)
    assert np.abs(np.asarray(Image.open(png).convert("RGB"), dtype=np.int16)
                  - np.asarray(grab(out, T.LEAD_IN + 0.5), dtype=np.int16)).max() == 0
    assert still.still_main([str(ep), "--video", "--at", "0.9"]) == 0


def test_still_from_video_without_one_says_what_to_run(tmp_path, capsys):
    assert still.still_main([str(demo(tmp_path)), "--video", "--at", "1"]) == 1
    assert "cc subs" in capsys.readouterr().out


def test_subs_main_needs_a_current_mix(tmp_path, capsys):
    assert subs.subs_main([str(mini(tmp_path))]) == 1
    assert "cc mix" in capsys.readouterr().out


def test_style_b_bar_is_one_clean_rectangle(tmp_path):
    # "สิ่งที่" stacks two marks on a consonant, which used to give the bar an uneven edge
    ep = demo(tmp_path, lambda tl: tl["episode"].update(subtitle_style="B", format="T-Q2"))
    tl = T.load(ep)
    at = T.scene_starts(tl)["s05"] + 4.0
    ass = subs.write_ass(ep).resolve()
    raw = subprocess.run(["ffmpeg", "-v", "error", "-f", "lavfi", "-i", "color=red:s=1920x1080:r=1", "-vf",
                          f"setpts=PTS+{at}/TB,ass={subs.filter_arg(ass)}:shaping=complex:fontsdir="
                          f"{subs.filter_arg(subs.FONTS_DIR)},format=rgb24", "-frames:v", "1", "-f", "rawvideo", "-"],
                         capture_output=True, check=True).stdout
    px = np.frombuffer(raw, np.uint8).reshape(1080, 1920, 3).astype(int)
    bar = ~((px[..., 0] > 200) & (px[..., 1] < 60) & (px[..., 2] < 60))   # everything that is not the red page
    ys, xs = np.flatnonzero(bar.any(axis=1)), np.flatnonzero(bar.any(axis=0))
    assert bar[ys[0] + 1:ys[-1], xs[0] + 1:xs[-1]].all()
    assert ys[0] >= 1080 - 200 and ys[-1] < 1080 and xs[-1] - xs[0] > 400


def _lines(text, dur=6.0, style="A", limit=790):
    return [c.text for c in subtitle_cues.cues_for_scene({"id": "s01", "display_text": text, "duration": dur}, limit, style)]


def test_cues_break_at_the_written_breaks_before_plain_spaces():
    # seen on a real draft: "เรื่อย ๆ แต่พอใช้กฎเดิม" joined the end of one phrase to the start of the next
    out = _lines("ในข้อมูลที่ใช้เลือก | กำไรพุ่งขึ้น เรื่อย ๆ | แต่พอใช้กฎเดิม | กับข้อมูลใหม่")
    assert any(c.endswith("เรื่อย ๆ") for c in out) and any(c.startswith("แต่พอ") for c in out)


def test_a_number_stays_with_the_word_it_counts():
    out = _lines("สมมติ เราลองกฎเทรด 200 แบบ | กับราคาในอดีต")
    assert any("200 แบบ" in c for c in out)


def test_a_count_out_of_a_total_is_one_line():
    # seen in a finished clip: "ขึ้นหรือลงล่ะ ขึ้น 25 จาก" then "28 ครั้ง ซื้อวันไหนก็ได้"
    out = _lines("แล้วถ้านับแค่ว่า|ขึ้นหรือลงล่ะ |ขึ้น 25 จาก 28 ครั้ง |ซื้อวันไหนก็ได้ |ก็ขึ้นราว 21 ครั้งอยู่แล้ว", 8.0)
    assert any("ขึ้น 25 จาก 28 ครั้ง" in c for c in out), out


def test_repeat_mark_never_starts_a_cue():
    for speech in ("กำไรพุ่งขึ้นไปเรื่อย ๆ ทุกเดือนทุกปี ไม่มีหยุดพักเลย", "ลองกฎเทรดใหม่ไปเรื่อย ๆ จนเจอกฎที่ดีที่สุด"):
        assert not any(c.startswith("ๆ") for c in _lines(speech))


def test_still_from_video_uses_the_current_version_not_the_newest_file(tmp_path):
    ep = mini(tmp_path)
    old, new = (ep / "build" / f"x-full-subbed-{h}.mp4" for h in ("aaaaaaaa", "bbbbbbbb"))
    (ep / "build").mkdir(exist_ok=True)
    old.write_bytes(b"a")
    manifest.mark_step(ep, "subs", output=str(old.relative_to(ep)))
    new.write_bytes(b"b")
    assert still.latest_video(ep) == old
