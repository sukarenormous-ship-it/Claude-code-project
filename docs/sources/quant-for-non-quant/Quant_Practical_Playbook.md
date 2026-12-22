# Quant Practical Playbook: รวมจุดปฏิบัติคมๆ จากสนามจริง

สกัดเฉพาะรายละเอียดเชิงเทคนิค เงื่อนไขตลาด และกับดักที่ซ่อนอยู่ระหว่างบรรทัดจากคอร์ส *Quant Trading For Non Quant* ครบทั้ง 17 วิดีโอ (20 ชั่วโมง 46 นาที 28 วินาที) โดยตัดทฤษฎีพื้นฐานออกเพื่อให้เปิดทบทวนก่อนลงเงินจริงได้ทันที

## ภาพรวมชุดข้อมูล

| รายการ | รายละเอียด |
| :--- | :--- |
| จำนวนวิดีโอ | 17 วิดีโอ (สกัดจาก transcript ครบทุกบท) |
| ความยาวรวม | 20 ชั่วโมง 46 นาที 28 วินาที |
| โฟกัสเนื้อหา | 32+ จุดปฏิบัติจริง เน้น Execution, Risk Management และ Model Traps |

## 1. กรอบคิด Quant และโครงสร้างตลาดจริง (Ch 1 – Ch 3 Ext)

- **`Ch 1 · 00:12:08` โฟกัสความเสี่ยงและ Sensitivity ก่อนผลตอบแทน:** นักลงทุนมืออาชีพไม่ได้ถามแค่ว่า “ได้กำไรกี่เปอร์เซ็นต์” แต่วัดว่าพอร์ตเปราะบางต่อเหตุการณ์ไหนบ้าง (Sensitivity Analysis) แล้วค่อยวางระบบป้องกันความเสี่ยง
- **`Ch 2 · 00:24:44` จับพฤติกรรม Inventory ของ Market Maker:** หากตลาดมีฝั่ง Long แน่นเกินไป Market Maker มักกดราคาลงมาเพื่อล้างหรือปรับสมดุลสต็อก ก่อนราคาจะเด้งกลับ เป็นจุดตั้งต้นของการเช็กข้อมูลจริงก่อนสร้างสมมติฐาน
- **`Ch 2 · 01:05:40` วางขนาดไม้ด้วย Kelly จากทุนปัจจุบันเสมอ:** อย่าใช้สัดส่วนคงที่จากเงินต้นก้อนแรก ให้คำนวณเป็นเปอร์เซ็นต์ของทุนที่เหลือจริงเพื่อกันพอร์ตแตก และในงานจริงต้องดูให้ครบ 4 Moments (`μ`, `σ`, `Skew`, `Kurtosis`)
- **`Ch 2 · 02:25:38` Normal Distribution พังเสมอเมื่อเจอ Tail Event:** กรณี EUR/CHF หลุด peg เหวี่ยงระดับ `156 SD` และเหตุการณ์ Brexit เหวี่ยงรุนแรงระดับหลาย SD แบบที่โมเดล Normal บอกว่า “แทบไม่มีทางเกิด”
- **`Ch 2 · 02:34:16` ใช้ Log Return สำหรับการคำนวณข้ามเวลา:** Simple Return อ่านง่ายแต่บวกข้ามงวดตรงๆ ไม่ได้ ส่วน Log Return = `ln(S_{t+1} / S_t)` ใช้รวมผลตอบแทนและ Calibrate โมเดลต่อเนื่องได้แม่นยำกว่า
- **`Ch 3 · 00:54:16` แปลง Funding Rate 8 ชั่วโมงให้เป็นรายปีก่อนเทียบ:** ตัวอย่างหน้างาน Binance แสดง BTC Funding Rate ที่ `0.0026%` ต่อ 8 ชั่วโมง เมื่อคูณ `1,095` รอบ/ปี (`3 × 365`) จะเท่ากับราว `2.85%/ปี`
- **`Ch 3 Ext · 00:03:16` เลือกกระดาน Options ให้ตรงขนาดพอร์ตและโครงสร้างสัญญา:** Binance เหมาะกับรายใหญ่ (หลัก `$50M` ขึ้นไปในบริบทการซื้อขายฝั่งใหญ่), Bybit ชำระกำไร/ขาดทุนเป็น USDT/USDC และเน้นอายุสั้นแบบรายวัน (คล้ายเก็งกำไรระยะสั้น), ส่วน Deribit เน้นอายุยาวและมาตรฐาน Coin-margined

