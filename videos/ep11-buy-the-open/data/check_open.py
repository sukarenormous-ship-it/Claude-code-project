"""The numbers of open_summary.json worked out a second way: dates in dictionaries, one day at a time, numpy's own polyfit and corrcoef, and the
trade bought at the open added up as money. Also how the answer moves when odd opening prices are left out."""
import datetime as dt
import json

import numpy as np

z, o = np.load("prices.npz"), np.load("open.npz")
i = [str(n) for n in z["names"]].index("S&P 500")
day = lambda s: dt.datetime.fromtimestamp(int(s), dt.timezone.utc).date()
us = {day(t): float(p) for t, p in zip(z[f"t{i}"], z[f"p{i}"])}
said = json.load(open("open_summary.json"))
for name in ("TDEX", "PTT", "AOT"):
    th = [(day(t), float(a), float(b)) for t, a, b in zip(o[f"t_{name}"], o[f"o_{name}"], o[f"c_{name}"])]
    rows = []
    for (d0, _, c0), (d1, o1, c1) in zip(th, th[1:]):
        if d1 < dt.date.fromisoformat(said[name]["from"]):
            continue
        between = [d for d in (d0 + dt.timedelta(k) for k in range((d1 - d0).days)) if d in us]
        if len(between) == 1:
            before = us[max(q for q in (between[0] - dt.timedelta(k) for k in range(1, 9)) if q in us)]
            rows.append(((us[between[0]] / before - 1) * 100, (c1 / c0 - 1) * 100, (o1 / c0 - 1) * 100, (c1 / o1 - 1) * 100))
    x, whole, jump, rest = np.array(rows).T
    for label, y in (("whole", whole), ("jump", jump), ("rest", rest)):
        b, a = np.polyfit(x, y, 1)
        s = said[name][label]
        wrong = [abs(np.polyfit(np.roll(x, k), y, 1)[0]) >= abs(b) for k in range(20, len(x) - 20)]
        got = (len(x), round(b, 3), round(a, 3), round(100 * np.corrcoef(x, y)[0, 1] ** 2, 2), round(100 * np.mean(wrong)))
        print(name, label, *got, "same" if got == tuple(s[k] for k in ("days", "slope", "start_pct", "r2_pct", "others_as_steep_of_100")) else f"DIFFERENT {s}")
    for label, least in (("rose", 1e-12), ("rose_1", 1)):
        money, trades = 0.0, 0
        for night, gain in zip(x, rest):                          # 100 baht each morning after such a night
            if night >= least:
                money, trades = money + gain, trades + 1
        s = said[name]["buy_open"][label]
        print("  ", label, trades, round(money / trades, 3), "same" if (trades, round(money / trades, 3)) == (s["trades"], s["average_pct"]) else f"DIFFERENT {s}")
    own = jump != 0
    print("   only days whose open differs from the last close:", own.sum(), "slopes", [round(np.polyfit(x[own], y[own], 1)[0], 3) for y in (whole, jump, rest)],
          "trade", round(rest[own & (x > 0)].mean(), 3))
