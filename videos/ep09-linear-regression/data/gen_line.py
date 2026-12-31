"""How the line of linear regression is worked out, small enough to do by hand, and the same line on a real chart.

Written before the results were seen:
  stall       a made-up drinks stall, 5 days: how hot it was, how many cups were sold. A first line that is not steep enough is turned round the
              average day one cup a degree at a time; each time: the miss of every day, their plain sum, and the sum of their squares
  moved       the best line moved up and down without turning: is it worse every time?
  no_sign     the other way people ask about: drop the minus signs and add. Two different lines, to see whether that picks only one
              (added after a reader asked "why squares?")
  odd_day     one day out of line: at 35 degrees the stall was shut for half the day and sold 20 cups, not 60. Where does the line go?
              (added when the owner agreed that the clip should say what the line is bad at)
  too_cold    what the line says for 20 degrees, a day unlike any it was drawn from
  chart       the same line through the last 100 closes of TDEX (across: the day, 1 to 100; up: the price)
              tdex_window.csv holds those closes and that line, and the line carried on 20 days, for the pictures
  ahead       the line of the last 100 closes carried on 20 trading days, on every day of the 8 usual markets: how far it misses the price that
              came, on average, beside the plainest guess there is, that the price stays where it is
              why: is the miss where the line starts (its end is not at today's price) or where it points? The same slope started from today's
              price, and how far today's price is from the line's end (added after a reader asked why the line loses; decided before looking)
"""
import json

import numpy as np
from codecraft import signals as S

DAYS, AHEAD = 100, 20
heat, cups = np.array([31., 32, 33, 34, 35]), np.array([42., 42, 50, 56, 60])


def missed(slope, up=0.0):
    guess = cups.mean() + up + slope * (heat - heat.mean())
    miss = cups - guess
    return {"slope": slope, "guess": guess.tolist(), "miss": miss.tolist(), "plain_sum": float(miss.sum()), "squares": (miss ** 2).tolist(),
            "total": float(np.sum(miss ** 2))}


def ahead(close):
    """The line through DAYS closes is a weighted sum of them, and so is where it stands AHEAD days later."""
    x = np.arange(DAYS) - (DAYS - 1) / 2
    weight = 1 / DAYS + x * (x[-1] + AHEAD) / np.sum(x ** 2)
    line = np.convolve(close, weight[::-1], "valid")[:-AHEAD]
    slope = np.convolve(close, (x / np.sum(x ** 2))[::-1], "valid")[:-AHEAD]
    today, came = close[DAYS - 1:-AHEAD], close[DAYS - 1 + AHEAD:]
    by_line, by_today = 100 * np.abs(line / came - 1), 100 * np.abs(today / came - 1)
    return {"days": len(came), "line_misses_pct": round(float(by_line.mean()), 2), "same_price_misses_pct": round(float(by_today.mean()), 2),
            "on_screen": [round(float(by_line.mean()), 1), round(float(by_today.mean()), 1)],       # not the two above rounded again
            "line_nearer_of_100": round(100 * float(np.mean(by_line < by_today)), 1),
            "slope_from_today_misses_pct": round(float(np.mean(100 * np.abs((today + AHEAD * slope) / came - 1))), 2),
            "today_off_the_line_pct": round(float(np.mean(100 * np.abs(today / (line - AHEAD * slope) - 1))), 2)}


def no_sign(slope, up=0.0):
    return {"slope": slope, "at_average_day": float(cups.mean()) + up, "total": float(np.sum(np.abs(missed(slope, up)["miss"])))}


best = S.line(heat, cups)
odd = S.line(heat, np.append(cups[:-1], 20.))
prices = S.load_prices("prices.npz")
tdex = prices["TDEX"]
day = np.arange(1., DAYS + 1)
real = S.line(day, tdex.close[-DAYS:])
out = {
    "stall": {"heat": heat.tolist(), "cups": cups.tolist(), "average_day": [float(heat.mean()), float(cups.mean())],
              "turned": [missed(s) for s in (3., 4., 5., 6., 7.)], "moved": {str(u): missed(5., u)["total"] for u in (-2., -1., 1., 2.)},
              "odd_day": {"heat": 35, "cups": 20, "slope": round(odd.slope, 2), "from_the_good_line": float(cups[-1] - 20 - missed(5.)["miss"][-1]),
                          "square": float(cups[-1] - 20 - missed(5.)["miss"][-1]) ** 2},
              "no_sign": [no_sign(5.), no_sign(4.5, 1.)],
              "slope": round(best.slope, 2), "start": round(best.start, 2), "usual_guess_total": float(np.sum((cups - cups.mean()) ** 2)), "r2_pct": round(best.r2_pct, 1), "at_34": round(best.start + best.slope * 34, 1),
              "too_cold": {"heat": 20, "cups": round(best.start + best.slope * 20, 1)}},
    "chart": {"market": "TDEX", "from": tdex.day(len(tdex.close) - DAYS), "to": tdex.day(len(tdex.close) - 1), "days": DAYS,
              "first_close": round(float(tdex.close[-DAYS]), 2), "last_close": round(float(tdex.close[-1]), 2), "a_day": round(real.slope, 4),
              "line_from": round(real.start + real.slope, 2), "line_to": round(real.start + real.slope * DAYS, 2), "r2_pct": round(real.r2_pct, 1)},
    "ahead": {"line_of": DAYS, "days_ahead": AHEAD, "markets": {k: ahead(m.close) for k, m in prices.items()}},
}
json.dump(out, open("line_summary.json", "w"), ensure_ascii=False, indent=1)
with open("tdex_window.csv", "w") as f:
    print("n,day,close,line", file=f)
    for n in range(1, DAYS + AHEAD + 1):
        past = len(tdex.close) - DAYS + n - 1
        print(n, *((tdex.day(past), round(float(tdex.close[past]), 3)) if n <= DAYS else ("", "")), round(real.start + real.slope * n, 4), sep=",", file=f)
