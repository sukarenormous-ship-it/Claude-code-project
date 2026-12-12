"""สำรวจโมเดลตะกร้า/co-movement: สินทรัพย์, ผู้ถือ, ความแออัด, (co-movement) ราคาเทียบโมเดล"""
from __future__ import annotations

import pandas as pd
import streamlit as st

from core import analyze, train
from core.corpus import add_weights
from views import charts
from views.common import (asset_table, crowding, display_options, download, holder_projection, holder_table,
                          holdings_market, holdings_stamp, kind_of, load_holdings, model, opt, pick_model, store,
                          training_table)

st.title("สำรวจ")
meta = pick_model()
name, stamp, market = meta["name"], meta["saved_at"], holdings_market(meta)
is_co = kind_of(meta) == "comovement"
kv = model(name, stamp)
if not is_co:
    df = load_holdings(market)
disp = display_options()
assets = asset_table(meta, disp)
by_asset = assets.set_index("asset")
lab = by_asset["label"].to_dict()
has_sector = assets["sector"].notna().any()

count_label = "วันที่ติดตะกร้า" if is_co else "ผู้ถือ"
COLOR_BY = {"focus": "เน้นตัวที่เลือก", "cluster": "กลุ่มของโมเดล", "sector": "sector (ตารางที่อัปโหลด)",
            "holders": f"จำนวน{count_label}"}
color_opts = [c for c in COLOR_BY if c != "sector" or has_sector]
PROG = lambda title, fmt="%.2f": st.column_config.ProgressColumn(title, min_value=0, max_value=1, format=fmt)  # noqa

names = ["สินทรัพย์", "ผู้ถือ", "ความแออัด"] if not is_co else ["สินทรัพย์", "ราคาเทียบโมเดล"]
tabs = dict(zip(names, st.tabs(names)))

