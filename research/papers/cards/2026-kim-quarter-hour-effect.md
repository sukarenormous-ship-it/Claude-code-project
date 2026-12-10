---
type: paper
kind: working-paper
check: full
ids:
  openalex: W7168158348
  doi: 10.48550/arxiv.2607.09426
  arxiv: 2607.09426
questions: [Q5]
markets: [crypto]
mechanisms: [scheduled-mechanical-flow]
carded: 2026-12-10
summary: >-
  ศึกษาการซื้อขายที่กระจุกตัวในช่วง 10 วินาทีแรกของทุก 15 นาที (นาทีที่ 0, 15, 30, 45) ใน
  perpetual futures แบบ USDT-margined ของ Binance หกเหรียญ ช่วง ม.ค. 2021 ถึง ต.ค. 2024
  และโยงการกระจุกตัวนี้กับ algorithm ที่ทำงานตามตารางเวลา ผู้เขียนรายงานว่าผลตอบแทน 10 วินาทีแรกของ
  แต่ละ 15 นาทีทำนายได้นอกตัวอย่าง (R2 OOS เฉลี่ย 3.37% ก่อนหักต้นทุน แต่ขนาดที่ทำนายได้ราว 0.5 bp
  เล็กกว่าค่าธรรมเนียม) และ order imbalance ในช่วงนั้นทำนายผลตอบแทน 4 ถึง 12 ชั่วโมงถัดไปได้
---
# The Quarter-Hour Effect: Periodic Algorithmic Trading and Return Predictability in Cryptocurrency Futures

- **ผู้เขียน:** Chan Kim (Korea Information Society Development Institute), Peter Reinhard Hansen (University of North Carolina, Chapel Hill)
- **ปีและที่เผยแพร่:** 2026 · arXiv 2607.09426 (q-fin.TR) ฉบับ v1 ส่ง 10 ก.ค. 2026 ฉบับ v2 แก้ 16 ก.ค. 2026 หน้าปก PDF ลงวันที่ July 20, 2026 ยังไม่ได้ตีพิมพ์ในวารสาร
- **ลิงก์:** https://arxiv.org/abs/2607.09426
- **ประเภท:** working paper
- **ตอบคำถามใน watchlist:** Q5
- **สถานะการตรวจ:** อ่านฉบับเต็มแล้ว (ข้อความ arXiv v2 ทั้งฉบับ: Section 1–7, Table 1–5, ภาคผนวก A.1–A.13 รวม Table A.1–A.14 และคำบรรยายรูปทุกรูป) ข้อจำกัด: อ่านจากข้อความที่ดึงออกจาก PDF จึงไม่ได้ดูตัวรูป (heatmap ของ ACM ใน Figure 3–4 และกราฟ CFE ใน Figure 5) ค่าที่อ่านได้จากกราฟเท่านั้นจึงไม่ได้ยกมา
- **วันที่ทำการ์ด:** 2026-12-10

## ทำอะไร
งานก่อนหน้าของ Hansen, Kim and Kimbrough (2024) พบว่า volatility และปริมาณซื้อขายของ crypto พุ่งเป็นจังหวะที่ทุก 1 นาที ทุก 5 นาที ทุก 15 นาที และแรงที่สุดตอนต้นชั่วโมง งานนี้รับข้อเท็จจริงนั้นมาแล้วถามต่อสี่ข้อ คือ การพุ่งนี้มาจากใคร มันส่งผลต่อ order flow และผลตอบแทนอย่างไร ทำนายได้หรือไม่ และ order flow ณ ขอบเวลาเหล่านั้นมีข้อมูลเรื่องราคาในอนาคตหรือไม่

ข้อค้นพบหลักตามที่ผู้เขียนสรุป (Section 7): ขนาดคำสั่งที่เป็นเลขกลม (ลงท้ายด้วยศูนย์) ลดลงในช่วงที่การซื้อขายพุ่ง ซึ่งสอดคล้องกับการที่ algorithm เข้ามามากขึ้น เครื่องมือใหม่ชื่อ Autocorrelation Map เผยให้เห็นว่า order flow และผลตอบแทนมี autocorrelation เฉพาะที่ขอบ 15 นาที ผลตอบแทน 10 วินาทีแรกของแต่ละ 15 นาทีทำนายได้นอกตัวอย่าง และ order imbalance ใน 10 วินาทีแรกนั้นทำนายผลตอบแทนสะสม 4 ถึง 12 ชั่วโมงถัดไปได้

