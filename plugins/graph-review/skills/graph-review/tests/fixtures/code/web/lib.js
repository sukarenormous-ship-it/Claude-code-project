// ฝังไว้: secret ไม่มีใครเรียก (C2 ⚠️) · unusedApi export แต่ไม่มีใครใช้ (C2 ℹ️) · helper ชนกับ app.js (C5)
const Lib = (() => {
  function init() { const secret = 1; return square(2) + secret; }
  function square(x) { return x * x; }
  function secret() { return 42; }
  function unusedApi() { return 1; }
  return { init, unusedApi, VERSION: '1.0' };
})();

function helper() { return 'lib'; }
