"""Looked at after the main result was known: does it hold in every period, and why does it happen?"""
import json, numpy as np
from codecraft import signals as S
import gen_macd as G
P = G.prices; out = {}
def yrs(m): return np.array([int(str(np.datetime64(int(t), "s").astype("datetime64[Y]"))) for t in m.time])
m = P["S&P 500"]; y = yrs(m); out["sp_by_period"] = {}
for lo, hi in ((1970,1979),(1980,1989),(1990,1999),(2000,2009),(2010,2019),(2020,2026)):
    t = S.after(S.between(G.buy(m), G.sell(m)), m.close, 1, "up", among=(y >= lo) & (y <= hi)); out["sp_by_period"][f"{lo}-{hi}"] = [t["after_pct"], t["normal_pct"], round(t["p"]*100, 1)]
b = P["Bitcoin"]; n = len(b.close)
out["bitcoin_halves"] = {k: [b.day(i0), b.day(i1), *(lambda t: (t["after_pct"], t["normal_pct"], round(t["p"]*100, 1)))(S.after(S.between(G.buy(b), G.sell(b)), b.close, 1, "up", among=(np.arange(n) >= i0) & (np.arange(n) <= i1)))] for k, i0, i1 in (("first", 0, n//2-1), ("second", n//2, n-1))}
out["late"] = {}
for name, q in P.items():
    c = q.close; w = np.lib.stride_tricks.sliding_window_view(c, 21); rise = np.r_[np.full(20, np.nan), (c[20:]/w.min(1)-1)*100]; fall = np.r_[np.full(20, np.nan), (c[20:]/w.max(1)-1)*100]
    pos = np.r_[np.full(20, np.nan), (c[20:]-w.min(1))/np.maximum(w.max(1)-w.min(1), 1e-9)*100]
    B, L = G.buy(q), G.sell(q)
    e = np.minimum(np.flatnonzero(B)+1, len(c)-1)
    out["late"][name] = {"rise_from_20d_low_at_buy": round(float(np.nanmean(rise[B])), 2), "any_day": round(float(np.nanmean(rise)), 2), "place_in_20d_range_at_buy": round(float(np.nanmean(pos[B]))), "place_any_day": round(float(np.nanmean(pos))), "place_at_sell": round(float(np.nanmean(pos[L])))}
h = S.between(G.buy(m), G.sell(m)); c = m.close; r = c[2:]/c[1:-1]-1; k = h[:-2]
best = np.argsort(-r)[:20]; worst = np.argsort(r)[:20]
out["sp_best20_days_outside"] = int((~k[best]).sum()); out["sp_worst20_days_outside"] = int((~k[worst]).sum())
out["sp_out_day_pct"] = round(float(r[~k].mean()*100), 4)
# the same number of in-and-out days slid along the history: how the 100 people end up in money
n1 = len(r); g = np.log1p(r); hit = k.astype(float)
end = np.fft.irfft(np.fft.rfft(g)*np.conj(np.fft.rfft(hit)), n1); others = np.exp(end[1:]); mine = np.exp(end[0])
out["sp_money"] = {"macd_100_becomes": round(100*mine), "others_median": round(100*float(np.median(others))), "others_10_90": [round(100*float(np.quantile(others, q))) for q in (.1, .9)], "others_as_good_of_100": round(float((others >= mine).mean()*100), 1), "hold_100_becomes": round(100*float(np.exp(g.sum())))}
json.dump(out, open("look_later.json", "w"), indent=1); print(json.dumps(out, indent=1)); print(json.dumps(G.out["trades"]["S&P 500"])); print(json.dumps(G.out["trades"]["Bitcoin"]))
