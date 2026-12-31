"""A first look at real prices for the later episodes of the linear regression series: does each belief hold, so which angle can it have?
Writes series_look.json. Each episode still makes its own data script; this one only decides what the plan may promise.

Fixed before looking at any result (2026-12-31):
  beta      belief: the beta in the app tells how hard this share will move with the market.
            Daily changes of 14 large Thai companies on TDEX, one line a calendar year (200 days or more). How far next year's beta lands from
            this year's, against guessing 1 for every share. Companies that are large today: a choice made with hindsight, to be said.
  prices    belief: two charts that move together belong together.
            Coins: 1,000 pairs of made-up prices, 2,500 steps each, steps drawn separately (seed 9). How often R squared is 50% or more,
            with the prices themselves and with their changes. Real: the 28 pairs of the channel's eight markets, both ways.
  channel   belief: price at the lower edge of a linear regression channel bounces, at the upper edge it falls back.
            TradingView's channel: line through the last 100 closes, edges 2 standard deviations away. First close outside an edge, next
            20 trading days, the channel's eight markets, pass mark as always (codecraft.signals).
  pair      belief: two companies in one business drift apart, then come back.
            KBANK-BBL, KBANK-KTB, PTT-PTTEP. Line through the last 250 days of log prices; the day the gap first passes 2 standard deviations,
            hold the gap with that day's slope for 20 days, bet on it closing. Same pass mark: the same days shifted along the history.
  one day   how much a single day can move the line of ep09: the day that changes the slope most when left out.
Price only: no dividends, fee or slippage. PTTEP counts from 2005-09-30: before that Yahoo repeats one price for 509 days (seen after the first run).
"""
import json

import numpy as np

from codecraft import signals as S

EIGHT = ["S&P 500", "Nasdaq 100", "Nikkei 225", "ทองคำ", "Bitcoin", "TDEX", "PTT", "AOT"]
THAI = ["PTT", "AOT", "KBANK", "BBL", "KTB", "PTTEP", "ADVANC", "CPALL", "SCC", "BDMS", "CPN", "HMPRO", "DELTA", "BH"]


def days(m):
    return m.time.astype("datetime64[s]").astype("datetime64[D]")


def slope_r2(x, y):
    c = np.cov(x, y, bias=True)
    return c[0, 1] / c[0, 0], 100 * c[0, 1] ** 2 / (c[0, 0] * c[1, 1])


def together(a, b, since="1970-01-01"):
    """Closes of two markets on the days both traded."""
    _, i, j = np.intersect1d(days(a), days(b), return_indices=True)
    keep = days(a)[i] >= np.datetime64(since)
    return a.close[i][keep], b.close[j][keep], days(a)[i][keep]


def change(p):
    return 100 * (p[1:] / p[:-1] - 1)


def beta(prices):
    rows, table = [], {}
    for name in THAI:
        market, share, d = together(prices["TDEX"], prices[name])
        x, y, year = change(market), change(share), d[1:].astype("datetime64[Y]").astype(int) + 1970
        real = (np.abs(x) < 20) & (np.abs(y) < 31)                     # a Thai share cannot move more than 30% in a day
        b = {int(k): slope_r2(x[(year == k) & real], y[(year == k) & real]) for k in np.unique(year) if ((year == k) & real).sum() >= 200}
        table[name] = {k: round(v[0], 2) for k, v in b.items()}
        rows += [(v[0], b[k + 1][0], v[1]) for k, v in b.items() if k + 1 in b]
    now, then, r2 = np.array(rows).T
    high, low = now >= np.quantile(now, 2 / 3), now <= np.quantile(now, 1 / 3)
    return {"pairs_of_years": len(rows), "miss_using_last_year": round(np.mean(np.abs(then - now)), 3), "miss_guessing_1": round(np.mean(np.abs(then - 1)), 3),
            "miss_halfway_to_1": round(np.mean(np.abs(then - (now + 1) / 2)), 3), "correlation": round(np.corrcoef(now, then)[0, 1], 2),
            "median_r2_pct": round(np.median(r2), 1), "highest_third": [round(now[high].mean(), 2), round(then[high].mean(), 2)],
            "lowest_third": [round(now[low].mean(), 2), round(then[low].mean(), 2)], "by_year": table}


def made_up_prices(pairs=1000, steps=2500):
    rng = np.random.default_rng(9)
    level, moves = [], []
    for _ in range(pairs):
        a, b = rng.choice([-1.0, 1.0], (2, steps))
        level.append(slope_r2(np.cumsum(a), np.cumsum(b))[1])
        moves.append(slope_r2(a, b)[1])
    level, moves = np.array(level), np.array(moves)
    return {"pairs": pairs, "steps": steps, "prices_r2_50_or_more_of_100": round(100 * np.mean(level >= 50), 1), "prices_median_r2": round(np.median(level), 1),
            "prices_highest_r2": round(level.max(), 1), "prices_r2_above_7_of_100": round(100 * np.mean(level > 7), 1),
            "changes_r2_50_or_more_of_100": round(100 * np.mean(moves >= 50), 1), "changes_highest_r2": round(moves.max(), 2)}


