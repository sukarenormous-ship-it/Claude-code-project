"""อ่านไฟล์ zip จาก data.binance.vision และ FRED ที่ fetch_binance.py ดึงไว้

ตั้งตำแหน่งข้อมูลด้วยตัวแปร environment BDATA (โฟลเดอร์ที่ fetch_binance.py --out เขียน)
และ FRED_DIR (ไฟล์ fredgraph.csv ชื่อ <SERIES>.csv)
"""
import glob, io, os, zipfile
import numpy as np
import pandas as pd

BDATA = os.environ.get("BDATA", "bdata")
FRED_DIR = os.environ.get("FRED_DIR", "fred")
KCOLS = ["open_time", "open", "high", "low", "close", "volume", "close_time",
         "quote_volume", "count", "taker_buy_volume", "taker_buy_quote_volume", "ignore"]


def _read_zip(path, names=None):
    with zipfile.ZipFile(path) as z:
        raw = z.read(z.namelist()[0])
    df = pd.read_csv(io.BytesIO(raw), header=None, names=names, dtype=str)
    first = df.iloc[:, 0].str.strip()
    return df[first.str.match(r"^-?[0-9]")]          # ไฟล์บางเดือนมีหัวตาราง บางเดือนไม่มี


def _ms_to_ts(s):
    v = pd.to_numeric(s).astype("int64")
    v = np.where(v > 10**14, v // 1000, v)            # spot ตั้งแต่ 2025 เป็นไมโครวินาที
    return pd.to_datetime(v, unit="ms", utc=True)


def klines(symbol, market, interval):
    """market = 'spot' หรือ 'um' คืน DataFrame index = open_time (UTC)"""
    base = "spot" if market == "spot" else "futures/um"
    files = sorted(glob.glob(f"{BDATA}/{base}/monthly/klines/{symbol}/{interval}/*.zip"))
    if not files:
        raise FileNotFoundError(symbol, market, interval)
    df = pd.concat([_read_zip(f, KCOLS) for f in files])
    out = pd.DataFrame({c: pd.to_numeric(df[c]) for c in
                        ["close", "quote_volume", "taker_buy_quote_volume"]})
    out.index = _ms_to_ts(df["open_time"])
    return out[~out.index.duplicated()].sort_index()


def funding(symbol):
    files = sorted(glob.glob(f"{BDATA}/futures/um/monthly/fundingRate/{symbol}/*.zip"))
    df = pd.concat([_read_zip(f, ["calc_time", "interval_h", "rate"]) for f in files])
    out = pd.DataFrame({"interval_h": pd.to_numeric(df["interval_h"]),
                        "rate": pd.to_numeric(df["rate"])})
    out.index = _ms_to_ts(df["calc_time"]).round("min")
    return out[~out.index.duplicated()].sort_index()


def metrics(symbol):
    files = sorted(glob.glob(f"{BDATA}/futures/um/daily/metrics/{symbol}/*.zip"))
    parts = []
    for f in files:
        with zipfile.ZipFile(f) as z:
            parts.append(pd.read_csv(io.BytesIO(z.read(z.namelist()[0])),
                                     usecols=["create_time", "sum_open_interest"]))
    df = pd.concat(parts)
    df.index = pd.to_datetime(df["create_time"], utc=True)
    s = pd.to_numeric(df["sum_open_interest"], errors="coerce")
    s = s.where(s > 0)                                 # บางแถวเป็น 0 ซึ่งเป็นความผิดพลาดของไฟล์ (พบ 2026-12-10)
    return s[~s.index.duplicated()].sort_index()


def fred(series):
    df = pd.read_csv(f"{FRED_DIR}/{series}.csv", na_values=".")
    s = pd.Series(df.iloc[:, 1].values, index=pd.to_datetime(df.iloc[:, 0]).dt.tz_localize("UTC"))
    return s.dropna()