## ทำที่ไหน
- **ตลาด:** Binance USDT-margined perpetual futures หกสัญญา คือ BTC, ETH, XRP, SOL, DOGE และ ADA ผู้เขียนเลือกเพราะ *"their long and liquid trading histories on Binance Futures"* (Section 2)
- **ช่วงเวลา:** 1 ม.ค. 2021 ถึง 31 ต.ค. 2024 รวม 1,400 วันตามปฏิทิน (Table 1) ส่วนทดสอบนอกตัวอย่างใช้ 1 ก.ค. 2021 ถึง 31 ต.ค. 2024 ราว 117,000 ขอบ 15 นาทีต่อสัญญา (Section 5.2.3)
- **ข้อมูล:** aggregate trades จาก Binance ระดับมิลลิวินาที แต่ละรายการมี timestamp ราคา ปริมาณ และ `isBuyerMaker` (Section 2) ผู้เขียนเขียนว่า *"No proprietary or access-restricted data were used."* (Data Availability) ข้อมูลฟรีทั้งหมด
- **ข้อมูลเสริม:** ข้อมูล bid-ask ของ Binance ซึ่งมีแค่ 16 พ.ค. 2023 ถึง 30 มี.ค. 2024 ใช้ทดสอบความทนทาน (เชิงอรรถ 5, Table A.14) และ aggregate trades ของ BTC กับ ETH บน Bybit ใช้ทำซ้ำข้ามตลาด (Figure A.4–A.6)
- **ขนาดตลาดในตัวอย่าง:** BTC ซื้อขายเฉลี่ย 1.54 ล้านรายการและ $14,579 ล้านต่อวัน ADA ซื้อขาย 0.29 ล้านรายการและ $544 ล้านต่อวัน (Table 1)
- ผู้เขียนแจ้งว่าไฟล์ทางการของ Binance มีช่วงข้อมูลหายเล็กน้อย ซึ่ง Binance แก้แล้วภายใน 16 มี.ค. 2026 และ *"Their frequency was negligible and immaterial to our analysis."* (เชิงอรรถ 3)

## ทำอย่างไร
**กลไกที่ผู้เขียนอ้าง:** algorithm จำนวนมากทำงานบนแท่งเวลามาตรฐาน (1, 5, 15, 60 นาที) ซึ่งเป็นแบบแผนร่วมของ API ของ exchange โปรแกรมกราฟ และค่าเริ่มต้นของ technical indicator เมื่อทุกคนใช้กรอบเวลาเดียวกัน คำสั่งจึงกระจุกที่ขอบแท่ง *"periodic bursts of trading activity at bar boundaries emerge as a structural feature of the market environment rather than an idiosyncratic choice of any single strategy"* (Section 1)

**ตัวแปรพื้นฐาน (Section 2.1):** รวมรายการซื้อขายเป็นช่วง 10 วินาทีและ 1 นาที จัดทิศทางด้วย `isBuyerMaker` (False = ผู้ซื้อเป็น taker = ฝั่งซื้อเป็นผู้ริเริ่ม) แล้วคำนวณ signed order flow OF = ผลรวมปริมาณคูณทิศทาง และ order imbalance OI = OF หารปริมาณรวม ซึ่งอยู่ในช่วง −1 ถึง 1 แต่ละนาทีแบ่งเป็นหก block ละ 10 วินาที block แรก (วินาที 0–9) เรียกว่า peak window เพราะกิจกรรมในนาทีที่เป็นขอบ 15 นาทีขึ้นสูงสุดในช่วงนี้ (Section 3.1, Figure 2)

**ขั้นที่ 1 ตรวจว่าเป็น algorithm หรือไม่ (Section 3.2):** คนมักส่งคำสั่งเป็นเลขกลม algorithm ไม่ค่อยทำ ผู้เขียนวัดสัดส่วนรายการที่ขนาด (นับในหน่วยเหรียญ เช่น 0.001 BTC) ลงท้ายด้วยศูนย์อย่างน้อย z ตัว โดยนับเฉพาะรายการที่ใหญ่พอจะมีศูนย์ z ตัวได้ เพื่อกันผลจากการที่ขนาดรายการเปลี่ยนในช่วงพุ่ง แล้ว regress สัดส่วนนี้ (ปรับเป็นหน่วย standard deviation) บน dummy ซ้อนกันของ 10 วินาทีแรกของทุกนาที ทุก 5 นาที ทุก 15 นาที และต้นชั่วโมง ใช้ HAC standard errors 30 lags