def real_pairs(prices):
    out = {}
    for i, a in enumerate(EIGHT):
        for b in EIGHT[i + 1:]:
            x, y, _ = together(prices[a], prices[b])
            out[f"{a} / {b}"] = [round(slope_r2(x, y)[1], 1), round(slope_r2(change(x), change(y))[1], 1)]
    v = np.array(list(out.values()))
    return {"pairs": out, "median_prices_r2": round(np.median(v[:, 0]), 1), "median_changes_r2": round(np.median(v[:, 1]), 1), "prices_50_or_more": int((v[:, 0] >= 50).sum()),
            "changes_50_or_more": int((v[:, 1] >= 50).sum())}


def where_in_channel(close, n=100):
    """How many standard deviations the last close lies from the line through the last n closes, for every day."""
    t = np.arange(n) - (n - 1) / 2
    out = np.full(len(close), np.nan)
    w = np.lib.stride_tricks.sliding_window_view(close, n)
    mean, slope = w.mean(1), w @ t / (t @ t)
    left = w - mean[:, None] - slope[:, None] * t
    out[n - 1:] = left[:, -1] / left.std(1)
    return out


def channel(prices):
    rules = {"lower_edge_buy": S.Rule(lambda m: S.crosses_below(where_in_channel(m.close), -2), "up"),
             "upper_edge_sell": S.Rule(lambda m: S.crosses_above(where_in_channel(m.close), 2), "down")}
    return S.test_all({k: prices[k] for k in EIGHT}, rules, days=20)


def pair(prices, a, b, n=250, hold=20):
    x, y, d = together(prices[a], prices[b], "2005-09-30" if "PTTEP" in (a, b) else "1970-01-01")
    x, y = np.log(x), np.log(y)
    wx, wy = (np.lib.stride_tricks.sliding_window_view(v, n) for v in (x, y))
    dx = wx - wx.mean(1)[:, None]
    s = (dx * wy).sum(1) / (dx ** 2).sum(1)
    left = wy - wy.mean(1)[:, None] - s[:, None] * dx
    wide = left.std(1)
    z = np.r_[np.full(n - 1, np.nan), left[:, -1] / np.where(wide > 1e-9, wide, np.nan)]          # a price that stood still has no gap to measure
    s = np.r_[np.full(n - 1, np.nan), s]
    ok = np.arange(n, len(x) - hold - 1)
    gain = 100 * ((y[ok + 1 + hold] - y[ok + 1]) - s[ok] * (x[ok + 1 + hold] - x[ok + 1]))       # in from the next close, slope of the signal day
    side = np.where((z[ok] > 2) & (z[ok - 1] <= 2), -1.0, 0.0) + np.where((z[ok] < -2) & (z[ok - 1] >= -2), 1.0, 0.0)
    hit = np.flatnonzero(side)
    made = np.mean(gain[hit] * side[hit])
    others = np.array([np.mean(gain[(hit + k) % len(ok)] * side[hit]) for k in range(hold, len(ok) - hold)])
    return {"from": str(d[n]), "to": str(d[-1]), "signals": len(hit), "average_pct": round(made, 2), "closed_of_100": round(100 * np.mean(gain[hit] * side[hit] > 0)),
            "others_as_good_of_100": round(100 * np.mean(others >= made), 1), "slope_range": [round(np.nanmin(s), 2), round(np.nanmax(s), 2)]}


def one_day(prices):
    us, th = prices["S&P 500"], prices["TDEX"]
    ud, td = days(us), days(th)
    first = np.datetime64("2008-12-09")
    rows = []
    for i in range(1, len(td)):
        a, b = np.searchsorted(ud, td[i - 1]) - 1, np.searchsorted(ud, td[i]) - 1
        if b - a == 1 and td[i] >= first:
            rows.append((i, 100 * (us.close[b] / us.close[a] - 1), 100 * (th.close[i] / th.close[i - 1] - 1)))
    at, x, y = np.array(rows).T
    full = slope_r2(x, y)[0]
    without = np.array([slope_r2(np.delete(x, k), np.delete(y, k))[0] for k in range(len(x))])
    k = int(np.argmax(np.abs(without - full)))
    return {"slope": round(full, 3), "without_it": round(without[k], 3), "day": str(td[int(at[k])]), "night_pct": round(x[k], 1), "day_pct": round(y[k], 1)}


prices = S.load_prices("prices.npz")
out = {"beta": beta(prices), "made_up_prices": made_up_prices(), "real_pairs": real_pairs(prices), "channel": channel(prices),
       "pair": {f"{a}-{b}": pair(prices, a, b) for a, b in (("KBANK", "BBL"), ("KBANK", "KTB"), ("PTT", "PTTEP"))}, "one_day": one_day(prices)}
json.dump(out, open("series_look.json", "w"), ensure_ascii=False, indent=1, default=float)
