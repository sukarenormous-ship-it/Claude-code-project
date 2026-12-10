"""รูปแบบที่ลองหลังเห็นผล (ดู result.md): คุมความผันผวนและการบังคับปิดย้อนหลังในข้อ 2 รันจากโฟลเดอร์นี้"""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(HERE, "..", "common"))
src = open(os.path.join(HERE, "run.py")).read()
src = src.split("# ข้อ 3ข panel")[0].replace('print("\\n".join(out))', '')
exec(src)
r1 = basket(lp - lp.shift(1))
vol = r1.rolling(30).std()
for nm, extra in [("คุมความผันผวน 30 วันย้อนหลัง", vol), ("คุมจำนวนชั่วโมงบังคับปิดใน 14 วันย้อนหลัง", sum(L.shift(k) for k in range(0, 14)))]:
    d = pd.DataFrame({"top": TOP365, "L": L14, "past": basket(lp - lp.shift(30)), "x": extra}).dropna()
    d = d[(d.index >= "2021-01-01") & (d.index <= "2026-11-16")]
    b, se = ols(d.L.values, np.column_stack([np.ones(len(d)), d.top, d.past, d.x]), nw_lags=14)
    print(f"{nm}: b(Top) = {b[1]:+.3f} (t {b[1]/se[1]:+.2f}) · สัมประสิทธิ์ตัวคุม t {b[3]/se[3]:+.2f}")
d = pd.DataFrame({"top": TOP365, "L": L14}).dropna(); d = d[(d.index >= "2021-12-01") & (d.index <= "2026-11-16")]
print(f"ช่วงที่มี 5 เหรียญครบ (2021-12 เป็นต้นไป): L14 วัน Top {d.L[d.top==1].mean():.2f} ({int(d.top.sum())} วัน) วันอื่น {d.L[d.top==0].mean():.2f}")
