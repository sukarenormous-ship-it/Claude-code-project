# Test a belief on real prices

For step 1, when the topic holds a belief that prices can test (`RSI เกิน 70 ให้ขาย`). Everything needed is on this page: do not open
the toolkit's code, and do not fetch prices or write the test yourself.
Not for a ratio, a cost or a portfolio (`Sharpe ratio เกิน 2 คือดี`): the data script works those out itself, under the rules of step 1.

[The whole data script](#the-whole-data-script) · [What the pieces are](#what-the-pieces-are) · [When the rule says when to sell as well](#when-the-rule-says-when-to-sell-as-well) · [When one thing is said to move with another](#when-one-thing-is-said-to-move-with-another) · [Mistakes that were made, so they are not made again](#mistakes-that-were-made-so-they-are-not-made-again)

## The whole data script

`cc prices <episode_dir>` writes `data/prices.npz` with the channel's eight markets ([markets.json](markets.json); for others, name them:
`"SET50=^SET50.BK"`. In an episode that has prices already, a named market is added to them). Prices are kept between episodes: a market is downloaded only when this machine does not have it, or has it more than 30 days
old when a new episode asks. An episode stays on its first last day; `--until 2026-12-30` moves it to another, and its numbers with it: run the data script again. Then one file in `data/`:

```python
"""Every number the episode states. Reads prices.npz, writes rsi_summary.json.

Fixed before looking at any result (2026-12-31):
  belief      RSI(14) closes above 70: sell. Closes below 30: buy.
  test        the 20 trading days after each signal, against an ordinary 20 days of the same market
  pass mark   of 100 people who trade as often on other dates, fewer than 5 do as well
  markets     the channel's eight, all of them reported; which one leads the story is chosen by what it shows
Tried afterwards, and told as such: 80 and 20, other holding times, each market's own best level.
Price only: no dividends, fee or slippage.
"""
import json

from codecraft import signals as S


def sell(level=70): return S.Rule(lambda m: S.crosses_above(S.rsi(m.close, 14), level), "down")
def buy(level=30): return S.Rule(lambda m: S.crosses_below(S.rsi(m.close, 14), level), "up")


prices = S.load_prices("prices.npz")
out = {"main": S.test_all(prices, {"sell70": sell(), "buy30": buy()}, days=20),
       "wider": S.test_all(prices, {"sell80": sell(80), "buy20": buy(20)}, days=20),        # another fixed level is a test of its own
       "other_days": {"sell70": S.other_days(prices, sell()), "buy30": S.other_days(prices, buy())},
       "own_level": S.tune(prices, sell, range(60, 91, 5))}                                 # the best level for each market: another question
json.dump(out, open("rsi_summary.json", "w"), ensure_ascii=False, indent=1)
```

Run it from `data/`: `PYTHONPATH="${CLAUDE_SKILL_DIR}/scripts" python3 gen_rsi.py` (an absolute path; about a second for eight markets).
The header is part of the method: what was fixed before any result, and what was tried after. `facts.json` points at the numbers in the
JSON by key (`main.assets.S&P 500.tests.sell70.signals`), and `cc facts` runs the script again to see that they still come out.

## What the pieces are

| Piece | Is |
|---|---|
| `S.Rule(signal, expect, among=None)` | `signal(m)`: True on the days it happens, one value a day. `expect`: `"up"` or `"down"`, what people say follows. `among(m)`: judge it among these days only, e.g. `lambda m: m.close > S.sma(m.close, 200)`. `test_all`, `other_days` and `tune` all keep to those days; `rounds` cannot, and says so |
| `m` (a market) | `m.close`, `m.high`, `m.low`, `m.volume`, one value a trading day; `m.day(i)` is the date. Old records copy the close into the high and low and leave volume 0: `cc prices` prints from which day each is usable |
| `S.test_all(prices, rules, days=20)` | every rule on every market: `assets.<market>.tests.<rule>` (the table below; `{"signals": 0}` where it never happened; or, with `too_few_days`, a market or an `among` that leaves too few days to compare with: say "not enough history", not "it failed"), `assets.<market>.from` and `.to` (`null` for a market with no days), and `totals` |
| `S.other_days(prices, rule, days=(5, 10, 40, 60))` | "what if I hold it longer?": `<market>.d5`, `.d10` … each as in the table below |
| `S.tune(prices, make_rule, choices, days=20)` | "what if I use the best number for this market?": the best choice on the first half of the history, judged on the second |
| Lines | `S.sma(price, n)`, `S.ema(price, n)`, `S.rsi(price, n=14)`, `S.macd(price, 12, 26, 9)` → (line, signal line), `S.bollinger(price, 20, 2)` → (middle, upper, lower), `S.stochastic(high, low, close, 14, 3)` → (K, D) |
| Signals | `S.crosses_above(x, level)`, `S.crosses_below(x, level)` (a level or another line), `S.new_high(price, n)`, `S.new_low(price, n)`, `S.unusual_volume(volume, 20, 2)`, `S.divergence(price, osc, "bearish" or "bullish")`, `S.between(buy, sell)`: the days a rule with an exit is in the market; test those with `days=1` |

