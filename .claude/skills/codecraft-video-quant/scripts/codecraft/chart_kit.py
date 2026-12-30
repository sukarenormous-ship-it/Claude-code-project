"""Charts drawn from real arrays: loading, drawdown, axes, and progressive reveal."""
from __future__ import annotations

import csv
import math
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw

from . import text
from .core import Box, Ctx
from .theme import rgb

TRADING_DAYS = 252


class ChartDataError(ValueError):
    """Chart data that cannot be drawn truthfully."""


def _check(y: np.ndarray, where: str) -> None:
    if len(y) < 2:
        raise ChartDataError(f"{where}: a chart needs at least 2 rows, found {len(y)}")
    bad = np.flatnonzero(~np.isfinite(y))
    if len(bad):
        raise ChartDataError(f"{where}: row {int(bad[0]) + 1} is NaN or infinite; fix the data")


def load_series(spec: dict, ep_dir: Path | str) -> tuple[np.ndarray, np.ndarray]:
    """(x, y) for a chart `data` spec: {"file", "x", "y"} or {"sim", "seed", "params"}."""
    if "sim" in spec:
        p = spec.get("params", {})
        rng = np.random.default_rng(int(spec.get("seed", 0)))
        n = int(p.get("n", 250))
        mu, sigma = float(p.get("mu", 0.08)), float(p.get("sigma", 0.2))
        if spec["sim"] == "gbm":
            dt = 1 / TRADING_DAYS
            steps = rng.normal((mu - 0.5 * sigma ** 2) * dt, sigma * math.sqrt(dt), n - 1)
            y = float(p.get("s0", 100.0)) * np.exp(np.concatenate([[0.0], np.cumsum(steps)]))
        elif spec["sim"] == "returns_normal":
            y = rng.normal(mu, sigma, n)
        else:
            raise ChartDataError(f"unknown sim {spec['sim']!r}; use gbm or returns_normal")
        _check(y, f"sim {spec['sim']}")
        return np.arange(len(y), dtype=float), y

    path = Path(ep_dir) / spec["file"]
    ycol = spec.get("y")
    if path.suffix == ".npy":
        arr = np.load(path)
        y = np.asarray(arr[:, -1] if arr.ndim == 2 else arr, dtype=float)
    else:
        with path.open(newline="", encoding="utf-8-sig") as f:
            reader = csv.DictReader(f)
            cols = reader.fieldnames or []
            if ycol not in cols:
                raise ChartDataError(f"{spec['file']}: no column {ycol!r}; columns are: {', '.join(cols)}")
            if spec.get("x") and spec["x"] not in cols:
                raise ChartDataError(f"{spec['file']}: no column {spec['x']!r}; columns are: {', '.join(cols)}")
            vals = []
            for i, row in enumerate(reader, start=1):
                try:
                    vals.append(float(row[ycol]))
                except (TypeError, ValueError):
                    raise ChartDataError(f"{spec['file']}: column {ycol!r} row {i} is not a number: {row[ycol]!r}")
            y = np.asarray(vals, dtype=float)
    _check(y, f"{spec['file']} column {ycol!r}")
    return np.arange(len(y), dtype=float), y


def load_line(spec: dict, column: str, ep_dir: Path | str) -> np.ndarray:
    """An indicator column of the same file. It may be empty at the start, before there is enough history, and nowhere else."""
    if "file" not in spec or Path(spec["file"]).suffix == ".npy":
        raise ChartDataError("lines need data.file to be a .csv with one column per line")
    with (Path(ep_dir) / spec["file"]).open(newline="", encoding="utf-8-sig") as f:
        reader = csv.DictReader(f)
        if column not in (reader.fieldnames or []):
            raise ChartDataError(f"{spec['file']}: no column {column!r}; columns are: {', '.join(reader.fieldnames or [])}")
        try:
            y = np.array([float(row[column] or "nan") for row in reader])
        except ValueError as e:
            raise ChartDataError(f"{spec['file']}: column {column!r}: {e}")
    known = np.flatnonzero(np.isfinite(y))
    if len(known) < 2 or known[-1] != len(y) - 1 or len(known) != len(y) - known[0]:
        raise ChartDataError(f"{spec['file']}: column {column!r} may be empty only at the start")
    return y


