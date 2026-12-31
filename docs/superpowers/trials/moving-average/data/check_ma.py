"""The main numbers of ma_summary.json and look_later.json again, another way: plain loops, a purse that buys and sells. Writes ma_check.json.

The average is added up from its closes for each day (gen_ma.py takes it from the toolkit); the money is a purse of cash or shares walked from
close to close (gen_ma.py multiplies daily changes); the 100 people are walked one at a time, every 97th place in the history.
"""
import json

from codecraft import signals as S


def purse(close, own):
    """100 to begin with. own[i]: hold shares from close i to close i+1. Returns the money at the end, the deepest fall in %, and every sale and buy."""
    cash, shares, best, worst, trades = 100.0, 0.0, 100.0, 0.0, []
    for i in range(len(close)):
        now = cash + shares * close[i]
        best = max(best, now)
        worst = min(worst, now / best - 1)
        want = i < len(own) and own[i]
        if want and not shares: shares, cash = now / close[i], 0.0; trades.append(("buy", close[i]))
        if not want and shares and i < len(own): cash, shares = now, 0.0; trades.append(("sell", close[i]))
    return cash + shares * close[-1], worst * 100, trades


out = {}
stated = json.load(open("ma_summary.json"))["money"]
later = json.load(open("look_later.json"))
for name, m in S.load_prices("prices.npz").items():
    c = [float(x) for x in m.close]
    above = [c[i] > sum(c[i - 199:i + 1]) / 200 for i in range(199, len(c) - 2)]          # known at close i, traded at close i + 1
    price = c[200:]
    end, fall, trades = purse(price, above)
    held, held_fall, _ = purse(price, [True] * len(above))
    rounds = [trades[i + 1][1] / trades[i][1] - 1 for i in range(0, len(trades) - 1, 2)]
    back = [trades[i + 1][1] > trades[i][1] for i in range(1, len(trades) - 1, 2)]
    k, as_little, as_rich, half, people = len(above), 0, 0, 0, 0
    for s in range(1, k, 97):
        e, f, _ = purse(price, above[-s:] + above[:-s])
        people += 1; as_little += f >= fall - 1e-6; as_rich += e >= end * (1 - 1e-9); half += f <= -50
    mine = {"rule_100_becomes": round(end), "hold_100_becomes": round(held), "rule_deepest_fall_pct": round(fall, 1), "hold_deepest_fall_pct": round(held_fall, 1),
            "rounds": len(rounds), "rounds_lost": sum(r <= 0 for r in rounds)}
    out[name] = {**mine, "same_as_gen_ma": all(stated[name][key] == v for key, v in mine.items()), "came_back_dearer": [sum(back), len(back)],
                 "same_as_look_later": [sum(back), len(back)] == [later[name]["came_back_dearer"], later[name]["times_out"]],
                 "people_walked": people, "fall_as_little_of_100": round(100 * as_little / people, 1), "end_as_rich_of_100": round(100 * as_rich / people, 1),
                 "lost_half_of_100": round(100 * half / people, 1),
                 "gen_ma_says": [stated[name][key] for key in ("others_fall_as_little_of_100", "others_end_as_rich_of_100", "others_lost_half_or_more_of_100")]}
json.dump(out, open("ma_check.json", "w"), ensure_ascii=False, indent=1)
if __name__ == "__main__":
    for name, v in out.items(): print(name, v)