## 2. Cash & Carry, Implied `r` และ Option Pricing (Ch 4 – Ch 4.2)

หัวใจของบทที่ 4 คือการเลิกท่องสูตร `K = S_0 * e^(rT)` แบบตายตัว แล้วพลิกสมการกลับมาดึงค่า Implied Interest Rate (`r`) จากตลาดสดมาสร้างกรอบเข้า–ออก รวมถึงมองหาต้นทุนเก็บ (`u`) และผลตอบแทนการถือครอง (`q`) ที่คนอื่นมองข้าม

```text
r_implied = (1 / T) * ln(K / S_0)
โมเดลเต็ม: K = S_0 * e^((r + u - q) * T)
```

- **`Ch 4 · 01:12:43–01:17:46` พล็อต Implied `r` รายวันแล้วตีกรอบ Mean ± xσ:** แทนที่จะถือรอจนวันหมดอายุอย่างเดียว การพล็อต `r` จากราคา Futures และ Spot สดๆ แล้วตีกรอบ `Mean ± 1σ/2σ` หรือ Percentile ช่วยหมุนรอบเปิด (Long Spot / Short Futures เมื่อ `r` พุ่ง) และปิด (เมื่อ `r` หด) กินส่วนต่างซ้ำได้หลายรอบ
- **`Ch 4 · 01:15:36` เลี่ยงสัญญาที่ใกล้หมดอายุมากๆ:** เวลาเหลืออายุสั้นเกินไป ส่วนต่างกำไรหดแคบลงจนค่าธรรมเนียมเปิด–ปิดทั้งสองขามักกินกำไรหมด ให้โฟกัสสัญญาที่มีกรอบระยะเวลาเหมาะสม (เช่น 3 เดือน) และหมดอายุช่วงศุกร์สุดท้ายของเดือน
- **`Ch 4 · 01:21:57` เคส Deutsche Bank: ตัดต้นทุนเก็บ `u` ให้เป็นศูนย์:** แทนที่จะส่งน้ำมันผ่านท่อแล้วเสียค่าโกดังเก็บ `2%/ปี` ทีมเลือกส่งผ่านรถบรรทุกให้วิ่งกินเวลา 1–3 เดือนตามอายุสัญญา Forward ทำให้ “ถังเก็บ” ไปรวมอยู่ในค่าขนส่ง ตัดตัวแปร `u` ออกแล้วทำ Arbitrage ได้เปรียบตลาด
- **`Ch 4 · 01:23:43` Futures ต่ำกว่า Spot ให้สงสัย `q` สูงทันที:** เช่น เหรียญ BNB ที่เอาไปวาง Earn/Launchpool แล้วได้เหรียญใหม่แจก (ยกตัวอย่างได้ ~`12%/ปี` เทียบต้นทุนดอกเบี้ย `5%`) Convenience Yield `q` ที่สูงกว่าดอกเบี้ย `r` กดราคา Futures ลงต่ำกว่า Spot ได้อย่างมีเหตุผล
- **`Ch 4.2 · 00:10:08` Binomial Tree คือภาพจำลอง Bid/Ask ในโลกจริง:** สมมติฐานที่ราคาไปได้แค่ 2 ทางไม่ได้เพ้อเจ้อ เพราะในระดับ Microstructure ราคาขยับทีละช่อง Bid หรือ Ask พอซ้อนหลายชั้นจึงคล้ายการทำงานของ Hedge จริง
- **`Ch 4.2 · 00:16:42` Triangular Arbitrage คือ Red Ocean แต่ Options ยังเป็น Blue Ocean:** สปอตข้ามกระดาน (เช่น Bitkub vs Binance) หรือ Futures ทำกันง่ายเกินไปจนบอทแย่งกันจนแทบไม่เหลือช่องว่าง แต่การ Pricing / Hedging ของ Options มีความซับซ้อนสูง คนทำน้อย จึงยังเหลือพื้นที่ให้คนที่มีทักษะทำกำไรได้
- **`Ch 4.2 · 01:20:03–01:22:38` แยก Measure ให้ถูกงาน (`P-measure` vs `Q-measure`):** `P-measure` (ใส่ความเชื่อจริง ซึ่ง subjective) ใช้ทำ Forecast, Stress Test และ VaR/CVaR ส่วน `Q-measure` (Risk-Neutral) ไม่ใช่ความน่าจะเป็นในโลกจริง ใช้แค่คำนวณราคาอนุพันธ์