**ขั้นที่ 2 Autocorrelation Map หรือ ACM (Section 4):** แทนที่จะคำนวณ autocorrelation โดยเฉลี่ยทุกช่วงเวลา ผู้เขียนแยกตามตำแหน่งบนนาฬิกา τ(k, m) = ค่าเฉลี่ยของ sign(x ที่นาที m × x ที่นาที m+k) โดย x เป็นผลตอบแทนหรือ order flow แล้ววาดเป็น heatmap แกนหนึ่งเป็น lag k อีกแกนเป็นนาทีของชั่วโมง m การใช้เครื่องหมายแทนค่าจริงทำให้ไม่ต้องประมาณ volatility ซึ่งเปลี่ยนตามเวลาและเป็นจังหวะเอง และค่า ACF แบบ robust ทั้งก้อนเท่ากับค่าเฉลี่ยถ่วงน้ำหนักของแถวใน ACM พอดี (Section 4.1) ทำทั้งแบบ 1 นาทีและแบบ 10 วินาทีแยกตาม block (Section 4.3) แล้วทดสอบ placebo โดยเลื่อนกริดไปที่นาที {2, 17, 32, 47}, {5, 20, 35, 50} และ {7, 22, 37, 52} (Figure A.7)

**ขั้นที่ 3 ทำนายผลตอบแทนตอนเปิด 15 นาที (Section 5):**
- ตัวแปรตาม: ผลตอบแทนจากราคาซื้อขายล่าสุดก่อนขอบเวลา T ไปถึง VWAP ของรายการใน 10 วินาทีหลัง T (ปรับจาก Ait-Sahalia et al. 2025) และแบบทิศทาง 1{ผลตอบแทน > 0} (Section 5.1)
- ตัวทำนายสองกลุ่ม: (ก) ผลตอบแทน 10 วินาทีแรกของ 12 ขอบ 15 นาทีก่อนหน้า (ย้อนหลัง 3 ชั่วโมง) (ข) technical indicator 28 ตัวตาม Fieberg et al. (2025) คำนวณจากแท่ง 15 นาที โดยแท่งล่าสุดคือ [T − 30 นาที, T − 15 นาที) จึงไม่ใช้ข้อมูล 15 นาทีสุดท้ายก่อนขอบ (Section 5.1) indicator ครอบคลุม momentum (RSI, stochastic, CCI), trend (ราคาเทียบ SMA หลายช่วง, MACD), volume (volume เทียบ SMA, volume MACD, Chaikin) และ volatility (Bollinger) (Appendix A.3)
- แบบจำลอง: LASSO สำหรับผลตอบแทน และ L1-penalized logistic regression สำหรับทิศทาง ฝึกบน 6 เดือนล่าสุด ปรับใหม่ทุกเดือน รวม 40 ครั้งต่อสัญญา เลือก λ จาก 20% ท้ายสุดของช่วงฝึกตามลำดับเวลา ค่า mean และ standard deviation สำหรับ standardize คำนวณจากช่วงฝึกเท่านั้น (Section 5.2, Appendix A.4)
- วัดผลด้วย R2 นอกตัวอย่างเทียบกับการทำนายเป็นศูนย์ AUC และ accuracy ที่ threshold 0.5 และทดสอบว่าเพิ่ม indicator แล้วดีขึ้นจริงด้วย Diebold–Mariano (Section 5.2.2, 5.4)

**ขั้นที่ 4 order imbalance ทำนายอนาคตได้ไกลแค่ไหน (Section 6):**
- regress ผลตอบแทนสะสมช่วง ℓ ∈ {30 วินาที ... 24 ชั่วโมง} บน OI ของช่วง 10 วินาที พร้อม interaction ซ้อนกันของ 10 วินาทีแรกของทุกนาที ทุก 5 นาที และทุก 15 นาที ผลรวมของสัมประสิทธิ์เรียกว่า Cumulative Forecasting Effect (CFE) ใส่ dummy กันการเด้งกลับของ bid-ask (จากฝั่งของรายการสุดท้ายในช่วง) ประมาณด้วย OLS บนตัวอย่างทั้งหมด ใช้ HAC Bartlett ที่ bandwidth เพิ่มตามช่วงเวลา (Section 6.1, สมการ 2)
- แยก OI ตอนเปิด 15 นาทีเป็นสามส่วนตาม Boehmer et al. (2021): ส่วนที่อธิบายด้วย OI ของ 12 ขอบก่อนหน้า (lagged flow) ส่วนที่อธิบายด้วย technical indicator 28 ตัว (public signal) และส่วนที่เหลือ (residual) แล้ว regress ผลตอบแทน 4, 8, 12 ชั่วโมงบนสามส่วนนี้ ใช้ moving-block bootstrap บล็อกละ 4 วันร่วมกันทุกสัญญา 1,000 รอบ (Section 6.2, Appendix A.8)

