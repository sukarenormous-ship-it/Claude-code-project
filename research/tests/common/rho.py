"""ρ รายชั่วโมงตาม Equation 17 ของ He et al. (การ์ด 2022-he-perpetual-futures-fundamentals)

ρ = κ·(F − S)/F + sgn(ι − r)·γ − r ต่อรอบ 8 ชั่วโมง แล้วคูณ 3 × 365 เป็นต่อปี
κ = 1, ι = 0.01%, γ = 0.05%, r = DTB3 / (3 × 365)
"""
import numpy as np
import pandas as pd
import load

HE5 = ["BTCUSDT", "ETHUSDT", "BNBUSDT", "DOGEUSDT", "ADAUSDT"]
KAPPA, IOTA, GAMMA, PER_YEAR = 1.0, 0.0001, 0.0005, 3 * 365


def hourly_rho(symbol, r_annual=None):
    S = load.klines(symbol, "spot", "1h")["close"]
    F = load.klines(symbol, "um", "1h")["close"]
    j = pd.concat({"S": S, "F": F}, axis=1).dropna()
    if r_annual is None:
        r_annual = load.fred("DTB3") / 100
    r = r_annual.reindex(j.index.floor("D")).ffill()
    r = pd.Series(r.values, index=j.index).ffill().bfill() / PER_YEAR
    rho8 = KAPPA * (j.F - j.S) / j.F + np.sign(IOTA - r) * GAMMA - r
    return pd.DataFrame({"rho": rho8 * PER_YEAR, "S": j.S, "F": j.F})


def all_hourly(symbols=HE5):
    r = load.fred("DTB3") / 100
    r = r.resample("D").ffill()
    return {s: hourly_rho(s, r) for s in symbols}
