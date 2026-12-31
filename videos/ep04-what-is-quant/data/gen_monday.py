"""Does the S&P 500 fall on Mondays?
Fixed before looking at any result (2026-12-30):
  belief    the market tends to fall on Mondays
  measure   average change from the previous close to Monday's close, against the other weekdays
  old data  1970-1979: what could be seen before French (1980) published the Monday effect
  new data  1980-2026: everything after it
  pass mark of 100 people who pick as many days without looking at the calendar, fewer than 5 do as badly
Reads prices.npz (daily closes from Yahoo Finance, not in the repository) and writes monday.json.
"""
import json
from datetime import datetime
from zoneinfo import ZoneInfo
import numpy as np
z = np.load("prices.npz"); t, p = z["t0"], z["p0"]
d = [datetime.fromtimestamp(int(x), ZoneInfo("America/New_York")).date() for x in t]
r = (p[1:] / p[:-1] - 1) * 100; day = np.array([x.weekday() for x in d[1:]]); yr = np.array([x.year for x in d[1:]])
rng = np.random.default_rng(1)
def test(lo, hi):
    m = (yr >= lo) & (yr <= hi); x, w = r[m], day[m]; mon = x[w == 0]; oth = x[w != 0]; n = len(mon)
    draws = np.array([x[rng.permutation(len(x))[:n]].mean() for _ in range(20000)])
    return dict(years=f"{lo}-{hi}", mondays=n, monday_pct=round(mon.mean(), 4), others_pct=round(oth.mean(), 4), all_pct=round(x.mean(), 4),
                monday_down_share=round((mon < 0).mean() * 100, 1), others_down_share=round((oth < 0).mean() * 100, 1),
                as_bad_of_100=round((draws <= mon.mean()).mean() * 100, 2), by_day=[round(x[w == k].mean(), 3) for k in range(5)],
                monday_median=round(float(np.median(mon)), 3), others_median=round(float(np.median(oth)), 3))
out = {"from": str(d[0]), "to": str(d[-1]), "weekdays": [int((day == k).sum()) for k in range(7)], "planned": [test(1970, 1979), test(1980, 2026)],
       "looked_at_later": [test(a, b) for a, b in ((1980, 1989), (1990, 1999), (2000, 2009), (2010, 2019), (2020, 2026), (1970, 2026), (1990, 2026))]}
json.dump(out, open("monday.json", "w"), indent=1)
