"""กราฟทั้งหมดของแอป — ฟังก์ชันรับ DataFrame/ndarray แล้วคืน plotly Figure

หลักการสี (ตามชุดสีที่ตรวจแล้วสำหรับผู้มองเห็นสีบกพร่อง)
- สีชุดหมวด 8 สีใช้ตามลำดับเสมอ กลุ่มที่ 9 ขึ้นไปเป็นสีเทา "อื่น ๆ"
- กราฟจุดที่มีหลายกลุ่ม ค่าเริ่มต้นคือไฮไลต์สิ่งที่สนใจและให้ที่เหลือเป็นสีเทา
- ค่าต่อเนื่องใช้สีเดียวไล่อ่อนไปเข้ม  ค่าบวก/ลบใช้สองขั้วโดยมีสีเทาตรงกลาง
"""
from __future__ import annotations

import numpy as np
import pandas as pd
import plotly.graph_objects as go

PALETTE = ["#257de0", "#f47230", "#00b894", "#f2a600", "#ee7fac", "#008a17", "#6a4ce2", "#ec4647"]
BLUE, ORANGE = PALETTE[0], PALETTE[1]
GREY, GREY_LIGHT = "#9c9c9c", "#d4d4d4"
SEQ = [[0, "#dbe9fa"], [1, "#0b4a94"]]                      # ค่าต่อเนื่อง: น้ำเงินอ่อน -> เข้ม
DIV = [[0, ORANGE], [0.5, "#e6e6e6"], [1, BLUE]]            # ลด (ส้ม) - คงที่ (เทา) - เพิ่ม (น้ำเงิน)
GRID = "rgba(128,128,128,0.15)"


def style(fig: go.Figure, height: int = 420, title: str | None = None) -> go.Figure:
    # มีหัวเรื่อง: หัวเรื่องชิดขอบบน คำอธิบายสีอยู่ใต้หัวเรื่อง (เผื่อสองแถว) ไม่ทับกัน
    shown = [t.showlegend for t in fig.data]
    legend_on = True in shown or sum(x is None for x in shown) > 1   # plotly ซ่อนคำอธิบายสีเมื่อมี trace เดียว
    top = (84 if legend_on else 48) if title else 20
    fig.update_layout(height=height + (top - 20), margin=dict(l=10, r=10, t=top, b=10),
                      plot_bgcolor="rgba(0,0,0,0)", paper_bgcolor="rgba(0,0,0,0)",
                      title=dict(text=title, font_size=15, yref="container", y=1, yanchor="top",
                                 pad=dict(t=10)) if title else None,
                      legend=dict(orientation="h", y=1.0, x=0, yanchor="bottom"),
                      hoverlabel=dict(font_size=13))
    fig.update_xaxes(gridcolor=GRID, zeroline=False)
    fig.update_yaxes(gridcolor=GRID, zeroline=False)
    return fig


def color_for(categories) -> dict:
    """หมวด -> สี ตามลำดับที่ส่งมา (เรียงตามความสำคัญก่อนส่ง) เกิน 8 หมวดเป็นสีเทา"""
    return {c: (PALETTE[i] if i < len(PALETTE) else GREY) for i, c in enumerate(categories)}


def _hide_axes(fig: go.Figure) -> go.Figure:
    fig.update_xaxes(showticklabels=False, showgrid=False)
    fig.update_yaxes(showticklabels=False, showgrid=False)
    return fig


def _unit(m: np.ndarray) -> np.ndarray:
    n = np.linalg.norm(m, axis=1, keepdims=True)
    return m / np.where(n == 0, 1, n)


