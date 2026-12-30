// เทสต์ของ js/greeks.js และค่าเริ่มต้นใน js/lessons.js — รัน: node --test tests/*.test.js
// โหลดไฟล์แบบเดียวกับเบราว์เซอร์ (script ธรรมดา ไม่ใช่ module) จึงไม่ต้องแก้โค้ดของแอป
const test = require('node:test');
const assert = require('node:assert');
const fs = require('node:fs');
const path = require('node:path');

const load = (file, name) =>
  new Function(fs.readFileSync(path.join(__dirname, '..', 'js', file), 'utf8') + `; return ${name};`)();
const Greeks = load('greeks.js', 'Greeks');
const LESSONS = load('lessons.js', 'LESSONS');

const close = (a, b, tol, msg) => assert.ok(Math.abs(a - b) < tol, `${msg}: ${a} ≠ ${b}`);

test('normalCDF ตรงกับตารางการแจกแจงปกติ', () => {
  const table = { '-2': 0.0227501, 0: 0.5, 0.1: 0.5398278, 0.5: 0.6914625, 1: 0.8413447, 1.96: 0.9750021, 3: 0.9986501 };
  for (const [x, v] of Object.entries(table)) close(Greeks.normalCDF(+x), v, 1e-6, `N(${x})`);
  close(Greeks.normalCDF(0.7) + Greeks.normalCDF(-0.7), 1, 1e-12, 'N(x) + N(-x)');
});

test('Black-Scholes: ค่าอ้างอิง และ put-call parity', () => {
  // S = K = 100, T = 1 ปี, r = 5%, σ = 20% → call 10.4506, put 5.5735 (ค่ามาตรฐานในตำรา)
  close(Greeks.callPrice(100, 100, 1, 0.05, 0.2), 10.4506, 1e-3, 'call');
  close(Greeks.putPrice(100, 100, 1, 0.05, 0.2), 5.5735, 1e-3, 'put');
  for (const S of [80, 100, 125]) {
    const T = 90 / 365;
    const lhs = Greeks.callPrice(S, 100, T, 0.02, 0.3) - Greeks.putPrice(S, 100, T, 0.02, 0.3);
    close(lhs, S - 100 * Math.exp(-0.02 * T), 1e-9, `parity S=${S}`);
  }
});

const spec = (kNear, kFar) => ({ kNear, kFar, daysNear: 30, daysFar: 90, r: 0.02, sigma: 0.25, S0: (kNear + kFar) / 2 });

test('Calendar Spread: P&L วันเปิดสถานะที่ S0 = 0', () => {
  close(Greeks.calendarSpreadPnL(100, spec(100, 100), 0), 0, 1e-12, 'P&L(S0, วันแรก)');
});

test('Calendar Spread: ขา Short ที่หมดอายุติดลบ intrinsic เมื่อ S > K', () => {
  const s = spec(100, 100);
  const debit = Greeks.timeSpreadNetDebit(s);
  const S = 140;
  const expected = Greeks.callPrice(S, 100, 60 / 365, s.r, s.sigma) - (S - 100) - debit;
  close(Greeks.calendarSpreadPnL(S, s, 30), expected, 1e-9, 'P&L ราคาสูง');
  assert.ok(Greeks.calendarSpreadPnL(S, s, 30) < 0, 'ราคาวิ่งหนี strike ต้องขาดทุน');
  assert.ok(Greeks.calendarSpreadPnL(100, s, 30) > 0, 'ราคาอยู่ที่ strike ตอนขา Near หมดอายุ ต้องกำไร');
});

test('Diagonal Spread: Long Far strike ต่ำกว่า Short Near = เอียงขาขึ้น (ตามบท 6.4)', () => {
  const bull = spec(105, 95);
  const at = S => Greeks.calendarSpreadPnL(S, bull, 30);
  assert.ok(at(105) > at(100) && at(100) > at(90), 'กำไรต้องเพิ่มเมื่อราคาขึ้นไปหา K₁');
  const bear = spec(95, 105);
  assert.ok(Greeks.calendarSpreadPnL(120, bear, 30) < 0, 'สลับ strike แล้วราคาขึ้นแรงต้องขาดทุน');
});

test('ค่าเริ่มต้นของทุกบทอยู่ในช่วงของ slider และตรงกับค่าเริ่มต้นของ slider', () => {
  // จับบั๊กหน่วยแบบ sigma: 0.25 ขณะที่ slider เป็น % (5–80)
  for (const l of LESSONS) {
    for (const c of l.controls || []) {
      if (c.type !== 'range') continue;
      const v = l.defaultParams && l.defaultParams[c.key];
      if (v === undefined) continue;
      assert.ok(v >= c.min && v <= c.max, `บท ${l.id} ${c.key} = ${v} อยู่นอกช่วง ${c.min}–${c.max}`);
      assert.strictEqual(v, c.default, `บท ${l.id} ${c.key}: defaultParams ${v} ≠ slider ${c.default}`);
    }
  }
});
