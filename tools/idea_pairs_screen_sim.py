#!/usr/bin/env python3
"""การจำลองประกอบเล่ม "คำถามก่อนโมเดล" (ชื่อชั่วคราว) Part 1: การคัดคู่ด้วย cointegration เลือกได้อะไร
เมื่อคู่ส่วนใหญ่ในจักรวาลไม่ได้ผูกกันจริง

เป็นภาพประกอบเท่านั้น ไม่ใช่หลักฐานจากตลาดจริง ทุกอย่างในนี้เป็นข้อมูลสมมติ

การตั้งค่า
- หุ้นสมมติ 100 ตัว ผลตอบแทนรายวันมีปัจจัยตลาดร่วมหนึ่งตัว (4,950 คู่)
- มี 5 คู่ที่ cointegrated จริง: log spread เป็น AR(1) ที่ half-life 10 วัน
- ช่วงคัดคู่ 252 วัน ช่วงเทรด 252 วันถัดไป ทำซ้ำ 20 รอบ (seed 0-19)
- คัดคู่ด้วย ADF บน residual ของ OLS เทียบสองเกณฑ์: ค่าวิกฤต ADF ธรรมดา (-2.87)
  กับค่าวิกฤต Engle-Granger (-3.37)
- เทรดด้วย z-score: เข้า 2.0 ออก 0.5 สัญญาณวันที่ t ถือสถานะตั้งแต่ t+1
  ต้นทุน 10 bps ต่อรอบไปกลับ (5 bps ต่อการหมุนหนึ่งขา ตามโค้ดของคอร์ส)

วิธีรัน
    python3 tools/idea_pairs_screen_sim.py           # ตารางหลัก
    python3 tools/idea_pairs_screen_sim.py --noise   # ตรวจว่ากำไรของคู่ปลอมต่างจากศูนย์ไหม (seed 100-129)

ใช้ numpy อย่างเดียว ค่าสถิติ ADF คำนวณเอง (lag 1 มีค่าคงที่)
"""
import sys

import numpy as np

N, T, F = 100, 504, 252
ADF_5 = -2.87      # plain ADF with constant, T~250 (MacKinnon)
EG_5 = -3.37       # Engle-Granger, 2 variables with constant, T~250 (MacKinnon)
COST_RT = 0.0010   # 10 bps per round trip on capital


def adf_t(s, lags=1):
    ds = np.diff(s)
    y = ds[lags:]
    X = [np.ones_like(y), s[lags:-1]]
    for k in range(1, lags + 1):
        X.append(ds[lags - k:-k])
    X = np.column_stack(X)
    b, *_ = np.linalg.lstsq(X, y, rcond=None)
    e = y - X @ b
    s2 = e @ e / (len(y) - X.shape[1])
    se = np.sqrt(s2 * np.linalg.inv(X.T @ X)[1, 1])
    return b[1] / se


def zscore_pnl(spread, mu, sd, entry=2.0, exit_z=0.5):
    """Trade a fixed-weight spread (half capital each leg). Signal at t, position from t+1."""
    z = (spread - mu) / sd
    pos = np.zeros_like(z)
    st = 0
    for t in range(len(z)):
        if st == 0:
            st = -1 if z[t] >= entry else (1 if z[t] <= -entry else 0)
        elif abs(z[t]) <= exit_z:
            st = 0
        pos[t] = st
    pos = np.roll(pos, 1)
    pos[0] = 0
    gross = pos[1:] * 0.5 * np.diff(spread)
    trips = np.sum(np.abs(np.diff(pos)) > 0) / 2
    return gross.sum(), trips


