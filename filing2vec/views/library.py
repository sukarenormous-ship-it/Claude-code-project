"""คลังข้อมูลและโมเดล: ดู/ลบข้อมูลในคลัง, ฝึกโมเดลด้วยชุดตัวเลือก, เทียบสองโมเดล"""
import pandas as pd
import streamlit as st

from core import analyze, train
from core.corpus import BENCHMARKS
from core.demo import demo_sectors, make_demo, make_demo_prices
from core.options import BASIC, DEFAULTS, KINDS, PRESETS, preset
from views import charts
from views.common import market_name, model, store

st.title("คลังข้อมูลและโมเดล")
s = store()

# ---------------------------------------------------------------- คลัง
st.subheader("ข้อมูลในคลัง")
st.caption("โมเดลตะกร้าและโมเดลราคาที่ฝึกใหม่เก็บสำเนาข้อมูลฝึกไว้กับโมเดล "
           "การลบคลังต้นทางจะไม่ลบสำเนา หากต้องการลบสำเนาให้ลบโมเดลด้วย")


def delete_ui(items: list, fmt, on_delete, key: str, what: str):
    if not items:
        return
    c1, c2, c3 = st.columns([3, 2, 1], vertical_alignment="bottom")
    pick = c1.selectbox(f"ลบ{what}", items, format_func=fmt, key=f"del_{key}", index=None, placeholder="เลือก…")
    sure = c2.checkbox("ยืนยันการลบ", key=f"del_{key}_ok")
    if c3.button("ลบ", key=f"del_{key}_btn", disabled=not (pick and sure)):
        on_delete(pick)
        st.session_state.pop(f"del_{key}_ok", None)
        st.rerun()


@st.cache_data(show_spinner=False, max_entries=4)
def _overview(kind: str, market: str, stamp: int) -> dict:
    if kind == "holdings":
        d = s.load_holdings(market)
        ps = sorted(d["period"].unique())
        return {"ผู้ถือ": d["holder"].nunique(), "งวด": len(ps), "ล่าสุด": ps[-1] if ps else "",
                "สินทรัพย์": d["asset"].nunique(), "แถว": len(d)}
    if kind == "docs":
        d = s.load_docs(market)
        return {"บริษัท": d["entity"].nunique(), "ฉบับ": d[["entity", "period"]].drop_duplicates().shape[0],
                "หัวข้อ": ", ".join(sorted(d["section"].unique())),
                "ตัวอักษร": int(d["text"].str.len().sum())}
    d = s.load_prices(market)
    return {"สินทรัพย์": d["asset"].nunique(), "วัน": d["date"].nunique(),
            "ตั้งแต่": str(d["date"].min())[:10], "ถึง": str(d["date"].max())[:10]}


def overview(kind: str, markets: list[str]):
    rows = [{"คลัง": market_name(m), "รหัส": m, **_overview(kind, m, s.stamp(kind, m))} for m in markets]
    st.dataframe(pd.DataFrame(rows), hide_index=True)


tabs = st.tabs(["ตะกร้าถือครอง", "เอกสาร", "ราคา", "ข้อมูลอ้างอิง", "ชุดตัวเลือกของฉัน"])
with tabs[0]:
    if s.markets():
        overview("holdings", s.markets())
        delete_ui(s.markets(), market_name, s.delete_market, "h", "คลังถือครอง")
    else:
        st.caption("ยังไม่มี — อัปโหลด 13F / CSV ตะกร้า ที่หน้า \"อัปโหลด\"")
with tabs[1]:
    if s.doc_markets():
        overview("docs", s.doc_markets())
        delete_ui(s.doc_markets(), market_name, s.delete_docs, "d", "คลังเอกสาร")
    else:
        st.caption("ยังไม่มี — อัปโหลด 10-K หรือ 56-1 ที่หน้า \"อัปโหลด\"")
with tabs[2]:
    if s.price_markets():
        overview("prices", s.price_markets())
        delete_ui(s.price_markets(), market_name, s.delete_prices, "p", "คลังราคา")
    else:
        st.caption("ยังไม่มี — อัปโหลด CSV ราคาปิดที่หน้า \"อัปโหลด\"")
