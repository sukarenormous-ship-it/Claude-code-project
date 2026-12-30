import numpy as np
import pytest
from PIL import Image

from codecraft import chart_kit, diagram_kit, draw, text
from codecraft.chart_kit import ChartDataError, drawdown, load_series
from codecraft.core import Ctx
from codecraft.theme import THEMES, rgb
from helpers import FIXTURE

CTX = Ctx(W=1080, H=1920, fps=30, theme=THEMES["light_editorial"], band=400, ep_dir=FIXTURE)
GBM = {"sim": "gbm", "seed": 7, "params": {"mu": 0.08, "sigma": 0.2, "n": 250}}


# ---- chart data ----
def test_drawdown_values():
    np.testing.assert_allclose(drawdown(np.array([100, 120, 90, 130.0])), [0, 0, -0.25, 0])


def test_sim_is_deterministic_by_seed():
    a, b = load_series(GBM, FIXTURE), load_series(GBM, FIXTURE)
    assert a[1].tobytes() == b[1].tobytes() and len(a[1]) == 250
    c = load_series({**GBM, "seed": 8}, FIXTURE)
    assert a[1].tobytes() != c[1].tobytes()


def test_loads_csv_column(tmp_path):
    x, y = load_series({"file": "data/equity.csv", "x": "date", "y": "equity"}, FIXTURE)
    assert len(x) == len(y) == 90 and y[0] == pytest.approx(100.0, abs=3)


def _csv(tmp_path, body):
    (tmp_path / "d.csv").write_text(body)
    return {"file": "d.csv", "x": "date", "y": "equity"}


def test_rejects_nan(tmp_path):
    with pytest.raises(ChartDataError) as e:
        load_series(_csv(tmp_path, "date,equity\n1,100\n2,nan\n3,101\n"), tmp_path)
    assert "d.csv" in str(e.value) and "equity" in str(e.value) and "row 2" in str(e.value)


def test_rejects_single_row(tmp_path):
    with pytest.raises(ChartDataError) as e:
        load_series(_csv(tmp_path, "date,equity\n1,100\n"), tmp_path)
    assert "at least 2" in str(e.value)


def test_rejects_missing_column(tmp_path):
    with pytest.raises(ChartDataError) as e:
        load_series(_csv(tmp_path, "date,close\n1,100\n2,101\n"), tmp_path)
    assert "equity" in str(e.value) and "close" in str(e.value)


def test_rejects_non_numeric_value(tmp_path):
    with pytest.raises(ChartDataError) as e:
        load_series(_csv(tmp_path, "date,equity\n1,100\n2,abc\n"), tmp_path)
    assert "abc" in str(e.value)


