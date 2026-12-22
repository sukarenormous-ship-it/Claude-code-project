"""คลัง 13F ทั้งไตรมาส จากชุดข้อมูล "Form 13F Data Sets" ของ SEC (ไฟล์ zip มี *.tsv)

ใช้ได้ 2 ทาง
  1) ดาวน์โหลด zip เองจากหน้า Form 13F Data Sets ของ sec.gov แล้วส่ง path/ไฟล์เข้ามา
  2) ให้โปรแกรมดาวน์โหลด: SEC บังคับให้ระบุ User-Agent ที่มีชื่อและอีเมลติดต่อ
     จึงต้องส่ง --user-agent เอง โปรแกรมไม่ฝังค่านี้ไว้

command line:
  python -m core.ingest.edgar_bulk --zip 2024q4_form13f.zip
  python -m core.ingest.edgar_bulk --url <ลิงก์ zip> --user-agent "ชื่อ อีเมล"
"""
from __future__ import annotations

import argparse
import csv
import io
import urllib.request
import zipfile

import pandas as pd

from ..corpus import normalize_holdings
from .sec_13f import DOLLARS_FROM, LAST_PERIOD_IN_THOUSANDS, canon_cik, canon_cusip, share_count


def _read(z: zipfile.ZipFile, stem: str, usecols: list[str]) -> pd.DataFrame:
    """TSV ของ SEC ไม่มีการครอบด้วยเครื่องหมายคำพูด จึงต้องปิด quoting
    ไม่งั้นชื่อที่ขึ้นต้นด้วย " จะกลืนแถวถัดไปหายไปเงียบ ๆ
    ไบต์ที่ไม่ใช่ UTF-8 ถูกแทนที่ แทนที่จะทำให้ทั้งไตรมาสนำเข้าไม่ได้"""
    name = next((n for n in z.namelist() if n.upper().endswith(f"{stem}.TSV")), None)
    if name is None:
        raise ValueError(f"ไม่พบไฟล์ {stem}.tsv ใน zip — ต้องเป็นไฟล์จากหน้า Form 13F Data Sets ของ SEC")
    with z.open(name) as f:
        return pd.read_csv(f, sep="\t", dtype=str, usecols=lambda c: c in usecols, low_memory=False,
                           quoting=csv.QUOTE_NONE, keep_default_na=False, na_values=[""],
                           encoding="utf-8", encoding_errors="replace")


def _date(s: pd.Series) -> pd.Series:
    d = pd.to_datetime(s, format="%d-%b-%Y", errors="coerce")
    rest = d.isna() & s.notna()
    if rest.any():
        d[rest] = pd.to_datetime(s[rest], errors="coerce", format="mixed")
    return d.dt.strftime("%Y-%m-%d")


def _holder_names(sub: pd.DataFrame) -> pd.Series:
    """CIK -> ชื่อที่ใช้เป็นรหัสผู้ถือ  ใช้ชื่อล่าสุดของแต่ละ CIK
    ถ้าคนละ CIK ใช้ชื่อเดียวกัน ต่อท้ายด้วย [CIK n] ไม่งั้นสองพอร์ตจะถูกรวมเป็นตะกร้าเดียว"""
    latest = sub.sort_values("filed").groupby("CIK")["FILINGMANAGER_NAME"].last()
    name = latest.fillna("").str.strip().str.upper()
    dup = name.duplicated(keep=False) & (name != "")
    name[dup] = name[dup] + " [CIK " + name[dup].index.astype(str) + "]"
    name[name == ""] = "CIK " + name[name == ""].index.astype(str)
    return name


INFO_COLS = ["ACCESSION_NUMBER", "NAMEOFISSUER", "CUSIP", "VALUE", "PUTCALL", "TITLEOFCLASS", "SSHPRNAMT", "SSHPRNAMTTYPE"]