with tabs[3]:
    sec = s.load_sectors()
    st.markdown(f"**ตาราง sector**: {len(sec):,} สินทรัพย์ · {sec['sector'].nunique()} กลุ่ม"
                if len(sec) else "**ตาราง sector**: ยังไม่มี (ใช้ลงสีแผนที่และเทียบกลุ่มของโมเดลกับ sector จริง)")
    if len(sec) and st.button("ล้างตาราง sector"):
        s.clear_sectors()
        st.rerun()
    st.markdown("**ดัชนีอ้างอิง** (ใช้เป็นฐานของ active tilt)")
    if s.benchmarks():
        st.dataframe(pd.DataFrame([{"ชื่อ": b, "สินทรัพย์": len(s.load_benchmark(b))} for b in s.benchmarks()]),
                     hide_index=True)
        delete_ui(s.benchmarks(), str, s.delete_benchmark, "b", "ดัชนี")
    else:
        st.caption("ยังไม่มี — อัปโหลด CSV คอลัมน์ asset, weight")
with tabs[4]:
    mine = s.load_presets()
    if mine:
        st.dataframe(pd.DataFrame([{"ชื่อ": k, "ชนิด": KINDS[v["kind"]], "ตัวเลือก": str(v["options"])}
                                   for k, v in mine.items()]), hide_index=True)
        delete_ui(list(mine), str, s.delete_preset, "pre", "ชุดตัวเลือก")
    else:
        st.caption("ยังไม่มี — บันทึกได้จากส่วนฝึกโมเดลด้านล่าง")

if st.button("สร้างข้อมูลตัวอย่างสังเคราะห์",
             help="กองทุนสมมติ 400 ราย × 2 งวด บนสินทรัพย์ 150 ตัว + ตาราง sector + ราคาปิดสังเคราะห์ 60 ตัว 500 วัน "
                  "ไม่ใช่ข้อมูลจริง"):
    demo = make_demo()
    s.add_holdings(demo)
    s.save_sectors(demo_sectors(demo))
    s.add_prices("demo_px", make_demo_prices())
    st.rerun()

# ---------------------------------------------------------------- ฝึก
st.divider()
st.subheader("ฝึกโมเดล")

SOURCES = {"basket": s.markets(), "comovement": s.price_markets(), "text": s.doc_markets()}
kinds = [k for k in KINDS if SOURCES[k]]
if not kinds:
    st.info("คลังยังว่าง — อัปโหลดไฟล์ที่หน้า \"อัปโหลด\" หรือกดสร้างข้อมูลตัวอย่างด้านบน")
    delete_ui([m["name"] for m in s.list_models()], str, s.delete_model, "m", "โมเดล")
    st.stop()

c1, c2 = st.columns(2)
kind = c1.radio("ชนิดโมเดล", kinds, format_func=KINDS.get, horizontal=True,
                help="ตะกร้าถือครอง = 13F/พอร์ตกองทุน/wallet · เคลื่อนไหวร่วม = สร้างตะกร้าจากวันที่ราคาขึ้น/ลงพร้อมกัน · "
                     "ข้อความ = 10-K/56-1")
market = c2.selectbox("คลังที่ใช้ฝึก", SOURCES[kind], format_func=market_name, key=f"src_{kind}")

if kind == "basket":
    source = s.load_holdings(market)
elif kind == "comovement":
    source = s.load_prices(market)
else:
    source = s.load_docs(market)

# ค่าของทุกช่องเก็บใน session_state คีย์ o_<kind>_<option>  การเลือกชุดตัวเลือกเขียนทับค่าเหล่านี้
user_presets = s.load_presets()
DEFAULT_NAME = "ค่าเริ่มต้น"
names = [DEFAULT_NAME] + [n for n, (k, _) in PRESETS.items() if k == kind] + [n for n, p in user_presets.items() if p["kind"] == kind]


def key(k: str) -> str:
    return f"o_{kind}_{k}"


def apply_preset():
    name = st.session_state.get(f"preset_{kind}")
    if name:
        opts = DEFAULTS[kind] if name == DEFAULT_NAME else preset(name, user_presets)[1]
        for k, v in opts.items():
            st.session_state[key(k)] = v


for k, v in DEFAULTS[kind].items():
    st.session_state.setdefault(key(k), v)

st.selectbox("ชุดตัวเลือก", names, key=f"preset_{kind}", index=None, placeholder="ปรับเอง (เลือกชุดเพื่อตั้งค่าทุกช่อง)",
             on_change=apply_preset,
             help="เลือกแล้วค่าทุกช่องด้านล่างถูกตั้งตามชุดนั้น จากนั้นปรับต่อได้")

