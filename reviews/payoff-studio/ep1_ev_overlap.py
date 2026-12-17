"""Sensitivity of the EP1 in-sample EV to window overlap.

Reads the 378 observation rows from lib/ep1-returns.ts (path given as argv[1])
and recomputes p1/delta/p2 for Long 5000 / Short 8000 + NO 3000 @ 0.77.
"""
import re, sys, math, statistics as st

txt = open(sys.argv[1]).read()
rows = [(m[0], int(m[1]), float(m[2]), float(m[3]), float(m[4]), int(m[5]))
        for m in re.findall(r'\["([\d-]+)", (\d+), ([\d.]+), ([\d.]+), ([\d.]+), (\d+)\]', txt)]
assert len(rows) == 378, len(rows)
INDEX = 4645.07
f_opt = 1 + 0.0422 * 3188 / 8760
f_pm = 1 + 0.0422 * 3329 / 8760
fee = 2 * min(INDEX * 0.0003, 0.125 * 148.64)  # both legs, 0.03% of index (cap not binding)
debit, N, P = 522.57, 3000, 0.77

def intr(k, s): return max(s - k, 0.0)
def deliv(k, s): return min(0.00015 * s, 0.125 * intr(k, s))

out = []
for d, y, fix, pre, late, bad in rows:
    p1 = intr(5000, fix) - intr(8000, fix) - deliv(5000, fix) - deliv(8000, fix) - (debit + fee) * f_opt
    hit = max(pre, late) >= 8000
    delta = (0 if hit else N) - P * N * f_pm
    out.append(dict(d=d, p1=p1, delta=delta, p2=p1 + delta, hit=hit, bad=bad, pre=pre))

mean = lambda xs: sum(xs) / len(xs)
p2 = [o["p2"] for o in out]
print("all 378: p1 %.4f delta %.4f p2 %.6f hit %.4f" % (mean([o["p1"] for o in out]), mean([o["delta"] for o in out]), mean(p2), mean([o["hit"] for o in out])))
clean = [o for o in out if not o["bad"]]
print("clean %d: p2 %.4f delta %.4f hit %.4f" % (len(clean), mean([o["p2"] for o in clean]), mean([o["delta"] for o in clean]), mean([o["hit"] for o in clean])))
print("touch before option expiry and S_T < 5000 (spread worthless, NO lost):",
      sum(1 for o in out if o["pre"] >= 8000 and o["p1"] < -500))

# Newey-West standard error (Bartlett kernel) for the mean of p2 with weekly
# overlapping windows of ~138.7 days -> 19.8 weeks of overlap.
def nw_se(xs, L):
    n = len(xs); m = mean(xs); e = [x - m for x in xs]
    g0 = sum(v * v for v in e) / n
    s = g0
    for l in range(1, L + 1):
        gl = sum(e[t] * e[t - l] for t in range(l, n)) / n
        s += 2 * (1 - l / (L + 1)) * gl
    return math.sqrt(s / n), math.sqrt(g0 / n)

for name, sub in [("all", out), ("clean", clean)]:
    xs = [o["p2"] for o in sub]
    nw, iid = nw_se(xs, 20)
    hs = [float(o["hit"]) for o in sub]
    nwh, iidh = nw_se(hs, 20)
    print("%s: mean p2 %.1f  SE iid %.1f  SE NW(20) %.1f  -> n_eff ~ %.0f ; hit %.3f SE iid %.3f NW %.3f" % (
        name, mean(xs), iid, nw, len(xs) * (iid / nw) ** 2, mean(hs), iidh, nwh))

# Non-overlapping phases: every 20th weekly start
print("non-overlapping phases (every 20th Friday):")
vals = []
for ph in range(20):
    sub = out[ph::20]
    vals.append(mean([o["p2"] for o in sub]))
    print("  phase %2d n=%2d p2 %8.1f hit %.2f" % (ph, len(sub), vals[-1], mean([o["hit"] for o in sub])))
print("phase range p2: %.1f .. %.1f, negative phases %d/20" % (min(vals), max(vals), sum(v < 0 for v in vals)))

# split by era
for lab, f in [("<=2021", lambda o: o["d"] < "2022"), (">=2022", lambda o: o["d"] >= "2022")]:
    sub = [o for o in out if f(o)]
    print(lab, len(sub), "p2 %.1f hit %.3f" % (mean([o["p2"] for o in sub]), mean([o["hit"] for o in sub])))

# Touch-and-return: the ranking floor assumes touch implies S_T >= 8000.
hit = [o for o in out if o["hit"]]
viol = [o for o, r in zip(out, rows) if o["hit"] and r[2] < 8000]
print("touched %d / 378; touched but S_T < 8000: %d (%.1f%% of windows, %.1f%% of touches)" % (
    len(hit), len(viol), 100 * len(viol) / 378, 100 * len(viol) / len(hit)))

# EV-mode NO size: linear objective n*noFreq - n*0.77*f_pm picks 0 or the cap.
for lab, sub in [("all", list(zip(out, rows))), ("clean", [(o, r) for o, r in zip(out, rows) if not r[5]]),
                 (">=2022", [(o, r) for o, r in zip(out, rows) if r[0] >= "2022"])]:
    nf = sum(not o["hit"] for o, _ in sub) / len(sub)
    print("%-7s no-touch freq %.4f vs NO cost incl carry %.4f -> EV mode n = %s" % (lab, nf, P * f_pm, N if nf > P * f_pm else 0))
print("break-even touch probability for the NO leg at 0.77: %.4f ; at 0.735: %.4f" % (1 - 0.77 * f_pm, 1 - 0.735 * f_pm))
