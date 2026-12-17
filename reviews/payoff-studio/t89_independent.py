"""Independent recomputation of T89 (EP1) from lib/ep1-calls.json.

Written from the problem statement, not from spread-search.ts, except the
fee conventions which are stated in REVIEW_TH / README (Deribit 0.03% of
index capped at 12.5% of premium; delivery 0.015% capped at 12.5% of
intrinsic; carry simple interest 4.22%/yr).
"""
import json, sys, math
from datetime import datetime, timezone

rows = json.load(open(sys.argv[1]))
INDEX = 4645.07
NO_P, N = 0.77, 3000
BUDGET = 2832.57
K_PM = 8000
t0 = datetime(2025, 8, 15, 12, tzinfo=timezone.utc).timestamp()
t_opt = datetime(2025, 12, 26, 8, tzinfo=timezone.utc).timestamp()
t_pm = datetime(2026, 1, 1, 5, tzinfo=timezone.utc).timestamp()
r = 0.0422
f_opt = 1 + r * (t_opt - t0) / (365 * 86400)
f_pm = 1 + r * (t_pm - t0) / (365 * 86400)

def intr(k, s): return max(s - k, 0.0)
def deliv(k, s): return min(0.00015 * s, 0.125 * intr(k, s))
def open_fee(p): return min(INDEX * 0.0003, 0.125 * p)

pairs = []
for i in range(len(rows)):
    for j in range(i + 1, len(rows)):
        kb, _, ask_b, _, _ = rows[i]
        ks, bid_s, _, _, _ = rows[j]
        debit = ask_b - bid_s
        pairs.append((kb, ks, debit, open_fee(ask_b) + open_fee(bid_s)))
print("pairs", len(pairs))
ok = [p for p in pairs if 0 < p[2] < p[1] - p[0] and p[2] + NO_P * N <= BUDGET + 1e-8]
print("within budget", len(ok), "excluded", len(pairs) - len(ok))

def floors(kb, ks, debit, fee, net):
    # terminal-price view used for ranking: no touch -> S_T anywhere < 8000 (min at low),
    # touch -> S_T >= 8000 (min at 8000 or at the high end of the grid)
    if not net:
        no = intr(kb, 3000) - intr(ks, 3000) + N
        hit = intr(kb, K_PM) - intr(ks, K_PM)
        return min(no, hit) - debit - NO_P * N
    pay = lambda s: intr(kb, s) - intr(ks, s) - deliv(kb, s) - deliv(ks, s)
    grid_no = [3000, kb, ks, kb * 1.0012, ks * 1.0012, K_PM]
    grid_hit = [K_PM, 11000, kb * 1.0012, ks * 1.0012]
    no = min(pay(s) for s in grid_no if s <= K_PM) + N
    hit = min(pay(s) for s in grid_hit if K_PM <= s <= 11000)
    return min(no, hit) - (debit + fee) * f_opt - NO_P * N * f_pm

best = max(ok, key=lambda p: floors(*p, False))
print("best gross", best[:2], round(floors(*best, False), 6))
kb, ks, debit, fee = best
print("net ranking value", round(floors(*best, True), 6))

def path_net(S, touched):
    spread = intr(kb, S) - intr(ks, S) - deliv(kb, S) - deliv(ks, S)
    return spread + (0 if touched else N) - (debit + fee) * f_opt - NO_P * N * f_pm

print("touch, option ends 4600:", round(path_net(4600, True), 6))
print("touch, option ends 7500:", round(path_net(7500, True), 6))
print("no touch, ends 7500:", round(path_net(7500, False), 6))
# true worst case over every path (touch can happen and price can come back,
# or touch can happen in the 141 h after option expiry)
worst = min(path_net(s, t) for s in [3000, 4600, kb, 7999.99, 8000, 11000] for t in (True, False)
            if not (s >= 8000 and not t))
print("true worst case over paths:", round(worst, 6))
print("factors", f_opt, f_pm, "gap hours", (t_pm - t_opt) / 3600)