bench_opts = list(BENCHMARKS) + [f"index:{b}" for b in s.benchmarks()]
if st.session_state.get(key("benchmark")) not in bench_opts and kind == "basket":
    st.session_state[key("benchmark")] = "exclude_large"
sec_opts = sorted(set(DEFAULTS["text"]["sections"]) | (set(source["section"]) if kind == "text" else set()))
if kind == "text":
    st.session_state[key("sections")] = [x for x in st.session_state[key("sections")] if x in sec_opts]

LABELS = {
    "min_size": ("ขนาดพอร์ตขั้นต่ำ (จำนวนสินทรัพย์)", "ตะกร้าที่มีสินทรัพย์น้อยกว่านี้ถูกตัด เพราะบอกความสัมพันธ์ได้น้อย"),
    "max_size": ("ขนาดพอร์ตสูงสุด (0 = ไม่จำกัด)",
                 "พอร์ตที่ใหญ่กว่านี้มักเป็นกองทุนดัชนีที่ถือแทบทุกตัว ไม่บอกอะไรเรื่องการเลือกสินทรัพย์"),
    "min_value": ("มูลค่าพอร์ตขั้นต่ำ (0 = ไม่กรอง)", "หน่วยเดียวกับคอลัมน์ value ในคลัง"),
    "equity_only": ("หุ้นสามัญเท่านั้น", "ตัด option, หุ้นกู้, warrant ออก (ใช้ได้เมื่อไฟล์มีชนิดหลักทรัพย์ เช่น 13F)"),
    "min_holders": ("ผู้ถือขั้นต่ำต่อสินทรัพย์", "สินทรัพย์ที่มีผู้ถือน้อยกว่านี้ไม่มีเวกเตอร์ เพราะข้อมูลน้อยเกินจะเชื่อได้"),
    "weighting": ("วิธีถ่วงน้ำหนักในพอร์ต",
                  "active tilt = น้ำหนักในพอร์ต ลบ น้ำหนักในฐานเปรียบเทียบ นับเฉพาะส่วนที่เกิน ช่วยตัดผลของหุ้นใหญ่ที่ทุกคนถือ"),
    "alpha": ("ความแรงของการถ่วงน้ำหนัก", "0 = ทุกตัวในพอร์ตมีโอกาสถูกเลือกเท่ากัน, 1 = ตามน้ำหนักเต็ม"),
    "benchmark": ("ฐานเปรียบเทียบของ active tilt",
                  "น้ำหนัก \"ตลาด\" ที่ใช้ลบออก: พอร์ตรวมของทุกผู้ถือ / ไม่นับพอร์ตใหญ่เกินขนาดสูงสุด / "
                  "ทุกสินทรัพย์เท่ากัน / ดัชนีที่อัปโหลด"),
    "dim": ("มิติของเวกเตอร์", "มากขึ้น = จับรายละเอียดได้มากขึ้นแต่ต้องการข้อมูลมากขึ้น"),
    "epochs": ("รอบการฝึก", "ข้อมูลน้อยควรใช้รอบมากขึ้น"),
    "max_len": ("ตัวอย่างต่อตะกร้าต่อรอบ", "พอร์ตใหญ่ถูกสุ่มเลือกตามน้ำหนักทีละรอบ"),
    "window": ("window (0 = ทั้งตะกร้า)", "ตะกร้าไม่มีลำดับ ค่า 0 ให้ทุกตัวในตะกร้าเป็นบริบทของกันและกัน"),
    "negative": ("negative samples", None),
    "sample": ("down-sampling ตัวที่พบบ่อย", "0 = ไม่ตัด (แนะนำสำหรับตะกร้า)"),
    "seed": ("seed", None),
    "runs": ("ฝึกซ้ำกี่รอบเพื่อวัดความเสถียร",
             "มากกว่า 1 = ฝึกหลาย seed แล้วนับว่าเพื่อนบ้านตัวไหนติดทุกรอบ (ใช้เวลาเพิ่มตามจำนวนรอบ)"),
    "top_frac": ("สัดส่วนบน/ล่างของแต่ละวัน", "เช่น 0.1 = 10% ที่ขึ้นมากสุดเป็นตะกร้า UP และ 10% ที่ลงมากสุดเป็น DOWN"),
    "horizon": ("ช่วงผลตอบแทน (วัน)", "1 = รายวัน, 5 = รายสัปดาห์ ลดสัญญาณรบกวนของสินทรัพย์ที่ซื้อขายน้อย"),
    "demean": ("ลบค่าเฉลี่ยตลาดรายวัน", None),
    "beta_adjust": ("ปรับ beta", "ตัดส่วนที่เคลื่อนตามตลาด เหลือส่วนที่เคลื่อนเฉพาะกลุ่ม"),
    "vol_scale": ("หารด้วยความผันผวน", "ไม่ให้เหรียญ/หุ้นที่ผันผวนสูงติดตะกร้าทุกวัน"),
    "winsor": ("ตัดค่าสุดขั้วที่ (เท่าของ SD, 0 = ไม่ตัด)", None),
    "min_obs": ("จำนวนวันขั้นต่ำต่อสินทรัพย์", None),
    "min_assets": ("สินทรัพย์ขั้นต่ำต่อวัน", "วันที่มีราคาน้อยกว่านี้ถูกข้าม"),
    "period": ("แบ่งงวดตะกร้า", None),
    "sections": ("หัวข้อที่ใช้", "ฉบับที่ไม่มีหัวข้อที่เลือกเลยใช้ทั้งฉบับ (full) แทน"),
    "min_count": ("ความถี่ขั้นต่ำของคำ", None),
    "stopwords": ("ตัดคำทั่วไป (stopwords)", None),
    "phrases": ("รวมคำที่มักมาคู่กันเป็นวลี", "เช่น supply chain → supply_chain"),
    "phrase_threshold": ("เกณฑ์การรวมวลี (ต่ำ = รวมมากขึ้น)", None),
    "doc_weighting": ("วิธีหาเวกเตอร์เอกสาร", "TF-IDF ลดน้ำหนักคำที่ทุกฉบับใช้"),
}
CHOICES = {
    "weighting": (["active", "weight", "equal"],
                  {"active": "ส่วนที่ถือเกินตลาด (active tilt)", "weight": "น้ำหนักในพอร์ต", "equal": "เท่ากันทุกตัว"}),
    "benchmark": (bench_opts, {"all": "รวมทุกผู้ถือ", "exclude_large": "ไม่นับพอร์ตใหญ่", "equal": "ทุกตัวเท่ากัน"}),
    "period": (["year", "month"], {"year": "รายปี", "month": "รายเดือน"}),
    "doc_weighting": (["tfidf", "mean"], {"tfidf": "TF-IDF", "mean": "เฉลี่ยเท่ากัน"}),
}
NUMBERS = {  # min, max, step
    "min_size": (1, 5000, 1), "max_size": (0, 100000, 50), "min_value": (0.0, 1e15, 1e6), "min_holders": (1, 10000, 1),
    "epochs": (1, 500, 5), "max_len": (5, 1000, 5), "window": (0, 500, 1), "negative": (1, 50, 1),
    "seed": (0, 10**6, 1), "runs": (1, 10, 1), "horizon": (1, 60, 1), "winsor": (0.0, 20.0, 0.5),
    "min_obs": (5, 5000, 5), "min_assets": (2, 10000, 1), "min_count": (1, 1000, 1),
}
SLIDERS = {"alpha": (0.0, 1.0, 0.1), "top_frac": (0.02, 0.5, 0.01), "phrase_threshold": (0.1, 1.0, 0.05)}


