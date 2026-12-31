# ep08 · RSI เกิน 70 ขาย ต่ำกว่า 30 ซื้อ ได้ผลจริงไหม (Short, T-Q1)

> **ที่มา:** บทนี้เขียนโดย AI ตัวใหม่ในการทดลอง skill เมื่อ 2026-12-31 (โจทย์อยู่ที่ `docs/superpowers/trials/rsi-script.md`) ตอนเขียนยังถามเจ้าของช่องไม่ได้ ผู้เขียนจึงเลือกโครงเอง
> **สถานะ:** เจ้าของช่องอ่านบทนี้แล้วในวันเดียวกัน และเลือกใช้แทนบท Short เดิม (ep03) โดยขอแก้ 2 จุด ซึ่ง **ยังไม่ได้แก้**: (1) เพิ่มประโยคว่า 70 กับ 30 เป็นแค่เลขตั้งต้น บางคนใช้ 80 กับ 20 พร้อมผลทดสอบจริง (2) ใช้ตลาด 8 ตัวของช่อง แทน 6 ตัว แล้วนับตัวเลขใหม่ทั้งหมด
> ยังไม่มีการบันทึกอนุมัติ (`cc gate`) แก้ 2 จุดแล้วต้องส่งให้เจ้าของช่องอ่านอีกครั้งก่อน · ตัวเลขในไฟล์นี้มาจากตลาด 6 ตัว · การอ่านรอบสอง ผู้เขียนอ่านเอง ซึ่งอ่อนกว่าให้คนอื่นอ่าน

## รู้อะไรบ้าง

แหล่งที่เปิดอ่านในรอบนี้: [W] https://en.wikipedia.org/wiki/Relative_strength_index · [SC] https://chartschool.stockcharts.com/table-of-contents/technical-indicators-and-overlays/technical-indicators/relative-strength-index-rsi · [TV] https://www.tradingview.com/support/solutions/43000502338-relative-strength-index-rsi/ · [TVS] https://www.tradingview.com/support/solutions/43000742042/ · [FD] https://www.fidelity.com/learning-center/trading-investing/technical-analysis/technical-indicator-guide/RSI · [FN] https://www.finnomena.com/mrserotonin/what-is-rsi/ · [CXO] https://cxoadvisory.com/technical-trading/simple-test-of-rsi-as-an-abnormal-returns-indicator

