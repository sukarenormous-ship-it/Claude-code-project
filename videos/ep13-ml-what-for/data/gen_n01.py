"""Every number the episode "what can machine learning answer in trading" states from prices. Reads prices.npz, writes n01_summary.json.

Fixed before looking at any result (2027-01-02):
  question     with the same simple method ("the same as the last period"), which is easier to guess: how hard the market
               will swing, or which way it will go?
  period       blocks of 5 trading days that do not overlap, counted from the first day of each history (1 and 21 days as a check)
  swing        the average size of the daily % change in the block, sign ignored
  "hard"       the swing is above the middle value (median) of every earlier block; the first 52 blocks only build that middle value
  direction    "up" when the last close of the block is above the last close before the block
  method       guess that this block is the same as the one before it
  compare      saying "soft" every time, "hard" every time, "up" every time, "down" every time: the better one of each pair
  markets      the channel's eight, the S&P 500 told first; also the S&P 500 from 1999 to 2018, the period of the first outline
Price only: no dividends.
"""
import json

import numpy as np
from codecraft import signals as S

WARM = 52


def blocks(close, n):
    r = np.abs(close[1:] / close[:-1] - 1) * 100
    k = len(r) // n
    swing = r[:k * n].reshape(k, n).mean(axis=1)
    ends = close[n::n][:k]
    starts = close[0::n][:k]
    return swing, ends > starts


def one(close, n=5):
    swing, up = blocks(close, n)
    hard = np.array([swing[i] > np.median(swing[:i]) for i in range(WARM, len(swing))])
    up = up[WARM:]
    pct = lambda x: round(float(np.mean(x)) * 100, 1)
    return {"blocks_judged": int(len(hard) - 1),
            "swing_same_as_last_pct": pct(hard[1:] == hard[:-1]),
            "swing_always_soft_pct": pct(~hard[1:]), "swing_always_hard_pct": pct(hard[1:]),
            "way_same_as_last_pct": pct(up[1:] == up[:-1]),
            "way_always_up_pct": pct(up[1:]), "way_always_down_pct": pct(~up[1:])}


def cut(m, a, b):
    d = m.time.astype("datetime64[s]").astype("datetime64[D]")
    return m.close[(d >= np.datetime64(a)) & (d <= np.datetime64(b))]


if __name__ == "__main__":
    prices = S.load_prices("prices.npz")
    out = {"settings": {"block_days": 5, "warm_blocks": WARM},
           "main": {name: one(m.close) for name, m in prices.items()},
           "sp500_1999_2018": one(cut(prices["S&P 500"], "1999-01-01", "2018-12-31")),
           "other_lengths": {str(n): one(prices["S&P 500"].close, n) for n in (1, 21)}}
    json.dump(out, open("n01_summary.json", "w"), ensure_ascii=False, indent=1)
    for k, v in out["main"].items(): print(k, v)
    print("1999-2018", out["sp500_1999_2018"]); print(out["other_lengths"])
