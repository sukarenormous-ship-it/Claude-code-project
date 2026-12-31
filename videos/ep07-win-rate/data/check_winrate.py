"""The main numbers of winrate.json worked out a second way: straight from the file, with whole-number price ratios and no shared code."""
import json, math
import numpy as np
z = np.load("prices.npz"); names = [str(n) for n in z["names"]]; J = json.load(open("winrate.json"))
def walk(p, top, bottom):
    start, wins, losses, gain, pain, money, run, worst = p[0], 0, 0, [], [], 100.0, 0, 0
    for x in p[1:]:
        ratio = x / start
        if ratio >= 1 + top or ratio <= 1 - bottom:
            money *= ratio
            if ratio > 1: wins += 1; gain.append(ratio - 1); run = 0
            else: losses += 1; pain.append(ratio - 1); run += 1; worst = max(worst, run)
            start = x
    return wins, losses, 100 * sum(gain) / len(gain), 100 * sum(pain) / len(pain), money * p[-1] / start, worst
def same(a, r):
    w, l, g, d, m, s = a
    ok = w == r["won"] and w + l == r["trades"] and abs(g - r["avg_win_pct"]) < .01 and abs(d - r["avg_loss_pct"]) < .01 and abs(m - r["money_from_100"]) < .1 and s == r["longest_losing_run"]
    return ok, a
for i, n in enumerate(names):
    p = [float(x) for x in z[f"p{i}"]]
    for k, t, b in (("often", .02, .18), ("seldom", .18, .02)): print(n, k, *same(walk(p, t, b), J["markets"][n][k]))
i = names.index("Nikkei 225"); d = np.array(z[f"t{i}"], "datetime64[s]").astype("datetime64[Y]").astype(int) + 1970
p = [float(x) for x, y in zip(z[f"p{i}"], d) if 1990 <= y <= 2009]; print("nikkei 90-09", *same(walk(p, .02, .18), J["nikkei_1990_2009"]["often"]))
print("coins", 100 * sum(math.factorial(10) / math.factorial(k) / math.factorial(10 - k) for k in (7, 8, 9, 10)) / 1024)
r = J["nikkei_1990_2009"]["often"]; print("nikkei expected", r["won"] / r["trades"] * r["avg_win_pct"] + (1 - r["won"] / r["trades"]) * r["avg_loss_pct"], "break-even win rate", -r["avg_loss_pct"] / (r["avg_win_pct"] - r["avg_loss_pct"]))
r = J["markets"]["S&P 500"]["often"]; print("one loss eats", -r["avg_loss_pct"] / r["avg_win_pct"], "wins; compounded", math.log(1 + r["avg_loss_pct"] / 100) / -math.log(1 + r["avg_win_pct"] / 100))