# ---------------------------------------------------------------- สินทรัพย์
with tabs["สินทรัพย์"]:
    c1, c2, c3 = st.columns([3, 1, 2])
    order = assets.sort_values("holders", ascending=False)["asset"].tolist()
    pick = c1.selectbox("สินทรัพย์", order, format_func=lambda a: f"{lab[a]} · {a}" if lab[a] != a else a,
                        key="asset_pick")
    n = c2.number_input("จำนวนเพื่อนบ้าน", 5, 50, 15)
    color_by = c3.selectbox("ลงสีแผนที่ตาม", color_opts, format_func=COLOR_BY.get)
    nb = analyze.neighbors(kv, pick, n).merge(assets[["asset", "label", "holders", "cluster", "sector"]],
                                              on="asset")
    left, right = st.columns([2, 3])
    with left:
        st.markdown(f"**อยู่ใกล้ {lab[pick]} มากที่สุด**")
        cols = ["label", "asset", "similarity", "holders", "cluster"] + (["sector"] if has_sector else [])
        st.dataframe(nb[cols], hide_index=True, height=470,
                     column_config={"label": st.column_config.TextColumn("ชื่อ", width="small"),   # ชื่อยาวดันคอลัมน์อื่นตกขอบ
                                    "asset": st.column_config.TextColumn("รหัส", width="small"),
                                    "holders": count_label, "cluster": "กลุ่ม", "similarity": PROG("ความใกล้ (cosine)")})
        download(nb[cols], f"neighbors_{pick}.csv")
    with right:
        hide = st.slider("ซ่อนจุดที่ติดตะกร้าน้อยกว่า (วัน)" if is_co else "ซ่อนจุดที่ผู้ถือน้อยกว่า",
                         0, int(max(assets["holders"].max(), 1)), 0,
                         help="ลดจุดรกบนแผนที่ (ตัวที่เลือกและเพื่อนบ้านแสดงเสมอ)")
        t = assets[(assets["holders"] >= hide) | assets["asset"].isin(nb["asset"]) | (assets["asset"] == pick)]
        t = t.assign(**{count_label: t["holders"], "กลุ่ม": t["cluster"]})
        col = {"cluster": "กลุ่ม", "holders": count_label}.get(color_by, color_by)
        st.plotly_chart(charts.point_map(t, color_by=col, focus=nb["asset"].tolist(), selected=pick,
                                         hover=[count_label, "กลุ่ม"], title="แผนที่สินทรัพย์ (ย่อเหลือ 2 มิติ)",
                                         height=470), key="asset_map")
        st.caption("จุดใกล้กัน = มักอยู่ในตะกร้าเดียวกัน · ตำแหน่งบนแผนที่เป็นการย่อมิติ "
                   "ระยะที่เชื่อได้คือค่า cosine ในตาราง · คลิกคำอธิบายสีเพื่อซ่อน/แสดงกลุ่ม")

    g1, g2 = st.columns(2)
    vecs = kv.vectors[[kv.key_to_index[a] for a in nb["asset"]]]
    group = (by_asset["sector"] if color_by == "sector" else by_asset["cluster"]).to_dict()
    g1.plotly_chart(charts.ego_network(pick, nb.rename(columns={"asset": "key"}), vecs, lab, group=group,
                                       title="เครือข่ายเพื่อนบ้าน (ใกล้กลาง = คล้ายมาก, เส้น = คล้ายกันเอง)"),
                    key="ego")
    keys = [pick] + nb["asset"].tolist()[:24]
    g2.plotly_chart(charts.similarity_heatmap(keys, kv.vectors[[kv.key_to_index[a] for a in keys]], lab,
                                              title="ความคล้ายระหว่างกัน (เรียงให้กลุ่มเป็นบล็อก)"), key="heat")

    stab = store().load_extra(name, "stability")
    runs = int(opt(meta, "runs", 1))
    if stab is not None and runs > 1:
        st.markdown("**ความเสถียรของเพื่อนบ้าน**")
        s = stab[stab["asset"] == pick].sort_values(["hits", "mean_similarity"], ascending=False).head(int(n))
        s = s.assign(label=s["neighbor"].map(lab).fillna(s["neighbor"]))
        full = (stab.groupby("asset")["hits"].apply(lambda h: (h == runs).mean())).mean()
        st.caption(f"ฝึก {runs} รอบด้วย seed ต่างกัน · แท่งเข้ม = ติดเพื่อนบ้าน top-{analyze.stability_k(len(kv))} "
                   "ทุกรอบ · "
                   f"ทั้งโมเดล {full:.0%} ของคู่เพื่อนบ้านติดทุกรอบ")
        st.plotly_chart(charts.stability_bar(s, runs), key="stab")
    else:
        st.caption("ฝึกซ้ำหลายรอบ (ตัวเลือก \"ฝึกซ้ำกี่รอบ\" > 1) เพื่อดูว่าเพื่อนบ้านตัวไหนเชื่อได้")

    with st.expander("สมาชิกของแต่ละกลุ่ม"):
        gs = sorted(assets["cluster"].unique())
        g = st.selectbox("กลุ่ม", gs, index=gs.index(by_asset.at[pick, "cluster"]))
        members = assets[assets["cluster"] == g].sort_values("holders", ascending=False)
        st.dataframe(members[["label", "asset", "holders"] + (["sector"] if has_sector else [])], hide_index=True,
                     column_config={"label": "ชื่อ", "asset": "รหัส", "holders": count_label})
        download(assets.drop(columns=["x", "y"]), f"clusters_{name}.csv", "ดาวน์โหลดทุกกลุ่ม (CSV)")
        if has_sector:
            from sklearn.metrics import adjusted_rand_score

            known = assets.dropna(subset=["sector"])
            st.metric("ความตรงกันของกลุ่มกับ sector (Adjusted Rand Index)",
                      f"{adjusted_rand_score(known['sector'], known['cluster']):.2f}",
                      help="1 = กลุ่มของโมเดลตรงกับ sector ทุกตัว · 0 = ไม่ดีกว่าการสุ่ม "
                           "(กลุ่มที่ไม่ตรง sector ไม่ได้แปลว่าผิด อาจเป็นธีมที่ข้าม sector)")
            st.dataframe(pd.crosstab(known["sector"], known["cluster"]))