## ต่างจากวิธีทั่วไปตรงไหน
- **ใช้ตำแหน่งบนนาฬิกาเป็นตัวแปร** แทนการมองเวลาระหว่างวันว่าเหมือนกันหมด ผู้เขียนเขียนว่า *"high-frequency return forecasting models should account for clock-time periodicity rather than treating intraday time as homogeneous"* (Section 5)
- **Autocorrelation Map เป็นเครื่องมือฝั่ง time domain** งานด้าน cyclostationary process เดิมใช้ Fourier ซึ่งบอกว่ามีความถี่ไหน แต่ไม่บอกว่า dependence อยู่ตรงไหนของรอบ (Section 4.1) และใช้ sign-based correlation จึงไม่ต้องประมาณ volatility
- **ย้ายตัววัด round-number ไปความถี่สูง** งานก่อนใช้สัดส่วนรายการเลขกลมรายวันวัดความเข้มของ algorithm (Cong et al. 2023; Wu et al. 2025) งานนี้ใช้ในช่วง 10 วินาที (Section 1)
- **ไม่ได้มองหา event ที่มีเหตุทางเศรษฐกิจ** งานหุ้นเดิมดูรูปแบบที่ผูกกับตารางที่มีเหตุผล เช่น สิ้นเดือน การปรับพอร์ต หรือตอนเปิดปิดตลาด แต่งานนี้ดูขอบ 15 นาทีทั่วไปที่ *"coincide with the calendar-time bar grid embedded in trading infrastructure"* (Section 1)
- **ข้อมูลทั้งหมดฟรีและ timestamp ละเอียดระดับมิลลิวินาที** ไม่ต้องใช้ order book หรือรหัสผู้ซื้อขาย

## ไอเดียต่อยอด
- ยังไม่มีไอเดีย รอขั้นขยาย

