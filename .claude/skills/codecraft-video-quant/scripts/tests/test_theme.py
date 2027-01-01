import pytest

from codecraft.drawing.theme import FORMATS, THEMES, ease_out, key, ramp, rgb, tone


def test_palette_matches_spec():
    L, D = THEMES["light_editorial"], THEMES["dark_blueprint"]
    assert (L["bg"], L["accent"], L["do"], L["warn"], L["risk"]) == (
        "#F8FAFC", "#0284C7", "#16A34A", "#D97706", "#DC2626")
    assert (D["bg"], D["accent"], D["do"], D["warn"], D["risk"]) == (
        "#0F172A", "#38BDF8", "#22C55E", "#F59E0B", "#EF4444")
    assert (L["grid"], L["text"], L["text2"], L["grid_style"]) == ("#E2E8F0", "#0F172A", "#475569", "dot")
    assert (D["grid"], D["text"], D["text2"], D["grid_style"]) == ("#1E293B", "#F8FAFC", "#94A3B8", "line")


def test_formats():
    q1, q2 = FORMATS["T-Q1"], FORMATS["T-Q2"]
    assert (q1["W"], q1["H"], q1["fps"], q1["band"], q1["sub_max_w"]) == (1080, 1920, 30, 400, 790)
    assert (q2["W"], q2["H"], q2["fps"], q2["band"], q2["sub_max_w"]) == (1920, 1080, 30, 200, 1200)


def test_ramp_is_6_in_4_out():
    assert ramp(0, 0, 2, 30) == 0
    assert ramp(6 / 30, 0, 2, 30) == 1
    assert ramp(1.0, 0, 2, 30) == 1
    assert ramp(2.0, 0, 2, 30) == 0
    assert 0 < ramp(2.0 - 2 / 30, 0, 2, 30) < 1
    assert ramp(-1, 0, 2, 30) == 0 and ramp(5, 0, 2, 30) == 0


def test_ramp_without_exit_stays_on():
    assert ramp(99, 0, None, 30) == 1


def test_ease_out_endpoints_and_shape():
    assert ease_out(0) == 0 and ease_out(1) == 1
    assert ease_out(0.5) > 0.5


def test_key_interpolates_and_clamps():
    pts = [(1.0, 0.0), (2.0, 10.0)]
    assert key(0.0, pts) == 0.0 and key(1.5, pts) == 5.0 and key(9.0, pts) == 10.0


def test_tone_returns_rgb():
    assert tone(THEMES["light_editorial"], "risk") == (0xDC, 0x26, 0x26)
    assert rgb("#0284C7") == (2, 132, 199)


def test_unknown_tone_raises_with_choices():
    with pytest.raises(ValueError) as e:
        tone(THEMES["light_editorial"], "purple")
    for name in ("accent", "do", "warn", "risk"):
        assert name in str(e.value)
