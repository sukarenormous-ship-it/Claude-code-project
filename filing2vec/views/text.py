"""สำรวจโมเดลข้อความ (10-K, 56-1): คำ, แนวคิด, เทียบปีต่อปี, บริษัทที่เขียนคล้ายกัน"""
import numpy as np
import pandas as pd
import streamlit as st

from core import analyze, text, train
from views import charts
from views.common import display_options, download, model, opt, pick_model, store

st.title("ข้อความ")
meta = pick_model(kinds=("text",))
name, stamp, market = meta["name"], meta["saved_at"], meta["market"]
kv = model(name, stamp)
disp = display_options()
if meta.get("warning"):
    st.warning(meta["warning"])
if market not in store().doc_markets():
    st.warning(f"ไม่พบคลังเอกสาร {market} ที่ใช้ฝึกโมเดลนี้ — ดูได้เฉพาะแท็บคำ")
    docs = pd.DataFrame(columns=["market", "entity", "period", "section", "text"])
    dstamp = 0
else:
    dstamp = store().stamp("docs", market)


@st.cache_data(show_spinner=False, max_entries=2)
def _docs(market: str, stamp: int, name: str, saved_at: str) -> pd.DataFrame:
    """เอกสารชุดเดียวกับที่ใช้ฝึก (หัวข้อตามตัวเลือกของโมเดล) แต่รวมงวดที่อัปโหลดเพิ่มหลังฝึกด้วย"""
    return train.select_docs(store().load_docs(market), meta.get("options")).reset_index(drop=True)


@st.cache_data(show_spinner="กำลังคำนวณเวกเตอร์เอกสาร…", max_entries=2)
def _docvecs(market: str, stamp: int, name: str, saved_at: str):
    return text.doc_vectors(_docs(market, stamp, name, saved_at), model(name, saved_at),
                            weighting=opt(meta, "doc_weighting", "tfidf"))


@st.cache_data(show_spinner="กำลังคำนวณแผนที่คำ…", max_entries=4)
def _word_map(name: str, saved_at: str, n: int, method: str, nn: int, md: float):
    m = model(name, saved_at)
    xy = analyze.project_2d(m.vectors[:n], method=method, n_neighbors=nn, min_dist=md)
    clus = analyze.cluster(m.vectors[:n], disp["k"], method=disp["cluster"]) + 1
    return pd.DataFrame({"word": m.index_to_key[:n], "x": xy[:, 0], "y": xy[:, 1], "กลุ่ม": clus,
                         "ความถี่": [text._count(m, w) for w in m.index_to_key[:n]]})


@st.cache_data(show_spinner="กำลังเทียบรายงานปีต่อปีของทุกบริษัท…", max_entries=4)
def _yoy_all(market: str, stamp: int, name: str, saved_at: str, section: str) -> pd.DataFrame:
    d = _docs(market, stamp, name, saved_at)
    vecs = _docvecs(market, stamp, name, saved_at)
    ents = d.loc[d["section"] == section, "entity"].unique()
    out = [text.year_over_year(d, e, section, vectors=vecs).assign(entity=e) for e in ents]
    return pd.concat(out, ignore_index=True) if out else pd.DataFrame()


if dstamp:
    docs = _docs(market, dstamp, name, stamp)

tabs = st.tabs(["คำ", "แนวคิด", "เทียบปีต่อปี", "บริษัทที่เขียนคล้ายกัน"])

# ---------------------------------------------------------------- คำ
with tabs[0]:
    c1, c2 = st.columns([3, 1])
    typed = c1.text_input("คำ (ภาษาอังกฤษตัวเล็ก หรือภาษาไทย วลีใช้ _ เช่น supply_chain)", key="word")
    n = c2.number_input("จำนวนคำใกล้เคียง", 5, 50, 20)
    known, missing = text.known_words(kv, [typed]) if typed.strip() else ([], [])
    if typed.strip() and not known:
        st.info(f"โมเดลไม่รู้จัก \"{typed}\" — ลองคำอื่น หรือดูคำที่พบบ่อยด้านล่าง")
    word = known[0] if known else kv.index_to_key[0]
    if missing and known:
        st.caption(f"ไม่รู้จัก: {', '.join(missing)} · ใช้ \"{word}\"")
    nb = analyze.neighbors(kv, word, int(n))
    nb["count"] = [text._count(kv, w) for w in nb["asset"]]
    left, right = st.columns([2, 3])
    with left:
        st.markdown(f"**คำที่ใช้ในบริบทคล้าย \"{word}\"**")
        st.dataframe(nb, hide_index=True, height=480,
                     column_config={"asset": "คำ", "count": "ความถี่",
                                    "similarity": st.column_config.ProgressColumn("ความใกล้ (cosine)", min_value=0,
                                                                                  max_value=1, format="%.2f")})
        download(nb.rename(columns={"asset": "word"}), f"words_{word}.csv")
    with right:
        vecs = kv.vectors[[kv.key_to_index[w] for w in nb["asset"]]]
        lab = {w: w for w in [word] + nb["asset"].tolist()}
        st.plotly_chart(charts.ego_network(word, nb.rename(columns={"asset": "key"}), vecs, lab,
                                           title="เครือข่ายคำ (ใกล้กลาง = คล้ายมาก)", height=480), key="word_ego")
    with st.expander("แผนที่คำที่พบบ่อย"):
        top = st.slider("จำนวนคำ", 200, min(5000, len(kv)), min(1500, len(kv)), 100) if len(kv) > 200 else len(kv)
        wm = _word_map(name, stamp, int(top), disp["method"], disp["n_neighbors"], disp["min_dist"])
        wm = wm.assign(label=wm["word"])
        st.plotly_chart(charts.point_map(wm, color_by="focus", focus=nb["asset"].tolist(), selected=word,
                                         key="word", hover=["ความถี่", "กลุ่ม"], height=560), key="word_map")
        st.caption("น้ำเงิน = คำใกล้เคียง · ส้ม = คำที่เลือก (แสดงเมื่ออยู่ในกลุ่มคำที่พบบ่อยที่เลือกไว้)")