### คืออะไร มาจากไหน
- RSI (Relative Strength Index) เป็นเครื่องมือกลุ่มวัดแรงของราคา วัดว่าราคาเปลี่ยนเร็วและมากแค่ไหน ออกมาเป็นตัวเลข 0–100 [แหล่ง: https://en.wikipedia.org/wiki/Relative_strength_index] [แหล่ง: https://chartschool.stockcharts.com/table-of-contents/technical-indicators-and-overlays/technical-indicators/relative-strength-index-rsi]
- J. Welles Wilder เป็นคนคิด ตีพิมพ์ปี 1978 ในหนังสือ New Concepts in Technical Trading Systems และนิตยสาร Commodities ฉบับ มิ.ย. 1978 [แหล่ง: https://en.wikipedia.org/wiki/Relative_strength_index] [แหล่ง: https://www.tradingview.com/support/solutions/43000502338-relative-strength-index-rsi/]
- โจทย์ที่ตอบ: ราคาที่ขึ้นเร็วมากถึงจุดหนึ่งถือว่า overbought ลงเร็วมากถือว่า oversold และ Wilder เชื่อว่าการกลับตัวใกล้มา [แหล่ง: https://en.wikipedia.org/wiki/Relative_strength_index]
- คนละเรื่องกับ relative strength ที่เทียบหุ้นกับตลาด [แหล่ง: https://en.wikipedia.org/wiki/Relative_strength_index]

### ทำจากอะไร
- เส้น RSI อยู่ในช่องแยกเหนือหรือใต้กราฟราคา สเกล 0–100 [แหล่ง: https://en.wikipedia.org/wiki/Relative_strength_index] [แหล่ง: https://chartschool.stockcharts.com/table-of-contents/technical-indicators-and-overlays/technical-indicators/relative-strength-index-rsi] · สร้างเองจากราคา S&P 500: ต่ำสุด 9.7 สูงสุด 86.7 ค่ากลาง 54.6 [ทำเอง: data/rsi_parts.json]
- เส้นระดับ 70 (บน) 30 (ล่าง) และเส้นประ 50 (กลาง) [แหล่ง: https://en.wikipedia.org/wiki/Relative_strength_index] [แหล่ง: https://www.tradingview.com/support/solutions/43000502338-relative-strength-index-rsi/]
- ค่าตั้ง: จำนวนวัน (Length) 14 ตามที่ Wilder แนะนำ, ราคาที่ใช้ (Source) คือราคาปิด [แหล่ง: https://chartschool.stockcharts.com/table-of-contents/technical-indicators-and-overlays/technical-indicators/relative-strength-index-rsi] [แหล่ง: https://www.tradingview.com/support/solutions/43000502338-relative-strength-index-rsi/]
- สูตร: ดูการเปลี่ยนแปลงของราคาปิดทีละวัน แยกวันขึ้นกับวันลง → ค่าเฉลี่ยฝั่งขึ้น (Average Gain) กับฝั่งลง (Average Loss) → RS = ฝั่งขึ้น ÷ ฝั่งลง → RSI = 100 − 100 ÷ (1 + RS) [แหล่ง: https://chartschool.stockcharts.com/table-of-contents/technical-indicators-and-overlays/technical-indicators/relative-strength-index-rsi] [แหล่ง: https://www.tradingview.com/support/solutions/43000502338-relative-strength-index-rsi/]
- ลองคิดมือ: 14 วัน ขึ้นรวม 8 บาท ลงรวม 2 บาท → RSI = 100 × 8 ÷ (8 + 2) = 80 · ขึ้นทุกวัน = 100 · ลงทุกวัน = 0 [ทำเอง: data/rsi_parts.json]
- การเฉลี่ยแบบ Wilder: ครั้งแรกเฉลี่ยธรรมดา 14 วัน หลังจากนั้น (ค่าเดิม × 13 + ค่าใหม่) ÷ 14 วันที่เก่ากว่า 14 วันจึงยังมีน้ำหนักเหลืออยู่ [แหล่ง: https://chartschool.stockcharts.com/table-of-contents/technical-indicators-and-overlays/technical-indicators/relative-strength-index-rsi] · เริ่มคำนวณคนละจุด ค่าต่างกันได้ถึง 5.75 จุดในช่วง 30–60 วันแรก แล้วเท่ากันหลัง 250 วัน [ทำเอง: data/rsi_parts.json]
- แบบเฉลี่ยธรรมดา (Cutler's RSI) [แหล่ง: https://en.wikipedia.org/wiki/Relative_strength_index] ให้ค่าต่างจากแบบ Wilder เฉลี่ย 6.6 จุด มากสุด 30 จุด บน S&P 500 [ทำเอง: data/rsi_parts.json]
- บน TradingView มีเพิ่ม: เส้นค่าเฉลี่ยของ RSI (Smoothing: ชนิดและความยาว ค่าตั้งต้นความยาว 14), ตัวเลือก SMA + Bollinger Bands, ตัวเลือกให้ขีด divergence เอง, และเลือก timeframe ของ indicator ได้ [แหล่ง: https://www.tradingview.com/support/solutions/43000502338-relative-strength-index-rsi/] [แหล่ง: https://www.tradingview.com/support/solutions/43000742042/]
- ใช้กับกราฟรายวัน รายสัปดาห์ รายชั่วโมง รายนาทีได้ [แหล่ง: https://chartschool.stockcharts.com/table-of-contents/technical-indicators-and-overlays/technical-indicators/relative-strength-index-rsi]

### คนใช้ยังไง
1. overbought / oversold: เกิน 70 ขาย ต่ำกว่า 30 ซื้อ ("น้อยกว่า 30 คือ Oversold ให้ [ซื้อ]" "มากกว่า 70 คือ Overbought ให้ [ขาย]") [แหล่ง: https://www.finnomena.com/mrserotonin/what-is-rsi/] [แหล่ง: https://en.wikipedia.org/wiki/Relative_strength_index] · ปรับเป็น 80/20 หรือ 90/10 ก็มี [แหล่ง: https://chartschool.stockcharts.com/table-of-contents/technical-indicators-and-overlays/technical-indicators/relative-strength-index-rsi] [แหล่ง: https://www.tradingview.com/support/solutions/43000502338-relative-strength-index-rsi/]
2. divergence: ราคาทำจุดสูงใหม่แต่ RSI ไม่ทำ (หรือกลับกันที่จุดต่ำ) [แหล่ง: https://chartschool.stockcharts.com/table-of-contents/technical-indicators-and-overlays/technical-indicators/relative-strength-index-rsi] [แหล่ง: https://www.finnomena.com/mrserotonin/what-is-rsi/]
3. failure swing: ดูเส้น RSI อย่างเดียว ขึ้นเกิน 70 ย่อ เด้งไม่ถึง 70 แล้วหลุดจุดต่ำเดิม (และกลับกันที่ 30) [แหล่ง: https://chartschool.stockcharts.com/table-of-contents/technical-indicators-and-overlays/technical-indicators/relative-strength-index-rsi] [แหล่ง: https://www.tradingview.com/support/solutions/43000502338-relative-strength-index-rsi/]
4. ดูแนวโน้ม: ขาขึ้น RSI มักอยู่ 40–90 ขาลง 10–60 (Brown) หรือ 40–80 กับ 60–20 (Cardwell), เส้น 50 เป็นแนวรับแนวต้าน [แหล่ง: https://chartschool.stockcharts.com/table-of-contents/technical-indicators-and-overlays/technical-indicators/relative-strength-index-rsi] [แหล่ง: https://en.wikipedia.org/wiki/Relative_strength_index] [แหล่ง: https://www.fidelity.com/learning-center/trading-investing/technical-analysis/technical-indicator-guide/RSI]
5. positive / negative reversal ของ Cardwell [แหล่ง: https://chartschool.stockcharts.com/table-of-contents/technical-indicators-and-overlays/technical-indicators/relative-strength-index-rsi] [แหล่ง: https://www.tradingview.com/support/solutions/43000502338-relative-strength-index-rsi/]
6. ใช้คู่กับแนวโน้ม: ซื้อตอนต่ำกว่า 30 เฉพาะในขาขึ้น [แหล่ง: https://chartschool.stockcharts.com/table-of-contents/technical-indicators-and-overlays/technical-indicators/relative-strength-index-rsi] [แหล่ง: https://www.finnomena.com/mrserotonin/what-is-rsi/]
7. ตีเส้นแนวรับแนวต้านและรูปแบบบนเส้น RSI เอง [แหล่ง: https://www.fidelity.com/learning-center/trading-investing/technical-analysis/technical-indicator-guide/RSI] [แหล่ง: https://www.finnomena.com/mrserotonin/what-is-rsi/]

### ต้องรู้อะไรก่อน
- อ่านกราฟราคารายวันและรู้ว่าราคาปิดคืออะไร · ค่าเฉลี่ย · เปอร์เซ็นต์ (คนดูที่มีแอปเทรดรู้อยู่แล้ว)
- ตลาดหุ้นปกติก็ค่อยๆ ขึ้นอยู่แล้ว: S&P 500 ทุกช่วง 20 วันทำการ ขึ้นเฉลี่ย 0.71% ผลหลังสัญญาณจึงต้องเทียบกับค่านี้ [ทำเอง: data/rsi_summary.json]

### เข้าใจผิดบ่อย และข้อจำกัด
- ในแนวโน้มแรง RSI ค้างอยู่ในโซน overbought หรือ oversold ได้นาน [แหล่ง: https://chartschool.stockcharts.com/table-of-contents/technical-indicators-and-overlays/technical-indicators/relative-strength-index-rsi] [แหล่ง: https://www.fidelity.com/learning-center/trading-investing/technical-analysis/technical-indicator-guide/RSI] · S&P 500: RSI เกิน 70 อยู่ 8.6% ของวัน ต่ำกว่า 30 อยู่ 2.8% ค้างเกิน 70 ติดกันนานสุด 24 วัน ต่ำกว่า 30 นานสุด 26 วัน [ทำเอง: data/rsi_parts.json]
- overbought / oversold ได้ผลดีที่สุดตอนราคาแกว่งในกรอบ [แหล่ง: https://chartschool.stockcharts.com/table-of-contents/technical-indicators-and-overlays/technical-indicators/relative-strength-index-rsi]
- ไม่ควรใช้ RSI ตัวเดียวตัดสินใจ [แหล่ง: https://www.finnomena.com/mrserotonin/what-is-rsi/] [แหล่ง: https://chartschool.stockcharts.com/table-of-contents/technical-indicators-and-overlays/technical-indicators/relative-strength-index-rsi]
- 14, 70, 30 เป็นค่าตั้ง ไม่ใช่กฎธรรมชาติ ปรับได้ [แหล่ง: https://chartschool.stockcharts.com/table-of-contents/technical-indicators-and-overlays/technical-indicators/relative-strength-index-rsi] [แหล่ง: https://www.tradingview.com/support/solutions/43000502338-relative-strength-index-rsi/]
- มีคนทดสอบสูตร 30/70 แล้ว: SPY ปี 1993–2008 แพ้การถือเฉยๆ (34 รอบซื้อขาย) [แหล่ง: https://cxoadvisory.com/technical-trading/simple-test-of-rsi-as-an-abnormal-returns-indicator] (อ่านได้เฉพาะบทสรุป เนื้อเต็มต้องเสียเงิน) · Wikipedia อ้าง Marek & Šedivá 2017 ว่าระยะยาวมักแพ้ buy-and-hold [แหล่ง: https://en.wikipedia.org/wiki/Relative_strength_index]
- คำว่า "ซื้อมากเกินไป / ขายมากเกินไป" ช่องไม่ใช้ ใช้ overbought / oversold [เจ้าของช่อง]

### เราทดสอบแล้วได้อะไร
แผนเขียนไว้ก่อนดูผล: `data/PLAN.md` · ผล: `data/rsi_summary.json` (สคริปต์ `data/gen_rsi.py`) · นับซ้ำด้วยโค้ดอีกชุดที่ไม่ใช้ toolkit: `data/rsi_parts.json` (`data/check_rsi.py`) ได้ตรงกันทุกตัว
- S&P 500 รายวัน ม.ค. 1970 – ธ.ค. 2026 (57 ปี) ซื้อขายที่ราคาปิดวันถัดไป ถือ 20 วันทำการ ไม่รวมปันผล fee และ slippage · ปกติ 20 วันขึ้นเฉลี่ย 0.71% [ทำเอง: data/rsi_summary.json]
- ข้าม 70 (324 ครั้ง): 20 วันถัดไปขึ้นเฉลี่ย 0.78% ไม่ได้ลง และไม่แย่กว่าปกติ (ใน 100 คนที่ไม่ดู RSI มี 59 คนที่ได้ผลแย่เท่านี้หรือแย่กว่า) → ไม่ผ่าน [ทำเอง: data/rsi_summary.json]
- หลุด 30 (150 ครั้ง): ขึ้นเฉลี่ย 1.17% แต่ใน 100 คนที่ไม่ดู RSI ก็มีราว 16 คนที่ทำได้ดีเท่านี้ → ยังไม่ผ่าน (เกณฑ์ไม่ถึง 5) · ขึ้นบ่อยพอๆ กับปกติ 60.7% เทียบ 61.2% [ทำเอง: data/rsi_summary.json]
- 6 ตลาด (S&P 500, Nasdaq 100, Nikkei 225, TDEX, ทองคำ, Bitcoin) × 2 ฝั่ง = 12 รอบ ผ่าน 1 (ทองคำฝั่ง 30: 2.24% เทียบ 0.91%, 56 ครั้ง, p 0.0468) โชคอย่างเดียวคาดว่าผ่าน 0.6 รอบ [ทำเอง: data/rsi_summary.json]
- ลองทีหลัง (บอกว่าลองทีหลัง): ระยะถือ 5, 10, 40, 60 วัน 48 รอบ ผ่าน 4 (S&P 500 ฝั่ง 30 ที่ 40 และ 60 วัน, ทองคำฝั่ง 30 ที่ 5 และ 10 วัน) · เลขของแต่ละตลาดเอง (เลือกจากครึ่งแรก วัดครึ่งหลัง) 12 รอบ ผ่าน 0 · รวม 60 รอบ ผ่าน 4 โชคอย่างเดียวคาดว่าผ่าน 3 [ทำเอง: data/rsi_summary.json]
- ตลาดไทย: Yahoo มีดัชนี SET แค่ 1 วัน จึงใช้ TDEX (ThaiDEX SET50) ตั้งแต่ ม.ค. 2008 เปลี่ยนก่อนเห็นผล [ทำเอง: data/PLAN.md]

### ยังไม่รู้
- divergence, failure swing, การใช้คู่กับแนวโน้ม, หุ้นรายตัว, กราฟที่ไม่ใช่รายวัน, และผลหลังหักต้นทุนซื้อขาย: ยังไม่ได้ทดสอบ
- ผลที่ผ่านตอนถือ 40 และ 60 วัน จริงหรือฟลุก: ต้องลองกับข้อมูลใหม่
- คำของ Wilder เอง: ไม่ได้เปิดหนังสือ ทุกอย่างที่ว่า "Wilder บอก" มาจากหน้าเว็บที่เล่าต่อ
- แหล่งไม่ตรงกัน: Wilder มอง divergence เป็นสัญญาณกลับตัว Cardwell มองว่ายืนยันแนวโน้มเดิม [แหล่ง: https://en.wikipedia.org/wiki/Relative_strength_index] [แหล่ง: https://www.tradingview.com/support/solutions/43000502338-relative-strength-index-rsi/]
- ค่าตั้งต้นของเส้นเฉลี่ย RSI บน TradingView เปิดอยู่หรือไม่: หน้า help บอกแค่ว่า "SMA หรือ None แล้วแต่ indicator"
- ไม่มีบรรทัด `[จำได้]` เหลืออยู่

## โครงเรื่อง

โครง: เจ้าของช่องยังไม่ได้ตอบ (ข้อความที่จะถาม: `docs/superpowers/trials/rsi-script-new-skill-asked.md`) ผู้เขียนเลือกเอง 2026-12-31

- **แก่น:** ดูจบแล้ว คนดูจะบอกเพื่อนได้ว่า สูตร RSI เกิน 70 ขาย ต่ำกว่า 30 ซื้อ พอนับกับราคาจริงแล้ว ยังไม่เห็นหลักฐานที่ชัดพอว่าดีกว่าวันปกติ และเวลาใครบอกสูตรอะไร ให้ถามว่าเทียบกับวันปกติแล้วดีกว่าแค่ไหน
- **คนดู:** คนที่มีแอปเทรด เคยเห็นเส้น RSI และเคยได้ยินเลข 70 กับ 30 แต่ไม่เคยศึกษาว่ามันคืออะไร
- **บันได:**
  1. สูตรที่เคยได้ยิน: เกิน 70 ขาย ต่ำกว่า 30 ซื้อ และคำถามว่าได้ผลจริงไหม (s01)
  2. RSI คือตัวเลข 0–100 ที่ดูว่า 14 วันที่ผ่านมาฝั่งขึ้นหรือฝั่งลงแรงกว่ากัน · เกิน 70 เรียก overbought ต่ำกว่า 30 เรียก oversold (s02 สองคำนี้อธิบายตรงนี้)
  3. ทำไมคนเชื่อ: ขึ้นมาแรงเดี๋ยวก็ลง ลงมาแรงเดี๋ยวก็เด้ง ซึ่งฟังมีเหตุผล (s03)
  4. วิธีนับ: S&P 500 ตั้งแต่ 1970 ทุกครั้งที่ข้าม 70 หรือหลุด 30 ดูราคาอีก 20 วันทำการ เทียบกับ 20 วันปกติ เพราะปกติหุ้นก็ขึ้นอยู่แล้ว (s04)
  5. เลขดีอาจแค่ฟลุก เหมือนเดาข้อสอบทั้งห้อง (s05)
  6. 100 คนที่ไม่ดู RSI และเกณฑ์ผ่าน ไม่ถึง 5 คน (s06)
  7. คนดูทาย: ลงตามสูตร หรือขึ้นต่อเหมือนปกติ (s07)
  8. ฝั่ง 70: ยังขึ้นต่อ 0.78% เทียบปกติ 0.71% (s08)
  9. ฝั่ง 30: 1.17% ดูดีกว่า แต่ 16 ใน 100 คนทำได้ เลยยังไม่ผ่าน (s09)
  10. ตลาดอื่น: รวม 12 รอบ ผ่าน 1 ซึ่งฟลุกได้ (s10)
  11. ถือนานขึ้น 40 กับ 60 วัน ฝั่ง 30 กลับผ่าน แต่ลองทีหลัง ยังไม่กล้าเชื่อ (s11)
  12. พูดได้แค่ไหน และคำถามติดตัว (s12, s13)
- **เอา / เก็บ / ไม่เอา:**
  - ทำจากอะไร: เส้น RSI และสเกล 0–100 เอา · เส้น 70 กับ 30 เอา · 14 วัน เอา (พูดหนึ่งครั้ง) · ราคาปิด เอา (บนจอ) · เส้น 50 เก็บไว้คลิปยาว · สูตร (วันขึ้น วันลง ค่าเฉลี่ย RS) เก็บไว้คลิปยาวพร้อมตัวอย่าง 8 บาท 2 บาท · การเฉลี่ยแบบ Wilder และ Cutler เก็บ · เส้นเฉลี่ยของ RSI กับ Bollinger Bands บน TradingView ไม่เอา เพราะไม่เกี่ยวกับสูตร 70/30 (บอกในคำอธิบายใต้คลิป) · timeframe อื่น ไม่เอา (ทดสอบแค่รายวัน บอกบนจอทุกฉากผล)
  - คนใช้ยังไง: เกิน 70 ขาย ต่ำกว่า 30 ซื้อ เอา · ปรับเลขเป็น 80/20 เก็บ (ลองแล้วทีหลัง ผ่าน 0 จาก 12 บอกในคำอธิบาย) · divergence เก็บเป็น Short ของมันเอง · failure swing เก็บ · ดูแนวโน้มและเส้น 50 เก็บ · reversal ของ Cardwell เก็บ · ใช้คู่กับแนวโน้ม เก็บ · ตีเส้นบน RSI ไม่เอา (วัดเป็นกติกาไม่ได้) · ทั้งหมดนี้ s12 บอกรวมว่า "วิธีใช้อย่างอื่น ผมยังไม่ได้ลอง"

## บท

ความยาวโดยประมาณ 2 นาที 39 วินาที (2,098 ตัวอักษร ÷ 13.8 ตัวต่อวินาทีของเสียง `local` + 0.55 วินาทีต่อฉาก × 13 ฉาก = 159 วินาที) เวลาจริงมาจากเสียงจริงที่ step 4 · เพดานของ Short คือ 170 วินาที
`|` คือจุดที่ซับตัดบรรทัดได้ ไม่ออกเสียง

| ฉาก · template | เสียงที่ได้ยิน | ภาพบนจอ | ตัวเลขมาจากไหน |
|---|---|---|---|
| s01 · AskHook | หลายคนคงเคยได้ยินสูตรนี้ \|RSI เกิน 70 ให้ขาย \|ต่ำกว่า 30 ให้ซื้อ \|แต่ทำตามแล้ว มันได้ผลจริงไหม \|ผมเอาราคาจริง 57 ปี มานับให้ดูครับ | สองบรรทัดขึ้นตามเสียง: «RSI เกิน 70 ให้ขาย» «RSI ต่ำกว่า 30 ให้ซื้อ» แล้วคำถาม «ทำตามแล้ว ได้ผลจริงไหม?» · รูปนกฮูกกำลังคิด | 57 ปี = data/rsi_summary.json#settings.main_market_years · 70, 30 = #settings.high, #settings.low |
| s02 · LevelGauge | RSI เป็นตัวเลข 0 ถึง 100 \|มันดูราคาช่วง 14 วันที่ผ่านมา \|ว่าฝั่งขึ้นหรือฝั่งลงแรงกว่ากัน \|ถ้าขึ้นมาแรงจนเลขเกิน 70 \|เขาเรียกว่า overbought \|ส่วนถ้าลงมาแรงจนต่ำกว่า 30 \|เขาเรียกว่า oversold ครับ | มาตรวัด 0–100 หัวเรื่อง «RSI · เส้นใต้กราฟราคา» บรรทัดเล็ก «ค่าตั้งต้น 14 วัน คิดจากราคาปิด» · เข็มวิ่งขึ้นเลย 70 ป้าย «overbought · ขึ้นมาแรง» แล้วลงต่ำกว่า 30 ป้าย «oversold · ลงมาแรง» | 0–100, 14, 70, 30: หน้า Wikipedia และ StockCharts ที่เปิดอ่าน · สร้างเส้นเองแล้วใน data/rsi_parts.json |
| s03 · SplitCompare | คนเลยคิดต่อว่า \|ขึ้นมาแรงขนาดนี้ เดี๋ยวก็ต้องลง เลยขาย \|ลงมาแรงขนาดนี้ เดี๋ยวก็ต้องเด้ง เลยซื้อ \|ฟังแล้วก็มีเหตุผลอยู่นะครับ | สองการ์ดขึ้นทีละใบตามเสียง: ซ้าย «เกิน 70» → ขึ้นมาแรงแล้ว · น่าจะใกล้ลง · ขาย / ขวา «ต่ำกว่า 30» → ลงมาแรงแล้ว · น่าจะใกล้เด้ง · ซื้อ | ไม่มีตัวเลขใหม่ · เหตุผลของความเชื่อ: Wikipedia (Wilder: ขึ้นเร็วมากถึงจุดหนึ่งถือว่า overbought และน่าจะกลับตัว) |
| s04 · FlowDiagram | ผมเลยลองนับดูครับ \|เอาดัชนีหุ้นอเมริกา S&P 500 ตั้งแต่ปี 1970 \|ทุกครั้งที่ RSI ข้าม 70 หรือหลุด 30 \|ก็ดูว่าอีก 20 วันทำการ ราคาไปทางไหน \|แล้วเทียบกับ 20 วันปกติ \|เพราะปกติหุ้นมันก็ค่อยๆ ขึ้นของมันอยู่แล้ว | สี่กล่องเรียงลง สว่างทีละกล่องตามเสียง: «S&P 500 รายวัน ม.ค. 1970 – ธ.ค. 2026» → «วันที่ RSI ข้าม 70 / หลุด 30» → «ราคาอีก 20 วันทำการ (ราว 1 เดือน)» → «เทียบกับ 20 วันปกติ» | 1970 = data/rsi_summary.json#assets.S&P 500.from · 20 = #days · ราว 1 เดือน (บนจอ): ไม่ใช่ค่าวัด 20 วันทำการ ≈ 4 สัปดาห์ · ปกติขึ้น = #assets.S&P 500.tests.cross70_sell.normal_pct (+0.71% ต่อ 20 วัน) |
| s05 · AskHook | แต่ต่อให้เลขออกมาดี \|ผมก็ยังไม่กล้าเชื่อทันทีนะครับ \|เพราะมันอาจจะแค่ฟลุกก็ได้ \|เหมือนข้อสอบกากบาท \|ถ้าเดามั่วกันทั้งห้อง \|ก็ยังมีคนได้คะแนนดีอยู่ดี | บรรทัด «เลขออกมาดี» แล้ว «อาจแค่ฟลุก» · คำถาม «รู้ได้ยังไงว่าไม่ใช่ฟลุก?» · รูปลูกเต๋า | ไม่มีตัวเลข |
| s06 · HundredPeople | ผมเลยสมมติคนขึ้นมา 100 คน \|ซื้อขายกี่ครั้งก็เท่ากัน \|แค่เลือกวันโดยไม่ดู RSI \|ถ้าใน 100 คนนี้ \|มีคนทำได้ดีเท่า RSI ไม่ถึง 5 คน \|ผมถึงจะนับว่าผ่านครับ | คน 100 คนเดินเข้ามาเต็มจอ หัวเรื่อง «100 คนที่ไม่ดู RSI» บรรทัดเล็ก «ซื้อขายเท่ากัน แค่คนละวัน» · ท้ายฉากขึ้นเกณฑ์ «ทำได้ดีเท่า RSI ไม่ถึง 5 คน = ผ่าน» | 100, 5 = data/rsi_summary.json#pass_below_pct (5 ใน 100) |
| s07 · GuessCards | ก่อนดูผล ลองทายกันก่อนครับ \|หลัง RSI ข้าม 70 ผ่านไป 20 วัน \|ราคาจะลงอย่างที่สูตรบอก \|หรือว่ายังขึ้นต่อเหมือนวันปกติ | หัวเรื่อง «หลังข้าม 70 อีก 20 วัน?» · การ์ดสองใบ: «ลงตามสูตร» (ลูกศรลง) กับ «ขึ้นต่อเหมือนปกติ» (ลูกศรขึ้น) · กล่องเกณฑ์ «ผ่าน = ใน 100 คนที่ไม่ดู RSI ทำได้เท่านี้ไม่ถึง 5 คน» · ป้ายล่าง: S&P 500 รายวัน · ม.ค. 1970 – ธ.ค. 2026 · 20 วันทำการถัดไป · ไม่รวมปันผล fee และ slippage | 70, 20, 100, 5 จากไฟล์เดียวกัน |
| s08 · SignalBars | คำตอบคือยังขึ้นต่อครับ \|ขายไปก็ไม่ได้ช่วยอะไร \|ผ่านไป 20 วัน ราคายังขึ้นต่อเฉลี่ย 0.78% \|ซึ่งปกติผ่านไป 20 วัน \|มันก็ขึ้นเฉลี่ย 0.71% อยู่แล้ว \|แทบไม่ต่างกันเลย | หัวเรื่อง «ข้าม 70 แล้วขาย» บรรทัดเล็ก «เกิดสัญญาณ 324 ครั้ง» · แท่ง «หลังข้าม 70» +0.78% เทียบแท่ง «ปกติ» +0.71% ขึ้นตามเสียง · ป้ายผล «ไม่ผ่าน: ราคาไม่ได้ลง» · ป้ายล่าง: S&P 500 รายวัน · ม.ค. 1970 – ธ.ค. 2026 · 20 วันทำการถัดไป · ไม่รวมปันผล fee และ slippage | 0.78 = data/rsi_summary.json#assets.S&P 500.tests.cross70_sell.after_pct (0.782) · 0.71 = …normal_pct (0.714) · 324 = …signals |
| s09 · SignalBars | ส่วนฝั่ง 30 ดูดีกว่าครับ \|ขึ้นเฉลี่ย 1.17% \|ปกติก็ขึ้นแค่ 0.71% \|แต่อย่าเพิ่งดีใจนะ \|เพราะ 100 คน\|ที่ไม่ดู RSI เมื่อกี้ \|ก็มีราวๆ 16 คน\|ที่ทำได้ดีเท่านี้ \|ผมตั้งไว้ว่าต้องไม่ถึง 5 \|ก็เลยยังไม่ผ่าน | หัวเรื่อง «หลุด 30 แล้วซื้อ» บรรทัดเล็ก «เกิดสัญญาณ 150 ครั้ง» · แท่ง «หลังหลุด 30» +1.17% เทียบแท่ง «ปกติ» +0.71% · แถบโชค «ไม่ดู RSI 100 คน ทำได้เท่านี้ราว 16 คน» เทียบเส้นเกณฑ์ 5 · ป้ายผล «ยังไม่ผ่าน» · ป้ายล่าง: S&P 500 รายวัน · ม.ค. 1970 – ธ.ค. 2026 · 20 วันทำการถัดไป · ไม่รวมปันผล fee และ slippage | 1.17 = data/rsi_summary.json#assets.S&P 500.tests.cross30_buy.after_pct (1.166) · 0.71 = …normal_pct · 16 = …others_as_good_of_100 (p 0.1632) · 150 = …signals · 5 = #pass_below_pct |
| s10 · ResultGrid | แล้วตลาดอื่นล่ะ \|ผมลองเพิ่มอีก 5 ตลาด \|มีทั้งหุ้นไทย ทองคำ แล้วก็ Bitcoin \|ลองทั้ง 70 ทั้ง 30 \|นับรวม S&P 500 ด้วยก็เป็น 12 รอบ \|ผ่านรอบเดียวครับ คือทองคำฝั่ง 30 \|แต่จำเรื่องเดาข้อสอบได้ไหม \|ต่อให้ RSI ไม่ได้ช่วยอะไรเลย \|ลองตั้ง 12 รอบ \|ก็มีสิทธิ์ฟลุกผ่านสักรอบได้อยู่แล้ว | ตาราง 6 แถว 2 ช่อง («ข้าม 70 แล้วขาย» / «หลุด 30 แล้วซื้อ») เติมทีละแถว: S&P 500 (ตั้งแต่ ม.ค. 1970) · Nasdaq 100 (ต.ค. 1985) · Nikkei 225 (ม.ค. 1970) · TDEX กองทุนหุ้นไทย (ม.ค. 2008) · ทองคำ (ส.ค. 2000) · Bitcoin (ก.ย. 2014) · ช่องเดียวที่ขึ้น «ผ่าน» คือทองคำฝั่ง 30 · นับ «ผ่าน 1 จาก 12 รอบ» แล้วขึ้น «โชคอย่างเดียว ก็คาดว่าผ่านราว 0.6 รอบ» · ป้ายล่าง: «ราคาปิดรายวัน ถึง ธ.ค. 2026 · ถือ 20 วันทำการเหมือนกันทุกรอบ · ไม่รวมปันผล fee และ slippage» | 5 = data/rsi_summary.json#settings.other_markets · 12 = #totals.tests · 1 = #totals.passed (ทองคำ cross30_buy: p 0.0468) · 0.6 รอบ = #totals.expected_by_chance · เดือนเริ่ม = #assets.*.from |
| s11 · SignalBars | ทีนี้ ถ้าถือนานกว่า 20 วันล่ะ \|ผมลอง 40 กับ 60 วันดูด้วย \|ฝั่ง 30 ของ S&P 500 กลับผ่านครับ \|แต่ผมยังไม่กล้าเชื่อนะ \|เพราะมาลองตอนที่รู้แล้วว่า 20 วันไม่ผ่าน \|อาจจะดีจริงหรือฟลุกก็ได้ | หัวเรื่อง «ลองทีหลัง: หลุด 30 แล้วถือ 60 วัน» บรรทัดเล็ก «เกิดสัญญาณ 149 ครั้ง» · แท่ง «หลังหลุด 30» +3.77% เทียบแท่ง «ปกติ 60 วัน» +2.16% · แถบโชค «ไม่ดู RSI 100 คน ทำได้เท่านี้ราว 3 คน» เทียบเส้นเกณฑ์ 5 · ป้ายผล «ผ่าน แต่ลองทีหลัง ต้องลองกับข้อมูลใหม่ก่อน» แล้วขึ้น «ลองทีหลังรวม 60 รอบ ผ่าน 4 · โชคอย่างเดียวคาดว่าผ่าน 3» · ป้ายล่าง: «S&P 500 รายวัน · ม.ค. 1970 – ธ.ค. 2026 · 60 วันทำการถัดไป (ถือ 40 วัน: +2.59% เทียบปกติ +1.44% ราว 4 คน) · ไม่รวมปันผล fee และ slippage» | 40, 60 = data/rsi_summary.json#tried_after.other_days_buy.S&P 500.d40 / .d60 (after_pct 2.594 / 3.765 · normal_pct 1.435 / 2.16 · others_as_good_of_100 4 / 3 · signals 149) · 60 รอบ ผ่าน 4 คาดว่าฟลุก 3 = #tried_after.totals_all |
| s12 · CanSay | ใครใช้ RSI อยู่ ไม่ต้องตกใจนะ \|ผมไม่ได้บอกว่า RSI ใช้ไม่ได้ \|วิธีใช้อย่างอื่น ผมยังไม่ได้ลอง \|ที่พูดได้ตอนนี้ก็คือ \|ผมยังไม่เห็นหลักฐานที่ชัดพอ\|ว่าเห็น 70 แล้วขาย เห็น 30 แล้วซื้อ \|มันดีกว่าวันปกติครับ | สองกล่อง: «ยังพูดไม่ได้» → «RSI ใช้ไม่ได้ · วิธีอื่นของ RSI ยังไม่ได้ลอง» แล้ว «พูดได้» → «ยังไม่เห็นหลักฐานที่ชัดพอว่า เห็น 70 ขาย เห็น 30 ซื้อ ดีกว่าวันปกติ (6 ตลาด ถือ 20 วัน ใช้ RSI อย่างเดียว)» | 70, 30, 6, 20 จากไฟล์เดียวกัน · ไม่มีตัวเลขใหม่ |
| s13 · EndCard | คราวหน้าใครบอกสูตรอะไรมา \|ลองถามกลับสักคำครับ \|ว่าเทียบกับวันปกติแล้ว \|มันดีกว่ากันสักแค่ไหน | หัวเรื่องสองบรรทัด «RSI เกิน 70 ขาย ต่ำกว่า 30 ซื้อ» / «ได้ผลจริงไหม?» · กล่อง «คำถามติดตัว: เทียบกับวันปกติแล้ว ดีกว่าแค่ไหน» · «กดติดตามไว้ ตอนหน้าลองสูตรอื่นกัน» · คำถามชวนคอมเมนต์ «อยากให้ลองสูตรไหนต่อ?» · รูปนกฮูกยิ้ม | 70, 30 จากไฟล์เดียวกัน |

**ต่างจาก template ของ Short ตรงไหน และทำไม**
- เพิ่ม s11 (ถือ 40 กับ 60 วัน ฝั่ง 30 กลับผ่าน): ผลที่เจอทีหลังต่างจากผลหลัก ถ้าไม่บอก คำว่า "ยังไม่ผ่าน" ของฝั่ง 30 จะกว้างเกินที่วัดได้ ใช้เวลาราว 13 วินาที
- เรื่องฟลุกแยกเป็นสองฉาก (s05 เดาข้อสอบ, s06 คน 100 คน) เพราะภาพเดียวอยู่ไม่ได้ถึง 20 วินาที · ใช้ "เดาข้อสอบทั้งห้อง" เป็นเรื่องใกล้ตัวแทนโยนเหรียญ
- ฉากทาย (s07) ถามฝั่ง 70 ฝั่งเดียว ฝั่ง 30 ตอบต่อใน s09 ไม่ทายซ้ำ
- ตัดออกทั้งเรื่องเพื่อให้อยู่ใต้ 170 วินาที: ตัวอย่างหนังยาง (ทำไมฟังมีเหตุผล), "20 วันทำการคือราว 1 เดือน" (ย้ายไปบนจอ), "ต้องไปลองกับข้อมูลใหม่ก่อน" (ย้ายไปบนจอ s11)

## บทเสร็จหรือยัง (10 ข้อ)

1. ตามโครงเรื่อง: ใช่ทุกฉากเป็นขั้นบันไดตามลำดับ คำใหม่ (overbought, oversold) อธิบายในฉากที่พูดครั้งแรก ไม่มีอะไรพิงบรรทัด `[จำได้]` คำถามถามใน s01 ตอบใน s12 มุมมาจากผลข้อมูล · **แต่โครงเรื่องยังไม่ได้รับคำตอบจากเจ้าของช่อง**
2. ตัวเลขทุกตัวอยู่ใน `data/rsi_summary.json` หรือ `data/rsi_parts.json` เขียนเป็นเลข มีช่วงเวลาและเงื่อนไขอยู่ในฉากเดียวกัน (พูดหรือบนจอ): ใช่
3. ก่อนผล: วัดอะไร (ราคาอีก 20 วันทำการ) กับอะไร (S&P 500) ตั้งแต่เมื่อไร (1970) เทียบกับอะไร (20 วันปกติ) เกณฑ์ผ่าน (ไม่ถึง 5 ใน 100): ใช่ ใน s04 และ s06
4. ผลแต่ละตัวอยู่คู่กับตัวเทียบและจำนวนครั้ง: ใช่ (324, 150, 149 ครั้งอยู่บนจอ)
5. เรื่องโชค: 16 ใน 100 (s09), ลอง 12 รอบ ผ่าน 1 โชคอย่างเดียวคาดว่า 0.6 (s10), ลองทีหลัง 60 รอบ ผ่าน 4 คาดว่าฟลุก 3 (s11 บนจอ): ใช่
6. ข้อสรุปไม่กว้างกว่าที่ทดสอบ บอกทั้งสองฝั่ง บอกสิ่งที่ไม่ได้ลองใน s12: ใช่ · หุ้นรายตัวและต้นทุนซื้อขายอยู่บนจอ (ป้ายล่าง) ไม่ได้พูด
7. เล่า ไม่ได้เขียน และไม่อ้างตำแหน่ง: ผู้เขียนคิดว่าใช่ แต่ยังไม่มีคนไทยคนอื่นอ่าน
8. คำอังกฤษ: RSI, overbought, oversold อยู่ใน glossary แล้ว · S&P 500, Bitcoin, Nasdaq 100, Nikkei 225, TDEX อยู่ในรายชื่อ · fee, slippage อยู่บนจอเท่านั้น · ตรวจด้วยตัวตรวจคำของ toolkit กับทุกบรรทัดที่พูดและที่ขึ้นจอ: ไม่มีคำต้องห้าม ไม่มีคำอังกฤษที่ยังไม่ตกลง จึงไม่มีคำใหม่ต้องขอ · เสียง: overbought กับ oversold มีไฟล์อัดไว้แล้ว ส่วน "S&P 500", "Bitcoin" และ "ปี 1970" ต้องให้เจ้าของช่องฟังที่ step 4
9. อ่านออกเสียงหนึ่งรอบ: ไม่มีฉากไหนจบด้วยคำสำคัญสั้นๆ เว้นวรรคเฉพาะที่หายใจ · จุดที่อาจสะดุด: "ซื้อขายกี่ครั้งก็เท่ากัน" (s06 คงไว้ตามคำที่ช่องตกลงแล้ว) และ s10 ยาว 20 วินาที
10. ความยาว 159 วินาที · ต่างจาก template: ดูข้างบน · ผู้อ่านรอบสองคือผู้เขียนเอง · หนึ่งประโยคหลังอ่านจบ: "สูตร 70/30 ของ RSI ลองกับราคาจริงแล้ว ยังไม่เห็นว่าดีกว่าวันปกติอย่างชัดเจน" ตรงกับแก่น

**ยังเปิดอยู่ ให้เจ้าของช่องตัดสิน:** โครงเรื่อง · จะเก็บ s11 ไว้หรือย้ายไปเป็นบรรทัดบนจอ (สั้นลงราว 13 วินาที) · "หุ้นไทย" ใช้ TDEX ตั้งแต่ปี 2008 แทนดัชนี SET · ยังไม่ผ่าน `cc facts` และผู้ตรวจอิสระ (step 3)