# ---------------------------------------------------------------- แผนที่จุด
def point_map(t: pd.DataFrame, color_by: str = "focus", focus: list | None = None,
              selected: str | None = None, hover: list[str] | None = None,
              key: str = "asset", name: str = "label", title: str | None = None,
              height: int = 520) -> go.Figure:
    """แผนที่ 2 มิติของสินทรัพย์หรือกองทุน  t ต้องมีคอลัมน์ x, y, key, name

    color_by
      focus      ไฮไลต์ focus (เพื่อนบ้าน) และ selected ที่เหลือสีเทา
      <คอลัมน์หมวด> เช่น cluster / sector  แต่ละหมวดเป็นหนึ่ง trace คลิกคำอธิบายสีเพื่อซ่อน/แยกดูได้
      <คอลัมน์ตัวเลข> เช่น holders  ไล่สีเดียว
    """
    hover = hover or []
    cols = [name, key] + hover
    tmpl = "<b>%{customdata[0]}</b><br>%{customdata[1]}" + "".join(
        f"<br>{h}: %{{customdata[{i + 2}]}}" for i, h in enumerate(hover)) + "<extra></extra>"
    fig = go.Figure()

    def add(part, color, size, label, opacity=1.0, show=True):
        if part.empty:
            return
        fig.add_scattergl(x=part["x"], y=part["y"], mode="markers", name=label, showlegend=show,
                          marker=dict(color=color, size=size, opacity=opacity,
                                      line=dict(width=1, color="rgba(255,255,255,0.9)")),
                          customdata=part[cols].to_numpy(), hovertemplate=tmpl)

    focus = set(focus or [])
    is_sel = t[key] == selected if selected is not None else pd.Series(False, index=t.index)
    if color_by == "focus":
        is_f = t[key].isin(focus) & ~is_sel
        add(t[~is_f & ~is_sel], GREY_LIGHT, 6, "อื่น ๆ", 0.7)
        add(t[is_f], BLUE, 10, "ใกล้ตัวที่เลือก")
    elif color_by in t and pd.api.types.is_numeric_dtype(t[color_by]) and t[color_by].nunique() > 12:
        v = np.log1p(t[color_by].clip(lower=0))
        fig.add_scattergl(x=t["x"], y=t["y"], mode="markers", showlegend=False,
                          marker=dict(color=v, colorscale=SEQ, size=7, line=dict(width=0.5, color="white"),
                                      colorbar=dict(title=color_by, thickness=10,
                                                    tickvals=np.log1p([1, 10, 100, 1000, 10000]),
                                                    ticktext=["1", "10", "100", "1k", "10k"])),
                          customdata=t[cols].to_numpy(), hovertemplate=tmpl)
    elif color_by in t:
        order = t[color_by].value_counts().index.tolist()      # หมวดใหญ่ได้สีก่อน
        cmap = color_for(order)
        for c in order[:len(PALETTE)]:
            add(t[(t[color_by] == c) & ~is_sel], cmap[c], 7, f"{color_by} {c}")
        rest = t[~t[color_by].isin(order[:len(PALETTE)]) & ~is_sel]
        add(rest, GREY, 6, "อื่น ๆ", 0.7)
    if is_sel.any():
        add(t[is_sel], ORANGE, 16, "ตัวที่เลือก")
    return _hide_axes(style(fig, height, title))


def trajectory(fig: go.Figure, path: pd.DataFrame, label: str = "เส้นทางข้ามงวด") -> go.Figure:
    """ลากเส้นทางของกองทุนหนึ่งข้ามงวดบนแผนที่ path มีคอลัมน์ x, y, period เรียงตามเวลา"""
    if len(path) < 2:
        return fig
    fig.add_scatter(x=path["x"], y=path["y"], mode="lines+markers+text", name=label,
                    line=dict(color=ORANGE, width=2), marker=dict(size=9, color=ORANGE,
                                                                  symbol="arrow", angleref="previous"),
                    text=path["period"], textposition="top center", textfont=dict(size=11),
                    hovertemplate="%{text}<extra></extra>")
    return fig


