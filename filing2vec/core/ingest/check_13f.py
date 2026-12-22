"""ตรวจว่าตัวถอด 13F อ่านไฟล์รายไตรมาสของ SEC ถูกไหม โดยเทียบกับยอดที่กองทุนแจ้งเองในฉบับเดียวกัน

command line:
  python -m core.ingest.check_13f ~/filings/13f_zip/*.zip

รายงานเป็นข้อความ คัดลอกส่งต่อได้ มีแต่ข้อมูลสาธารณะจากไฟล์ ไม่มีชื่อหรืออีเมลของผู้ใช้
"""
from __future__ import annotations

import argparse
import time
import zipfile
from pathlib import Path

import numpy as np
import pandas as pd

from ..corpus import EQUITY_PATTERN
from .edgar_bulk import INFO_COLS, _read, select_filings, to_table
from .sec_13f import canon_cusip

KNOWN = {"1067983": "BERKSHIRE HATHAWAY"}   # พอร์ตที่ตรวจด้วยตาได้ง่ายจากข่าว


def check_zip(src) -> dict:
    """คืนผลตรวจของ zip หนึ่งไฟล์ (ตัวเลขล้วน)  ใช้ render() แปลงเป็นข้อความ"""
    t0 = time.time()
    with zipfile.ZipFile(src) as z:
        use, sub = select_filings(z)
        info = _read(z, "INFOTABLE", INFO_COLS)
        try:
            summ = _read(z, "SUMMARYPAGE", ["ACCESSION_NUMBER", "TABLEENTRYTOTAL", "TABLEVALUETOTAL"])
        except ValueError:
            summ = None
    for c in INFO_COLS:
        if c not in info:
            info[c] = pd.NA
    table = to_table(use, info, "check")
    value = pd.to_numeric(info["VALUE"].str.replace(",", ""), errors="coerce")
    used = info["ACCESSION_NUMBER"].isin(use["ACCESSION_NUMBER"])
    option = info["PUTCALL"].fillna("").str.strip() != ""
    bad_cusip = canon_cusip(info["CUSIP"]) == ""
    # แต่ละแถวนับเหตุผลเดียว ผลรวมจึงเท่าจำนวนแถวทั้งไฟล์
    reason = np.select([~used, option, bad_cusip, ~(value > 0)],
                       ["ฉบับที่ถูกแทนที่หรือไม่ใช้", "option (put/call)", "CUSIP เสีย", "มูลค่าเป็นศูนย์หรืออ่านไม่ได้"], "ใช้")
    amend = sub["AMENDMENTTYPE"].fillna("").str.strip().str.upper()
    additions = sub[(sub["SUBMISSIONTYPE"] == "13F-HR/A") & (amend == "NEW HOLDINGS")]
    r = {
        "name": Path(str(src)).name if isinstance(src, (str, Path)) else "ไฟล์ที่อัปโหลด",
        "filings": len(sub), "used": len(use), "additions_without_base": int((~additions["ACCESSION_NUMBER"].isin(
            use["ACCESSION_NUMBER"])).sum()),
        "periods": use["period"].value_counts().head(6).to_dict(),
        "rows": len(info), "reasons": pd.Series(reason).value_counts().to_dict(), "stored_rows": len(table),
        "unknown_shares": float(table["shares"].isna().mean()) if "shares" in table and len(table) else 1.0,
        "values": None, "units": _units(use, info[used & ~option], value), "classes": _classes(info[used & ~option], value),
        "known": {},
    }
    if summ is not None:
        r["values"] = _totals(summ, info, value)
    for cik, name in KNOWN.items():
        t = table[table["cik"] == cik]
        if len(t):
            t = t[t["period"] == t["period"].max()]
            top = t.nlargest(5, "value")
            r["known"][name] = [(a, float(v / t["value"].sum()), s) for a, v, s in zip(top["label"], top["value"], top["shares"])]
    r["seconds"] = time.time() - t0
    return r


