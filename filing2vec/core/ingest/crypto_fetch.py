"""ดึงราคาปิดรายวันของ crypto จากข้อมูลตลาดสาธารณะของ Binance (data-api.binance.vision) เป็น CSV date, asset, close

ไม่ต้องใช้บัญชีหรือ API key  ราคาเป็นคู่กับ USDT  วัน = วันตามเวลา UTC

command line:
  python -m core.ingest.crypto_fetch --top 80 --days 900 --out crypto_prices.csv
  python -m core.ingest.crypto_fetch --symbols BTC,ETH,SOL --days 365 --save-market crypto

CSV ที่ได้อัปโหลดเข้าแอปได้ทันที (ชนิด "CSV ราคา") หรือใช้ --save-market เพื่อบันทึกเข้าคลังราคาเลย
"""
from __future__ import annotations

import argparse
import json
import time
import urllib.error
import urllib.parse
import urllib.request

import pandas as pd

BASE = "https://data-api.binance.vision/api/v3"
UA = "filing2vec-crypto-fetch/0.1"
QUOTE = "USDT"
# ไม่ใช่สินทรัพย์ที่อยากดูการเคลื่อนไหว: เหรียญตรึงมูลค่า เงินตรา และเหรียญห่อที่ราคาตามตัวจริงแทบทุกจุด
STABLE = {"USDC", "FDUSD", "TUSD", "BUSD", "DAI", "USDP", "USDD", "PYUSD", "USD1", "USDE", "XUSD", "BFUSD", "RLUSD",
          "EUR", "EURI", "AEUR", "GBP", "TRY", "BRL", "ARS", "JPY", "PAXG", "XAUT",
          "WBTC", "WBETH", "WETH", "BNSOL", "STETH"}
LEVERAGED = ("UP", "DOWN", "BULL", "BEAR")
DAY_MS = 86_400_000


def _get(path: str, params: dict | None = None, retries: int = 3, pause: float = 0.15):
    url = f"{BASE}/{path}" + ("?" + urllib.parse.urlencode(params) if params else "")
    for attempt in range(retries):
        try:
            req = urllib.request.Request(url, headers={"User-Agent": UA})
            with urllib.request.urlopen(req, timeout=30) as r:
                time.sleep(pause)
                return json.loads(r.read())
        except urllib.error.HTTPError as e:
            if e.code in (418, 429) and attempt < retries - 1:   # ถูกจำกัดความถี่: รอแล้วลองใหม่
                time.sleep(5 * (attempt + 1))
                continue
            raise
        except (urllib.error.URLError, TimeoutError):
            if attempt == retries - 1:
                raise
            time.sleep(2 * (attempt + 1))


def is_candidate(base: str, bases: set[str] | None = None) -> bool:
    """ตัดเหรียญตรึงมูลค่า/เงินตรา/เหรียญห่อ และโทเคน leverage (BTCUP, ETHDOWN ...)

    โทเคน leverage = ชื่อเหรียญอื่นในรายการ (bases) ต่อท้ายด้วย UP/DOWN/BULL/BEAR
    ดูจากชื่ออย่างเดียวไม่ได้ เพราะเหรียญจริงบางตัวลงท้ายแบบเดียวกัน (SYRUP, JUP)
    """
    if base in STABLE:
        return False
    return not any(base.endswith(s) and base[:-len(s)] in (bases or ()) for s in LEVERAGED)


def top_symbols(n: int = 80, tickers: list[dict] | None = None) -> list[str]:
    """ชื่อเหรียญ (ไม่มี USDT ต่อท้าย) ที่มูลค่าซื้อขาย 24 ชั่วโมงสูงสุด n ตัว"""
    tickers = tickers if tickers is not None else _get("ticker/24hr")
    rows = [(t["symbol"][:-len(QUOTE)], float(t["quoteVolume"])) for t in tickers
            if t["symbol"].endswith(QUOTE) and float(t.get("quoteVolume") or 0) > 0]
    bases = {b for b, _ in rows}
    rows = [(b, v) for b, v in rows if is_candidate(b, bases)]
    return [b for b, _ in sorted(rows, key=lambda r: -r[1])[:n]]