One test, as `test_all` returns it (S&P 500, sell above 70, 1970 to 2026):

| Key | Example | Means |
|---|---|---|
| `signals` | 324 | times it happened, with a whole holding time after it |
| `after_pct` | 0.782 | average change over the `days` after a signal, in % |
| `normal_pct` | 0.714 | the same over every day of that market: the ordinary 20 days |
| `after_median_pct` | 1.346 | the middle one instead of the average |
| `normal_median_pct` | 1.069 | |
| `up_share_pct` | 66.4 | how often the price was higher afterwards, in % |
| `normal_up_share_pct` | 61.2 | |
| `days` | 20 | the holding time tested |
| `others` | 14349 | how many other placings of the same pattern of signals were compared |
| `p` | 0.5894 | share of those placings whose average is at least as good |
| `others_as_good_of_100` | 59 | `p` as the count the voice says: `ใน 100 คนที่ไม่ดู RSI ก็มี 59 คนที่ทำได้ดีเท่านี้` |
| `up_p` | 0.9494 | the same question about how often it went up |
| `others_up_as_often_of_100` | 95 | |
| `passed` | false | `p` below 0.05. `p` is written with 4 digits, or with more where 4 would put it on the other side of 0.05 (0.04995 passes) |

| Key | Means |
|---|---|
| `tests` | how many tests were run (rules × markets where the rule happened and there were days enough to compare) |
| `too_few_days` | in place of a result: only this many days count, and it takes more than 20, or the best of a handful would "pass" by being the best of a handful. The other markets go on. In `tune`: the first half has only this many to choose on (10 is the least) |
| `passed` | how many passed |
| `expected_by_chance` | how many would pass if no rule did anything: `tests` × 0.05. Sixteen tests give 0.8, so one pass is what luck gives |
| `choice` | (`tune`) the choice that did best on the first half, or `None` when none had 10 signals there |
| `tried` | how many choices were tried |
| `first_half_edge_pct` | its average over the ordinary, on the half it was chosen on |
| `second_half` | the test of that choice on the half it has not seen, as in the table above |
| `second_half_edge_pct` | its average over the ordinary there |