def select_filings(z: zipfile.ZipFile) -> tuple[pd.DataFrame, pd.DataFrame]:
    """คืน (ฉบับที่ใช้, 13F-HR และฉบับแก้ไขทั้งหมด)  ฉบับที่ใช้มีคอลัมน์ holder, period, filed, scale"""
    sub = _read(z, "SUBMISSION", ["ACCESSION_NUMBER", "FILING_DATE", "SUBMISSIONTYPE", "CIK", "PERIODOFREPORT"])
    cov = _read(z, "COVERPAGE", ["ACCESSION_NUMBER", "FILINGMANAGER_NAME", "AMENDMENTTYPE"])
    if "AMENDMENTTYPE" not in cov:
        cov["AMENDMENTTYPE"] = pd.NA
    sub = sub[sub["SUBMISSIONTYPE"].isin(["13F-HR", "13F-HR/A"])].merge(cov, on="ACCESSION_NUMBER", how="left")
    sub["period"] = _date(sub["PERIODOFREPORT"])
    sub["filed"] = _date(sub["FILING_DATE"])
    bad = sub["period"].isna().mean() if len(sub) else 0.0
    if bad > 0.05:
        raise ValueError(f"อ่านวันที่งวดรายงานไม่ได้ {bad:.0%} ของรายงาน — รูปแบบไฟล์อาจเปลี่ยน")
    sub = sub[sub["period"].notna()]
    sub["filed"] = sub["filed"].fillna("")
    amend = sub["AMENDMENTTYPE"].fillna("").str.strip().str.upper()
    full = (sub["SUBMISSIONTYPE"] == "13F-HR") | (amend == "RESTATEMENT")
    base = (sub[full].sort_values(["filed", "ACCESSION_NUMBER"])
            .drop_duplicates(["CIK", "period"], keep="last"))
    adds = sub[(sub["SUBMISSIONTYPE"] == "13F-HR/A") & (amend == "NEW HOLDINGS")]
    adds = adds.merge(base[["CIK", "period", "filed"]], on=["CIK", "period"], suffixes=("", "_base"))
    adds = adds[adds["filed"] >= adds["filed_base"]]
    use = pd.concat([base, adds[base.columns]], ignore_index=True)
    use["holder"] = use["CIK"].map(_holder_names(sub))
    thousands = (use["filed"] < DOLLARS_FROM) & (use["filed"] != "") | \
                (use["filed"] == "") & (use["period"] <= LAST_PERIOD_IN_THOUSANDS)
    use["scale"] = thousands.map({True: 1000, False: 1})
    return use, sub


def parse_dataset_zip(src, market: str = "us_13f", include_options: bool = False) -> pd.DataFrame:
    """src = path หรือ file-like ของ zip  คืนตารางถือครอง

    ต่อ (ผู้จัดการ, งวด) ใช้ฉบับล่าสุดที่เป็นพอร์ตทั้งหมด คือ 13F-HR หรือฉบับแก้ไขแบบ RESTATEMENT
    แล้วเติมรายการจากฉบับแก้ไขแบบ NEW HOLDINGS ที่ยื่นหลังจากนั้น
    ไม่ใช้ 13F-NT (รายงานแจ้งเท่านั้น ไม่มีรายการถือครอง)
    มูลค่าคืนเป็นดอลลาร์เสมอ: ฉบับที่ยื่นก่อน 3 ม.ค. 2023 รายงานเป็นพันดอลลาร์ จึงคูณ 1000
    """
    with zipfile.ZipFile(src) as z:
        use, _ = select_filings(z)
        info = _read(z, "INFOTABLE", INFO_COLS)
    return to_table(use, info, market, include_options)


def to_table(use: pd.DataFrame, info: pd.DataFrame, market: str, include_options: bool = False) -> pd.DataFrame:
    if not include_options and "PUTCALL" in info:
        info = info[info["PUTCALL"].isna() | (info["PUTCALL"].str.strip() == "")]
    df = info.merge(use[["ACCESSION_NUMBER", "holder", "period", "scale", "CIK", "filed"]], on="ACCESSION_NUMBER")
    out = pd.DataFrame({
        "holder": df["holder"],
        "period": df["period"],
        "asset": canon_cusip(df["CUSIP"]),
        "label": df["NAMEOFISSUER"].fillna("").str.strip(),
        "value": pd.to_numeric(df["VALUE"].str.replace(",", ""), errors="coerce") * df["scale"],
        "asset_class": df["TITLEOFCLASS"] if "TITLEOFCLASS" in df else "",
        "cik": df["CIK"].map({c: canon_cik(c) for c in df["CIK"].unique()}),
        "filed": df["filed"],
    })
    if {"SSHPRNAMT", "SSHPRNAMTTYPE"} <= set(info):
        out["shares"] = share_count(df["SSHPRNAMT"], df["SSHPRNAMTTYPE"])
    return normalize_holdings(out, market)


def download(url: str, user_agent: str, timeout: int = 300) -> io.BytesIO:
    if not user_agent.strip():
        raise ValueError("SEC ต้องการ User-Agent ที่ระบุชื่อและอีเมลติดต่อ")
    req = urllib.request.Request(url, headers={"User-Agent": user_agent})
    with urllib.request.urlopen(req, timeout=timeout) as r:
        return io.BytesIO(r.read())


def main() -> None:
    from ..store import Store

    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--zip")
    ap.add_argument("--url")
    ap.add_argument("--user-agent", default="")
    ap.add_argument("--market", default="us_13f")
    ap.add_argument("--data-dir")
    a = ap.parse_args()
    if not (a.zip or a.url):
        ap.error("ต้องระบุ --zip หรือ --url")
    src = a.zip or download(a.url, a.user_agent)
    df = parse_dataset_zip(src, a.market)
    n = Store(a.data_dir).add_holdings(df)
    print(f"เพิ่ม {n:,} ตะกร้า ({len(df):,} แถว) เข้าคลัง {a.market}")


if __name__ == "__main__":
    main()