def _totals(summ: pd.DataFrame, info: pd.DataFrame, value: pd.Series) -> dict:
    """ยอดรวมที่อ่านได้ต่อฉบับ เทียบกับที่กองทุนแจ้งในหน้าสรุป (รวม option เพราะหน้าสรุปนับด้วย)"""
    num = lambda s: pd.to_numeric(s.str.replace(",", ""), errors="coerce")  # noqa: E731
    got = pd.DataFrame({"a": info["ACCESSION_NUMBER"], "v": value}).groupby("a")["v"].agg(["sum", "size"])
    s = summ.drop_duplicates("ACCESSION_NUMBER").set_index("ACCESSION_NUMBER")
    t = got.join(pd.DataFrame({"value": num(s["TABLEVALUETOTAL"]), "rows": num(s["TABLEENTRYTOTAL"])}), how="inner")
    t = t[t["value"] > 0]
    ratio = t["sum"] / t["value"]
    return {"compared": len(t), "value_ok": float((abs(ratio - 1) <= 0.01).mean()) if len(t) else np.nan,
            "rows_ok": float((t["size"] == t["rows"]).mean()) if len(t) else np.nan,
            "off_1000": int(((ratio > 500) & (ratio < 2000) | (ratio > 1 / 2000) & (ratio < 1 / 500)).sum())}


def _units(use: pd.DataFrame, info: pd.DataFrame, value: pd.Series) -> dict:
    """ราคาต่อหุ้นที่คำนวณจากแต่ละฉบับ เทียบกับค่ากลางของทุกฉบับ  ต่างราว 1,000 เท่า = ฉบับนั้นใช้หน่วยไม่ตรงแบบฟอร์ม"""
    n = pd.to_numeric(info["SSHPRNAMT"].astype(str).str.replace(",", ""), errors="coerce")
    d = pd.DataFrame({"a": info["ACCESSION_NUMBER"], "c": canon_cusip(info["CUSIP"]), "v": value.reindex(info.index), "n": n})
    d = d[(info["SSHPRNAMTTYPE"].fillna("").str.strip().str.upper() == "SH") & (d["v"] > 0) & (d["n"] > 0) & (d["c"] != "")]
    if d.empty:
        return {"checked": 0, "thousands": 0, "other": 0}
    meta = use.drop_duplicates("ACCESSION_NUMBER").set_index("ACCESSION_NUMBER")
    d["price"] = np.log10(d["v"] * d["a"].map(meta["scale"]) / d["n"])
    d["p"] = d["a"].map(meta["period"])
    g = d.groupby(["p", "c"])["price"]
    d = d[g.transform("size") >= 5]
    off = (d["price"] - d.groupby(["p", "c"])["price"].transform("median")).groupby(d["a"]).median()
    return {"checked": len(off), "thousands": int(off.between(-3.3, -2.7).sum()),
            "other": int((off.abs() > 0.3).sum() - off.between(-3.3, -2.7).sum())}


def _classes(info: pd.DataFrame, value: pd.Series) -> dict:
    c = info["TITLEOFCLASS"].fillna("").str.strip().str.upper()
    t = pd.DataFrame({"c": c, "v": value.reindex(info.index)}).groupby("c")["v"].agg(["size", "sum"])
    keep = t.index.str.contains(EQUITY_PATTERN, regex=True) | (t.index == "")
    total = t["sum"].sum() or 1
    top = t.assign(keep=keep).nlargest(50, "size")
    return {"kept_value": float(t.loc[keep, "sum"].sum() / total),
            "top": [(k, int(r["size"]), float(r["sum"] / total), bool(r["keep"])) for k, r in top.iterrows()]}