## ผลและข้อจำกัด
ตัวเลขหลัก (ผู้เขียนรายงานเอง):
- **ขนาดของการพุ่ง:** เฉลี่ยหกสัญญา 10 วินาทีแรกของนาทีที่เป็นขอบ 15 นาทีมีจำนวนรายการมากกว่านาทีปกติราว 26% dollar volume มากกว่าราว 32% และค่าสัมบูรณ์ผลตอบแทนมากกว่าราว 26% ทุกค่ามีนัยสำคัญที่ 1% (Section 3.1, Table A.2 ค่าเฉลี่ย 1.261, 1.323, 1.255)
- **round-number ลดลงเป็นลำดับขั้น:** BTC ที่ศูนย์ ≥ 2 ตัว ลดลง −0.043 SD ตอนเปิดนาทีปกติ −0.066 ทุก 5 นาที −0.145 ทุก 15 นาที และ −0.201 ต้นชั่วโมง ลำดับเดียวกันพบในทุกสัญญา (Table 2) ผู้เขียนเตือนเองว่า *"We therefore treat the decline as consistent with periodic algorithmic participation rather than as proof of it."* (Section 3.2) เพราะคำสั่งใหญ่ของสถาบัน การ liquidation ที่กระจุก หรือ arbitrage ตาม funding ก็ลดความกลมได้ ข้อยกเว้นในตาราง: SOL ที่ ≥ 3 ศูนย์ระดับนาทีปกติ (−0.0032) และ ADA ที่ ≥ 1 ศูนย์ (+0.0010) ไม่มีนัยสำคัญ
- **ACM:** ผลตอบแทน 1 นาทีมี autocorrelation ติดลบที่ lag 1 ข้ามขอบ 15 นาที เช่นระหว่างนาทีที่ 14 กับ 15 ซึ่งผู้เขียนตีความว่าเป็นการกลับตัวที่ liquidity provider ดูดซับไม่หมด (Section 4.2) และมีโครงตาข่ายของ autocorrelation บวกที่ lag ทวีคูณของ 15 ณ นาที 0, 15, 30, 45 โครงนี้อยู่เกือบทั้งหมดใน block แรก 10 วินาที และแทบหายใน block ที่สอง (Section 4.3, Figure A.8) placebo ที่เลื่อนกริดให้ค่าต่ำกว่ากริดจริง *"across all six assets and for both order flow and returns"* (Section 4.4) และพบรูปแบบเดียวกันบน Bybit (Figure A.4–A.6)
- **ทำนายผลตอบแทน 10 วินาทีแรกนอกตัวอย่าง (Table 3):** R2 OOS เฉลี่ยหกสัญญา Lag 2.464% · TI28 2.090% · Lag + TI28 3.367% (สูงสุดของ ADA 5.846% ต่ำสุดของ SOL 1.595%) AUC เฉลี่ย 0.6011 accuracy เฉลี่ย 57.12% Diebold–Mariano ของ Lag เทียบศูนย์ได้ t ระหว่าง 4.78 (SOL) ถึง 22.95 (ADA) และการเพิ่ม TI28 บน Lag ได้ t ระหว่าง 1.28 ถึง 11.97 มีนัยสำคัญที่ 1% ในห้าจากหกสัญญา (Section 5.4, Table 4)
- **ต้นทุน: ผลการทำนายยังไม่หักต้นทุน และผู้เขียนบอกเองว่าเล็กกว่าต้นทุน** *"The predictable component is small relative to trading costs."* (Section 5.3) ผลตอบแทนก่อนค่าธรรมเนียมเมื่อเทรดตามทิศที่ทำนายทุกขอบ E[sign(Ŷ)Y] เฉลี่ย 0.510 bp ต่อครั้ง (BTC 0.375, ADA 0.775) hit rate เฉลี่ย 56.6% (Table A.3) เทียบกับค่าธรรมเนียม standard tier ช่วงตัวอย่าง taker 5.0 bp maker 2.0 bp ต่อข้าง (เชิงอรรถ 6) คือราวหนึ่งในสิบของค่า taker ข้างเดียว ผู้เขียนเตือนว่าราคาอ้างอิงตอนเปิด *"is not necessarily attainable"* และให้มองการทำนายเป็น *"an input to execution and liquidity provision rather than as a standalone trading strategy"* (Section 5.3)
- **order imbalance ทำนาย 4–12 ชั่วโมง:** CFE ของ OI ตอนเปิด 15 นาทีติดลบในครึ่งชั่วโมงแรก (การกลับตัวระยะสั้น) แล้วกลายเป็นบวกและมักสูงสุดที่ 8–12 ชั่วโมง ระหว่าง 4–12 ชั่วโมงมีนัยสำคัญที่ 95% สี่จากหกสัญญาทุกช่วง SOL ที่ 8 ชั่วโมงเป็นช่องเดียวที่ไม่มีนัยสำคัญ (Section 6.1.1) ค่าประมาณจุด เช่น BTC 3.85, 5.56, 6.40 bp ต่อหน่วย OI ที่ 4, 8, 12 ชั่วโมง และ DOGE 5.03, 8.50, 11.34 (Table A.6 ซึ่งระบุว่าค่าประมาณจุดเท่ากับ baseline) OI ตอนเปิดมี IQR ราว 0.78–1.00 (Table A.8) ส่วน OI ทุกนาทีและทุก 1 นาทีแทบไม่มีพลังทำนาย (Section 6.1.1)
- **ทดสอบความทนทานของ CFE:** ตัด interaction 1 และ 5 นาทีออก ใช้แค่เครื่องหมายของ OI ใช้ Hodrick (1992) standard errors และตัดขอบที่ตรงกับเวลาจ่าย funding (00:00, 08:00, 16:00 UTC) ค่ายังเป็นบวกทุกช่อง แต่บางช่องอ่อนลงจนถึงหรือต่ำกว่าระดับ 10% โดยเฉพาะแบบใช้เครื่องหมายที่ 4 ชั่วโมง (Appendix A.7, Table A.4–A.7) แยกต้นชั่วโมงออกแล้วผลของ 15 นาทีแทบไม่เปลี่ยน และส่วนเพิ่มของต้นชั่วโมงไม่มีนัยสำคัญที่ 4 ชั่วโมง (Appendix A.11)
- **แยกส่วนของ OI:** lagged flow และ technical indicator อธิบายความแปรปรวนของ OI ตอนเปิดได้รวมราว 6% (4.6% และ 0.6%, Table A.9) เมื่อเทียบผลต่อผลตอบแทน ส่วนแบ่งของ public signal เพิ่มจาก 20% ที่ 4 ชั่วโมงเป็น 65% ที่ 12 ชั่วโมง ส่วน lagged flow ลดจาก 58% เป็น 22% ส่วนต่าง +45 percentage points ช่วง bootstrap 95% [12, 52] เป็นบวก 996 จาก 1,000 รอบและในทุกสัญญา (Table 5, Table A.12) interquartile effect ของ public signal ที่ 12 ชั่วโมงเท่ากับ 16.9 bp และของ lagged flow 6.4 bp (Table A.10) R2 ในตัวอย่างของ regression ขั้นที่สองต่ำมาก 0.046–0.176% (Table A.10)
- **ทดสอบด้วย mid-price:** ในช่วงที่มีข้อมูล bid-ask (16 พ.ค. 2023 ถึง 30 มี.ค. 2024 ราว 14,500 ขอบต่อสัญญา) ใช้ mid-price เป็นราคาอ้างอิงแล้ว AUC เฉลี่ย 0.609 เทียบกับ 0.602 เมื่อใช้ราคาซื้อขาย แต่ใน mid-price กลุ่ม TI28 อย่างเดียวได้ R2 OOS เฉลี่ยแค่ 0.07% (Table A.14) ผู้เขียนบอกว่าช่วงสั้นนี้เทียบกับ Table 3 ตรงๆ ไม่ได้