def load_labels(spec: dict, ep_dir: Path | str) -> list[str] | None:
    """The x column as written (dates, months, names), or None when the data has none."""
    if not (spec.get("file") and spec.get("x")) or Path(spec["file"]).suffix == ".npy":
        return None
    with (Path(ep_dir) / spec["file"]).open(newline="", encoding="utf-8-sig") as f:
        return [str(row[spec["x"]] or "") for row in csv.DictReader(f)]


def drawdown(equity: np.ndarray) -> np.ndarray:
    """Fraction below the running peak (0 at a new high, negative otherwise)."""
    equity = np.asarray(equity, dtype=float)
    if equity.min() <= 0:
        raise ChartDataError("a drawdown chart needs account value above 0 on every row; for cumulative profit, "
                             "add the starting capital first")
    return equity / np.maximum.accumulate(equity) - 1.0


def histogram(values: np.ndarray, bins: int = 16) -> tuple[np.ndarray, np.ndarray]:
    counts, edges = np.histogram(values, bins=bins)
    return (edges[:-1] + edges[1:]) / 2, counts.astype(float)


def y_range(y: np.ndarray, zero_based: bool = False) -> tuple[float, float]:
    lo, hi = float(np.min(y)), float(np.max(y))
    if zero_based:
        lo, hi = min(lo, 0.0), max(hi, 0.0)
    pad = (hi - lo) * 0.08 or 1.0
    return (lo if zero_based and lo == 0 else lo - pad), (hi if zero_based and hi == 0 else hi + pad)


def _to_px(area, x, y, xr, yr):
    x0, y0, x1, y1 = area
    px = x0 + (np.asarray(x, dtype=float) - xr[0]) / ((xr[1] - xr[0]) or 1.0) * (x1 - x0)
    py = y1 - (np.asarray(y, dtype=float) - yr[0]) / ((yr[1] - yr[0]) or 1.0) * (y1 - y0)
    return px, py


def fmt_num(v: float, pct: bool = False) -> str:
    if pct:
        return f"{v * 100:.0f}%"
    if abs(v) >= 1000:
        return f"{v:,.0f}"
    return f"{v:.0f}" if abs(v) >= 10 else f"{v:.2f}"


def draw_axes(img: Image.Image, area, x, y, ctx: Ctx, pct: bool = False,
              zero_based: bool = False, ticks: int = 4) -> list[Box]:
    """Static chart chrome: horizontal gridlines with y labels, and the baseline."""
    d = ImageDraw.Draw(img)
    x0, y0, x1, y1 = area
    yr = y_range(np.asarray(y), zero_based)
    boxes: list[Box] = []
    size = ctx.px(34)
    for i in range(ticks + 1):
        v = yr[0] + (yr[1] - yr[0]) * i / ticks
        py = int(y1 - (y1 - y0) * i / ticks)
        d.line((x0, py, x1, py), fill=rgb(ctx.theme["grid"]), width=max(1, ctx.px(2)))
        boxes.append(text.draw_text(img, (x0 - ctx.px(14), py - round(size * 0.85)), fmt_num(v, pct), size,
                                    rgb(ctx.theme["text2"]), "medium", anchor="ra", box_id=f"ytick{i}"))
    d.line((x0, y1, x1, y1), fill=rgb(ctx.theme["text2"]), width=max(1, ctx.px(3)))
    return boxes


def draw_x_labels(img: Image.Image, area, labels: list[str], ctx: Ctx, bars: bool) -> list[Box]:
    """Names under the baseline: every bar when they all fit, otherwise the first and the last."""
    x0, _, x1, y1 = area
    size, n, colour = ctx.px(30), len(labels), rgb(ctx.theme["text2"])
    top, slot = y1 + ctx.px(12), (x1 - x0) / n
    widths = [text.measure(l, size, "medium")[0] if l else 0 for l in labels] if n <= 24 else []
    if bars and widths and max(widths) <= slot * 0.94:
        spots = [(x0 + (i + 0.5) * slot, "ma", l) for i, l in enumerate(labels)]
    else:
        spots = [(x0, "la", labels[0]), (x1, "ra", labels[-1])]
    return [text.draw_text(img, (round(x), top), l, size, colour, "medium", anchor=a, box_id=f"xlabel{i}")
            for i, (x, a, l) in enumerate(spots) if l]


FILL_ALPHA = 48     # 0-255: the soft area between the line and its baseline