def klines_to_frame(asset: str, klines: list[list]) -> pd.DataFrame:
    """แถว kline ของ Binance: [เวลาเปิด ms, open, high, low, close, ...] -> date, asset, close"""
    if not klines:
        return pd.DataFrame({"date": pd.to_datetime([]), "asset": pd.Series([], dtype=str),
                             "close": pd.Series([], dtype=float)})
    t = pd.DataFrame({"date": pd.to_datetime([k[0] for k in klines], unit="ms").normalize(),
                      "asset": asset, "close": [float(k[4]) for k in klines]})
    return t[t["close"] > 0]


def fetch_daily(asset: str, days: int = 900, end_ms: int | None = None) -> pd.DataFrame:
    """ราคาปิดรายวันย้อนหลัง days วัน (ไม่รวมวันปัจจุบันที่ยังไม่ปิด)  เหรียญที่เพิ่งเข้าตลาดได้เท่าที่มี"""
    end_ms = end_ms or (int(time.time() * 1000) // DAY_MS) * DAY_MS - 1   # สิ้นวันเมื่อวาน (UTC)
    start = end_ms + 1 - days * DAY_MS
    parts = []
    while start <= end_ms:
        k = _get("klines", {"symbol": asset + QUOTE, "interval": "1d", "startTime": start, "endTime": end_ms,
                            "limit": 1000})
        if not k:
            break
        parts.append(klines_to_frame(asset, k))
        start = k[-1][0] + DAY_MS
        if len(k) < 1000:
            break
    parts = [p for p in parts if len(p)]
    return pd.concat(parts, ignore_index=True) if parts else klines_to_frame(asset, [])


def fetch_prices(symbols: list[str], days: int = 900, progress=None) -> tuple[pd.DataFrame, list[str]]:
    """คืน (ตารางราคา, รายชื่อที่ดึงไม่ได้)"""
    out, failed = [], []
    for i, s in enumerate(symbols):
        try:
            t = fetch_daily(s.upper(), days)
        except (urllib.error.URLError, urllib.error.HTTPError, TimeoutError, ValueError):
            t = None
        if t is None or t.empty:      # ไม่มีคู่ USDT หรือยังไม่มีราคาในช่วงนี้
            failed.append(s)
        else:
            out.append(t)
        if progress:
            progress(i + 1, len(symbols), s)
    df = pd.concat(out, ignore_index=True) if out else klines_to_frame("", [])
    return df.sort_values(["date", "asset"]).reset_index(drop=True), failed


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--top", type=int, default=80, help="จำนวนเหรียญตามมูลค่าซื้อขาย (ใช้เมื่อไม่ระบุ --symbols)")
    ap.add_argument("--symbols", help="รายชื่อเหรียญคั่นด้วย , เช่น BTC,ETH,SOL")
    ap.add_argument("--days", type=int, default=900)
    ap.add_argument("--out", help="ไฟล์ CSV ที่จะเขียน")
    ap.add_argument("--save-market", help="บันทึกเข้าคลังราคาชื่อนี้ด้วย")
    ap.add_argument("--data-dir")
    a = ap.parse_args()
    if not (a.out or a.save_market):
        ap.error("ต้องระบุ --out หรือ --save-market")
    symbols = [s.strip().upper() for s in a.symbols.split(",") if s.strip()] if a.symbols else top_symbols(a.top)
    df, failed = fetch_prices(symbols, a.days,
                              progress=lambda i, n, s: print(f"\r[{i}/{n}] {s:<12}", end="", flush=True))
    print(f"\n{df['asset'].nunique()} เหรียญ · {df['date'].nunique()} วัน · {len(df):,} แถว"
          + (f" · ดึงไม่ได้: {', '.join(failed)}" if failed else ""))
    if a.out:
        df.assign(date=df["date"].dt.strftime("%Y-%m-%d")).to_csv(a.out, index=False)
        print(f"เขียน {a.out}")
    if a.save_market:
        from ..store import Store

        Store(a.data_dir).add_prices(a.save_market, df)
        print(f"บันทึกเข้าคลังราคา {a.save_market}")


if __name__ == "__main__":
    main()