ข้อจำกัดที่ผู้เขียนเตือนเอง:
- ข้อมูลไม่มีรหัสผู้ซื้อขายหรือข้อความระดับคำสั่ง จึงโยงการพุ่งกับ algorithm ผ่านจังหวะเวลาและตัววัดพฤติกรรมเท่านั้น ไม่ใช่การระบุตัวตรงๆ (Section 7) และแยกไม่ได้ว่า order flow ที่ต่อเนื่องมาจากคนเดียวแบ่งคำสั่งหรือหลายคนเห็นสัญญาณเดียวกัน (Section 5)
- CFE เป็น *"a horizon-specific predictive association ... not as a structural impulse response"* (Section 6.1) และการแยกสามส่วน *"is empirical rather than structural"* (Section 6.2) ผู้เขียนบอกว่าไม่พึ่งค่าประมาณรายช่องหรือนัยสำคัญรายสัญญาเพราะ forward return ซ้อนทับกันและ indicator เคลื่อนช้า t-statistic จึงอาจบิด (Section 6.2)
- ไม่มีข้อมูล order book จึงไม่ได้ทดสอบว่า liquidity provider ปรับ quote ตามตารางเวลาด้วยหรือไม่ (Section 4.4)

สิ่งที่ยังไม่ได้ตรวจ:
- **ยังไม่ได้ตรวจเรื่องต้นทุนของการใช้ OI ทำนาย 4–12 ชั่วโมง:** Section 6 ไม่ได้สร้างกลยุทธ์หรือหักต้นทุน มีแค่สัมประสิทธิ์ในหน่วย bp ต่อหน่วย OI
- **ยังไม่ได้ตรวจเรื่อง look-ahead ใน Section 6:** regression ของ CFE และการแยกสามส่วนประมาณบนตัวอย่างทั้งหมด (in-sample, Section 6.1 และ Appendix A.8) ไม่ได้ทดสอบนอกตัวอย่างแบบ Section 5 ส่วน Section 5 ผู้เขียนระบุว่าใช้เฉพาะข้อมูลก่อนเดือนทดสอบ
- **ยังไม่ได้ตรวจเรื่อง survivorship และการเลือกเหรียญ:** หกเหรียญเลือกเพราะมีประวัติยาวและสภาพคล่องสูง ซึ่งรู้ได้เมื่อมองย้อนกลับ งานไม่ได้ทดสอบกับเหรียญที่เล็กกว่าหรือเหรียญที่ถูกถอดออก
- **ยังไม่ได้ตรวจเรื่องผลนอกช่วงตัวอย่าง:** ตัวอย่างจบ ต.ค. 2024 และงานไม่ได้รายงานผลแยกตามปี
- ผู้เขียนอ้างผลทดสอบที่ใช้ข้อมูลถึง T − 1 นาทีว่าทำนายได้ดีขึ้น แต่ไม่ได้แสดงตัวเลข (Section 5.1 และ 5.3) และระบุว่าโค้ดจะเผยแพร่ตามนโยบายของวารสาร ยังไม่มีให้ (Data Availability)

