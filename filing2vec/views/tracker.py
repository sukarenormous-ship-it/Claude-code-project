"""กองทุนของฉัน (หน้าแรก): กองทุนที่ติดตามซื้อขายอะไรในไตรมาสล่าสุด  ไม่ต้องฝึกโมเดล"""
import pandas as pd
import streamlit as st

from core import tracker as tk
from views import charts
from views.common import download, holdings_stamp, load_holdings, market_name, store

CHECKED_WITH_REAL_FILES = False      # เปลี่ยนเมื่อผลตรวจไฟล์จริงของ SEC ผ่าน (core/ingest/check_13f.py)

s = store()
st.title("กองทุนของฉัน")


@st.cache_data(show_spinner="กำลังเทียบสองไตรมาส…", max_entries=2)
def compared(market: str, stamp: int, previous: str, latest: str):
    pair = tk.compare(load_holdings(market), previous, latest)
    return pair, tk.crowding_change(pair)


@st.cache_data(show_spinner="กำลังเปิดคลัง…", max_entries=2)
def overview(market: str, stamp: int):
    df = load_holdings(market)
    ps = tk.periods(df)
    ids = df[["holder", "cik"]].drop_duplicates("holder") if "cik" in df else df[["holder"]].drop_duplicates().assign(cik="")
    has_shares = "shares" in df and bool(df["shares"].notna().any())
    return ps, tk.default_latest(df, ps) if ps else "", ids.fillna("").set_index("holder")["cik"].sort_index(), has_shares


def go_upload(label: str) -> None:
    st.page_link("views/upload.py", label=label, icon=":material/upload:")


markets = s.markets()
if not markets:
    st.info("ยังไม่มีข้อมูล เริ่มจากดึงรายงาน 13F จาก SEC ในหน้าอัปโหลด (กรอกชื่อกับอีเมล แล้วกดปุ่มเดียว)")
    go_upload("ไปหน้าอัปโหลด")
    st.stop()

first = markets.index("us_13f") if "us_13f" in markets else 0
market = st.sidebar.selectbox("คลัง", markets, index=first, format_func=market_name) if len(markets) > 1 else markets[0]
stamp = holdings_stamp(market)
periods, default, ids, has_shares = overview(market, stamp)
if len(periods) < 2:
    st.info(f"คลัง {market_name(market)} มีข้อมูลงวดเดียว ต้องมีอย่างน้อย 2 งวดจึงเห็นการซื้อขาย")
    go_upload("ดึงเพิ่มจากหน้าอัปโหลด")
    st.stop()
if not has_shares:
    st.warning("คลังนี้ไม่มีจำนวนหุ้น (นำเข้าก่อนแอปรุ่นนี้ หรือไฟล์ต้นทางไม่มี) จึงบอกไม่ได้ว่ากองทุนซื้อหรือขาย "
               "กรุณานำเข้าไฟล์ 13F เดิมอีกครั้ง ข้อมูลใหม่จะแทนที่ของเดิม")
    go_upload("ไปหน้าอัปโหลด")
    st.stop()

if market == "demo":
    st.warning("กำลังดูข้อมูลสังเคราะห์ ไม่ใช่กองทุนจริง")
elif not CHECKED_WITH_REAL_FILES:
    st.warning("หน้านี้ยังไม่ได้ตรวจกับไฟล์ SEC จริง เทียบกับรายงานต้นฉบับก่อนใช้ตัดสินใจ")

# ---------------------------------------------------------------- รายการติดตาม
saved_all = s.load_settings().get("watchlist", {})
saved = saved_all.get(market, [])
by_cik = {c: h for h, c in ids.items() if c}
found = [by_cik.get(w.get("cik")) or (w["name"] if w["name"] in ids.index else None) for w in saved]   # CIK ก่อนชื่อ
missing = [w for w, f in zip(saved, found) if f is None]
current = list(dict.fromkeys(f for f in found if f))
c1, c2 = st.columns([4, 1])
funds = c1.multiselect(f"กองทุนที่ติดตาม (ค้นจาก {len(ids):,} รายด้วยการพิมพ์ชื่อ)", ids.index.tolist(), default=current,
                       key=f"watch_{market}", placeholder="พิมพ์ชื่อผู้จัดการกองทุน เช่น BERKSHIRE")
later = periods[1:]
latest = c2.selectbox("งวด", later[::-1], index=later[::-1].index(default) if default in later else 0)
previous = periods[periods.index(latest) - 1]
if funds != current:
    s.save_setting("watchlist", {**saved_all, market: [{"cik": ids[f], "name": f} for f in funds] + missing})