# ---------------------------------------------------------------- ผู้ถือ
if "ผู้ถือ" in tabs:
    with tabs["ผู้ถือ"]:
        idx, mat = holder_table(meta)
        if idx.empty:
            st.info("ไม่มีพอร์ตใดที่โมเดลรู้จักสินทรัพย์")
        else:
            c1, c2 = st.columns([3, 1])
            holders = sorted(idx["holder"].unique())
            h = c1.selectbox("ผู้ถือ", holders, key="holder_pick")
            hp = sorted(idx.loc[idx["holder"] == h, "period"])
            p = c2.selectbox("งวด", hp, index=len(hp) - 1, key="holder_period")
            row = idx[(idx["holder"] == h) & (idx["period"] == p)].index[0]
            cov = idx.at[row, "coverage"]
            m1, m2 = st.columns(2)
            m1.metric("จำนวนสินทรัพย์ที่ถือ", f"{idx.at[row, 'n_assets']:,}")
            m2.metric("สัดส่วนพอร์ตที่โมเดลรู้จัก", f"{cov:.0%}")
            if opt(meta, "equity_only", False) and "asset_class" in df:
                st.caption("จำนวนสินทรัพย์ สัดส่วนที่โมเดลรู้จัก และเวกเตอร์พอร์ตคิดหลังกรองหุ้นสามัญตามตัวเลือกตอนฝึก")
            if cov < 0.5:
                st.warning("โมเดลรู้จักไม่ถึงครึ่งของพอร์ตนี้ ตำแหน่งที่ได้จึงสะท้อนเพียงบางส่วนของพอร์ต")

            same = idx[idx["period"] == p]
            near = analyze.nearest_rows(mat[same.index], mat[row], 21)
            near = near.assign(holder=same["holder"].to_numpy()[near["row"]],
                               n_assets=same["n_assets"].to_numpy()[near["row"]])
            near = near[near["holder"] != h].head(20)

            xy = holder_projection(meta, disp)
            ht = idx.assign(x=xy[:, 0], y=xy[:, 1], key=idx["holder"] + " · " + idx["period"], name=idx["holder"])
            ht = ht.assign(**{"งวด": ht["period"], "สินทรัพย์": ht["n_assets"]})
            left, right = st.columns([3, 2])
            with left:
                show = ht[ht["period"] == p]
                fig = charts.point_map(show, focus=(near["holder"] + " · " + p).tolist(), selected=f"{h} · {p}",
                                       key="key", name="name", hover=["งวด", "สินทรัพย์"],
                                       title=f"แผนที่พอร์ต งวด {p} (ส้ม = ที่เลือก, น้ำเงิน = คล้ายที่สุด 20 ราย)")
                path = ht[ht["holder"] == h].sort_values("period")
                st.plotly_chart(charts.trajectory(fig, path), key="holder_map")
                if len(path) > 1:
                    st.caption("เส้นส้ม = ตำแหน่งของพอร์ตนี้ในแต่ละงวด (ทุกงวดย่อมิติพร้อมกันจึงเทียบกันได้)")
            with right:
                st.markdown("**พอร์ตที่คล้ายที่สุด (งวดเดียวกัน)**")
                st.dataframe(near[["holder", "similarity", "n_assets"]], hide_index=True, height=440,
                             column_config={"holder": "ผู้ถือ", "n_assets": "จำนวนสินทรัพย์",
                                            "similarity": PROG("ความใกล้ (cosine)", "%.3f")})
                download(near[["holder", "similarity", "n_assets"]], f"similar_{h}_{p}.csv")

            left, right = st.columns(2)
            mine = add_weights(df[(df["holder"] == h) & (df["period"] == p)]).sort_values("weight", ascending=False)
            mine["cluster"] = mine["asset"].map(by_asset["cluster"])
            with left:
                st.markdown("**ถืออะไร**")
                st.dataframe(mine[["label", "asset", "weight", "cluster"]].head(100), hide_index=True, height=380,
                             column_config={"label": "ชื่อ", "asset": "รหัส", "cluster": "กลุ่ม",
                                            "weight": st.column_config.NumberColumn("น้ำหนัก", format="percent")})
                download(mine[["label", "asset", "value", "weight", "cluster"]], f"holdings_{h}_{p}.csv")
            with right:
                by = st.radio("แบ่งตาม", ["cluster", "sector"] if has_sector else ["cluster"], horizontal=True,
                              format_func={"cluster": "กลุ่มของโมเดล", "sector": "sector"}.get, key="expo_by")
                allp = add_weights(df[df["holder"] == h])
                allp["group"] = allp["asset"].map(by_asset[by])
                allp["group"] = allp["group"].map(lambda g: f"กลุ่ม {int(g)}" if by == "cluster" and pd.notna(g)
                                                  else g).fillna("โมเดลไม่รู้จัก")
                ex = allp.groupby(["period", "group"])["weight"].sum().reset_index()
                st.plotly_chart(charts.exposure_area(ex, title="สัดส่วนพอร์ตตามกลุ่ม ข้ามงวด"), key="expo")