## 3. โมเดลจำลองราคา Position Sizing และ Risk Management (Ch 5 – Ch 6.2)

ไม่มีโมเดลไหนถูก 100% มีแต่โมเดลที่ใช้ได้กับสถานการณ์ไหนและพังตอนไหน การเลือกผิดสมมติฐานโดยเฉพาะในตลาดคริปโตคือสาเหตุอันดับต้นๆ ที่ทำให้พอร์ตเสียหายหนัก

| โมเดล | Timestamp | คุณสมบัติหลัก | เหมาะกับงานจริงแบบไหน | จุดตาย / กับดักหน้างาน |
| :--- | :--- | :--- | :--- | :--- |
| **ABM** | `Ch 5 · 01:04:45` | โตเชิงเส้น, ติดลบได้ | Interest rate spread, Bond basis, Price spread ของสินค้าคู่เทรด | ห้ามใช้กับราคาหุ้น/BTC เพราะราคาจริงติดลบไม่ได้และโตแบบทบต้น |
| **GBM** | `Ch 5.2 · 00:24:47` | โตทบต้น, ไม่ติดลบ, `σ` คงที่ | โครงสร้างพื้นฐาน Black-Scholes และหุ้นในช่วงตลาดปกติ | ใช้กับคริปโตแบบไม่รู้ตัว = อันตราย ไม่มี Jump และมองช่วงเงียบกับวิกฤตแกว่งเท่ากัน |
| **OU Process** | `Ch 5.2 · 00:38:41` | Mean-reverting ดึงกลับค่าเฉลี่ย | Volatility (เช่น VIX), Implied `r`, และกลยุทธ์ Pair Trading | ต้องเช็กให้แน่ใจว่าคู่สินทรัพย์ยังมีพื้นฐานเชื่อมกันจริง ไม่ใช่หลุดโครงสร้างถาวร |
| **Jump Diffusion** | `Ch 5.2 · 00:55:02` | เพิ่มตัวแปรกระโดดกะทันหัน | สินทรัพย์ที่มี Shock แรง เช่น BTC หรือช่วงประกาศข่าวใหญ่ | ต้องประมาณอัตราการเกิด Jump (`dN_t`) เพิ่มจากข้อมูลอดีต |
| **Heston Model** | `Ch 5.2 · 00:58:16` | ให้ Volatility mean-revert ได้ | จำลอง Volatility Smile และพฤติกรรมตลาดหลายระบอบ | Calibrate พารามิเตอร์หลายตัว (`κ, θ`) ยากมาก คนใช้น้อยกว่าที่คิด |