def widget(k: str, where):
    label, help_ = LABELS[k]
    kk = key(k)
    if k in CHOICES:
        opts, names_ = CHOICES[k]
        fmt = lambda v: names_.get(v, f"ดัชนี {v[6:]}" if str(v).startswith("index:") else v)  # noqa: E731
        where.selectbox(label, opts, key=kk, format_func=fmt, help=help_)
    elif k == "sections":
        where.multiselect(label, sec_opts, key=kk, help=help_)
    elif k == "dim":
        st.session_state[kk] = min([16, 32, 48, 64, 100, 128, 200, 300], key=lambda d: abs(d - st.session_state[kk]))
        where.select_slider(label, [16, 32, 48, 64, 100, 128, 200, 300], key=kk, help=help_)
    elif k == "sample":
        opts = [0.0, 1e-5, 1e-4, 1e-3, 1e-2]
        st.session_state[kk] = min(opts, key=lambda d: abs(d - st.session_state[kk]))
        where.select_slider(label, opts, key=kk, help=help_, format_func=lambda v: "0" if v == 0 else f"{v:.0e}")
    elif k in SLIDERS:
        lo, hi, step = SLIDERS[k]
        where.slider(label, lo, hi, step=step, key=kk, help=help_)
    elif isinstance(DEFAULTS[kind][k], bool):
        where.checkbox(label, key=kk, help=help_)
    else:
        lo, hi, step = NUMBERS[k]
        if isinstance(lo, float):
            st.session_state[kk] = float(st.session_state[kk])
        where.number_input(label, lo, hi, step=step, key=kk, help=help_)