# ---------------------------------------------------------------- ความแออัด
if "ความแออัด" in tabs:
    with tabs["ความแออัด"]:
        periods = sorted(df["period"].unique())
        p = st.selectbox("งวด", periods, index=len(periods) - 1, key="crowd_period")
        c = crowding(market, holdings_stamp(market), p)
        st.plotly_chart(charts.crowding_scatter(c, highlight=[st.session_state.get("asset_pick")],
                                                title="ผู้ถือมาก + น้ำหนักสูง = แออัด (ขนาดจุด = มูลค่ารวม)"),
                        key="crowd")
        if periods.index(p) > 0:
            prev = periods[periods.index(p) - 1]
            c0 = crowding(market, holdings_stamp(market), prev)
            ch = c[["asset", "label", "holders"]].merge(c0[["asset", "holders"]], on="asset", how="outer",
                                                        suffixes=("", "_prev"))
            ch["label"] = ch["label"].fillna(ch["asset"])
            ch = ch.fillna({"holders": 0, "holders_prev": 0})
            ch["diff"] = ch["holders"] - ch["holders_prev"]
            st.plotly_chart(charts.change_bars(ch, "diff", 20, fmt="+,d",
                                               title=f"จำนวนผู้ถือที่เปลี่ยนมากที่สุด {prev} → {p} "
                                                     "(น้ำเงิน = เพิ่ม, ส้ม = ลด)"), key="crowd_change")
        st.dataframe(c, hide_index=True,
                     column_config={"label": "ชื่อ", "asset": "รหัส", "holders": "ผู้ถือ",
                                    "value": st.column_config.NumberColumn("มูลค่ารวม", format="compact"),
                                    "mean_weight": st.column_config.NumberColumn("น้ำหนักเฉลี่ยในพอร์ต",
                                                                                 format="percent"),
                                    "holder_hhi": st.column_config.NumberColumn(
                                        "การกระจุกของผู้ถือ (HHI)", format="%.3f",
                                        help="ใกล้ 1 = มูลค่าเกือบทั้งหมดอยู่กับผู้ถือรายเดียว")})
        download(c, f"crowding_{market}_{p}.csv")

# ---------------------------------------------------------------- co-movement
if "ราคาเทียบโมเดล" in tabs:
    with tabs["ราคาเทียบโมเดล"]:
        @st.cache_data(show_spinner="กำลังคำนวณ correlation…", max_entries=2)
        def _corr(name: str, saved_at: str, price_market: str, pstamp: int | None, options: dict):
            prices = training_table(name, "prices") if pstamp is None else store().load_prices(price_market)
            ret = train.model_returns(prices, options)
            return analyze.corr_vs_similarity(ret, model(name, saved_at))

        pm = meta.get("price_market", meta["market"])
        snapshot = meta.get("training_snapshot", False)
        if not snapshot and pm not in store().price_markets():
            st.warning(f"ไม่พบคลังราคา {pm} ที่ใช้ฝึกโมเดลนี้")
        else:
            t, rho = _corr(name, stamp, pm, None if snapshot else store().stamp("prices", pm), meta.get("options", meta))
            if t.empty:
                st.info("สินทรัพย์ร่วมกันไม่พอจะคำนวณ")
            else:
                st.metric("Spearman ระหว่าง correlation กับ cosine", f"{rho:.2f}",
                          help="ใกล้ 1 = โมเดลเรียงลำดับคู่ที่เคลื่อนไหวร่วมกันได้ตรงกับ correlation ตรง ๆ")
                st.caption("correlation คิดจากผลตอบแทนส่วนเกินตลาดแบบเดียวกับที่ใช้สร้างตะกร้า "
                           "(ตัวเลือก demean / beta / vol ของโมเดล) · คู่ที่อยู่สูงกว่าแนวโน้ม = โมเดลเห็นว่าคล้ายกว่า "
                           "ที่ correlation บอก (มักเป็นคู่ที่ขยับแรงพร้อมกันในวันสุดขั้ว)")
                t = t.assign(a=t["a"].map(lab).fillna(t["a"]), b=t["b"].map(lab).fillna(t["b"]))
                st.plotly_chart(charts.corr_vs_similarity(t), key="cvs")
                # สองค่าอยู่คนละสเกล เทียบด้วยอันดับ (percentile) แทนการลบกันตรง ๆ
                t["gap"] = t["similarity"].rank(pct=True) - t["corr"].rank(pct=True)
                st.markdown("**คู่ที่โมเดลเห็นว่าใกล้กว่าที่ correlation บอกมากที่สุด**")
                st.dataframe(t.sort_values("gap", ascending=False).head(50), hide_index=True,
                             column_config={"a": "สินทรัพย์ ก", "b": "สินทรัพย์ ข", "corr": "correlation",
                                            "similarity": "cosine", "n_obs": "วันร่วม",
                                            "gap": st.column_config.NumberColumn(
                                                "อันดับ cosine − อันดับ corr", format="%.2f",
                                                help="ต่างของ percentile: +0.5 = cosine อยู่สูงกว่าอันดับของ "
                                                     "correlation ครึ่งหนึ่งของทุกคู่")})
                download(t, f"corr_vs_similarity_{name}.csv")
        st.caption("ใช้ตะกร้า UP/DOWN และราคาที่บันทึกไว้กับโมเดลตอนฝึก" if snapshot else
                   f"ใช้ตะกร้า UP/DOWN จากคลัง {market} และราคาปัจจุบันจากคลัง {pm}")
