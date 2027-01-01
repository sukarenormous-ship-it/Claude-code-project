"""The main numbers of night_summary.json worked out a second way: dates in dictionaries, numpy's own polyfit and corrcoef, and the line of the
drinks stall found by trying slopes. Also how the answer moves when the wildest days are left out, and what one single day can do to the line."""
import datetime as dt
import json

import numpy as np

z = np.load("prices.npz")
names = [str(n) for n in z["names"]]


def closes(name):
    i = names.index(name)
    return {dt.datetime.fromtimestamp(int(t), dt.timezone.utc).date(): float(p) for t, p in zip(z[f"t{i}"], z[f"p{i}"])}


said = json.load(open("night_summary.json"))
us, th = closes("S&P 500"), sorted(closes("TDEX").items())
rows = []
for (d0, c0), (d1, c1) in zip(th, th[1:]):
    if d1 < dt.date.fromisoformat(said["from"]):
        continue
    between = [d for d in (d0 + dt.timedelta(k) for k in range((d1 - d0).days)) if d in us]
    if len(between) == 1:
        before = us[max(q for q in (between[0] - dt.timedelta(k) for k in range(1, 9)) if q in us)]
        rows.append(((us[between[0]] / before - 1) * 100, (c1 / c0 - 1) * 100))
x, y = np.array(rows).T
b, a = np.polyfit(x, y, 1)
r2, s = 100 * np.corrcoef(x, y)[0, 1] ** 2, said["whole"]
ok = len(x) == s["days"] and abs(b - s["slope"]) < 0.0006 and abs(a - s["start_pct"]) < 0.0006 and abs(r2 - s["r2_pct"]) < 0.006
print("TDEX", len(x), round(b, 3), round(a, 3), round(r2, 2), "same" if ok else f"DIFFERENT {s}")
wrong = [abs(np.polyfit(np.roll(x, k), y, 1)[0]) for k in range(20, len(x) - 20)]
print("wrong pairings", len(wrong), "steepest", round(max(wrong), 3), "same" if (len(wrong), round(max(wrong), 3)) == (s["others"], s["steepest_other"]) else "DIFFERENT")
calm = np.abs(y) < 5
print("without the", (~calm).sum(), "days that moved 5% or more: slope", round(np.polyfit(x[calm], y[calm], 1)[0], 3))
heat, cups = np.array(said["stall"]["heat"]), np.array(said["stall"]["cups"])
tries = [(np.sum((cups - cups.mean() - k * (heat - heat.mean())) ** 2), k) for k in np.arange(0, 10, 0.01)]
print("stall: best slope by trying", round(min(tries)[1], 2), "squares left", round(min(tries)[0], 1), "polyfit", np.polyfit(heat, cups, 1).round(3),
      "R2", round(100 * np.corrcoef(heat, cups)[0, 1] ** 2, 1))
flat = min((np.sum((cups - k) ** 2), k) for k in np.arange(40, 60.1, 0.5))
print("stall: best single guess for every day", flat[1], "squares", flat[0], "gone with the line", round(100 * (1 - min(tries)[0] / flat[0]), 1),
      "same" if [flat[1], flat[0]] == list(said["stall"]["same_guess_every_day"].values()) and round(100 * (1 - min(tries)[0] / flat[0]), 1) == said["stall"]["r2_pct"] else "DIFFERENT")