# ---------------------------------------------------------------- แนวคิด
with tabs[1]:
    st.caption("ใส่คำตั้งต้นของแนวคิด (เช่น tariff, supply_chain หรือ ภาษี, ห่วงโซ่อุปทาน) → โมเดลเสนอคำที่ใช้ในบริบท"
               "เดียวกัน → คัดคำที่ใช่ → นับสัดส่วนคำเหล่านี้ในรายงานแต่ละฉบับ (นับคำตรง ๆ ไม่ใช้โมเดล)")
    seeds = st.text_input("คำตั้งต้น (คั่นด้วย ,)", key="concept_seeds")
    words = [w.strip() for w in seeds.split(",") if w.strip()]
    if words:
        known, missing = text.known_words(kv, words)
        if missing:
            st.caption(f"โมเดลไม่รู้จัก: {', '.join(missing)}")
        ex = text.expand_concept(kv, words, 40) if known else pd.DataFrame(columns=["word", "similarity", "count"])
        ex.insert(0, "ใช้", ex.index < 15)
        st.markdown("**คำที่โมเดลเสนอ** — ติ๊กเฉพาะคำที่ตรงความหมาย (คำตรงข้ามมักอยู่ใกล้กันในโมเดลแบบนี้)")
        ed = st.data_editor(ex, hide_index=True, disabled=["word", "similarity", "count"], key="concept_edit",
                            column_config={"word": "คำ", "count": "ความถี่",
                                           "similarity": st.column_config.NumberColumn("ความใกล้", format="%.2f")})
        chosen = list(dict.fromkeys(known + ed.loc[ed["ใช้"], "word"].tolist()))
        st.caption(f"รายการคำที่ใช้นับ ({len(chosen)}): {', '.join(chosen[:40])}")
        if dstamp and chosen:
            expo = text.concept_exposure(docs, chosen)
            if expo.empty:
                st.info("ไม่มีเอกสาร")
            else:
                avg = expo.groupby("period")["share"].mean().reset_index().assign(series="ค่าเฉลี่ยทุกบริษัท")
                ents = sorted(expo["entity"].unique())
                top_ent = expo.groupby("entity")["share"].mean().sort_values(ascending=False).index[:3].tolist()
                pick = st.multiselect("บริษัทที่จะแสดง", ents, default=top_ent, key="concept_ents")
                lines = pd.concat([avg] + [expo[expo["entity"] == e][["period", "share"]].assign(series=e)
                                           for e in pick])
                st.plotly_chart(charts.lines(lines, "period", "share", series="series", fmt=".2%",
                                             y_title="สัดส่วนคำของแนวคิด",
                                             title="การพูดถึงแนวคิดนี้ข้ามงวด"), key="concept_lines")
                latest = expo["period"].max()
                st.markdown(f"**พูดถึงมากที่สุด งวด {latest}**")
                tbl = expo[expo["period"] == latest].sort_values("share", ascending=False)
                st.dataframe(tbl, hide_index=True,
                             column_config={"entity": "บริษัท", "period": "งวด", "n_tokens": "จำนวนคำ",
                                            "hits": "คำที่ตรง",
                                            "share": st.column_config.NumberColumn("สัดส่วน", format="percent")})
                download(expo, "concept_exposure.csv")

