"""supply รายวันของ stablecoin จากไฟล์ JSON ของ stablecoins.llama.fi/stablecoin/<id>

ตั้งโฟลเดอร์ด้วยตัวแปร environment LLAMA_DIR (ไฟล์ชื่อ sc<id>.json) ดึงด้วย
curl -o sc1.json https://stablecoins.llama.fi/stablecoin/1   (USDT; USDC คือ 2)
"""
import json, os
import pandas as pd

LLAMA_DIR = os.environ.get("LLAMA_DIR", "llama")


def supply(sid, drop_today=True):
    j = json.load(open(os.path.join(LLAMA_DIR, f"sc{sid}.json")))
    s = pd.Series({pd.Timestamp(x["date"], unit="s", tz="UTC"): x["circulating"].get("peggedUSD")
                   for x in j["tokens"]}).sort_index().astype(float)
    return s.iloc[:-1] if drop_today else s


def mint(sid):
    """M_d = circ(d+1) − circ(d) และ m_d = M_d / circ(d) ประทับที่วัน d"""
    c = supply(sid)
    M = c.shift(-1) - c
    return pd.DataFrame({"circ": c, "M": M, "m": M / c}).dropna()


def big_mint(m, window=365, q=0.9, min_obs=180):
    out = pd.Series(float("nan"), index=m.index)
    for i, t in enumerate(m.index):
        prior = m[(m.index >= t - pd.Timedelta(days=window)) & (m.index < t)]
        if len(prior) >= min_obs:
            out.iloc[i] = float(m.iloc[i] >= prior.quantile(q))
    return out
