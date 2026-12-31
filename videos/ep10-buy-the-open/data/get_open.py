"""The opening prices `cc prices` does not keep: daily open and close of three Thai names from Yahoo Finance, cut at the day in prices.json.
Writes open.npz (Yahoo's prices: it stays out of the repository, like prices.npz). Run once a machine, after `cc prices`."""
import json
import subprocess
import time

import numpy as np

record = json.load(open("prices.json"))["markets"]
out = {}
for name in ("TDEX", "PTT", "AOT"):
    url = f"https://query1.finance.yahoo.com/v8/finance/chart/{record[name]['symbol']}?period1=0&period2={int(time.time())}&interval=1d"
    raw = subprocess.run(["curl", "-sS", "--fail", "-m", "40", "-A", "Mozilla/5.0", url], capture_output=True, check=True).stdout
    found = json.loads(raw)["chart"]["result"][0]
    quote = found["indicators"]["quote"][0]
    t = np.array(found["timestamp"])
    o, c = (np.array([np.nan if v is None else v for v in quote[k]], float) for k in ("open", "close"))
    last = np.datetime64(record[name]["to"])
    keep = np.isfinite(o) & np.isfinite(c) & (o > 0) & (c > 0) & (t.astype("datetime64[s]").astype("datetime64[D]") <= last)
    out |= {f"t_{name}": t[keep], f"o_{name}": o[keep], f"c_{name}": c[keep]}
    print(name, keep.sum(), "days")
np.savez("open.npz", **out)