def one_run(seed):
    """One simulated universe. Returns (is_true_pair, t_in, t_out, pnl, round_trips) per pair passing plain ADF."""
    r = np.random.default_rng(seed)
    m = r.normal(0, 0.01, T)
    beta = r.uniform(0.8, 1.2, N)
    ret = beta[:, None] * m[None, :] + r.normal(0, 0.015, (N, T))
    logp = np.cumsum(ret, axis=1)
    true_pairs = set()
    for k in range(5):
        i, j = 2 * k, 2 * k + 1
        phi = 0.5 ** (1 / 10)          # half-life 10 days
        s = np.zeros(T)
        for t in range(1, T):
            s[t] = phi * s[t - 1] + r.normal(0, 0.01)
        logp[j] = logp[i] + s
        true_pairs.add((i, j))
    out = []
    for i in range(N):
        for j in range(i + 1, N):
            y, x = logp[i, :F], logp[j, :F]
            X = np.column_stack([np.ones(F), x])
            (a, b), *_ = np.linalg.lstsq(X, y, rcond=None)
            res = y - a - b * x
            t_in = adf_t(res)
            if t_in > ADF_5:
                continue
            spread_out = logp[i, F:] - a - b * logp[j, F:]
            t_out = adf_t(spread_out)
            pnl, trips = zscore_pnl(spread_out, res.mean(), res.std())
            out.append(((i, j) in true_pairs, t_in, t_out, pnl, trips))
    return out


def main_table():
    runs = [one_run(s) for s in range(20)]
    pairs_total = N * (N - 1) // 2
    for crit, name in ((ADF_5, "ADF ธรรมดา -2.87"), (EG_5, "Engle-Granger -3.37")):
        n_sel = n_true = 0
        oos_false = oos_true = 0
        pnl_f, pnl_t, cost_f, cost_t = [], [], [], []
        for rows in runs:
            sel = [r for r in rows if r[1] <= crit]
            true = [r for r in sel if r[0]]
            false = [r for r in sel if not r[0]]
            n_sel += len(sel)
            n_true += len(true)
            oos_false += sum(r[2] <= ADF_5 for r in false)
            oos_true += sum(r[2] <= ADF_5 for r in true)
            pnl_f += [r[3] for r in false]
            pnl_t += [r[3] for r in true]
            cost_f += [r[4] * COST_RT for r in false]
            cost_t += [r[4] * COST_RT for r in true]
        k = len(runs)
        nf = n_sel - n_true
        print(f"== เกณฑ์ {name} (เฉลี่ยต่อรอบ จาก {k} รอบ, คู่ทั้งหมด {pairs_total}, คู่จริง 5)")
        print(f"   คู่ที่ผ่าน {n_sel/k:.0f} คู่ (คิดเป็น {100*n_sel/k/pairs_total:.1f}% ของทั้งหมด) "
              f"เป็นคู่จริง {n_true/k:.1f} คู่ คู่ปลอม {nf/k:.0f} คู่")
        print(f"   ผ่าน ADF ซ้ำในปีถัดไป: คู่ปลอม {100*oos_false/max(nf,1):.0f}%  คู่จริง {100*oos_true/max(n_true,1):.0f}%")
        print(f"   กำไรเฉลี่ยต่อคู่ในปีถัดไป ก่อนต้นทุน: คู่ปลอม {100*np.mean(pnl_f):+.2f}%  คู่จริง {100*np.mean(pnl_t):+.2f}%")
        print(f"   หลังต้นทุน 10 bps ต่อรอบ:            คู่ปลอม {100*(np.mean(pnl_f)-np.mean(cost_f)):+.2f}%  "
              f"คู่จริง {100*(np.mean(pnl_t)-np.mean(cost_t)):+.2f}%")
        allp = np.array(pnl_f + pnl_t) - np.array(cost_f + cost_t)
        print(f"   พอร์ตที่ถือทุกคู่ที่ผ่านเท่ากัน: กำไรเฉลี่ยต่อคู่หลังต้นทุน {100*allp.mean():+.2f}%")


def noise_check():
    """กำไรก่อนต้นทุนของคู่ปลอมต่างจากศูนย์ไหม ดูจาก 30 รอบที่ใช้ seed คนละชุดกับตารางหลัก"""
    per_run = []
    for s in range(100, 130):
        rows = one_run(s)
        per_run.append(np.mean([r[3] for r in rows if r[1] <= EG_5 and not r[0]]))
    per_run = np.array(per_run)
    se = per_run.std(ddof=1) / np.sqrt(len(per_run))
    print(f"กำไรเฉลี่ยก่อนต้นทุนของคู่ปลอม (เกณฑ์ Engle-Granger) จาก {len(per_run)} รอบ: "
          f"{100*per_run.mean():+.2f}%  (SE {100*se:.2f}%)")


if __name__ == "__main__":
    if "--noise" in sys.argv[1:]:
        noise_check()
    else:
        main_table()
