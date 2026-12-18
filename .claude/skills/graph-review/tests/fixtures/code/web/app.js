// ฝังไว้: ใช้ Later ตอนโหลดทั้งที่ later.js โหลดทีหลัง (C6) · เรียก Lib.missing ที่ไม่ได้ export (C6)
const App = (() => {
  const early = Later.compute(1);
  function start() {
    Lib.init();
    Lib.missing();
    const note = "call secret() later"; // ชื่อในสตริงไม่นับเป็นการเรียก
    return helper() + note + early;
  }
  return { start };
})();

function helper() { return 'app'; }

document.addEventListener('DOMContentLoaded', App.start);