## สายที่มา
- **ต่อยอดโดยตรงจาก:** Hansen, Kim and Kimbrough (2024) "Periodicity in cryptocurrency volatility and liquidity" (Journal of Financial Econometrics) ซึ่งพบจังหวะซ้อนของ volatility และสภาพคล่อง งานนี้เขียนว่า *"Relative to Hansen et al. (2024), who document that these periodicities exist, we take them as given and characterize their source, propagation, and predictability."* (Section 1) ยังไม่มีการ์ด
- **จังหวะการซื้อขายของ algorithm ในตลาดอื่น:** Muravyev and Picard (2022) หุ้นสหรัฐฯ ระดับต่ำกว่านาที, Chen et al. (2022) รอบ 1 นาทีใน FX, Wu et al. (2025) spectral volume models ในหุ้นสหรัฐฯ และจีน, Shynkevich (2026a, 2026b) จังหวะระดับต่ำกว่าวินาทีใน crypto (Section 3) ยังไม่มีการ์ด
- **ตัววัด algorithm จากขนาดเลขกลม:** Garvey and Wu (2014), Cong et al. (2023) "Crypto wash trading" (Section 3.2)
- **การออกแบบการทำนาย:** Ait-Sahalia, Fan, Xue and Zhu (2025) "How and when are high-frequency stock returns predictable?" (Section 5) และ technical indicator ชุด TI28 จาก Fieberg et al. (2025) trend factor ของ crypto
- **การแยก order imbalance:** Boehmer, Jones, Zhang and Zhang (2021) "Tracking retail investor activity" (Section 6)
- **รูปแบบตามตารางเวลาในหุ้นที่ผู้เขียนยกมาเทียบ:** Heston, Korajczyk and Sadka (2010), Bogousslavsky (2016) infrequent rebalancing, Etula et al. (2020) dash for cash, Gao et al. (2018) market intraday momentum (Section 1)
- **ผู้ต่อยอด:** OpenAlex บันทึกว่าถูกอ้างถึง 0 ครั้ง ณ วันที่ทำการ์ด

## แปลงเป็นการเทรดได้ไหม
งานนี้ไม่ได้เสนอ spread และผู้เขียนบอกชัดว่าส่วนที่ทำนายได้ตอนเปิด 15 นาทีเล็กกว่าค่าธรรมเนียม (Section 5.3, Table A.3) สิ่งที่ใช้ได้ตามที่งานรองรับจึงเป็นสามแบบ

- **ตัวกรองจังหวะการส่งคำสั่ง:** ถ้า engine อื่นต้องเข้าหรือออกใกล้ขอบ 15 นาที การทำนายทิศของ 10 วินาทีแรกช่วยเลือกว่าจะส่งก่อนขอบ รอหลังขอบ หรือวาง limit order ฝั่งที่คาดว่าจะถูกชน ผู้เขียนเสนอแนวนี้เอง *"a trader or quote-setter operating at the boundary can use the forecast to adjust aggressiveness, delay submission, cancel quotes, or supply liquidity"* (Section 5.3) และเสนอให้ผู้ที่เทรดตามตารางสุ่มเวลาส่งคำสั่งเพื่อไม่ให้ถูกคาดเดา (Section 1)
- **สัญญาณทิศทางช่วง 4–12 ชั่วโมง:** OI ตอนเปิด 15 นาทีมีความสัมพันธ์บวกกับผลตอบแทน 4–12 ชั่วโมงถัดไป ความถี่ระดับนี้ห่างจากค่าธรรมเนียมมากกว่าระดับ 10 วินาที แต่งานรายงานเป็นสัมประสิทธิ์ในตัวอย่าง ไม่ใช่กลยุทธ์ และ R2 ต่ำมาก (Table A.10) ต้องทดสอบนอกตัวอย่างและหักต้นทุนเอง
- **ตัวกรองไม่ให้เข้าสวนช่วงสั้น:** CFE ติดลบในครึ่งชั่วโมงแรกแล้วเป็นบวกภายหลัง (Section 6.1.1) และผลตอบแทน 1 นาทีกลับตัวข้ามขอบ 15 นาที (Section 4.2) ใช้เป็นข้อมูลว่าการเคลื่อนไหวตอนเปิดมักกลับบางส่วนในระยะสั้นแต่ทิศของ flow สอดคล้องกับระยะกลาง