- **`Ch 6 · 00:24:16–00:27:45` Monte Carlo กับงานปล่อยกู้ (Default Risk):** แทนที่จะเชื่อสูตรกระดาษอย่างเดียว ลองสุ่ม `0/1` โอกาสเบี้ยวหนี้ `1%` ดอกเบี้ย `10%` กับคนกู้ 10,000 คน (คูณ 110) เพื่อดูการลู่เข้าของกำไรจริงแถว 86,000–89,000 บาท
- **`Ch 6 · 00:41:37–00:47:40` Modified Kelly สำหรับระบบ TP/SL:**
  $$f^* = \frac{p}{L} - \frac{1-p}{R}$$
  เมื่อ `L` = % Stop Loss และ `R` = % Take Profit — ถ้า `f* < 0` ห้ามลงเงิน, ถ้า `f* > 1` แปลว่าสูตรแนะนำให้ใช้ Leverage ได้เพราะเวลาผิดเสียแค่ตามสัดส่วน `L` ไม่ใช่ล้างพอร์ต
- **`Ch 6 · 01:08:16–01:08:32` พล็อต 10,000 เส้นให้ดูออก:** อย่าพล็อตทับกันหมด ให้ยุบเหลือแค่ **3 เส้น** คือ Percentile ที่ 5, ค่าเฉลี่ย (Mean) และ Percentile ที่ 95 เพื่อวางกรอบบริหารความเสี่ยง
- **`Ch 6.2 · 00:15:08–00:16:20` ดู CVaR คู่กับ VaR เสมอ:** VaR 95% บอกแค่จุดตัดขอบว่าจะเสียไม่เกินเท่าไหร่ใน 95% ที่ดีที่สุด แต่ปิดตาไม่ดูหาง 5% ที่เหลือ ซึ่งอาจล้างพอร์ตได้ CVaR (Expected Shortfall) นำหาง 5% นั้นมาเฉลี่ยให้เห็นความเสียหายจริง
- **`Ch 6.2 · 00:44:09–00:45:22` รายละเอียด Calibrate Simulation-based VaR:** ใช้ Log Return, ตั้ง `dt = 1/252` (วันเทรดหุ้น ไม่รวมเสาร์-อาทิตย์), Scale ค่าเฉลี่ยด้วย `× 252` และ Scale ส่วนเบี่ยงเบนมาตรฐานด้วย `× √252`
- **`Ch 6.2 · 00:48:33–00:49:28` คำถามเดียวคัดกรองผู้จัดการกองทุน:** เวลามีคนชวนลงกองทุนที่โชว์แต่กำไรย้อนหลัง ให้ถามว่า **“30-day 95% VaR กับ 30-day 99% VaR เท่าไหร่?”** ถ้าตอบไม่ได้หรือทำหน้างง ให้ถอยห่างทันที

## 4. Volatility Drag, Greeks และ Delta Hedging หน้างานจริง (Ch 7 – Ch 9)

