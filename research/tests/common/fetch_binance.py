"""ดึงไฟล์ zip ย้อนหลังจาก data.binance.vision แบบขนาน ข้ามไฟล์ที่มีแล้ว

ใช้ร่วมกันใน research/tests/ (I-083, I-090, I-091) ข้อมูลดิบไม่ commit
python3 fetch_binance.py --out <dir> [--sets klines1h,funding,klines1m,metrics]
"""
import argparse, datetime as dt, os, sys, time, urllib.error, urllib.request, zipfile
from concurrent.futures import ThreadPoolExecutor

BASE = "https://data.binance.vision/data"
HE5 = ["BTCUSDT", "ETHUSDT", "BNBUSDT", "DOGEUSDT", "ADAUSDT"]   # ชุดเหรียญของ He et al.
MIN4 = ["BTCUSDT", "ETHUSDT", "SOLUSDT", "DOGEUSDT"]             # ชุดของ I-091


def months(a, b):
    y, m = a
    while (y, m) <= b:
        yield f"{y:04d}-{m:02d}"
        m += 1
        if m == 13:
            y, m = y + 1, 1


def days(a, b):
    d = a
    while d <= b:
        yield d.isoformat()
        d += dt.timedelta(days=1)


def targets(sets):
    t = []
    if "klines1h" in sets:
        for s in HE5:
            for mo in months((2020, 1), (2026, 11)):
                t.append(f"spot/monthly/klines/{s}/1h/{s}-1h-{mo}.zip")
                t.append(f"futures/um/monthly/klines/{s}/1h/{s}-1h-{mo}.zip")
    if "funding" in sets:
        for s in sorted(set(HE5 + MIN4)):
            for mo in months((2020, 1), (2026, 11)):
                t.append(f"futures/um/monthly/fundingRate/{s}/{s}-fundingRate-{mo}.zip")
    if "klines1m" in sets:
        for s in MIN4:
            for mo in months((2021, 1), (2026, 11)):
                t.append(f"spot/monthly/klines/{s}/1m/{s}-1m-{mo}.zip")
                t.append(f"futures/um/monthly/klines/{s}/1m/{s}-1m-{mo}.zip")
    if "metrics" in sets:
        for s in HE5:
            for d in days(dt.date(2020, 9, 1), dt.date(2026, 11, 30)):
                t.append(f"futures/um/daily/metrics/{s}/{s}-metrics-{d}.zip")
    return t


def get(rel, out):
    dst = os.path.join(out, rel)
    if os.path.exists(dst):
        return "have"
    if os.path.exists(dst + ".404"):
        return "404"
    os.makedirs(os.path.dirname(dst), exist_ok=True)
    for wait in (0, 5, 20, 60):
        time.sleep(wait)
        try:
            with urllib.request.urlopen(f"{BASE}/{rel}", timeout=120) as r:
                data = r.read()
            tmp = dst + ".part"
            with open(tmp, "wb") as f:
                f.write(data)
            zipfile.ZipFile(tmp).testzip()
            os.replace(tmp, dst)
            return "ok"
        except urllib.error.HTTPError as e:
            if e.code == 404:
                open(dst + ".404", "w").close()
                return "404"
        except Exception:
            pass
    return "fail"


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", required=True)
    ap.add_argument("--sets", default="klines1h,funding,klines1m,metrics")
    ap.add_argument("--workers", type=int, default=8)
    a = ap.parse_args()
    t = targets(a.sets.split(","))
    n = {"ok": 0, "have": 0, "404": 0, "fail": 0}
    with ThreadPoolExecutor(a.workers) as ex:
        for i, r in enumerate(ex.map(lambda x: get(x, a.out), t), 1):
            n[r] += 1
            if i % 500 == 0:
                print(i, len(t), n, flush=True)
    print("done", len(t), n, flush=True)
    sys.exit(1 if n["fail"] else 0)


if __name__ == "__main__":
    main()
