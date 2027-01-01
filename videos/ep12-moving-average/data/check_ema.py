"""The exponential line again, without the toolkit: plain loops over the closes, the line started at the first close. Reads prices.npz, writes
check_ema.json: for each market how often each kind sells, what 100 becomes, the deepest fall in %.

look_later.py starts its line another way, so its money differs a little (S&P 500: 3,393 there, 3,360 here); which kind sells more often does not.
"""
import json

from codecraft import signals as S

DAYS = 200


def lines(close):
    simple, quick, total, e = [None] * len(close), [None] * len(close), 0.0, close[0]
    for i, x in enumerate(close):
        total += x - (close[i - DAYS] if i >= DAYS else 0)
        e += (x - e) * 2 / (DAYS + 1)
        if i >= DAYS - 1: simple[i], quick[i] = total / DAYS, e
    return simple, quick


def follow(close, line):
    """Above yesterday's line: hold from today's close. Below it: cash."""
    money = top = 1.0
    deepest, owned, sales = 0.0, False, 0
    for i in range(DAYS, len(close)):
        if owned: money *= close[i] / close[i - 1]
        top = max(top, money)
        deepest = min(deepest, money / top - 1)
        want = close[i - 1] > line[i - 1]
        sales += owned and not want
        owned = want
    return {"sales": sales, "100_becomes": round(money * 100), "deepest_fall_pct": round(deepest * 100, 1)}


out = {}
for name, m in S.load_prices("prices.npz").items():
    close = [float(x) for x in m.close]
    simple, quick = lines(close)
    out[name] = {"simple": follow(close, simple), "exponential": follow(close, quick)}
out["sells_more_often_with_exponential"] = sum(v["exponential"]["sales"] > v["simple"]["sales"] for v in out.values())
json.dump(out, open("check_ema.json", "w"), ensure_ascii=False, indent=1)
print(json.dumps(out, ensure_ascii=False))