**กลไกที่ดึงราคา (ตามที่งานอ้าง):** flow ที่ขอบเวลามาจาก algorithm ที่ทำงานตามแท่งเวลาร่วมกัน ไม่ใช่จากข่าวของเหรียญ liquidity ไม่ดูดซับการเปลี่ยนของ flow ที่ขอบได้ทั้งหมดจึงเหลือการกลับตัว (Section 4.2) ส่วนพลังทำนายระยะกลางในช่วงไกลมาจากส่วนของ OI ที่ technical indicator อธิบายได้มากขึ้นเรื่อยๆ (Table 5) ในมุมของ Q5 flow นี้เป็นการซื้อขายตามตารางที่ไม่ได้เลือกเวลาตามราคา งานตัดเวลาจ่าย funding ออกแล้วผลไม่เปลี่ยน (Table A.7) จึงไม่ได้มาจากแรงบังคับของกติกา funding แต่งานไม่ได้แยกว่าเป็นการ liquidation หรือไม่ (Section 3.2)

## ช่องว่างสำหรับรายย่อย
- **ข้อมูลเข้าถึงได้ฟรีและดึงได้จาก environment นี้:** งานใช้ aggregate trades ของ Binance USDT-margined futures ซึ่งมาจาก `data.binance.vision` (โฟลเดอร์ `futures/um/daily/aggTrades/`) ตรวจแล้วในรอบนี้ว่าไฟล์ `BTCUSDT-aggTrades-2024-10-31.zip` ตอบ HTTP 200 (ตรวจด้วย HEAD ยังไม่ได้ดาวน์โหลดเต็ม) ไฟล์ `bookTicker` ของ BTCUSDT วันที่ 2024-03-01 ก็ตอบ 200 ซึ่งตรงกับช่วงที่ผู้เขียนบอกว่ามี bid-ask (เชิงอรรถ 5) environment นี้ดาวน์โหลด klines, funding และ metrics จาก `data.binance.vision` ได้ รวมถึง public API ของ OKX และ Deribit และ stablecoin ของ DefiLlama แต่ `api.binance.com` ถูกบล็อก (451) ข้อมูลทั้งหมดจึงต้องมาจากไฟล์ย้อนหลัง ไม่ใช่ API สด ส่วน `public.bybit.com/trading/BTCUSDT/` ตอบ 200 เช่นกัน (ตรวจด้วย HEAD) ใช้ทำซ้ำข้ามตลาดแบบที่ผู้เขียนทำได้
- **ความถี่เทียบกับค่าธรรมเนียม:** ระดับ 10 วินาทีไม่คุ้มสำหรับรายย่อยที่จ่าย taker 5 bp ต่อข้าง เพราะผู้เขียนวัดได้ราว 0.5 bp ต่อครั้งก่อนค่าธรรมเนียม (Table A.3) ส่วนระยะ 4–12 ชั่วโมงเหมาะกับความถี่ของรายย่อยมากกว่า แต่งานไม่ได้วัดว่าหักต้นทุนแล้วเหลือเท่าไร
- **ไม่ต้องใช้ระบบเร็ว:** ตัวทำนายใน Section 5 คำนวณได้ตั้งแต่ 15 นาทีก่อนขอบ และผู้เขียนเขียนว่า *"its construction does not require low-latency infrastructure"* (Section 7)
- **สิ่งที่งานเปิดไว้:** ผู้เขียนเสนอให้ใช้ข้อมูลระดับคำสั่งแยกประเภทผู้ซื้อขาย และเทียบสินทรัพย์เดียวกัน เช่น tokenized Treasury หุ้น หรือ commodity ระหว่าง venue แบบ crypto กับตลาดดั้งเดิม (Section 7) งานยังไม่ได้ดูเหรียญนอกหกตัว ตลาด spot exchange อื่นนอกจาก Bybit ข้อมูลหลัง ต.ค. 2024 และไม่ได้ทดสอบนอกตัวอย่างสำหรับ OI ระยะ 4–12 ชั่วโมง