def problems(r: dict) -> list[str]:
    """สิ่งที่ควรแก้หรือระวัง  ว่าง = ผ่าน"""
    out = []
    if not r["used"]:
        return ["ไม่มีรายงานที่ใช้ได้เลย"]
    v = r["values"]
    if v is None:
        out.append("ไม่มีหน้าสรุปให้เทียบยอด")
    elif not v["compared"]:
        out.append("เทียบยอดกับหน้าสรุปไม่ได้แม้แต่ฉบับเดียว")
    elif v["value_ok"] < 0.95:
        out.append(f"ยอดมูลค่าตรงกับหน้าสรุปเพียง {v['value_ok']:.1%} ของฉบับ (ควรเกิน 95%)")
    if r["reasons"].get("CUSIP เสีย", 0) > 0.01 * r["rows"]:
        out.append(f"CUSIP เสีย {r['reasons']['CUSIP เสีย'] / r['rows']:.1%} ของแถว (ควรต่ำกว่า 1%)")
    if r["unknown_shares"] > 0.2:
        out.append(f"ไม่รู้จำนวนหุ้น {r['unknown_shares']:.0%} ของรายการ จะบอกการซื้อขายไม่ได้")
    if r["units"]["checked"] and r["units"]["other"] > 0.05 * r["units"]["checked"]:
        out.append(f"ราคาต่อหุ้นผิดปกติ {r['units']['other']:,} ฉบับ")
    return out


def render(r: dict, classes: int = 50) -> str:
    bad = problems(r)
    L = [f"== {r['name']} ==", "ผล: " + ("ผ่าน" if not bad else "ควรตรวจ — " + "; ".join(bad)),
         f"รายงาน 13F-HR: {r['filings']:,} ฉบับ ใช้ {r['used']:,} · "
         f"ฉบับเพิ่มรายการที่ไม่มีต้นฉบับในไฟล์นี้ {r['additions_without_base']:,}",
         "งวด: " + ", ".join(f"{k} ({v:,})" for k, v in r["periods"].items()),
         f"แถว: {r['rows']:,} → เก็บ {r['stored_rows']:,} (รวมแถวซ้ำแล้ว)"]
    L += [f"  - {k}: {v:,} ({v / max(r['rows'], 1):.2%})" for k, v in r["reasons"].items()]
    if v := r["values"]:
        L.append(f"เทียบหน้าสรุป {v['compared']:,} ฉบับ: มูลค่าตรง {v['value_ok']:.1%} · จำนวนแถวตรง {v['rows_ok']:.1%} · "
                 f"ต่างราว 1,000 เท่า {v['off_1000']:,} ฉบับ")
    u = r["units"]
    L.append(f"หน่วยมูลค่า ตรวจ {u['checked']:,} ฉบับ: รายงานเป็นพันดอลลาร์ผิดแบบฟอร์ม {u['thousands']:,} · "
             f"ผิดปกติแบบอื่น {u['other']:,}")
    L.append(f"ไม่รู้จำนวนหุ้น: {r['unknown_shares']:.1%} ของรายการ")
    for name, top in r["known"].items():
        L.append(f"{name}: " + ", ".join(f"{a} {w:.1%}" + (f" ({s:,.0f} หุ้น)" if s == s else "") for a, w, s in top))
    c = r["classes"]
    L.append(f"ตัวกรองหุ้นสามัญเก็บ {c['kept_value']:.1%} ของมูลค่า  ชนิดที่พบบ่อย (จำนวนแถว, % มูลค่า):")
    L += [f"  {'เก็บ' if k else 'ตัด '} {t or '(ว่าง)'}: {n:,}, {w:.2%}" for t, n, w, k in c["top"][:classes]]
    L.append(f"ใช้เวลา {r['seconds']:.0f} วินาที")
    return "\n".join(L)


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("zip", nargs="+")
    ap.add_argument("--out", help="เขียนรายงานลงไฟล์ข้อความด้วย")
    a = ap.parse_args()
    text = "\n\n".join(render(check_zip(p)) for p in a.zip)
    print(text)
    if a.out:
        Path(a.out).write_text(text, encoding="utf-8")


if __name__ == "__main__":
    main()