if missing:
    st.caption("ไม่พบในคลังนี้: " + ", ".join(w["name"] for w in missing))

months = (pd.Timestamp(latest) - pd.Timestamp(previous)).days / 30.4 if latest[:4].isdigit() else 3
gap = f" · **ระหว่างสองงวดนี้มีงวดที่ขาดไป ({months:.0f} เดือน)**" if months > 4 else ""
st.caption(f"เทียบ {previous} กับ {latest}{gap} · ตัดสินซื้อขายจากจำนวนหุ้น ไม่ใช่มูลค่า · "
           "13F ยื่นช้าได้ถึง 45 วันหลังสิ้นไตรมาส เห็นเฉพาะฝั่งซื้อของหลักทรัพย์ที่ต้องรายงาน ไม่เห็นการขายชอร์ต เงินสด หรือหุ้นนอกสหรัฐฯ "
           "และไม่รวม option")

pair, crowd = compared(market, stamp, previous, latest)
df = load_holdings(market)
if pair.known < 0.5:
    st.warning(f"รู้จำนวนหุ้นเพียง {pair.known:.0%} ของรายการที่ถือทั้งสองงวด ที่เหลือแสดงว่า \"{tk.UNKNOWN}\" "
               "นำเข้าไฟล์ของทั้งสองงวดอีกครั้งเพื่อให้ครบ")

pct = lambda label, **k: st.column_config.NumberColumn(label, format="percent", **k)  # noqa: E731
num = lambda label, **k: st.column_config.NumberColumn(label, format="localized", **k)  # noqa: E731
TRADE_HELP = "จำนวนหุ้นที่เปลี่ยน × ราคาสิ้นงวด เทียบกับขนาดพอร์ต เป็นค่าประมาณ เพราะไม่รู้ราคาที่ซื้อขายจริง"


def tables(names: list[str]) -> None:
    summ = tk.summary(df, pair, names)
    st.dataframe(summ, hide_index=True, column_config={
        "กองทุน": st.column_config.TextColumn(width="medium"),
        "มูลค่า": st.column_config.NumberColumn("มูลค่า ($)", format="compact"), "จำนวนหุ้นที่ถือ": num("ถือ (ตัว)"),
        "ซื้อรวม": pct("ซื้อ %", help=TRADE_HELP), "ขายรวม": pct("ขาย %", help=TRADE_HELP)})
    late = summ.loc[summ["สถานะ"] == tk.NO_LATEST, "กองทุน"].tolist()
    if late:
        st.info(f"ยังไม่มีรายงานงวด {latest}: {', '.join(late)} — ไม่ได้แปลว่าขาย")


def fund_tab(names: list[str]) -> None:
    fund = st.selectbox("กองทุน", names, key="fund_changes")
    c = tk.changes(pair, fund)
    if c.empty:
        st.info("กองทุนนี้ไม่มีรายงานครบทั้งสองงวด จึงเทียบไม่ได้")
        return
    moved = c[c["trade"].abs() > 0]
    if moved.empty:
        st.info("ไม่มีการซื้อขายในไตรมาสนี้")
    else:
        st.plotly_chart(charts.change_bars(moved, "trade", 15, title="ซื้อขายก้อนใหญ่สุดต่อขนาดพอร์ต (น้ำเงิน = ซื้อ · ส้ม = ขาย)"),
                        width="stretch")
    options = [x for x in (tk.NEW, tk.ADD, tk.CUT, tk.OUT, tk.SAME, tk.UNKNOWN) if (c["status"] == x).any()]
    show = st.pills("แสดง", options, selection_mode="multi", default=[x for x in options if x in tk.BUY + tk.SELL] or options)
    c = c[c["status"].isin(show or options)].drop(columns=["holder", "value_after"])
    st.dataframe(c, hide_index=True, column_order=["label", "status", "trade", "weight_before", "weight_after", "shares_before",
                                                   "shares_after", "note", "asset"], column_config={
        "label": st.column_config.TextColumn("หุ้น", width="medium"), "status": "การเปลี่ยนแปลง",
        "trade": pct("ซื้อขาย/พอร์ต", help=TRADE_HELP), "weight_before": pct("น้ำหนักก่อน"), "weight_after": pct("น้ำหนักหลัง"),
        "shares_before": num("หุ้นก่อน"), "shares_after": num("หุ้นหลัง"), "note": "หมายเหตุ", "asset": "CUSIP"})
    download(c, f"changes_{latest}.csv")


