"""The main numbers of gen_n01.py counted again another way: plain loops, no numpy reshaping, read straight from prices.npz."""
import json
import statistics

import numpy as np

z = np.load("prices.npz", allow_pickle=True)
names = [str(x) for x in z["names"]]


def count(close, n=5, warm=52):
    swings, ups = [], []
    i = 1
    while i + n - 1 < len(close):
        day = [abs(close[j] / close[j - 1] - 1) * 100 for j in range(i, i + n)]
        swings.append(sum(day) / n)
        ups.append(close[i + n - 1] > close[i - 1])
        i += n
    hard = [swings[k] > statistics.median(swings[:k]) for k in range(warm, len(swings))]
    ups = ups[warm:]
    same_s = same_w = soft = up = 0
    for k in range(1, len(hard)):
        same_s += hard[k] == hard[k - 1]; same_w += ups[k] == ups[k - 1]; soft += not hard[k]; up += ups[k]
    m = len(hard) - 1
    return {"blocks_judged": m, "swing_same_as_last_pct": round(same_s / m * 100, 1), "swing_always_soft_pct": round(soft / m * 100, 1),
            "way_same_as_last_pct": round(same_w / m * 100, 1), "way_always_up_pct": round(up / m * 100, 1)}


ref = json.load(open("n01_summary.json"))
out = {}
for i, name in enumerate(names):
    got = count([float(x) for x in z[f"p{i}"]])
    out[name] = {"check": got, "same": all(ref["main"][name][k] == v for k, v in got.items())}
json.dump(out, open("n01_check.json", "w"), ensure_ascii=False, indent=1)
print({k: v["same"] for k, v in out.items()})