- **`Ch 7 · 01:10:19–01:11:53` ยิ่งถือนาน Variance ต่อปี (Annualized) ยิ่งหดแคบ:** ในเชิงคณิตศาสตร์เมื่อมองเป็น Log Return ต่อปี Variance จะถูกหารด้วย `t` ทำให้ยิ่งลงทุนยาว (เช่น 5–10 ปี) โอกาสได้ผลตอบแทนเฉลี่ยใกล้เคียงค่า `μ` จริงจะยิ่งสูงขึ้น
- **`Ch 7 · 01:12:00–01:12:22` ผลตอบแทนจริงไม่ใช่ `μ` แต่คือ `μ - σ²/2` (Volatility Drag):** การลงทุน 2 ตัวที่มีค่าเฉลี่ยผลตอบแทนเท่ากันเป๊ะ ตัวที่แกว่งแรงกว่า (`σ` สูงกว่า) จะให้ผลตอบแทนทบต้นจริงต่ำกว่าเสมอ
- **`Ch 7.2 · 00:01:12–00:03:42` ระวังตัวเลขผลตอบแทนเฉลี่ยกองทุนรวม (Misleading Average):** กองทุนที่ทำผลตอบแทน 5 ปีคือ `+15%, +20%, +30%, -20%, +25%` มีค่าเฉลี่ยเลขคณิต `14%/ปี` (ทบต้นคงที่จาก `$100` จะได้ **`$192.54`**) แต่เมื่อคูณทบต้นจริงตามเส้นทางจะได้แค่ **`$179.40`** (หายไป `$13.14` จาก Volatility Drag; หมายเหตุ: ในคลิปผู้สอนปัดพูดเป็น `$179.44`)
- **`Ch 7.3 · 00:38:45–00:40:26` Theta จากสูตรเป็นต่อปี ต้องหาร 365 หรือ 252:** ตัวอย่าง `Θ = -4.31` เท่ากับไหลลง `-$0.0118/วัน` (คริปโตหาร 365) เวลาเทรดจริงดูจากคอลัมน์บน Deribit หรือ Bybit ได้เลย
- **`Ch 7.3 · 00:41:55–00:44:49` กฎการใช้งาน Theta ฝั่งซื้อ vs ฝั่งขาย:** ช่วง **ATM ใกล้หมดอายุ** ค่า Theta Decay รุนแรงมากจึงไม่ควรถือถึงวันหมดอายุ ส่วนเวลาซื้อ Put เพื่อประกันพอร์ตให้เลือกอายุยาว (Theta ต่ำ) เพื่อลดค่าประกันรายวัน
- **`Ch 7.3 · 00:47:16–00:49:04` Gamma พีคสุดที่จุด ATM:** เมื่อราคา Spot อยู่ใกล้ Strike `K` ขยับราคานิดเดียว Delta อาจกระโดดจาก `0.6 → 0.9` หรือ `1.0` ทันที ทำให้ Dynamic Hedging เหวี่ยงและมีต้นทุน rebalance พุ่งสูง
- **`Ch 8 · 00:24:49–00:25:36` & `00:30:44–00:35:11` วิธีบวก Buffer ราคาขายของ Market Maker:** โลกจริง Hedge ต่อเนื่องไม่ได้และมีค่าธรรมเนียม เศษกำไร/ขาดทุน `B_N` จึงไม่เป็นศูนย์ มืออาชีพจำลอง Monte Carlo → รัน Delta Hedge → พล็อต Histogram ของ `B_N` แล้วนำค่าขาดทุน Worst-case (หรือ VaR 95–99%) เช่น `$200` ไปบวกเพิ่มในราคาขาย Premium
- **`Ch 9 · 00:23:42–00:25:47` ห้ามใช้ Black-Scholes Delta ทำ Vol Arb บน Bitcoin:** เพราะ BTC มี Jump ผิดสมมติฐาน GBM ให้ค้นหางานวิจัย `Option Pricing for BTC` (Jump Diffusion) บน Google Scholar แล้วใช้ Delta จากสูตรนั้นแทน ส่วน SET50 พฤติกรรมใกล้ Normal กว่าจึงยังพออนุโลมใช้ Black-Scholes ได้
- **`Ch 9 · 00:09:11–00:09:29` หมายเหตุตัวเลขในคลิป:** ผู้สอนพูดเลขขาดทุนขา Short Future ผิดเป็น `-20` (กำไรสุทธิ `+10`) ที่ถูกต้องตามโจทย์ `100 - 110` คือขาดทุน `-10` และกำไรสุทธิ `+20`

## 5. Statistical Arbitrage, Order Book และการจัดพอร์ตรายย่อย (Ch 10 – Ch 11)