def together_tab(names: list[str]) -> None:
    if len(names) < 2:
        st.info("เลือกกองทุนอย่างน้อย 2 รายเพื่อดูหุ้นที่ซื้อหรือขายพร้อมกัน")
        return
    cut = st.slider("ไม่นับการซื้อขายที่เล็กกว่า (% ของพอร์ต)", 0.0, 2.0, 0.1, 0.1) / 100
    t = tk.together(pair, names, cut)
    for title, part, who in (("ซื้อพร้อมกัน", t[t["buyers"] >= 2].sort_values(["buyers", "trade"], ascending=False), "who_buys"),
                             ("ขายพร้อมกัน", t[t["sellers"] >= 2].sort_values(["sellers", "trade"], ascending=[False, True]), "who_sells")):
        st.markdown(f"**{title} (ตั้งแต่ 2 กองทุน): {len(part):,} หุ้น**")
        if len(part):
            st.dataframe(part.head(100), hide_index=True, column_order=["label", "buyers", "sellers", who, "note", "asset"], column_config={
                "label": st.column_config.TextColumn("หุ้น", width="medium"), "buyers": "ซื้อ (ราย)", "sellers": "ขาย (ราย)",
                who: st.column_config.TextColumn("กองทุน", width="large"), "note": "หมายเหตุ", "asset": "CUSIP"})


def crowd_tab(names: list[str]) -> None:
    held = pair.table[pair.table["holder"].isin(names) & pair.table["weight_after"].notna()]["asset"].unique()
    only = st.toggle("เฉพาะหุ้นที่กองทุนที่ติดตามถือ", value=bool(names), disabled=not names)
    c = crowd[crowd["asset"].isin(held)] if only and names else crowd
    st.caption("จำนวนกองทุนทั้งคลังที่ถือหุ้นแต่ละตัว นับเฉพาะรายที่ยื่นทั้งสองงวด การเปลี่ยนแปลงจึงไม่ได้มาจากการยื่นช้า")
    cfg = {"label": st.column_config.TextColumn("หุ้น", width=130), "before": num("ก่อน"), "after": num("หลัง"),
           "change": st.column_config.NumberColumn("เปลี่ยน", format="%+d"), "new": num("เข้าใหม่"), "out": num("ออก"),
           "asset": "CUSIP"}
    order = ["label", "before", "after", "change", "new", "out", "asset"]
    a, b = st.columns(2)
    a.markdown("**คนเข้ามากขึ้น**")
    a.dataframe(c[c["change"] > 0].head(50), hide_index=True, column_order=order, column_config=cfg)
    b.markdown("**คนออกมากขึ้น**")
    b.dataframe(c[c["change"] < 0].iloc[::-1].head(50), hide_index=True, column_order=order, column_config=cfg)
    download(c, f"crowding_{latest}.csv", key="dl_crowd")


def similar_tab(names: list[str]) -> None:
    fund = st.selectbox("กองทุน", names, key="fund_similar")
    t = tk.similar_funds(pair, fund)
    if t.empty:
        st.info(f"กองทุนนี้ยังไม่มีรายงานงวด {latest} หรือไม่มีใครถือหุ้นร่วม")
        return
    st.caption("ซ้อนทับ = ส่วนของพอร์ตที่ถือเหมือนกันทั้งหุ้นและน้ำหนัก (100% = พอร์ตเดียวกัน) คำนวณจากพอร์ตจริง ไม่ใช้โมเดล")
    st.dataframe(t, hide_index=True, column_order=["holder", "overlap", "shared", "holdings", "names"], column_config={
        "holder": st.column_config.TextColumn("กองทุน", width="medium"), "overlap": pct("ซ้อนทับ"), "shared": num("หุ้นที่ถือร่วม"),
        "holdings": num("ถือทั้งหมด"), "names": st.column_config.TextColumn("ถือร่วมก้อนใหญ่สุด", width="large")})


if not funds:
    st.info("พิมพ์ชื่อกองทุนที่อยากติดตามในช่องด้านบน แอปจะจำไว้ให้ ระหว่างนี้ดูภาพรวมทั้งตลาดด้านล่างได้")
    st.subheader("ความแออัดทั้งตลาด")
    crowd_tab([])
    st.stop()

tables(funds)
views = {"ซื้อขายรายกองทุน": fund_tab, "ซื้อขายพร้อมกัน": together_tab, "ความแออัด": crowd_tab, "กองทุนที่คล้ายกัน": similar_tab}
for tab, show in zip(st.tabs(list(views)), views.values()):
    with tab:
        show(funds)