How the comparison works, for the script: the signal is known at a day's close, so the trade starts at the next close. The whole pattern of
signals is then slid to every other place in the history, which keeps signals that come in clusters together, and `p` is how many placings
do as well. A placing that does exactly as well counts, so a signal on every day gets `p` 1: there is nothing to compare it with. Nothing is random: a rerun gives the same answer. How to say it to a viewer: [narrative.md](narrative.md#testing-a-belief-the-channels-own-story).

## When the rule says when to sell as well

`หลุดขอบล่างซื้อ ถึงเส้นกลางขาย`, `อยู่เหนือเส้นถือ หลุดเส้นขาย`: a viewer asks how often it gains and what the money becomes.

```python
def low_to_middle(m):
    middle, _, lower = S.bollinger(m.close, 20, 2)
    return S.between(m.close < lower, m.close >= middle)                 # True on the days the rule says to own it

out["money"] = S.rounds(prices, S.Rule(low_to_middle, "up"), first=19)   # first: the first day there is a line (n - 1)
```

A rule with `among` is refused here: `among` says which days are judged, not when to sell. Own it on those days only with `signal & those_days`.

One market of the result (TDEX, 2008 to 2026). It counts what happened; whether it is luck is still `test_all` of the same rule with `days=1`:

| Key | Example | Means |
|---|---|---|
| `rounds`, `won`, `won_pct` | 74, 48, 64.9 | bought once and sold once; how many gained. `still_open`: a last round not sold yet, in the money below but not in this count |
| `average_win_pct`, `average_loss_pct`, `average_pct` | 2.52, −6.13, −0.52 | how much a round that gained gave, one that lost took, and all of them |
| `worst_pct`, `worst_from`, `worst_to` | −29.8, 2008-09-04, 2008-11-05 | the worst round: say on screen that it was picked because it is the worst |
| `days_a_round`, `in_market_pct` | 16.4, 26.3 | trading days a round lasts; how much of the time the money is in the market |
| `rule_100_becomes`, `hold_100_becomes` | 57, 182 | 100 followed by the rule, and 100 held over the same days (`from`, `to`, `years`). Say both: the second is what gives the first its meaning |
| `rule_deepest_fall_pct`, `hold_deepest_fall_pct` | −52.3, −58.3 | the deepest fall from the highest the money had been |

`S.deepest_fall(money)` gives the same for any row of prices or money you worked out yourself (a portfolio): `fall_pct`, and `top` and `low`, the places of the two days (`m.day(top)`).

## When one thing is said to move with another

`หุ้นอเมริกาขึ้น หุ้นไทยก็ขึ้นตาม` has no day to buy on: it is a line, not a signal. Give both as changes in %, one pair a day.

```python
at, night, left_out = S.last_night(prices["TDEX"], prices["S&P 500"])        # the one New York session between two Thai days
close = prices["TDEX"].close
out = S.follows(night, 100 * (close[at] / close[at - 1] - 1))
```

`last_night` leaves out the days with no session before them, or several, and counts them (`left_out`). For two markets that trade at the same hours,
pair their changes by date yourself. `follows` returns:

| Key | Example | Means |
|---|---|---|
| `days` | 4002 | pairs counted |
| `slope` | 0.237 | the first one up 1%: the other up 0.24% on average  (`start_pct`: what the other did on average when the first one stood still) |
| `r2_pct` | 6.53 | how much of the other's ups and downs the line accounts for, of 100 |
| `others_as_steep_of_100` | 0 | the first one put beside the wrong day, every way that is off by 20 days or more (`others` of them): how many of 100 give a line as steep (`p`, the same as a share). `passed`: fewer than 5 |
| `steepest_other` | 0.054 | the steepest of those wrong lines |
| `first_half_slope`, `second_half_slope` | 0.29, 0.196 | is it still so? `first_half_line_on_second_r2_pct`: how well the first half's line did on days it had not seen; below 0 is worse than guessing the average. `null` for a half in which the first one never moves (`x_never_moves_in` names it): there is no line to draw there, and the rest of the result stands |
| `rose_after_up_pct`, `rose_after_down_pct`, `rose_any_day_pct` | 55.8, 38.7, 48.1 | how often the other rose when the first one had risen, had fallen, and on any day |
| `after_up_pct`, `after_down_pct`, `any_day_pct` | 0.218, −0.196, 0.032 | its average change then |

A line that is there is not yet money: ask when in the day the move happens, and what is left once a viewer could have bought (ep11). `S.line(x, y)` is
the plain line (`slope`, `start`, `r2_pct`, `left`: how far each point is from it), for a worked example in round numbers.

## Mistakes that were made, so they are not made again

- **Prices compared with prices.** Two coins tossed 2,500 times and added up lie close to one line (R squared 50% or more) in about 15 of 100 pairs, though
  neither has to do with the other; the S&P 500 and gold give 80% as prices and 0% as daily changes. Compare changes.

- **`tune` reported as a test of 80 and 20.** `tune` picks a level for each market; a fixed other level is `test_all` with that level, as `wider` above.
- **The first value of a line counted as a crossing** (151 signals where there are 150). Use `crosses_above` and `crosses_below`: they need the day before.
- **A second script that counts the toolkit's results again.** The toolkit's own tests already count them a slow second way, and 160 values
  counted again on real prices came out equal (2026-12-31). What does need a second way is what the episode's own code works out (a fee, a
  growth figure, a win rate), and the parts of a tool rebuilt by hand for `## รู้อะไรบ้าง`.
- **A level or holding time tried until one passes.** Fix them in the header first; everything tried afterwards is told as tried afterwards, and `totals` counts it.
- **A day whose price is missing (`NaN`), infinite or 0.** One of them turned an ordinary signal into a find. Every test now stops and names the market and the day; nothing
  is left out in silence, since a day less makes every trade over it longer. `cc prices` keeps such days out; in a file of your own, put the price right, or drop the day before the rule is worked out and say so.
- **A price that stands still for months.** A feed with nothing to give repeats the last one (PTTEP, 510 days to September 2005): `cc prices` names such stretches. Start after a long one;
  21 days in April 1972 (Nikkei 225) change nothing in 56 years. Yahoo's baht before March 2008 is the offshore rate (30 to the dollar in July 2007; the official average of that year was 34.5): a price turned into baht starts after it.
- **Prices fetched by hand, with today's unfinished day in them.** `cc prices` leaves it out and records each market's last day in `data/prices.json` (commit it; `prices.npz` stays out of the repository).