- **`Ch 10 · 00:36:08–00:36:15` เช็กค่า Swap วันพุธคูณ 2 บน CFD/Forex:** กลยุทธ์ที่กินส่วนต่างเล็กๆ ต้องอ่านเงื่อนไขผลิตภัณฑ์ให้ขาด เพราะค่า Swap คูณสองในวันพุธอาจพลิกกำไรเป็นขาดทุนได้ในคืนเดียว
- **`Ch 10 · 00:37:29–00:37:36` อย่าจับคู่สินทรัพย์มากเกินไป (เช่น 20 ขาพร้อมกัน):** บนกระดาษอาจดูกระจายความเสี่ยงสวย แต่ในตลาดจริง “ซื้อหลาย asset มันซื้อไม่ทัน” จนโดน Slippage และ Transaction Cost กินกำไรหมด
- **`Ch 10 · 01:11:32–01:13:25` Funding Rate Arb ต้องใช้ Strong Cointegration:** เพราะเป้าหมายคือเก็บกระแสเงินสดจาก Funding Rate ไม่ใช่เดาราคา คู่ Perp Future กับ Spot ที่เลือกจึงต้องเกาะกันนิ่งที่สุด
- **`Ch 11 · 00:00:56–00:02:16` ระวังกำแพง Bid/Ask หลอกในตลาดที่ Market Maker น้อยราย:** ออเดอร์ใหญ่ฝั่ง Bid/Ask อาจถูกวางหลอกแล้วถอนหายทันที (“กำแพงเบ้อเริ่มเทิ่ม วันดีคืนดียกหายไหลปื๊ด”) ใช้ Order Book Depth เพื่อดู **ขนาดไม้ที่ยิงได้จริง** มากกว่าใช้ทายทิศทางราคา

| โครงสร้างพอร์ต | Timestamp | บทบาทและเงินต้น | กลยุทธ์ที่เหมาะวาง | ความเสี่ยงแฝงที่ต้องเฝ้า |
| :--- | :--- | :--- | :--- | :--- |
| **Beta Port** | `Ch 11 · 00:32:05` | เงินต้นใหญ่ ก้อนที่ไม่อยากเสีย เป้า `~15–25%/ปี` | Cash & Carry / Arbitrage เพื่อผลิต Cash Flow สม่ำเสมอ | **Exchange Counterparty Risk:** ตลาดบูม Exchange ไม่ล้ม แต่พอเข้าตลาดหมีต้องถอนหรือโยกออก |
| **Alpha Port** | `Ch 11 · 00:32:45` | เงินที่ยอมเสียได้ เติมจาก Cash Flow ของ Beta Port | Directional Trading, Short Options หรือกลยุทธ์หวังการเติบโตสูง | ความผันผวนสูงและ Drawdown ลึก ต้องแยกทุนออกจาก Beta Port เด็ดขาด |

## 6 กฎเช็กหน้างานก่อนลงเงินจริง

1. คำนวณต้นทุนจริงให้ครบทุกมิติ: ค่าธรรมเนียมเปิด–ปิด, Slippage, Swap วันพุธคูณ 2 และ Funding Rate รายปี (`× 1,095`)
2. เช็ก Implied `r` บนกราฟ `Mean ± xσ` และสงสัย Convenience Yield `q` ทันทีถ้า Futures เทรดต่ำกว่า Spot
3. เลือกโมเดลให้ตรงสินทรัพย์: อย่าเอา GBM / Black-Scholes Delta ไปใช้ตรงๆ กับคริปโตที่มี Jump
4. วางขนาดไม้ด้วย Modified Kelly (`p/L - (1-p)/R`) และวัดความเสี่ยงพอร์ตด้วย CVaR + 30-day 95%/99% VaR
5. คุม Options Greeks ก่อนหมดอายุ: ปิด ATM Options หนี Theta Decay รุนแรง และเผื่อ Buffer จาก Residual Histogram
6. แยกเงินต้นเป็น Beta Port กับ Alpha Port และลด Exchange Counterparty Risk เมื่อตลาดเปลี่ยนเป็นขาลง

## Sources (ครบทั้ง 17 วิดีโอ)

