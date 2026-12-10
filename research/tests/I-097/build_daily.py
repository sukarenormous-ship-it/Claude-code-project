"""I-097: ดึง Binance BTCUSDT 1s klines กับ OKX BTC-USDT trades ทีละเดือน สรุปเป็นค่ารายวัน แล้วลบไฟล์ดิบ

python3 build_daily.py --work <โฟลเดอร์ชั่วคราว> --out daily_gamma.csv
เขียนต่อจากเดือนที่มีใน --out แล้ว (รันซ้ำได้)
"""
import argparse, datetime as dt, io, os, shutil, time, urllib.error, urllib.request, zipfile
from concurrent.futures import ThreadPoolExecutor
import numpy as np
import pandas as pd

BIN = "https://data.binance.vision/data/spot/monthly/klines/BTCUSDT/1s/BTCUSDT-1s-{ym}.zip"
OKX = "https://static.okx.com/cdn/okex/traderecords/trades/daily/{d8}/BTC-USDT-trades-{d}.zip"
FRESH = 5  # วินาที


def fetch(url, dst):
    for wait in (0, 5, 20, 60, 120):
        time.sleep(wait)
        try:
            with urllib.request.urlopen(url, timeout=300) as r:
                data = r.read()
            with open(dst, "wb") as f:
                f.write(data)
            zipfile.ZipFile(dst).testzip()
            return True
        except urllib.error.HTTPError as e:
            if e.code == 404:
                return False
        except Exception:
            pass
    raise RuntimeError(f"fetch failed: {url}")


def read_csv_zip(path, **kw):
    z = zipfile.ZipFile(path)
    return pd.read_csv(io.BytesIO(z.read(z.namelist()[0])), **kw)


def binance_month(path):
    df = read_csv_zip(path, header=None, usecols=[0, 4, 5], names=["t", "close", "vol"])
    df = df[pd.to_numeric(df.t, errors="coerce").notna()]
    t = df.t.astype("int64").values
    t = np.where(t > 10**14, t // 1000, t)  # ไมโครวินาทีตั้งแต่ 2025
    s = pd.Series(df.close.astype(float).values, index=pd.to_datetime(t, unit="ms", utc=True))
    s = s[df.vol.astype(float).values > 0]
    return s[~s.index.duplicated()]


def okx_files(paths):
    parts = []
    for p in paths:
        df = read_csv_zip(p, usecols=["price", "created_time"], encoding_errors="replace")
        parts.append(df)
    df = pd.concat(parts)
    df["sec"] = pd.to_datetime(df.created_time.astype("int64") // 1000 * 1000, unit="ms", utc=True)
    return df.groupby("sec").price.last().astype(float)


def daily_stats(b, o, month_start, month_end):
    grid = pd.date_range(month_start, month_end - pd.Timedelta(seconds=1), freq="s", tz="UTC")
    B = b.reindex(grid).ffill(limit=FRESH)
    O = o.reindex(grid).ffill(limit=FRESH)
    s = np.log(O) - np.log(B)
    rows = []
    for day, sd in s.groupby(s.index.normalize()):
        x = sd - sd.median()
        ax = x.abs()
        nxt = ax.shift(-1)
        ok = ax.notna() & nxt.notna()
        persist = ax[ok & (nxt >= ax)]
        bd = B[B.index.normalize() == day]
        b5 = bd.resample("5min").last().dropna()
        rv = float(np.sqrt((np.log(b5).diff() ** 2).sum()))
        rows.append({"date": day.date().isoformat(), "n_sec": int(sd.notna().sum()),
                     "median_s": float(sd.median()), "gamma": float(persist.quantile(0.95)) if len(persist) > 1000 else np.nan,
                     "q99_abs_x": float(ax.quantile(0.99)), "rv5m": rv})
    return rows


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--work", required=True)
    ap.add_argument("--out", required=True)
    ap.add_argument("--start", default="2022-01")
    ap.add_argument("--end", default="2026-11")
    a = ap.parse_args()
    done = set()
    if os.path.exists(a.out):
        done = set(pd.read_csv(a.out).date.str[:7])
    months = pd.period_range(a.start, a.end, freq="M")
    for m in months:
        ym = str(m)
        if ym in done:
            continue
        wd = os.path.join(a.work, ym); os.makedirs(wd, exist_ok=True)
        ms = pd.Timestamp(m.start_time, tz="UTC"); me = ms + pd.offsets.MonthBegin(1)
        bpath = os.path.join(wd, "bin.zip")
        fetch(BIN.format(ym=ym), bpath)
        days = pd.date_range(ms, me, freq="D")  # ไฟล์ของวัน D ครอบคลุม 16:00 UTC วัน D−1 ถึง 16:00 UTC วัน D
        def get(d):
            p = os.path.join(wd, f"okx-{d.date()}.zip")
            return p if fetch(OKX.format(d8=d.strftime("%Y%m%d"), d=d.date().isoformat()), p) else None
        with ThreadPoolExecutor(8) as ex:
            opaths = [p for p in ex.map(get, days) if p]
        b = binance_month(bpath)
        o = okx_files(opaths)
        rows = daily_stats(b, o, ms, me)
        pd.DataFrame(rows).to_csv(a.out, mode="a", header=not os.path.exists(a.out), index=False)
        shutil.rmtree(wd)
        print(ym, len(rows), "days", f"okx files {len(opaths)}/{len(days)}", flush=True)


if __name__ == "__main__":
    main()