basic = BASIC[kind]
cols = st.columns(len(basic))
for k, c in zip(basic, cols):
    widget(k, c)

periods = None
if kind in ("basket", "text"):
    ps = sorted(source["period"].unique())
    periods = st.multiselect("งวดที่ใช้", ps, default=ps, key=f"periods_{kind}_{market}") or None

with st.expander("ตัวเลือกขั้นสูง"):
    rest = [k for k in DEFAULTS[kind] if k not in basic]
    cols = st.columns(3)
    for i, k in enumerate(rest):
        widget(k, cols[i % 3])

options = {k: st.session_state[key(k)] for k in DEFAULTS[kind]}

# ---- ขนาดข้อมูลก่อนฝึก
pv = train.preview(kind, source, options, periods)
if kind == "basket":
    st.caption(f"จะฝึกบน {pv['baskets']:,} ตะกร้า · {pv['assets']:,} สินทรัพย์ที่ผ่านเกณฑ์")
    if pv["baskets"] < 200:
        st.warning("ตะกร้าน้อยกว่า 200 — เวกเตอร์จะไม่เสถียร ควรเพิ่มข้อมูล หรือใช้ชุด \"ไทย ข้อมูลน้อย\" "
                   "และฝึกซ้ำหลายรอบเพื่อดูว่าเพื่อนบ้านตัวไหนเชื่อได้")
    ready = pv["assets"] >= 2
elif kind == "comovement":
    st.caption(f"ราคา {pv['assets']:,} สินทรัพย์ · {pv['days']:,} วัน")
    if pv["assets"] < options["min_assets"]:
        st.warning(f"มีสินทรัพย์ {pv['assets']} ตัว น้อยกว่าเกณฑ์ขั้นต่ำต่อวัน ({options['min_assets']}) — "
                   "ลดค่า \"สินทรัพย์ขั้นต่ำต่อวัน\" ในตัวเลือกขั้นสูง")
    ready = pv["assets"] >= 2
else:
    st.caption(f"{pv['filings']:,} ฉบับ · {pv['docs']:,} หัวข้อ · {pv['chars']:,} ตัวอักษร")
    ready = pv["docs"] > 0

# ---- บันทึกชุดตัวเลือก
with st.popover("บันทึกตัวเลือกชุดนี้"):
    pname = st.text_input("ชื่อชุด", key="preset_name")
    if st.button("บันทึกชุด", disabled=not pname.strip()):
        if pname in PRESETS or pname == DEFAULT_NAME:
            st.error("ชื่อซ้ำกับชุดสำเร็จ — ใช้ชื่ออื่น")
        else:
            s.save_preset(pname.strip(), {"kind": kind, "options": options})
            st.success(f"บันทึกชุด {pname} แล้ว")

# ---- ชื่อโมเดลและฝึก
c1, c2 = st.columns([3, 1], vertical_alignment="bottom")
default_name = f"{market}_{kind}" + (f"_{periods[-1]}" if periods else "")
name = c1.text_input("ชื่อโมเดล", default_name, key=f"name_{kind}_{market}")
exists = bool(name.strip()) and s.model_exists(name)
overwrite = c2.checkbox("เขียนทับ", disabled=not exists, help="มีโมเดลชื่อนี้แล้ว ติ๊กเพื่อแทนที่")
if exists and not overwrite:
    st.caption("มีโมเดลชื่อนี้แล้ว — เปลี่ยนชื่อ หรือติ๊ก \"เขียนทับ\"")

if st.button("ฝึกโมเดล", type="primary", disabled=not (ready and name.strip()) or (exists and not overwrite)):
    runs = int(options.get("runs", 1))
    try:
        with st.spinner(f"กำลังฝึก{f' {runs} รอบ' if runs > 1 else ''}…"):
            if kind == "basket":
                b = options["benchmark"]
                custom = s.load_benchmark(b[6:]) if str(b).startswith("index:") and b[6:] in s.benchmarks() else None
                r = train.train_basket(source, market, options, custom_bench=custom, periods=periods)
            elif kind == "comovement":
                r, _ = train.train_comovement(source, market, options)
            else:
                r = train.train_text(source, market, options, periods)
            s.save_model(name, r.kv, r.meta, r.extras)
    except ValueError as e:
        st.error(str(e))
    else:
        st.session_state["model_name"] = name.strip()
        st.success(f"บันทึกโมเดล {name} แล้ว ({len(r.kv):,} {'คำ' if kind == 'text' else 'สินทรัพย์'}) — "
                   f"ดูผลที่หน้า \"{'ข้อความ' if kind == 'text' else 'สำรวจ'}\"")
        if r.meta.get("warning"):
            st.warning(r.meta["warning"])