1. [Chapter 1 — Quant Trading For Non Quant](https://www.google.com/search?q=https%3A%2F%2Fwww.youtube.com%2Fwatch%3Fv%3DY3Lpf1PuJc8) (21:03)
2. [Chapter 2 — Quant Trading For Non Quant 2](https://www.google.com/search?q=https%3A%2F%2Fwww.youtube.com%2Fwatch%3Fv%3D6rgR3KQET_o) (3:15:37)
3. [Chapter 3 — Quant Trading For Non Quant 3](https://www.google.com/search?q=https%3A%2F%2Fwww.youtube.com%2Fwatch%3Fv%3DB9I3byb4cIk) (1:54:26)
4. [Chapter 3 (Ext) — Quant Trading For Non Quant 3extens](https://www.google.com/search?q=https%3A%2F%2Fwww.youtube.com%2Fwatch%3Fv%3DPoVk_5uu1EE) (19:32)
5. [Chapter 4 — Quant Trading For Non Quant 4](https://www.google.com/search?q=https%3A%2F%2Fwww.youtube.com%2Fwatch%3Fv%3DMpg8I_kOPMU) (1:29:56)
6. [Chapter 4.2 — Quant Trading For Non Quant 42](https://www.google.com/search?q=https%3A%2F%2Fwww.youtube.com%2Fwatch%3Fv%3D-VVEz11MlUc) (1:31:08)
7. [Chapter 5 — Quant Trading For Non Quant 5](https://www.google.com/search?q=https%3A%2F%2Fwww.youtube.com%2Fwatch%3Fv%3DyiEdo3zM0D4) (1:43:31)
8. [Chapter 5.2 — Quant Trading For Non Quant 52](https://www.google.com/search?q=https%3A%2F%2Fwww.youtube.com%2Fwatch%3Fv%3DIyFebhzMMYU) (1:02:33)
9. [Chapter 6 — Quant Trading For Non Quant 6](https://www.google.com/search?q=https%3A%2F%2Fwww.youtube.com%2Fwatch%3Fv%3DbEGhAEGA6S8) (1:31:13)
10. [Chapter 6.2 — Quant Trading For Non Quant 62](https://www.google.com/search?q=https%3A%2F%2Fwww.youtube.com%2Fwatch%3Fv%3DUIyJ6nsTOJw) (1:01:17)
11. [Chapter 7 — Quant Trading For Non Quant 7](https://www.google.com/search?q=https%3A%2F%2Fwww.youtube.com%2Fwatch%3Fv%3Duy0idUPR6gI) (1:17:27)
12. [Chapter 7.2 — Quant Trading For Non Quant 72](https://www.google.com/search?q=https%3A%2F%2Fwww.youtube.com%2Fwatch%3Fv%3DZPiiEl3xfic) (28:45)
13. [Chapter 7.3 — Quant Trading For Non Quant 73](https://www.google.com/search?q=https%3A%2F%2Fwww.youtube.com%2Fwatch%3Fv%3DZ0sgEWC9KC8) (1:08:38)
14. [Chapter 8 — Quant Trading For Non Quant 8](https://www.google.com/search?q=https%3A%2F%2Fwww.youtube.com%2Fwatch%3Fv%3DM6me7RM5erM) (49:58)
15. [Chapter 9 — Quant Trading For Non Quant 9](https://www.google.com/search?q=https%3A%2F%2Fwww.youtube.com%2Fwatch%3Fv%3DCuLd_PowaOs) (26:27)
16. [Chapter 10 — Quant Trading For Non Quant 10](https://www.google.com/search?q=https%3A%2F%2Fwww.youtube.com%2Fwatch%3Fv%3DFsbaaquF6cc) (1:28:05)
17. [Chapter 11 — Quant Trading For Non Quant 11](https://www.google.com/search?q=https%3A%2F%2Fwww.youtube.com%2Fwatch%3Fv%3DbjWa3_pUE5M) (56:52)
