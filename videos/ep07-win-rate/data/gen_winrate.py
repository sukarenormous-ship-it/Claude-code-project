"""Every number the "probability for trading" episode states. Reads prices.npz (daily closes, Yahoo Finance, fetched 2026-12-30), writes winrate.json.

Fixed before looking at any result (2026-12-30):
  belief       a system that wins more often leaves more money.
  often wins   sell at the first close 2% or more above the buy; if it falls, wait until a close 18% or more below.
  seldom wins  the other way round: sell at the first close 2% or more below the buy; let a gain run until 18% or more above.
  both         after a sale buy again at the same close, so both own the same thing on every day. Known in advance, by arithmetic: before fees
               both must end with exactly the money of buying and holding. What is not known: how often each one wins, and the size of its wins and losses.
  what it says if the win rates are far apart and the money is the same, the win rate alone says nothing about the money.
  sum          with no drift, the chance of reaching +2 before -18 is 18 / (2 + 18) = 90%.
  market       S&P 500 from 1970 first; then the other seven.
  losing case  the same often-wins system in a market that fell: Nikkei 225, first trading day of 1990 to last of 2009 (two whole decades, chosen
               because the market is known to have fallen: one case is enough to show that a high win rate can lose; it says nothing about how often).
  no skill     start the often-wins system on every single day of the history: in how many does the 2% come first?
  other sizes  1/9, 3/27, 5/45 (also 90% by the sum) and 10/10 (50%).
  few trades   100 people toss a fair coin 10 times: how many win 7 or more? exact binomial.
Added after the first results and a reader's objection (the coin compares with 50%, but this system wins 90% with no skill at all):
  ten in a row 100 people use the often-wins system 10 times each on a price that moves like a coin toss: how many win all 10? 0.9 ** 10.
Price only: no dividends. Fee, where it is counted, 0.1% each way.
"""
import json
from math import comb
import numpy as np
from codecraft import signals as S

FEE = 0.001

def trades(c, up, down):
    """Returns of the finished trades, in per cent, and what is left of the unfinished last one (as a growth factor)."""
    out, days, b = [], [], 0
    for i in range(1, len(c)):
        r = c[i] / c[b] - 1
        if r >= up / 100 or r <= -down / 100:
            out.append(r); days.append(i - b); b = i
    return np.array(out), np.array(days), c[-1] / c[b]

def streak(lost):
    best = now = 0
    for x in lost: now = now + 1 if x else 0; best = max(best, now)
    return best

def report(c, up, down):
    r, days, rest = trades(c, up, down); w = r > 0
    p, win, loss = w.mean(), r[w].mean() * 100 if w.any() else None, r[~w].mean() * 100 if (~w).any() else None
    return {"trades": len(r), "won": int(w.sum()), "won_pct": round(float(p * 100), 1), "avg_win_pct": round(float(win), 2) if win is not None else None,
            "avg_loss_pct": round(float(loss), 2) if loss is not None else None, "expected_per_trade_pct": round(float(r.mean() * 100), 3),
            "days_avg": round(float(days.mean()), 1), "longest_losing_run": streak(~w), "money_from_100": round(float(np.prod(1 + r) * rest * 100), 1),
            "money_from_100_after_fee": round(float(np.prod((1 + r) * (1 - FEE) ** 2) * rest * (1 - FEE) * 100), 1)}

def share_first(c, up, down):
    """Of every possible start day: how many reach +up before -down (starts that reach neither are left out)."""
    won = lost = 0
    for b in range(len(c) - 1):
        r = c[b + 1:] / c[b] - 1; u, d = np.argmax(r >= up / 100), np.argmax(r <= -down / 100)
        hu, hd = r[u] >= up / 100, r[d] <= -down / 100
        if hu and (not hd or u < d): won += 1
        elif hd: lost += 1
    return round(won / (won + lost) * 100, 1)

prices = S.load_prices("prices.npz"); out = {"markets": {}, "sizes": {}}
for name, m in prices.items():
    out["markets"][name] = {"from": m.day(0), "to": m.day(-1), "hold_from_100": round(float(m.close[-1] / m.close[0] * 100), 1),
                            "often": report(m.close, 2, 18), "seldom": report(m.close, 18, 2)}
sp = prices["S&P 500"].close
for up, down in ((1, 9), (3, 27), (5, 45), (10, 10)): out["sizes"][f"{up}/{down}"] = report(sp, up, down)
out["any_start_day_wins_pct"] = share_first(sp, 2, 18)
nk = prices["Nikkei 225"]; day = np.array([nk.day(i) for i in range(len(nk.close))]); part = (day >= "1990-01-01") & (day <= "2009-12-31")
c = nk.close[part]; out["nikkei_1990_2009"] = {"from": day[part][0], "to": day[part][-1], "hold_from_100": round(float(c[-1] / c[0] * 100), 1), "often": report(c, 2, 18), "seldom": report(c, 18, 2)}
out["coins"] = {"7_or_more_of_10_pct": round(sum(comb(10, k) for k in range(7, 11)) / 2 ** 10 * 100, 1), "70_or_more_of_100_pct": round(sum(comb(100, k) for k in range(70, 101)) / 2 ** 100 * 100, 4)}
out["no_skill_10_of_10_pct"] = round((18 / 20) ** 10 * 100, 1)
json.dump(out, open("winrate.json", "w"), indent=1)
if __name__ == "__main__":
    for n, v in out["markets"].items(): print(n, v["from"], "hold", v["hold_from_100"]); print("   often ", v["often"]); print("   seldom", v["seldom"])
    for k in ("sizes", "any_start_day_wins_pct", "nikkei_1990_2009", "coins", "no_skill_10_of_10_pct"): print(k, json.dumps(out[k], indent=0).replace("\n", " "))