# ---------------------------------------------------------------- เครือข่ายเพื่อนบ้าน
def ego_network(center: str, nb: pd.DataFrame, vectors: np.ndarray, label: dict,
                edge_min: float | None = None, group: dict | None = None,
                title: str | None = None, height: int = 520) -> go.Figure:
    """ตัวที่เลือกอยู่กลาง  เพื่อนบ้านวางรอบ ๆ ระยะจากกลาง = 1 - ความคล้าย
    มุมได้จากการย่อเวกเตอร์ของเพื่อนบ้านเหลือ 2 มิติ ทำให้เพื่อนบ้านที่คล้ายกันเองอยู่ทิศเดียวกัน
    เส้นเชื่อมเพื่อนบ้านคู่ที่ความคล้ายเกิน edge_min (ค่าเริ่มต้น = ค่ามัธยฐานของคู่ทั้งหมด)

    nb: คอลัมน์ key, similarity (เรียงจากมากไปน้อย)  vectors: เวกเตอร์ของ nb ตามลำดับเดียวกัน
    """
    n = len(nb)
    sim = nb["similarity"].to_numpy()
    u = _unit(vectors)
    if n >= 3:
        c = u - u.mean(axis=0)
        _, _, vt = np.linalg.svd(c, full_matrices=False)
        p = c @ vt[:2].T
        ang = np.arctan2(p[:, 1], p[:, 0])
    else:
        ang = np.linspace(0, 2 * np.pi, n, endpoint=False)
    # กระจายมุมให้ไม่ทับกันแต่รักษาลำดับ
    order = np.argsort(ang)
    ang[order] = np.linspace(-np.pi, np.pi, n, endpoint=False) + np.pi / max(n, 1)
    lo, hi = sim.min(), sim.max()
    r = 0.35 + 0.65 * (hi - sim) / (hi - lo if hi > lo else 1)
    x, y = r * np.cos(ang), r * np.sin(ang)

    pair = u @ u.T
    iu = np.triu_indices(n, 1)
    thr = float(np.median(pair[iu])) if edge_min is None and n > 1 else (edge_min or 1.0)
    fig = go.Figure()
    ex, ey = [], []
    for i, j in zip(*iu):
        if pair[i, j] >= thr:
            ex += [x[i], x[j], None]
            ey += [y[i], y[j], None]
    if ex:
        fig.add_scatter(x=ex, y=ey, mode="lines", line=dict(color=GREY_LIGHT, width=1),
                        hoverinfo="skip", name="คล้ายกันเอง", showlegend=True)
    sx, sy = [], []
    for i in range(n):
        sx += [0, x[i], None]
        sy += [0, y[i], None]
    fig.add_scatter(x=sx, y=sy, mode="lines", line=dict(color=BLUE, width=1.5), opacity=0.35,
                    hoverinfo="skip", showlegend=False)
    keys = nb["key"].tolist()
    names = [label.get(k, k) for k in keys]
    if group:
        cats = pd.Series([group.get(k) for k in keys]).value_counts().index.tolist()
        cmap = color_for(cats)
        colors = [cmap.get(group.get(k), GREY) for k in keys]
    else:
        colors = BLUE
    fig.add_scatter(x=x, y=y, mode="markers+text", text=[s if len(s) <= 20 else s[:19] + "…" for s in names],
                    textposition="top center", textfont=dict(size=11), showlegend=False,
                    marker=dict(size=8 + 14 * (sim - lo) / (hi - lo if hi > lo else 1), color=colors,
                                line=dict(width=2, color="white")),
                    customdata=np.stack([names, keys, sim], axis=1),
                    hovertemplate="<b>%{customdata[0]}</b><br>%{customdata[1]}<br>"
                                  "ความคล้าย %{customdata[2]:.3f}<extra></extra>")
    fig.add_scatter(x=[0], y=[0], mode="markers+text", text=[label.get(center, center) if len(label.get(center, center)) <= 24
                                          else label.get(center, center)[:23] + "…"],
                    textposition="bottom center", textfont=dict(size=13), showlegend=False,
                    marker=dict(size=22, color=ORANGE, line=dict(width=2, color="white")),
                    hovertemplate=f"<b>{label.get(center, center)}</b><extra></extra>")
    fig.update_yaxes(scaleanchor="x", scaleratio=1)
    return _hide_axes(style(fig, height, title))


# ---------------------------------------------------------------- heatmap ความคล้าย
def similarity_heatmap(keys: list, vectors: np.ndarray, label: dict,
                       title: str | None = None) -> go.Figure:
    """เรียงแถวด้วย hierarchical clustering ให้กลุ่มที่คล้ายกันเป็นบล็อก"""
    u = _unit(vectors)
    s = np.clip(u @ u.T, -1, 1)
    if len(keys) > 2:
        from scipy.cluster.hierarchy import leaves_list, linkage
        from scipy.spatial.distance import squareform

        d = np.clip(1 - s, 0, 2)
        np.fill_diagonal(d, 0)
        order = leaves_list(linkage(squareform(d, checks=False), "average"))
    else:
        order = np.arange(len(keys))
    names = [label.get(keys[i], keys[i])[:24] for i in order]
    z = s[np.ix_(order, order)]
    fig = go.Figure(go.Heatmap(z=z, x=names, y=names, colorscale=SEQ, zmin=max(0, float(z.min())), zmax=1,
                               colorbar=dict(title="cosine", thickness=10),
                               hovertemplate="%{y}<br>%{x}<br>ความคล้าย %{z:.3f}<extra></extra>"))
    fig.update_yaxes(autorange="reversed")
    fig.update_xaxes(tickangle=-45)
    return style(fig, max(380, 22 * len(keys) + 140), title)


