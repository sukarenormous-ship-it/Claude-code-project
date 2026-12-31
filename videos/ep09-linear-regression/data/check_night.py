"""The main numbers of night_summary.json worked out a second way: dates in dictionaries, numpy's own polyfit and corrcoef, and a line fitted by
trying slopes. Also the drinks stall of the script (made-up numbers), and how the answer moves when odd opening prices are left out."""
import datetime as dt
import json

import numpy as np

z = np.load("prices.npz")
names = [str(n) for n in z["names"]]
i = names.index("S&P 500")
day = lambda s: dt.datetime.fromtimestamp(int(s), dt.timezone.utc).date()
us = {day(t): float(p) for t, p in zip(z[f"t{i}"], z[f"p{i}"])}
sessions = sorted(us)
o = np.load("open.npz")
said = json.load(open("night_summary.json"))
for name in ("TDEX", "PTT", "AOT"):
    th = [(day(t), float(a), float(b)) for t, a, b in zip(o[f"t_{name}"], o[f"o_{name}"], o[f"c_{name}"])]
    first = dt.date.fromisoformat(said[name]["from"])
    rows = []
    for (d0, _, c0), (d1, o1, c1) in zip(th, th[1:]):
        if d1 < first:
            continue
        between = [s for s in us if d0 <= s < d1] if (d1 - d0).days > 6 else [d0 + dt.timedelta(k) for k in range((d1 - d0).days) if d0 + dt.timedelta(k) in us]
        if len(between) == 1:
            s = between[0]
            before = us[max(q for q in (s - dt.timedelta(k) for k in range(1, 9)) if q in us)]
            rows.append(((us[s] / before - 1) * 100, (c1 / c0 - 1) * 100, (o1 / c0 - 1) * 100, (c1 / o1 - 1) * 100))
    x, whole, jump, rest = np.array(rows).T
    for label, y in (("whole", whole), ("jump", jump), ("rest", rest)):
        b, a = np.polyfit(x, y, 1)
        r2 = 100 * np.corrcoef(x, y)[0, 1] ** 2
        s = said[name][label]
        ok = len(x) == s["days"] and abs(b - s["slope"]) < 0.0006 and abs(a - s["start_pct"]) < 0.0006 and abs(r2 - s["r2_pct"]) < 0.006
        print(name, label, len(x), round(b, 3), round(a, 3), round(r2, 2), "same" if ok else f"DIFFERENT {s}")
    calm = (np.abs(jump) < 5) & (np.abs(rest) < 5)
    print("   without days that jump or move 5% or more:", (~calm).sum(), "days;", [round(np.polyfit(x[calm], y[calm], 1)[0], 3) for y in (whole, jump, rest)])
    own = jump != 0
    print("   only days whose open differs from the last close:", own.sum(), "days;", [round(np.polyfit(x[own], y[own], 1)[0], 3) for y in (whole, jump, rest)])
heat, cups = np.array(said["stall"]["heat"]), np.array(said["stall"]["cups"])
tries = [(np.sum((cups - cups.mean() - b * (heat - heat.mean())) ** 2), b) for b in np.arange(0, 10, 0.01)]
print("stall: best slope by trying", round(min(tries)[1], 2), "polyfit", np.polyfit(heat, cups, 1).round(3), "R2", round(100 * np.corrcoef(heat, cups)[0, 1] ** 2, 1))
