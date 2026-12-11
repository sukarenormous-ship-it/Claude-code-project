"""อ่านไฟล์ตารางที่ผู้ใช้อัปโหลด: เดารหัสอักขระ (UTF-8, UTF-16, cp874 ของ Excel ไทย), ตัวคั่น, ตัวเลข และวันที่

ใช้ร่วมกันโดย baskets_csv และ prices_csv
"""
from __future__ import annotations

import io

import numpy as np
import pandas as pd

_TH_MONTHS = [
    ("มกราคม", r"ม\.ค\.?"), ("กุมภาพันธ์", r"ก\.พ\.?"), ("มีนาคม", r"มี\.ค\.?"), ("เมษายน", r"เม\.ย\.?"),
    ("พฤษภาคม", r"พ\.ค\.?"), ("มิถุนายน", r"มิ\.ย\.?"), ("กรกฎาคม", r"ก\.ค\.?"), ("สิงหาคม", r"ส\.ค\.?"),
    ("กันยายน", r"ก\.ย\.?"), ("ตุลาคม", r"ต\.ค\.?"), ("พฤศจิกายน", r"พ\.ย\.?"), ("ธันวาคม", r"ธ\.ค\.?"),
]
_EN_MONTHS = "Jan Feb Mar Apr May Jun Jul Aug Sep Oct Nov Dec".split()
_NUMERIC_DATE = r"^(\d{1,4})[/\-.](\d{1,2})[/\-.](\d{1,4})(?![\d/\-.])"


def read_table(data: bytes | str) -> pd.DataFrame:
    if isinstance(data, bytes):
        if data[:2] in (b"\xff\xfe", b"\xfe\xff"):
            text = data.decode("utf-16")
        else:
            try:
                text = data.decode("utf-8-sig")
            except UnicodeDecodeError:
                text = data.decode("cp874", errors="replace")  # Excel ไทยรุ่นเก่า (TIS-620)
    else:
        text = data.lstrip("﻿")
    head = next((ln for ln in text.splitlines() if ln.strip()), "")
    sep = max(",;\t|", key=head.count)
    if not text.strip():
        raise ValueError("ไฟล์ว่างเปล่า")
    # keep_default_na=False: ticker อย่าง NA / NULL / NONE ต้องไม่กลายเป็นค่าว่าง
    return pd.read_csv(io.StringIO(text), sep=sep, dtype=str, skipinitialspace=True,
                       keep_default_na=False, na_values=[""])


def to_number(s: pd.Series) -> pd.Series:
    """ตัวเลขที่อาจมีคั่นหลักพัน/สัญลักษณ์เงิน  จุลภาคที่ไม่ใช่ตัวคั่นหลักพัน (ทศนิยมแบบยุโรป) อ่านเป็นค่าว่าง ไม่เดา"""
    s = s.astype("object").fillna("").astype(str).str.replace(r"[\s฿$€£]", "", regex=True)
    s = s.str.replace(r"(?<=\d),(?=\d{3}(?:\D|$))", "", regex=True)
    return pd.to_numeric(s, errors="coerce")


def parse_dates(s: pd.Series, dayfirst: bool | None = None) -> pd.Series:
    """รับ ISO, yyyymmdd, dd/mm/yyyy, mm/dd/yyyy, ชื่อเดือนอังกฤษ/ไทย, ปี พ.ศ. (24xx-26xx ลบ 543), epoch วินาที/มิลลิวินาที

    dd/mm กับ mm/dd: ดูทั้งไฟล์ ถ้ามีแถวที่ตัวแรกเกิน 12 = วันก่อน, ถ้ามีแต่แถวที่ตัวที่สองเกิน 12 = เดือนก่อน,
    ตัดสินไม่ได้ = วันก่อน (แบบไทย)  ปี 2 หลักไม่รับ เพราะแยก ค.ศ./พ.ศ. ไม่ได้
    """
    s = s.astype("object").fillna("").astype(str).str.strip()
    epoch = s.str.fullmatch(r"\d{10}|\d{13}")
    if len(s) and epoch.all():
        sec = s.astype("int64") // np.where(s.str.len() == 13, 1000, 1)
        return pd.to_datetime(sec, unit="s").dt.normalize()
    for (full, abbr), en in zip(_TH_MONTHS, _EN_MONTHS):
        s = s.str.replace(rf"\s*(?:{full}|{abbr})\s*", f" {en} ", regex=True)
    s = s.str.replace(r"^(\d{4})(\d{2})(\d{2})$", r"\1-\2-\3", regex=True)
    s = s.str.replace(r"(?<!\d)(2[4-6]\d\d)(?!\d)", lambda m: str(int(m.group(1)) - 543), regex=True)

    m = s.str.extract(_NUMERIC_DATE).astype(float)
    a, b, c = m[0], m[1], m[2]
    ymd = a >= 1000
    if dayfirst is None:
        dayfirst = not ((b[~ymd] > 12).any() and not (a[~ymd] > 12).any())
    first_is_day = (a > 12) | (dayfirst & ~(b > 12))
    parts = pd.DataFrame({
        "year": np.where(ymd, a, c.where(c >= 1000)),
        "month": np.where(ymd, b, np.where(first_is_day, b, a)),
        "day": np.where(ymd, c, np.where(first_is_day, a, b)),
    }, index=s.index)
    out = pd.to_datetime(parts, errors="coerce")
    rest = a.isna() & (s != "")
    if rest.any():
        named = pd.to_datetime(s[rest], errors="coerce", format="mixed", dayfirst=True, utc=True)
        out = out.astype("datetime64[ns]")
        out[rest] = named.dt.tz_localize(None).astype("datetime64[ns]")
    return out.dt.normalize()


def iso_period(s: pd.Series) -> pd.Series:
    """งวดเป็น YYYY-MM-DD เมื่ออ่านเป็นวันที่ได้ (รับ dd/mm/yyyy และปี พ.ศ.)  ค่าที่ไม่ใช่วันที่ (เช่น 2025Q3) คงเดิม

    ทำให้การเรียงงวดแบบข้อความถูกลำดับเวลา
    """
    s = s.astype("object").fillna("").astype(str).str.strip()
    looks = s.str.contains(r"\d{4}|\d{1,2}[/\-.]\d{1,2}[/\-.]\d", regex=True) & ~s.str.fullmatch(r"\d{4}")
    looks &= ~s.str.contains(r"[Qq]\d", regex=True)
    out = s.copy()
    if looks.any():
        d = parse_dates(s[looks])
        ok = d.notna()
        out.loc[d.index[ok]] = d[ok].dt.strftime("%Y-%m-%d")
    yr = s.str.fullmatch(r"2[4-6]\d\d")
    out[yr] = (s[yr].astype(int) - 543).astype(str)  # ปี พ.ศ. ล้วน
    return out