def draw_series(lay: Image.Image, area, x, y, upto: float, colour, ctx: Ctx,
                width: int = 7, zero_based: bool = False, fill_y: int | None = None, scale_y=None,
                x_range: tuple | None = None) -> tuple[int, int]:
    """Draw the first `upto` fraction (0..1) of a line, left to right. Returns the tip.

    fill_y: pixel row of the baseline; the area between it and the line is softly filled.
    scale_y, x_range: what the axes span, when that is more than this line (several lines on one chart).
    """
    x, y = np.asarray(x, dtype=float), np.asarray(y, dtype=float)
    xr = x_range or (float(x[0]), float(x[-1]))
    px, py = _to_px(area, x, y, xr, y_range(y if scale_y is None else scale_y, zero_based))
    upto = min(1.0, max(0.0, upto))
    cut = xr[0] + (xr[1] - xr[0]) * upto
    k = int(np.searchsorted(x, cut, side="right"))
    pts = list(zip(px[:k].tolist(), py[:k].tolist()))
    if 0 < k < len(x):                       # interpolate the exact end point
        f = (cut - x[k - 1]) / ((x[k] - x[k - 1]) or 1.0)
        pts.append((px[k - 1] + (px[k] - px[k - 1]) * f, py[k - 1] + (py[k] - py[k - 1]) * f))
    if len(pts) >= 2:
        if fill_y is not None:
            area_lay = Image.new("RGBA", lay.size, (0, 0, 0, 0))
            ImageDraw.Draw(area_lay).polygon(pts + [(pts[-1][0], fill_y), (pts[0][0], fill_y)],
                                             fill=tuple(colour) + (FILL_ALPHA,))
            lay.alpha_composite(area_lay)
        ImageDraw.Draw(lay).line(pts, fill=tuple(colour) + (255,), width=ctx.px(width), joint="curve")
    tip = pts[-1] if pts else (px[0], py[0])
    return round(tip[0]), round(tip[1])


def _bar_rects(area, counts, upto: float) -> list[tuple[float, float, float, float]]:
    """One rectangle per bar, measured from zero on the same scale as `draw_axes`."""
    x0, _, x1, _ = area
    counts, slot = np.asarray(counts, dtype=float), (x1 - x0) / len(counts)
    _, py = _to_px(area, [0.0] * (len(counts) + 1), [0.0, *(counts * min(1.0, max(0.0, upto)))], (0.0, 1.0),
                   y_range(counts, True))
    return [(x0 + (i + 0.06) * slot, min(py[0], v), x0 + (i + 0.94) * slot, max(py[0], v)) for i, v in enumerate(py[1:])]


def draw_bars(lay: Image.Image, area, centres, counts, upto: float, colour, ctx: Ctx) -> None:
    """Bars that grow from zero to full height as `upto` goes 0..1 (distribution and bar charts)."""
    d = ImageDraw.Draw(lay)
    for r in _bar_rects(area, counts, upto):
        if r[3] - r[1] >= 1:
            d.rectangle(r, fill=tuple(colour) + (255,))


def curve_px(area, x, y, zero_based: bool = False, bars: bool = False, scale_y=None) -> tuple[np.ndarray, np.ndarray]:
    """The drawn outline of a series as pixel points, dense enough to test what a label would cover."""
    if bars:
        return tuple(np.concatenate(p) for p in zip(*[(np.linspace(r[0], r[2], 8), np.full(8, r[1]))
                                                      for r in _bar_rects(area, y, 1.0)]))
    px, py = _to_px(area, x, y, (float(x[0]), float(x[-1])), y_range(np.asarray(y if scale_y is None else scale_y), zero_based))
    fine = np.union1d(px, np.linspace(px[0], px[-1], max(2, int(px[-1] - px[0]) // 2)))
    return fine, np.interp(fine, px, py)


def bar_point(area, y, frac: float) -> tuple[int, int]:
    """Top centre of the bar at fraction `frac` (0..1) along the chart."""
    r = _bar_rects(area, y, 1.0)[min(len(y) - 1, max(0, int(frac * len(y))))]
    return round((r[0] + r[2]) / 2), round(r[1])


def point_at(area, x, y, frac: float, zero_based: bool = False, scale_y=None) -> tuple[int, int]:
    """Pixel position of the series at fraction `frac` (0..1) along x."""
    x, y = np.asarray(x, dtype=float), np.asarray(y, dtype=float)
    xv = x[0] + (x[-1] - x[0]) * frac
    yv = float(np.interp(xv, x, y))
    px, py = _to_px(area, [xv], [yv], (float(x[0]), float(x[-1])), y_range(y if scale_y is None else scale_y, zero_based))
    return round(float(px[0])), round(float(py[0]))
