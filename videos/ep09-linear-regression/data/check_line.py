"""The main numbers of line_summary.json worked out again, another way: numpy's own fit, every line tried one by one, and one day at a time."""
import json

import numpy as np

told = json.load(open("line_summary.json"))
heat, cups = np.array(told["stall"]["heat"]), np.array(told["stall"]["cups"])
tried = {(round(s, 2), round(a, 1)): float(np.sum((cups - a - s * heat) ** 2)) for s in np.arange(0, 10.01, 0.25) for a in np.arange(-300, 60.1, 0.5)}
best = min(tried, key=tried.get)
print("stall: best of", len(tried), "lines", best, tried[best], "| polyfit", np.polyfit(heat, cups, 1).round(2),
      "same" if best == (told["stall"]["slope"], told["stall"]["start"]) and round(tried[best], 6) == told["stall"]["turned"][2]["total"] else "DIFFERENT")
plain = {k: round(float(np.sum(np.abs(cups - k[1] - k[0] * heat))), 6) for k in tried}
equal = [k for k in plain if plain[k] == min(plain.values())]
print("without the signs: least", min(plain.values()), "reached by", len(equal), "of the lines tried", equal,
      "same" if len(equal) > 1 and all(t["total"] == min(plain.values()) for t in told["stall"]["no_sign"]) else "DIFFERENT")
odd = np.append(cups[:-1], 20.)
tilt = np.polyfit(heat, odd, 1).round(2)
print("one odd day: polyfit", tilt, "same" if tilt[0] == told["stall"]["odd_day"]["slope"] else "DIFFERENT")
print("50 cups every day:", float(np.sum((cups - 50) ** 2)), "gone with the line:", round(100 * (1 - tried[best] / np.sum((cups - 50) ** 2)), 1),
      "same" if round(100 * (1 - tried[best] / np.sum((cups - 50) ** 2)), 1) == told["stall"]["r2_pct"] else "DIFFERENT")
prices = np.load("prices.npz", allow_pickle=True)
number = {str(name): i for i, name in enumerate(prices["names"])}
for name, want in told["ahead"]["markets"].items():
    close, by_line, by_today, by_slope, off = prices[f"p{number[name]}"], [], [], [], []
    across = np.vstack([np.arange(100), np.ones(100)]).T
    for t in range(99, len(close) - 20):
        slope, start = np.linalg.lstsq(across, close[t - 99:t + 1], rcond=None)[0]
        by_line.append(abs((start + slope * 119) / close[t + 20] - 1) * 100)
        by_today.append(abs(close[t] / close[t + 20] - 1) * 100)
        by_slope.append(abs((close[t] + 20 * slope) / close[t + 20] - 1) * 100)
        off.append(abs(close[t] / (start + 99 * slope) - 1) * 100)
    got = (len(by_line), round(float(np.mean(by_line)), 2), *(round(float(np.mean(v)), 2) for v in (by_today, by_slope, off)))
    shown = [round(float(np.mean(v)), 1) for v in (by_line, by_today)]
    print(name, *got, *shown, "same" if shown == want["on_screen"] and got == (want["days"], want["line_misses_pct"], want["same_price_misses_pct"], want["slope_from_today_misses_pct"], want["today_off_the_line_pct"]) else "DIFFERENT")
    if name == told["chart"]["market"]:
        slope, start = np.polyfit(np.arange(1, 101), close[-100:], 1)
        print("  chart", round(slope, 4), round(start + slope, 2), round(start + 100 * slope, 2), "told", told["chart"]["a_day"], told["chart"]["line_from"], told["chart"]["line_to"])