# ---------------------------------------------------------------- ความเสถียร
def stability_bar(t: pd.DataFrame, runs: int, title: str | None = None) -> go.Figure:
    """t: คอลัมน์ label, hits (จำนวนรอบที่ติดเพื่อนบ้าน), mean_similarity  เรียงมากไปน้อย"""
    t = t.iloc[::-1]
    fig = go.Figure(go.Bar(x=t["hits"] / runs, y=t["label"].str[:28], orientation="h",
                           marker_color=[BLUE if h == runs else "#8fb8ec" for h in t["hits"]],
                           customdata=np.stack([t["hits"], t["mean_similarity"]], axis=1),
                           hovertemplate="%{y}<br>ติดเพื่อนบ้าน %{customdata[0]}/" + str(runs) +
                                         " รอบ · ความคล้ายเฉลี่ย %{customdata[1]:.3f}<extra></extra>"))
    fig.update_xaxes(tickformat=".0%", range=[0, 1.02])
    return style(fig, 80 + 24 * len(t), title)


# ---------------------------------------------------------------- พอร์ตตามกลุ่มข้ามงวด
def exposure_area(t: pd.DataFrame, title: str | None = None) -> go.Figure:
    """t: คอลัมน์ period, group, weight (ผลรวมต่องวด = 1)  พื้นที่ซ้อน 100%"""
    totals = t.groupby("group")["weight"].sum().sort_values(ascending=False)
    groups = totals.index.tolist()
    cmap = color_for(groups)
    keep = groups[:len(PALETTE) - 1] if len(groups) > len(PALETTE) else groups
    t = t.assign(group=t["group"].where(t["group"].isin(keep), "อื่น ๆ"))
    if "อื่น ๆ" in set(t["group"]):
        cmap["อื่น ๆ"] = GREY
        keep = keep + ["อื่น ๆ"]
    p = t.pivot_table(index="period", columns="group", values="weight", aggfunc="sum").fillna(0).sort_index()
    fig = go.Figure()
    for g in keep:
        if g in p:
            fig.add_scatter(x=p.index, y=p[g], name=f"{g}", stackgroup="one", mode="lines",
                            line=dict(width=0.5, color="white"), fillcolor=cmap[g],
                            hovertemplate=f"{g}<br>%{{x}}: %{{y:.1%}}<extra></extra>")
    fig.update_yaxes(tickformat=".0%", range=[0, 1])
    fig.update_xaxes(type="category")
    return style(fig, 360, title)


# ---------------------------------------------------------------- เปรียบเทียบสองพอร์ต
def weight_scatter(t: pd.DataFrame, name_a: str, name_b: str, title: str | None = None) -> go.Figure:
    """t: คอลัมน์ label, asset, weight_a, weight_b  จุดบนเส้นทแยง = ถือเท่ากัน"""
    both = (t["weight_a"] > 0) & (t["weight_b"] > 0)
    m = float(max(t["weight_a"].max(), t["weight_b"].max(), 1e-6)) * 1.05
    fig = go.Figure()
    fig.add_scatter(x=[0, m], y=[0, m], mode="lines", line=dict(color=GREY, dash="dot", width=1),
                    hoverinfo="skip", name="ถือเท่ากัน")
    for mask, color, lab in [(~both & (t["weight_a"] > 0), ORANGE, f"มีเฉพาะ {name_a[:20]}"),
                             (~both & (t["weight_b"] > 0), "#00b894", f"มีเฉพาะ {name_b[:20]}"),
                             (both, BLUE, "ถือทั้งคู่")]:
        p = t[mask]
        if p.empty:
            continue
        fig.add_scattergl(x=p["weight_a"], y=p["weight_b"], mode="markers", name=lab,
                          marker=dict(color=color, size=9, line=dict(width=1, color="white")),
                          customdata=p[["label", "asset"]].to_numpy(),
                          hovertemplate="<b>%{customdata[0]}</b> %{customdata[1]}<br>"
                                        "ก %{x:.2%} · ข %{y:.2%}<extra></extra>")
    fig.update_xaxes(title=f"น้ำหนักใน ก ({name_a[:30]})", tickformat=".0%", range=[0, m])
    fig.update_yaxes(title=f"น้ำหนักใน ข ({name_b[:30]})", tickformat=".0%", range=[0, m],
                     scaleanchor="x", scaleratio=1)
    return style(fig, 480, title)


def change_bars(t: pd.DataFrame, value: str = "diff", n: int = 20, fmt: str = "+.2%",
                title: str | None = None) -> go.Figure:
    """แท่งแนวนอนของค่าที่เปลี่ยนมากที่สุด n ตัว  บวก = น้ำเงิน  ลบ = ส้ม"""
    top = t.reindex(t[value].abs().sort_values(ascending=False).index).head(n).iloc[::-1]
    fig = go.Figure(go.Bar(x=top[value], y=top["label"].str[:28], orientation="h",
                           marker_color=[BLUE if v > 0 else ORANGE for v in top[value]],
                           hovertemplate="%{y}: %{x:" + fmt + "}<extra></extra>"))
    if "%" in fmt:
        fig.update_xaxes(tickformat=fmt.replace(".2", ".0"))
    return style(fig, 80 + 24 * len(top), title)