# ---- drawing ----
def test_translucent_fill_goes_through_alpha_composite():
    bg = Image.new("RGB", (CTX.W, CTX.H), CTX.theme["bg"])
    lay = draw.layer(CTX)
    box = draw.badge(lay, (200, 300), "slippage", CTX, "warn")
    out = draw.composite(bg, lay)
    px = out.getpixel((box.x0 + 6, (box.y0 + box.y1) // 2))      # inside the pill, left of the text
    assert px != rgb(CTX.theme["bg"]) and px != rgb(CTX.theme["warn"])
    assert out.getpixel((5, 5)) == rgb(CTX.theme["bg"])           # untouched elsewhere


def test_grid_draws_dots_for_light_and_lines_for_dark():
    for name in ("light_editorial", "dark_blueprint"):
        ctx = Ctx(W=400, H=400, fps=30, theme=THEMES[name], band=0)
        img = Image.new("RGB", (400, 400), ctx.theme["bg"])
        draw.grid(img, ctx)
        colours = {c for _, c in img.getcolors(maxcolors=100000)}
        assert rgb(ctx.theme["grid"]) in colours


def test_inactive_node_alpha_between_40_and_55_percent():
    assert 0.40 <= diagram_kit.INACTIVE_ALPHA <= 0.55
    lay = draw.layer(CTX)
    diagram_kit.draw_node(lay, (100, 100, 500, 300), "Signal", "กฎเข้า-ออก", CTX,
                          alpha=diagram_kit.INACTIVE_ALPHA, active=False)
    peak = lay.getchannel("A").getextrema()[1] / 255
    assert 0.40 <= peak <= 0.55


def test_active_node_is_fully_opaque_with_accent_border():
    lay = draw.layer(CTX)
    boxes = diagram_kit.draw_node(lay, (100, 100, 500, 300), "Signal", "กฎเข้า-ออก", CTX, alpha=1.0, active=True)
    assert lay.getchannel("A").getextrema()[1] == 255
    assert lay.getpixel((100 + 40, 100 + 1))[:3] == rgb(CTX.theme["accent"])      # top border
    assert {b.kind for b in boxes} == {"shape", "text"}


def test_layout_nodes_stay_inside_area_and_do_not_overlap():
    nodes = [{"id": c} for c in "abcd"]
    for layout in ("row", "column", "grid"):
        boxes = diagram_kit.layout_nodes(nodes, layout, (60, 200, 1020, 1400))
        assert list(boxes) == list("abcd")
        rects = list(boxes.values())
        for x0, y0, x1, y1 in rects:
            assert 60 <= x0 < x1 <= 1020 and 200 <= y0 < y1 <= 1400
        for i, a in enumerate(rects):
            for b in rects[i + 1:]:
                assert a[2] <= b[0] or b[2] <= a[0] or a[3] <= b[1] or b[3] <= a[1]


def test_packet_pos_endpoints():
    assert diagram_kit.packet_pos((0, 0), (100, 50), 0) == (0, 0)
    assert diagram_kit.packet_pos((0, 0), (100, 50), 1) == (100, 50)
    assert diagram_kit.packet_pos((0, 0), (100, 50), 0.5) == (50, 25)


def test_series_upto_half_draws_nothing_right_of_midpoint():
    x, y = load_series(GBM, FIXTURE)
    area = (100, 400, 980, 1200)
    lay = draw.layer(CTX)
    tip = chart_kit.draw_series(lay, area, x, y, 0.5, rgb(CTX.theme["accent"]), CTX)
    bbox = lay.getchannel("A").getbbox()
    mid = (area[0] + area[2]) // 2
    assert bbox is not None and bbox[2] <= mid + 8 and abs(tip[0] - mid) <= 2
    assert chart_kit.draw_series(draw.layer(CTX), area, x, y, 0.0, (0, 0, 0), CTX)[0] == area[0]


def test_series_fully_drawn_reaches_right_edge():
    x, y = load_series(GBM, FIXTURE)
    area = (100, 400, 980, 1200)
    lay = draw.layer(CTX)
    chart_kit.draw_series(lay, area, x, y, 1.0, (0, 0, 0), CTX)
    assert lay.getchannel("A").getbbox()[2] >= area[2] - 2


def test_axes_report_text_boxes_inside_frame():
    x, y = load_series(GBM, FIXTURE)
    img = Image.new("RGB", (CTX.W, CTX.H), CTX.theme["bg"])
    boxes = chart_kit.draw_axes(img, (160, 400, 980, 1200), x, y, CTX)
    assert boxes and all(b.kind == "text" and 0 <= b.x0 and b.x1 <= CTX.W for b in boxes)


def test_fit_picks_largest_size_that_fits():
    px, lines = text.fit("Risk Check", 400, 200, (96, 72, 56, 40))
    assert px == 72 and lines == ["Risk Check"]
    px2, lines2 = text.fit("ทดสอบ out-of-sample", 300, 300, (96, 72, 56, 40))
    assert len(lines2) == 2 and text.measure(lines2[0], px2)[0] <= 300


def test_fit_raises_when_nothing_fits():
    with pytest.raises(text.TextOverflow):
        text.fit("ก" * 60, 200, 100, (56, 40))


def test_badge_hides_lines_that_pass_behind_it():
    from PIL import ImageDraw
    ctx = Ctx(W=600, H=300, fps=30, theme=THEMES["light_editorial"], band=0)
    def shot(with_line):
        lay = draw.layer(ctx)
        if with_line:
            ImageDraw.Draw(lay).line((0, 134, 600, 134), fill=(0, 0, 0, 255), width=8)
        box = draw.badge(lay, (100, 100), "slippage", ctx, "warn")
        img = draw.composite(Image.new("RGB", (600, 300), ctx.theme["bg"]), lay)
        return np.asarray(img.crop((box.x0 + 10, box.y0 + 4, box.x1 - 10, box.y1 - 4)))
    assert np.array_equal(shot(True), shot(False))


def test_bar_height_agrees_with_the_axis_and_negative_bars_hang_from_zero():
    from codecraft.core import Ctx
    ctx = Ctx(W=400, H=400, fps=30, theme=THEMES["light_editorial"], band=0, scale=1.0)
    area, y = (0, 0, 400, 300), np.array([10.0, -5.0, 5.0, 10.0])
    lay = Image.new("RGBA", (400, 400), (0, 0, 0, 0))
    chart_kit.draw_bars(lay, area, np.arange(4), y, 1.0, (255, 0, 0), ctx)
    ink = np.asarray(lay)[..., 3] > 0
    lo, hi = chart_kit.y_range(y, True)
    row = lambda v: 300 - (v - lo) / (hi - lo) * 300
    for i, v in enumerate(y):
        rows = np.flatnonzero(ink[:, i * 100 + 50])
        assert abs(rows[0] - row(max(v, 0))) <= 1.5 and abs(rows[-1] - row(min(v, 0))) <= 1.5


@pytest.mark.parametrize("y", [[5, -8, 3, -12, 6, 2], [-1, -5, -3], [100, 50, 75]])
def test_every_bar_reads_its_own_value_on_the_axis(y):         # review C1
    from codecraft.core import Ctx
    ctx = Ctx(W=600, H=400, fps=30, theme=THEMES["light_editorial"], band=0, scale=1.0)
    y, area = np.asarray(y, float), (0, 20, 600, 380)
    lay = Image.new("RGBA", (600, 400), (0, 0, 0, 0))
    chart_kit.draw_bars(lay, area, np.arange(len(y)), y, 1.0, (255, 0, 0), ctx)
    ink, (lo, hi), slot = np.asarray(lay)[..., 3] > 0, chart_kit.y_range(y, True), 600 / len(y)
    for i, v in enumerate(y):
        rows = np.flatnonzero(ink[:, int((i + 0.5) * slot)])
        read = lambda row: lo + (380 - row) / 360 * (hi - lo)
        far = read(rows[0] if v > 0 else rows[-1])
        assert abs(far - v) < (hi - lo) * 0.01


def test_excel_csv_with_bom_loads(tmp_path):
    (tmp_path / "a.csv").write_text("\ufeffequity,d\n1,a\n2,b\n", encoding="utf-8")
    assert load_series({"file": "a.csv", "y": "equity"}, tmp_path)[1].tolist() == [1, 2]


def test_unknown_x_column_is_an_error(tmp_path):
    (tmp_path / "a.csv").write_text("d,equity\na,1\nb,2\n")
    with pytest.raises(ChartDataError, match="nope"):
        load_series({"file": "a.csv", "x": "nope", "y": "equity"}, tmp_path)
    assert chart_kit.load_labels({"file": "a.csv", "x": "d", "y": "equity"}, tmp_path) == ["a", "b"]


def test_drawdown_of_cumulative_profit_explains_what_it_needs():
    with pytest.raises(ChartDataError, match="above 0"):
        drawdown(np.array([0.0, 5.0, 3.0]))


def test_badge_text_is_visible_to_overlap_lint():               # review I3
    from codecraft import lint
    lay = draw.layer(CTX)
    boxes = [draw.badge(lay, (100, 100), "Overfitting", CTX, "risk", box_id="a"),
             draw.badge(lay, (140, 110), "Slippage", CTX, "warn", box_id="b")]
    assert [p.field for p in lint.check(boxes, CTX, "s01")] == ["overlap"]
