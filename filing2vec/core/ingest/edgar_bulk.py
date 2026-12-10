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
import io
import urllib.request
import zipfile

import pandas as pd

from ..corpus import normalize_holdings


def _read(z: zipfile.ZipFile, stem: str, usecols: list[str]) -> pd.DataFrame:
    name = next(n for n in z.namelist() if n.upper().endswith(f"{stem}.TSV"))
    with z.open(name) as f:
        return pd.read_csv(f, sep="\t", dtype=str, usecols=lambda c: c in usecols, low_memory=False)


def _date(s: pd.Series) -> pd.Series:
    return pd.to_datetime(s, format="%d-%b-%Y", errors="coerce").dt.strftime("%Y-%m-%d")


def parse_dataset_zip(src, market: str = "us_13f", include_options: bool = False) -> pd.DataFrame:
    """src = path หรือ file-like ของ zip  คืนตารางถือครอง

    ใช้เฉพาะ 13F-HR ฉบับล่าสุดของแต่ละ (ผู้จัดการ, งวด)  ไม่รวมฉบับแก้ไข 13F-HR/A
    เพราะฉบับแก้ไขบางฉบับเป็นรายการเพิ่มเติม ไม่ใช่พอร์ตทั้งหมด
    """
    with zipfile.ZipFile(src) as z:
        sub = _read(z, "SUBMISSION", ["ACCESSION_NUMBER", "FILING_DATE", "SUBMISSIONTYPE", "CIK", "PERIODOFREPORT"])
        cov = _read(z, "COVERPAGE", ["ACCESSION_NUMBER", "FILINGMANAGER_NAME"])
        info = _read(z, "INFOTABLE", ["ACCESSION_NUMBER", "NAMEOFISSUER", "CUSIP", "VALUE", "PUTCALL"])
    sub = sub[sub["SUBMISSIONTYPE"] == "13F-HR"].copy()
    sub["period"] = _date(sub["PERIODOFREPORT"])
    sub["filed"] = _date(sub["FILING_DATE"])
    sub = sub.sort_values("filed").drop_duplicates(["CIK", "period"], keep="last")
    sub = sub.merge(cov, on="ACCESSION_NUMBER")
    if not include_options and "PUTCALL" in info:
        info = info[info["PUTCALL"].isna() | (info["PUTCALL"].str.strip() == "")]
    df = info.merge(sub[["ACCESSION_NUMBER", "FILINGMANAGER_NAME", "period"]], on="ACCESSION_NUMBER")
    df = pd.DataFrame({
        "holder": df["FILINGMANAGER_NAME"].str.strip().str.upper(),
        "period": df["period"],
        "asset": df["CUSIP"].str.strip().str.upper(),
        "label": df["NAMEOFISSUER"].str.strip(),
        "value": df["VALUE"],
    })
    return normalize_holdings(df, market)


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