# ---------------------------------------------------------------- ความแออัด
def crowding_scatter(c: pd.DataFrame, highlight: list | None = None, title: str | None = None) -> go.Figure:
    """c: คอลัมน์ label, asset, holders, mean_weight, value  แกน x ลอการิทึม"""
    c = c[c["holders"] > 0]
    size = 6 + 26 * np.sqrt(c["value"] / max(float(c["value"].max()), 1e-12))
    hl = c["asset"].isin(highlight or [])
    fig = go.Figure()
    for mask, color, lab in [(~hl, BLUE, "สินทรัพย์"), (hl, ORANGE, "ที่เลือก")]:
        p = c[mask]
        if p.empty:
            continue
        fig.add_scattergl(x=p["holders"], y=p["mean_weight"], mode="markers", name=lab,
                          showlegend=bool(hl.any()),
                          marker=dict(size=size[mask], color=color, opacity=0.6 if color == BLUE else 1,
                                      line=dict(width=1, color="white")),
                          customdata=p[["label", "asset", "value"]].to_numpy(),
                          hovertemplate="<b>%{customdata[0]}</b> %{customdata[1]}<br>ผู้ถือ %{x:,}"
                                        "<br>น้ำหนักเฉลี่ย %{y:.2%}<br>มูลค่ารวม %{customdata[2]:,.0f}"
                                        "<extra></extra>")
    fig.update_xaxes(type="log", title="จำนวนผู้ถือ (สเกลลอการิทึม)")
    fig.update_yaxes(title="น้ำหนักเฉลี่ยในพอร์ตของผู้ถือ", tickformat=".1%")
    return style(fig, 460, title)


# ---------------------------------------------------------------- เส้นตามเวลา
def lines(t: pd.DataFrame, x: str, y: str, series: str | None = None, fmt: str = ".3f",
          y_title: str | None = None, ref: float | None = None, title: str | None = None,
          height: int = 340) -> go.Figure:
    """กราฟเส้น  series = คอลัมน์ที่แยกเส้น (เกิน 8 เส้นที่เหลือเป็นสีเทา)"""
    fig = go.Figure()
    groups = [(None, t)] if series is None else list(t.groupby(series, sort=False))
    cmap = color_for([g for g, _ in groups])
    for g, p in groups:
        p = p.sort_values(x)
        fig.add_scatter(x=p[x], y=p[y], mode="lines+markers", name=str(g) if g is not None else y,
                        showlegend=series is not None, line=dict(width=2, color=cmap[g]),
                        marker=dict(size=8), hovertemplate=f"{g if g is not None else ''} %{{x}}: "
                                                          f"%{{y:{fmt}}}<extra></extra>")
    if ref is not None:
        fig.add_hline(y=ref, line=dict(color=GREY, dash="dot", width=1))
    fig.update_xaxes(type="category")
    if "%" in fmt:
        fig.update_yaxes(tickformat=fmt)
    if y_title:
        fig.update_yaxes(title=y_title)
    return style(fig, height, title)


def histogram(values, marker: float | None = None, marker_label: str = "", x_title: str = "",
              title: str | None = None, nbins: int = 40) -> go.Figure:
    fig = go.Figure(go.Histogram(x=values, nbinsx=nbins, marker_color=BLUE,
                                 marker_line=dict(width=1, color="white"),
                                 hovertemplate="%{x}: %{y} รายการ<extra></extra>"))
    if marker is not None:
        fig.add_vline(x=marker, line=dict(color=ORANGE, width=2),
                      annotation_text=marker_label, annotation_position="top")
    fig.update_xaxes(title=x_title)
    fig.update_yaxes(title="จำนวน")
    return style(fig, 320, title)


def corr_vs_similarity(t: pd.DataFrame, title: str | None = None) -> go.Figure:
    """t: คอลัมน์ a, b, corr, similarity (หนึ่งแถวต่อคู่สินทรัพย์)"""
    fig = go.Figure(go.Scattergl(x=t["corr"], y=t["similarity"], mode="markers",
                                 marker=dict(size=5, color=BLUE, opacity=0.35),
                                 customdata=t[["a", "b"]].to_numpy(),
                                 hovertemplate="%{customdata[0]} — %{customdata[1]}<br>corr %{x:.2f}"
                                               " · cosine %{y:.2f}<extra></extra>"))
    fig.update_xaxes(title="correlation ของผลตอบแทน")
    fig.update_yaxes(title="ความคล้ายในโมเดล (cosine)")
    return style(fig, 420, title)