# ---------------------------------------------------------------- เทียบปีต่อปี
with tabs[2]:
    if not dstamp or docs.empty:
        st.info("ไม่มีเอกสาร")
    else:
        st.caption("รายงานที่เปลี่ยนจากปีก่อนมากผิดปกติ มักมีเรื่องใหม่ที่ควรอ่าน (แนวคิดจากงาน \"Lazy Prices\") · "
                   "cosine_tf / jaccard นับคำตรง ๆ ไม่ขึ้นกับโมเดล · cosine_embed ใช้โมเดล")
        c1, c2 = st.columns(2)
        secs = sorted(docs["section"].unique())
        sec = c1.selectbox("หัวข้อ", secs, index=secs.index("item1a") if "item1a" in secs else 0, key="yoy_sec")
        multi = docs[docs["section"] == sec].groupby("entity")["period"].nunique()
        multi = sorted(multi[multi >= 2].index)
        if not multi:
            st.info("ต้องมีรายงานอย่างน้อย 2 งวดของบริษัทเดียวกันในหัวข้อนี้")
        else:
            ent = c2.selectbox("บริษัท", multi, key="yoy_ent")
            allyoy = _yoy_all(market, dstamp, name, stamp, sec)
            mine = allyoy[allyoy["entity"] == ent]
            long = mine.melt(id_vars="to", value_vars=["cosine_tf", "jaccard", "cosine_embed"],
                             var_name="series", value_name="value").dropna()
            st.plotly_chart(charts.lines(long, "to", "value", series="series",
                                         y_title="ความคล้ายกับงวดก่อน (1 = ไม่เปลี่ยน)",
                                         title=f"{ent} · {sec}"), key="yoy_lines")
            last = allyoy[allyoy["to"] == mine["to"].max()]
            me = mine["cosine_tf"].iloc[-1]
            st.plotly_chart(charts.histogram(last["cosine_tf"].dropna(), marker=me, marker_label=ent[:20],
                                             x_title="cosine_tf กับงวดก่อน",
                                             title=f"ทุกบริษัท งวด {mine['to'].max()} (ซ้าย = เปลี่ยนมาก)"),
                            key="yoy_hist")
            st.markdown("**เปลี่ยนจากปีก่อนมากที่สุด**")
            st.dataframe(last.sort_values("cosine_tf")[["entity", "from", "to", "cosine_tf", "jaccard",
                                                        "cosine_embed", "n_tokens_to"]].head(50), hide_index=True,
                         column_config={"entity": "บริษัท", "from": "จาก", "to": "ถึง", "n_tokens_to": "จำนวนคำ"})
            download(allyoy, f"yoy_{sec}.csv")

# ---------------------------------------------------------------- บริษัทคล้ายกัน
with tabs[3]:
    if not dstamp or docs.empty:
        st.info("ไม่มีเอกสาร")
    else:
        idx, mat = _docvecs(market, dstamp, name, stamp)
        if idx.empty:
            st.info("โมเดลไม่รู้จักคำในเอกสารใดเลย")
        else:
            c1, c2, c3 = st.columns([2, 1, 1])
            secs = ["ทุกหัวข้อรวมกัน"] + sorted(idx["section"].unique())
            sec = c2.selectbox("หัวข้อ", secs, key="sim_sec")
            sub = idx if sec == secs[0] else idx[idx["section"] == sec]
            # เวกเตอร์ต่อ (บริษัท, งวด) = ค่าเฉลี่ยของหัวข้อ
            g = sub.groupby(["entity", "period"]).indices
            keys = list(g)
            m = np.vstack([mat[sub.index[list(v)]].mean(axis=0) for v in g.values()])
            ek = pd.DataFrame(keys, columns=["entity", "period"])
            ent = c1.selectbox("บริษัท", sorted(ek["entity"].unique()), key="sim_ent")
            ps = sorted(ek.loc[ek["entity"] == ent, "period"])
            p = c3.selectbox("งวด", ps, index=len(ps) - 1, key="sim_p")
            same = ek[ek["period"] == p]
            q = m[ek[(ek["entity"] == ent) & (ek["period"] == p)].index[0]]
            near = analyze.nearest_rows(m[same.index], q, 21)
            near["entity"] = same["entity"].to_numpy()[near["row"]]
            near = near[near["entity"] != ent].head(20)[["entity", "similarity"]]
            st.markdown(f"**บริษัทที่เขียน{'รายงาน' if sec == secs[0] else sec}คล้าย {ent} ที่สุด (งวด {p})**")
            st.dataframe(near, hide_index=True,
                         column_config={"entity": "บริษัท",
                                        "similarity": st.column_config.ProgressColumn(
                                            "ความใกล้ (cosine)", min_value=0, max_value=1, format="%.3f")})
            download(near, f"similar_docs_{ent}_{p}.csv")
            st.caption("ใช้หาคู่แข่งหรือบริษัทที่ทำธุรกิจคล้ายกันโดยไม่ต้องพึ่งการจัดหมวดอุตสาหกรรม "
                       "· เทียบเฉพาะรายงานงวดเดียวกัน")
