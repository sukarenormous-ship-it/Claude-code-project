"""Frame formats, colour themes, and the easing helpers every scene shares.

All values here are copied from references/visual-system.md and
references/render-encode.md. Change them there first.
"""
from __future__ import annotations

FORMATS = {
    # band: bottom pixels reserved for subtitles; sub_max_w: widest allowed cue; aim_s: a longer episode needs the user's yes
    # (past three minutes a vertical video is no longer a Short)
    "T-Q1": {"W": 1080, "H": 1920, "fps": 30, "band": 400, "sub_max_w": 790, "aim_s": 170},
    "T-Q2": {"W": 1920, "H": 1080, "fps": 30, "band": 200, "sub_max_w": 1200, "aim_s": 360},
}

THEMES = {
    "light_editorial": {
        "bg": "#F8FAFC", "grid": "#E2E8F0", "grid_style": "dot",
        "text": "#0F172A", "text2": "#475569", "card": "#FFFFFF",
        "accent": "#0284C7", "do": "#16A34A", "warn": "#D97706", "risk": "#DC2626",
    },
    "dark_blueprint": {
        "bg": "#0F172A", "grid": "#1E293B", "grid_style": "line",
        "text": "#F8FAFC", "text2": "#94A3B8", "card": "#16213A",
        "accent": "#38BDF8", "do": "#22C55E", "warn": "#F59E0B", "risk": "#EF4444",
    },
}

TONES = ("accent", "do", "warn", "risk")

# Entrance / exit length in frames (visual-system.md: "6 frames in, 4 frames out").
RAMP_IN_FRAMES = 6
RAMP_OUT_FRAMES = 4


def rgb(hex_colour: str) -> tuple[int, int, int]:
    h = hex_colour.lstrip("#")
    return int(h[0:2], 16), int(h[2:4], 16), int(h[4:6], 16)


def tone(theme: dict, name: str) -> tuple[int, int, int]:
    """Colour for a semantic role. Templates never use literal hex values."""
    if name not in TONES:
        raise ValueError(f"unknown tone {name!r}; choose one of: {', '.join(TONES)}")
    return rgb(theme[name])


def ease_out(x: float) -> float:
    x = min(1.0, max(0.0, x))
    return 1.0 - (1.0 - x) ** 3


def ramp(t: float, t_in: float, t_out: float | None, fps: int,
         n_in: int = RAMP_IN_FRAMES, n_out: int = RAMP_OUT_FRAMES) -> float:
    """Visibility 0..1 of an element that enters at t_in and leaves at t_out.

    Rises over n_in frames with ease_out, falls over the n_out frames that end
    at t_out. t_out=None means the element never leaves.
    """
    if t <= t_in:
        return 0.0
    up = ease_out((t - t_in) / (n_in / fps))
    if t_out is None:
        return up
    if t >= t_out:
        return 0.0
    down = ease_out((t_out - t) / (n_out / fps))
    return min(up, down)


def key(t: float, points: list[tuple[float, float]]) -> float:
    """Piecewise-linear keyframes, clamped at both ends."""
    if t <= points[0][0]:
        return points[0][1]
    for (t0, v0), (t1, v1) in zip(points, points[1:]):
        if t <= t1:
            return v0 + (v1 - v0) * (t - t0) / (t1 - t0)
    return points[-1][1]


ILLUSTRATIVE = "Illustrative / ข้อมูลจำลอง"