# ---------------------------------------------------------------- โมเดล
models = sorted(s.list_models(), key=lambda m: m.get("saved_at", ""), reverse=True)
if models:
    st.divider()
    st.subheader("โมเดลที่มี")

    def opt(m, k, default=None):
        return m.get("options", {}).get(k, m.get(k, default))

    st.dataframe(pd.DataFrame([{
        "ชื่อ": m["name"], "ชนิด": KINDS.get(m.get("kind", "basket")), "คลัง": market_name(m["market"]),
        "สินทรัพย์/คำ": m["n_assets"], "ตะกร้า/ฉบับ": m["n_baskets"], "มิติ": opt(m, "dim"),
        "ถ่วงน้ำหนัก": opt(m, "weighting", "—"), "ฝึกซ้ำ": opt(m, "runs", 1), "ฝึกเมื่อ": m["saved_at"]}
        for m in models]), hide_index=True)
    with st.expander("ตัวเลือกที่ใช้ฝึกแต่ละโมเดล"):
        m = st.selectbox("โมเดล", models, format_func=lambda m: m["name"], key="meta_pick")
        st.json(m, expanded=1)
    delete_ui([m["name"] for m in models], str, s.delete_model, "m", "โมเดล")

    st.markdown("**เทียบสองโมเดล**")
    st.caption("ต่อสินทรัพย์ที่มีในทั้งสองโมเดล: สัดส่วนเพื่อนบ้าน top-k ที่ตรงกัน — ใช้ดูว่าการเปลี่ยนตัวเลือก "
               "(หรือ seed) เปลี่ยนผลแค่ไหน ค่าใกล้ 1 = ผลเหมือนเดิม")
    if len(models) < 2:
        st.caption("ต้องมีอย่างน้อย 2 โมเดล")
    else:
        c1, c2, c3 = st.columns([2, 2, 1])
        a = c1.selectbox("โมเดล ก", models, format_func=lambda m: m["name"], key="cmp_a")
        others = sorted([m for m in models if m["name"] != a["name"]],
                        key=lambda m: m.get("kind", "basket") != a.get("kind", "basket"))  # ชนิดเดียวกันขึ้นก่อน
        b = c2.selectbox("โมเดล ข", others, format_func=lambda m: m["name"], key="cmp_b")
        k = c3.number_input("k", 3, 50, 10, key="cmp_k")
        ov = analyze.neighbor_overlap(model(a["name"], a["saved_at"]), model(b["name"], b["saved_at"]), int(k))
        if ov.empty:
            st.info("สองโมเดลนี้มีสินทรัพย์/คำร่วมกันไม่ถึง 3 ตัว เทียบไม่ได้")
        else:
            m1, m2 = st.columns(2)
            m1.metric("เพื่อนบ้านตรงกันเฉลี่ย", f"{ov['overlap'].mean():.0%}")
            m2.metric("สินทรัพย์/คำที่มีในทั้งคู่", f"{len(ov):,}")
            st.plotly_chart(charts.histogram(ov["overlap"], marker=ov["overlap"].mean(), marker_label="เฉลี่ย",
                                             x_title=f"สัดส่วนเพื่อนบ้าน top-{k} ที่ตรงกัน", nbins=20))
            st.markdown("**ตัวที่เปลี่ยนมากที่สุด**")
            st.dataframe(ov.head(50), hide_index=True,
                         column_config={"asset": "สินทรัพย์/คำ", "only_a": "มีเฉพาะใน ก", "only_b": "มีเฉพาะใน ข",
                                        "overlap": st.column_config.ProgressColumn(
                                            "ตรงกัน", min_value=0, max_value=1, format="%.2f")})
            st.download_button("ดาวน์โหลด CSV", ov.to_csv(index=False).encode("utf-8-sig"),
                               f"compare_{a['name']}_{b['name']}.csv", "text/csv")
