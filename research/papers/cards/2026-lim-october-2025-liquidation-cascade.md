---
type: paper
kind: working-paper
check: full
ids:
  doi: 10.21203/rs.3.rs-9459584/v1
  openalex: W7158340170
questions: [Q5]
markets: [crypto]
mechanisms: [forced-deleveraging, arbitrage-limits]
carded: 2026-12-10
summary: >-
  ใช้เหตุการณ์ liquidation cascade วันที่ 10 ตุลาคม 2025 เป็นการทดลองธรรมชาติ
  เทียบว่า BTC และ ETH ตัวเดียวกันเจอแรงกระแทกเดียวกันแล้วราคาบน Binance (CeFi) กับ
  Hyperliquid (DeFi) ต่างกันแค่ไหน ด้วย tick data ของ Binance และ L2 order book ระดับวินาทีของ Hyperliquid
  ผู้เขียนรายงานว่าราคา BTC สองตลาดห่างกัน 7.24% ในวินาทีเดียว และ threshold VECM ของ Hansen–Seo
  ปฏิเสธความสัมพันธ์เชิงเส้น โดยช่วง cascade สัมประสิทธิ์ปรับตัวของ Binance กลับเครื่องหมาย
  ผู้เขียนยังเสนอว่าตัวเลข liquidation ที่ Binance เผยแพร่ผ่าน stream เป็นแค่ขอบล่าง
  เพราะ stream ส่งได้ไม่เกินหนึ่งรายการต่อ symbol ต่อวินาที
---
# Same Shock, Same Assets, Different Microstructure: A Comparative Analysis of CeFi and DeFi Venue Performance During the October 10, 2025 Cryptocurrency Cascade

- **ผู้เขียน:** Boon Chuan Lim (Independent Researcher)
- **ปีและที่เผยแพร่:** 2026 · preprint บน Research Square ลงวันที่ 28 เมษายน 2026 (version 1) สัญญาอนุญาต CC BY 4.0
- **ลิงก์:** https://doi.org/10.21203/rs.3.rs-9459584/v1 (PDF: https://www.researchsquare.com/article/rs-9459584/latest.pdf)
- **ประเภท:** working paper
- **ตอบคำถามใน watchlist:** Q5
- **สถานะการตรวจ:** อ่านฉบับเต็มแล้ว (PDF 25 หน้าจาก Research Square: บทคัดย่อ, Section 1–5, Table 1–8, คำบรรยาย Figure 1–8, Declarations และรายการอ้างอิง ส่วนภาพกราฟของ Figure 1–8 อ่านเฉพาะคำบรรยายใต้ภาพ ไม่ได้ดูตัวกราฟ)
- **วันที่ทำการ์ด:** 2026-12-10

## ทำอะไร
งานนี้ใช้เหตุการณ์ liquidation cascade คืนวันที่ 10 ตุลาคม 2025 เป็นการทดลองธรรมชาติ แรงกระแทกเดียวกัน (ประกาศภาษีนำเข้าจีน 100%) กระทบสินทรัพย์ตัวเดียวกัน (BTC, ETH) พร้อมกันในตลาดที่สถาปัตยกรรมต่างกัน คือ exchange แบบรวมศูนย์ (Binance) กับ perpetual DEX บน chain (Hyperliquid) และเทียบกับ Aave กับ Uniswap เชิงบรรยาย คำถามคือราคาของสินทรัพย์เดียวกันแยกจากกันแค่ไหน และการแยกนั้นมาจากการออกแบบตลาดหรือไม่

ข้อค้นพบหลักตามที่ผู้เขียนรายงาน: ราคา BTC ระหว่าง Binance กับ Hyperliquid ห่างกัน 7.24% ($7,387) ในวินาทีเดียว spread ของ ETH บน Hyperliquid กว้างขึ้น 602 เท่า และ bid depth หายไปถึง 99.8% การทดสอบ threshold cointegration ของ Hansen–Seo (2002) ปฏิเสธความสัมพันธ์ราคาแบบเชิงเส้น ช่วงปกติสองตลาดปรับเข้าหากันแบบสมมาตร แต่ช่วง cascade ตัวปรับของ Binance กลับเครื่องหมาย (ราคาเดินห่างออก) ขณะที่ Hyperliquid ปรับเข้าหาเร็วขึ้น 14 เท่า ผู้เขียนเรียกปรากฏการณ์นี้ว่า **"architectural fragmentation"** และเสนอว่าความสามารถในการสังเกตตลาด (observability) ก็เป็นคุณสมบัติของสถาปัตยกรรม เพราะ stream liquidation ของ Binance ส่งได้ไม่เกินหนึ่งรายการต่อ symbol ต่อวินาที ตัวเลขที่สาธารณะเห็นจึงเป็นขอบล่างของของจริง

## ทำที่ไหน
- **ตลาด:** crypto คู่ BTC/USDT และ ETH/USDT บน Binance และ Hyperliquid ส่วน Aave, Uniswap และ Bybit ปรากฏในตารางเชิงบรรยาย (Table 1) ไม่ได้อยู่ในการวิเคราะห์เชิงสถิติ
- **ข้อสำคัญเรื่องคู่ที่เทียบ:** Section 5.1 เขียนว่าการวิเคราะห์ระดับวินาที *"is restricted to the BTC pair on two venues (Binance spot and Hyperliquid perpetual)"* คือเทียบราคา spot ของ Binance กับ perpetual ของ Hyperliquid
- **ช่วงเวลา:** เหตุการณ์เดียว ข้อมูลรายชั่วโมงช่วง crash 10–11 ตุลาคม 2025 เทียบกับช่วงฐาน 8–9 ตุลาคม 2025 (Section 3.6, Table 2) ข้อมูลรายนาทีจาก L2 ช่วง 20:00–23:00 UTC และข้อมูลรายวินาทีช่วง 21:10–21:30 UTC (Section 3.6) ส่วน threshold VECM ใช้ 20:00–22:00 UTC รวม 7,050 วินาทีที่จับคู่ได้ (Section 3.8)
- **แหล่งข้อมูล (ฟรีทั้งหมดสำหรับส่วนที่วิเคราะห์เอง):**
  - Binance tick-level trades ของ BTC วันที่ 10 ตุลาคม จาก data.binance.vision รวม 11.4 ล้านเทรด รวบเป็น VWAP รายวินาที (Section 3.6; รายการอ้างอิงระบุเป็น "Daily aggregate trades: BTCUSDT") ETH ของ Binance ใช้ kline รายนาทีจาก API (Table 3 notes) และ kline รายชั่วโมงจาก Binance public API (Table 2 notes)
  - Hyperliquid L2 order book snapshot จาก S3 archive สาธารณะ ราว 6,550 snapshot ต่อชั่วโมงต่อสินทรัพย์ และ candleSnapshot จาก public API (Section 3.6, Table 2–3)
  - ตัวเลขบรรยายเหตุการณ์ (ยอด liquidation, การชดเชย, timeline) มาจากแหล่งทุติยภูมิ: Amberdata, CoinGlass, Binance blog post-mortem, Chaos Labs, CoinDesk, Aave blog และโพสต์บน X (Table 1 notes, Section 2.1) ผู้เขียนไม่ได้คำนวณเอง
  - ผู้เขียนบอกว่าข้อมูลที่ประมวลแล้วและโค้ดขอได้จากผู้เขียน (Data Availability)

## ทำอย่างไร
**กรอบคิดที่ผู้เขียนอ้าง:** งานด้าน fragmentation เดิม (Foucault et al. 2013; O'Hara and Ye 2011) ถือว่ามี arbitrage ทำงานอยู่ ราคาต่างกันจึงเล็กและกลับเร็ว งานนี้เสนอว่าในวิกฤต ลิงก์ arbitrage ถูกตัดขาดเชิงกลไก เพราะ "state machine" ภายในของแต่ละตลาด ได้แก่ oracle, liquidation engine, การถอนเงิน และ order book ให้สัญญาณราคาต่างกัน ผู้เขียนนิยาม architectural fragmentation ด้วยสามเงื่อนไข (Section 1.1): (i) มีเกณฑ์แรงเสียดทานที่ arbitrage ข้ามไม่ได้ช่วงวิกฤต (โอนเงินช้า ถอนเงินหยุด depth หาย) (ii) error correction ขึ้นกับ regime และพังไม่สมมาตร (iii) มีข้อมูลพอให้เห็นการพังนั้น ผู้เขียนบอกเองว่านี่เป็นกรอบบรรยาย *"it is not a formal model"*

**ห้าแกนของความต่างทางสถาปัตยกรรม (Section 3.1–3.5, Table 1):**
1. **Oracle:** Binance ใช้ราคา spot ภายในจาก order book ของตัวเอง เมื่อ USDe ถูกเทขาย ราคาบน Binance ลงไปถึง $0.65 ขณะที่ที่อื่นยังใกล้ $1 ทำให้ตำแหน่งที่ใช้ USDe เป็นหลักประกันบน Binance ถูก margin call ทั้งที่สินทรัพย์ไม่ได้เสียมูลค่าที่อื่น Hyperliquid ใช้ weighted median จาก 8 exchange และ Aave ใช้ Chainlink
2. **ความโปร่งใสของ liquidation:** DeFi บันทึกทุกรายการบน chain ส่วน Binance ส่งผ่าน forceOrder WebSocket ได้ไม่เกินหนึ่ง snapshot ต่อ symbol ต่อวินาที
3. **การให้สภาพคล่อง:** CLOB ของ Hyperliquid เห็น market maker ถอนตัว ส่วน AMM ของ Uniswap ถอนแบบนั้นไม่ได้และรับ volume ราว 10 เท่าของปกติ
4. **Auto-deleveraging (ADL):** Hyperliquid เปิด ADL ครั้งแรกในสองปี Aave ใช้ safety module "Umbrella" Binance รายงานว่ามี ADL ภายในแต่ไม่เปิดรายละเอียด
5. **ความพร้อมของระบบ:** Binance มีระบบโอนเงินเสื่อม 21:18–21:51 UTC และ index price ของ USDe, WBETH, BNSOL เพี้ยน 21:36–22:15 UTC ส่วน Hyperliquid และ Uniswap ไม่หยุด แต่ค่า gas บน Ethereum พุ่งราว 450 Gwei

**การวัดราคาแยกกัน (Section 3.6):** divergence = (Hyperliquid − Binance) / Binance × 100 วัดสามความละเอียด: รายชั่วโมงจาก kline, รายนาทีจาก mid-price ของ L2, และรายวินาทีโดยจับคู่ VWAP รายวินาทีของ Binance กับ L2 snapshot ของ Hyperliquid ที่ความคลาดเคลื่อนเวลาหนึ่งวินาที (Section 3.8.4)

**Regression เชิงบรรยาย (Section 3.7, Table 4 และ 6):** OLS ของ |divergence| บน depth, spread, ตัวแปรหุ่น BTC และตัวแปรหุ่นช่วง cascade (20:50–21:30 UTC) N = 240 ผู้เขียนเขียนชัดว่า *"these regressions do not identify causal effects"* เพราะ depth, spread และ divergence เป็นผลจากกระบวนการเดียวกัน

**Threshold cointegration (Section 3.8):** ใช้ log price รายวินาทีของ BTC (VWAP ของ Binance, mid ของ Hyperliquid) ช่วง 20:00–22:00 UTC ก่อนอื่น Engle-Granger ไม่ปฏิเสธว่าไม่มี cointegration ผู้เขียนตีความว่าเป็นเพราะ model เชิงเส้นผิดรูป เนื่องจาก arbitrage ทำงานเฉพาะเมื่อช่องว่างเกินเกณฑ์ที่ชนะแรงเสียดทาน จึงใช้ sup-LM test ของ Hansen–Seo (2002) ค้นหาเกณฑ์ γ บน grid 300 จุด และ bootstrap แบบ fixed-regressor 300 รอบ แล้วประมาณ VECM สอง regime (lag = 4, trim = 0.05) ตรวจความทนทานด้วย lag 2 และ 6, trim 0.10 และ residual bootstrap (Table 8) และเทียบกับ Hasbrouck information share และ Gonzalo-Granger component share จาก VECM เชิงเส้น (Section 3.8.6)

**ขอบล่างของ liquidation บน CeFi (Section 2.3, 3.7, Table 5):** ให้ N_t เป็นจำนวน liquidation จริง และ Ñ_t เป็นจำนวนที่เห็นจาก stream เมื่อเพดานหนึ่งรายการต่อ symbol ต่อวินาทีทำงาน Ñ_t ≤ N_t และยิ่งตลาดผันผวน เพดานยิ่งถูกชน ตัวเลข $2.41B ที่รวบรวมผ่าน stream จึงเป็นขอบล่าง ผู้เขียนไม่ได้ประมาณขอบบน

## ต่างจากวิธีทั่วไปตรงไหน
- **ใช้เหตุการณ์ liquidation เดียวเป็นการทดลองธรรมชาติข้ามสถาปัตยกรรม** แทนการศึกษา fragmentation ของสินทรัพย์เดียวกันหลายตลาดที่สถาปัตยกรรมคล้ายกัน ตัวแปรที่ต่างคือการออกแบบตลาด (oracle, liquidation engine, ADL, การถอนเงิน) ไม่ใช่ข้อมูลข่าวสาร
- **ใช้ L2 order book ของ DEX จาก archive สาธารณะ** คู่กับ tick data ฟรีของ Binance ในระดับวินาที ข้อมูลทั้งหมดที่ใช้วิเคราะห์เองเป็นข้อมูลสาธารณะ
- **ใช้ threshold VECM แทน VECM เชิงเส้น** เพื่อแยก regime ปกติกับ regime วิกฤต และชี้ว่า information share เชิงเส้นเป็นค่าเฉลี่ยข้าม regime
- **มองข้อมูล liquidation ที่เผยแพร่เป็นผลของการออกแบบ API** ไม่ใช่การวัดที่ผิดพลาด คือมองว่าข้อจำกัดของ data feed เองเป็นตัวแปรของตลาด
- **ตัวเลขบรรยายเหตุการณ์ส่วนใหญ่มาจากบล็อกของบริษัทข้อมูล exchange และโพสต์บน X** งานนี้ผสมแหล่งสายปฏิบัติเข้ากับ econometrics ทางวิชาการ

## ไอเดียต่อยอด

ไอเดียที่งานนี้จุดประกาย เขียนแบบเปิดรับและยังไม่ได้ทดสอบ แบบฟอร์มเต็ม (กลไก สิ่งที่ต้องเห็นถ้าจริง การทดสอบเล็กสุด) อยู่ในไฟล์ของแต่ละไอเดีย ดูทั้งหมดที่[สมุดไอเดีย](../../ideas.md)

- [I-090](../../ideas/I-090.md) ส่วนร่วมของ ρ ข้ามเหรียญเป็นมาตรวัด leverage ที่แออัด: ρ ร่วมสูงทำนายการบังคับปิดสถานะและผลตอบแทนติดลบ · สิ่งที่ผู้เขียนวัดแต่ไม่ได้ใช้, กลับทิศ · สถานะ: ยังพิสูจน์ไม่ได้
- [I-094](../../ideas/I-094.md) ขอบ 15 นาทีที่ตรงกับการบังคับปิดสถานะ: imbalance ตอนเปิดแท่งทำนายการกลับตัว ไม่ใช่การไปต่อ · กลับทิศ, รวมสองงาน · สถานะ: เปิด
- [I-096](../../ideas/I-096.md) เหรียญหลักประกันที่ราคาหลุดบน exchange ที่ใช้ oracle ภายใน: ผู้ถูกบังคับขายอยู่ที่เดียว ราคากลับเมื่อถอนและไถ่ถอนได้ · ใครถูกบังคับ ใครรู้ช้า, ข้อมูลเดิม กลไกใหม่ · สถานะ: เปิด
- [I-097](../../ideas/I-097.md) ความกว้างของแถบที่ arbitrage ไม่ทำงานระหว่างสองตลาด วัดเป็นรายวัน: แถบกว้างบอกว่าทุนของ arbitrageur ตึง และทำนาย ρ ของ perpetual ที่เบี่ยงมากและหดช้า · สิ่งที่ผู้เขียนวัดแต่ไม่ได้ใช้, เปลี่ยนกรอบเวลา · สถานะ: เลือกแล้ว
- [I-098](../../ideas/I-098.md) วัดการบังคับปิดสถานะจากการหายไปของ open interest แทน stream ที่ถูกจำกัด แล้วทดสอบการกลับตัวหลังชั่วโมงที่ขายบังคับมาก · ข้อจำกัดเป็นไอเดีย, ใครถูกบังคับ ใครรู้ช้า · สถานะ: เปิด
- [I-099](../../ideas/I-099.md) ตลาดไทย: force sell ของบัญชี margin คือ liquidation engine ของหุ้นไทย หุ้นที่ซื้อด้วย margin ได้ถูกขายต่อเช้าวันถัดไปแล้วฟื้นใน 2–5 วัน · สลับตลาด, ใครถูกบังคับ ใครรู้ช้า · สถานะ: เปิด
- [I-100](../../ideas/I-100.md) เข้าเทรดส่วนต่างข้ามตลาดเฉพาะตอนที่ช่องทางโอนกลับมาเปิด: ส่วนต่างของ CeFi ที่หยุดถอนกับตลาดอื่นหลัง cascade · สลับตัวจุดชนวน, สลับเครื่องมือ · สถานะ: เปิด
- [I-102](../../ideas/I-102.md) ρ ร่วมสูงทำนายความผันผวนและหางทั้งสองฝั่ง ไม่ใช่ทิศ: leverage ที่แออัดขยายแรงกระแทกไม่ว่าทิศไหน · ข้อมูลเดิม กลไกใหม่, ใครถูกบังคับ ใครรู้ช้า · สถานะ: เปิด

## ผลและข้อจำกัด
งานนี้ไม่ได้เสนอกลยุทธ์ ตัวเลขทั้งหมดด้านล่างเป็นตัวเลขที่ผู้เขียนรายงานเองจากเหตุการณ์เดียว

ตัวเลขหลัก:
- **ราคาแยกระดับวินาที (BTC):** เวลา 21:24:09 UTC Binance อยู่ที่ $102,000 ขณะที่ best bid ของ Hyperliquid อยู่ที่ $109,387 ห่าง $7,387 หรือ 7.24% และ Binance มี 26,558 เทรดในวินาทีนั้น ราคาบน Binance ในวินาทีเดียวกันอยู่ระหว่าง $102,000 ถึง $109,000 (Section 3.6, Table 3)
- **ทิศกลับภายใน 7 นาที:** 21:18:17 UTC Hyperliquid ต่ำกว่า Binance 3.77% ($105,748 vs $109,707) แล้ว 21:24:09 สูงกว่า 7.24% เป็นการแกว่ง 11 จุดเปอร์เซ็นต์ (Section 3.6, Figure 5) ช่วงที่กลับทิศตรงกับช่วงที่ระบบโอนเงินของ Binance เสื่อม ส่วน ETH นั้น Hyperliquid ต่ำกว่า Binance ตลอด สูงสุด 5.32% ($185) ที่ 21:19 UTC (Table 3)
- **สภาพคล่องหาย:** spread ของ ETH บน Hyperliquid จากราว 0.5 bps เป็น 301 bps (602 เท่า) ที่ 21:19 bid depth ของ ETH จากราว $5M เหลือ $8,745 (99.8%) ของ BTC เหลือ $56,313 (98.9%) และ spread BTC สูงสุด 160.9 bps ที่ 21:17:42 (Table 3)
- **รายชั่วโมงเห็นน้อยกว่ามาก:** close-price divergence ของ BTC สูงสุด 0.27% วัน crash เทียบกับ 0.08% วันฐาน ของ ETH จาก low สูงสุด 5.64% (Table 2)
- **Arbitrage บนกระดาษ:** กำไรขั้นต้น 7.24% ต่อ BTC หักค่า taker รวมราว 0.135% (Binance 0.10%, Hyperliquid 0.035%) เหลือเกิน 7% แต่ผู้เขียนสรุปว่า *"practically non-executable"* ด้วยสามเหตุผล: การโอน USDT ข้ามตลาดใช้ 5–30 นาทีขณะที่ช่องว่างกลับทิศใน 7 นาที, ระบบโอนเงินของ Binance เสื่อม 21:18–21:51 UTC, และ depth ที่เหลือรับได้แค่ราว 0.5 BTC หรือ 2.5 ETH (Section 3.6) การคำนวณนี้รวมค่าธรรมเนียม taker แต่ไม่รวม slippage
- **Hansen–Seo test:** sup-LM = 47.77 เทียบ critical value 5% = 35.14, bootstrap p < 0.003 เกณฑ์ γ = 0.00252 (ราว 0.25% ใน error-correction term) 95% ของ 7,050 วินาทีอยู่ใน regime ปกติ และ 5% (ราว 353 วินาที) อยู่ใน regime cascade ที่กระจุกในช่วง 20:50–21:30 UTC (Section 3.8.2, Table 7)
- **สัมประสิทธิ์ปรับตัว (Table 7):** regime ปกติ Binance α = −0.0071 (p = 0.002), Hyperliquid α = +0.0076 (p = 0.002) regime cascade Binance α = +0.0246 (p = 0.0003) คือกลับเครื่องหมายและเดินห่างจากสมดุล Hyperliquid α = +0.1068 (p < 10⁻³³) เร็วกว่าช่วงปกติราว 14 เท่า cointegrating β = −1.000 ใน threshold model เทียบกับ −1.091 ใน model เชิงเส้น
- **ความทนทาน (Table 8):** lag 2 (sup-LM 36.48) และ lag 6 (58.59) ยังปฏิเสธ แต่ trim = 0.10 ได้ 34.62 กับ p = 0.040 ซึ่งผู้เขียนเรียกว่า "marginal" ส่วน residual bootstrap มี compute warning และผู้เขียนให้ใช้ baseline กับ lag เป็นหลักฐานหลัก
- **ใครนำราคา (เชิงเส้น):** ช่วง 21:10–21:30 UTC (N = 1,102 วินาที) Binance มี Hasbrouck information share 82.5% (ขอบ 80.2–84.8%) และ Gonzalo-Granger share 76.3% ใน rolling window 5 นาที Binance นำทุก window ระหว่าง 77.2% ถึง 99.6% (Section 3.8.6, Figure 8)
- **Regression เชิงบรรยาย:** spread อย่างเดียวอธิบาย divergence ได้ R² = 0.561 (t = 16.49, Table 4 Model 2) ตัวแปรหุ่นช่วง cascade เป็นบวก t = 2.09–3.03 และ Spread × Cascade ไม่มีนัยสำคัญ (t = 0.63) (Table 6)
- **การฟื้นตัวและ ADL:** ทั้งสองตลาดลงไปจุดต่ำใกล้กัน (BTC: Binance 96.5%, Hyperliquid 96.6% ของราคา 20:00 UTC; ETH: 95.4% และ 95.8%) และกลับขึ้นมา 95% ภายในสองชั่วโมง ผู้เขียนสรุปว่า ADL ไม่ได้ทำให้ Hyperliquid ฟื้นช้าลงอย่างวัดได้ที่ความละเอียดรายชั่วโมง (Section 3.7, Figure 7)
- **ขนาด liquidation (ตัวเลขจากแหล่งทุติยภูมิที่ผู้เขียนยกมา):** Binance $2.41B (ผ่าน stream, CoinGlass), Hyperliquid $10.31B, Aave $250M+ (Table 1) Amberdata ประมาณอัตรา liquidation ช่วงพีค $10.39B ต่อชั่วโมง และ $3.21B ใน 60 วินาทีที่ 21:15 UTC (Section 2.1, Table 5) บทคัดย่อเขียนว่ายอดรวมทุกตลาด *"plausibly exceeding $19 billion"* ส่วน Section 1 เขียน $9.89B บน CEX ถึง 03:00 UTC วันถัดไป
- **การชดเชย:** Binance ชดเชยเกิน $328M ภายใน 22 ตุลาคม 2025 ส่วน Hyperliquid ไม่ชดเชย และ HLP vault ได้ค่า liquidation fee ราว $40M (Section 4.1)

ข้อจำกัดที่ผู้เขียนเขียนเอง (Section 3.7, 3.8.4, 4.3, 5.1):
- ไม่ได้ระบุเหตุและผล การกลับเครื่องหมายของ Binance อธิบายได้หลายทาง: oracle วนกลับเข้าตัวเอง, market maker ถอน, depth หาย, เวลาที่ไม่ตรงกันระหว่าง tick ของ Binance กับ snapshot ของ Hyperliquid ที่ความคลาดเคลื่อนหนึ่งวินาที, bid-ask bounce ตอนสภาพคล่องบาง และความหน่วงของ feed
- regime cascade มีแค่ราว 353 วินาที จึงมีปัญหาตัวอย่างเล็ก
- threshold VECM ทำเฉพาะ BTC บนสองตลาด ยังไม่ได้ทำ ETH
- ขอบล่างของ liquidation มาจากเพดานของ stream อย่างเดียว ยังไม่มี model ที่แปลงเป็นค่าประมาณจริง ผู้เขียนบันทึกคำกล่าวของ Jeff Yan ว่าของจริงอาจเป็น 10–100 เท่า แต่ไม่ใช้ในการวิเคราะห์ เพราะไม่ได้มาจาก model และผู้พูดดำเนินตลาดคู่แข่ง
- Binance ปรับเกณฑ์ index deviation, การอ้างอิงราคาหลักประกันข้าม exchange และ circuit breaker หลังเหตุการณ์ (Section 4.3 อ้าง Binance post-mortem มกราคม 2026) พฤติกรรมเดิมจึงอาจไม่เกิดซ้ำแบบเดิม

ข้อสังเกตจากการอ่านและสิ่งที่ยังไม่ได้ตรวจ:
- **ยังไม่ได้ตรวจเรื่องต้นทุน:** ไม่มีกลยุทธ์ให้หักต้นทุน มีเพียงการคำนวณ arbitrage ที่หักค่า taker 0.135% แต่ไม่หัก slippage หรือค่าโอน
- **ยังไม่ได้ตรวจเรื่องการเทียบ spot กับ perpetual:** Section 5.1 บอกว่าเทียบ Binance spot กับ Hyperliquid perpetual ดังนั้น divergence ที่วัดได้มีส่วนของ basis และ funding ระหว่าง spot กับ perp อยู่ด้วย งานไม่ได้แยกส่วนนี้ออก
- **ยังไม่ได้ตรวจเรื่องนิยามราคาที่ 21:24:09:** Section 3.8 ใช้ VWAP รายวินาทีของ Binance กับ mid ของ Hyperliquid แต่ข้อความที่ยกตัวเลข 7.24% เทียบ "Binance’s BTC price crashed to $102,000" กับ "Hyperliquid’s best bid" ขณะที่ Binance ในวินาทีนั้นมีเทรดตั้งแต่ $102,000 ถึง $109,000 (Section 3.6) จึงยังไม่ชัดว่า $102,000 เป็น VWAP หรือราคาต่ำสุดของวินาที
- **timeline ในงานไม่ตรงกันเอง:** Section 1 เขียนว่าประกาศภาษีเกิด *"At 20:50 UTC"* แต่ Section 2.1 (อ้าง Amberdata) ให้ประกาศภาษีเป็น Phase 2 เวลา 14:57 UTC ตามด้วยการเทขายหกชั่วโมงก่อน cascade ช่วง 20:50–21:30 UTC การ์ดนี้ไม่ได้ตรวจกับแหล่งต้นทาง
- **สัมประสิทธิ์ depth เป็นบวก:** ใน Table 4 และ 6 depth มากขึ้นสัมพันธ์กับ divergence มากขึ้น (เช่น 0.0245, t = 3.78) ซึ่งตรงข้ามกับกลไก "depth หาย → ราคาแยก" คำบรรยาย Figure 6 บอกว่า ETH มีความชันลบตามคาด ส่วน BTC ชันบวกเพราะ endogeneity ช่วงฟื้นตัว
- **ข้อมูล ETH ฝั่ง Binance เป็น kline รายนาที** ขณะที่ฝั่ง Hyperliquid เป็น L2 ระดับ sub-second (Table 3 notes) ตัวเลข ETH จึงเทียบต่างความละเอียด
- **ยังไม่ได้ตรวจเรื่อง look-ahead และ survivorship:** ไม่เกี่ยวโดยตรงเพราะไม่มีการทดสอบนอกตัวอย่างหรือกลยุทธ์ แต่เกณฑ์ γ และช่วงเวลาถูกเลือกหลังรู้ว่าเหตุการณ์เกิดเมื่อไร
- ผู้เขียนแจ้งใน Declarations ว่าใช้ Claude ของ Anthropic ช่วยทบทวนวรรณกรรม สังเคราะห์ข้อมูล และร่างต้นฉบับ แล้วผู้เขียนตรวจแก้เอง

## สายที่มา
- **ต่อยอดจาก:** price discovery ข้ามตลาดของ Hasbrouck (1995, 2007) และ Gonzalo-Granger, threshold cointegration ของ Hansen and Seo (2002), market design ของ Budish, Cramton and Shim (2015), Flash Crash 2010 ของ Kirilenko et al. (2017), flow toxicity ของ Easley, López de Prado and O'Hara (2012) และงาน fragmentation ของ O'Hara and Ye (2011) กับ Foucault, Pagano and Röell (2013) (Section 1.1) ยังไม่มีการ์ดของงานเหล่านี้
- **แหล่งสายปฏิบัติที่ใช้บรรยายเหตุการณ์:** Amberdata (2026) "How $3.21B vanished in 60 seconds", Binance (2026) post-mortem "The October 10 crypto market flash crash", Chaos Labs (2025) risk report บน Aave governance forum, CoinGlass และเอกสาร API ของ Binance เรื่อง liquidation order streams
- **มีผู้ต่อยอดแล้ว:** OpenAlex แสดงว่าถูกอ้างถึง 0 ครั้ง (ตรวจ 2026-12-10) ยังไม่มีการ์ด crypto อื่นใน vault ให้เชื่อม

## แปลงเป็นการเทรดได้ไหม
งานนี้เป็นการบรรยายเหตุการณ์เดียว ไม่ได้ทดสอบกฎการเทรด สิ่งที่งานให้ได้คือ:
- **เป็นตัวกรองไม่ให้เข้า (หรือให้ออก) สำหรับ spread ข้ามตลาด:** ช่วงปกติ BTC ระหว่าง Binance กับ Hyperliquid ปรับเข้าหากันช้าและสมมาตร แต่เมื่อช่องว่างเกินราว 0.25% ในช่วง cascade พฤติกรรมเปลี่ยน regime และ Binance เดินห่างออกจากสมดุล (Table 7) engine ที่เทรด spread ข้ามตลาดหรือ basis ใช้ขนาดช่องว่างหรือสัญญาณ cascade (spread กว้าง, depth หาย, จำนวนเทรดต่อวินาทีพุ่ง) เป็นตัวหยุดได้ แต่เกณฑ์ 0.25% มาจากเหตุการณ์เดียวสองชั่วโมง งานไม่ได้ทดสอบว่าใช้ได้กับวันอื่น
- **เป็น spread ที่เทรดได้หรือไม่:** ผู้เขียนสรุปว่าช่องว่าง 7.24% เทรดไม่ได้จริง สองในสามเหตุผลเป็นเรื่องโอนเงินข้ามตลาด (5–30 นาที และระบบโอนของ Binance เสื่อม) ซึ่งไม่เกี่ยวถ้ามีเงินวางไว้ทั้งสองตลาดล่วงหน้า แต่เหตุผลที่สามคือ depth บน Hyperliquid รับได้ราว 0.5 BTC (Section 3.6) งานไม่ได้ทดสอบกรณีมีเงินวางทั้งสองฝั่ง
- **กลไกที่ดึงราคากลับตามที่งานอ้าง:** เมื่อ order book ของ Hyperliquid กลับมาเต็ม ราคาของ Hyperliquid ไล่ตาม Binance เร็วขึ้น 14 เท่า (α = +0.1068 ใน regime cascade, Table 7) และระดับราคาของทั้งสองตลาดกลับมา 95% ของราคาก่อน cascade ภายในสองชั่วโมง (Figure 7) ในกรอบ Q5 นี่คือหลักฐานจากเหตุการณ์เดียวว่าราคาฟื้นหลังแรงบังคับขายหมด แต่ไม่ได้บอกว่าฟื้นเกินหรือฟื้นได้กำไรหลังต้นทุนหรือไม่
- **เป็นตัววัดความเสี่ยงของหลักประกัน:** oracle ที่อ้างราคาจาก order book ของตัวเองทำให้หลักประกันอย่าง USDe ถูกตีราคาต่ำเฉพาะตลาดนั้น ($0.65 บน Binance, Table 1) ใช้เป็นตัวกรองความเสี่ยงของการวาง margin ด้วยสินทรัพย์ที่ราคาขึ้นกับ order book เดียว
- **ข้อควรระวังเรื่องข้อมูลสำหรับ Q5:** ถ้าจะใช้ยอด liquidation ของ CeFi เป็นตัวแปร งานนี้ชี้ว่าค่าจาก stream ถูกตัดที่เพดานหนึ่งรายการต่อ symbol ต่อวินาที ยิ่ง cascade แรง ยิ่งวัดได้ต่ำกว่าจริง

## ช่องว่างสำหรับรายย่อย
- **สิ่งที่ผู้เขียนเสนอไว้แต่ยังไม่ได้ทำ (Section 4.3):** ทำ threshold VECM กับ ETH, ดูการนำราคารายนาทีของ ETH และสินทรัพย์อื่น, เทียบ effective depth (ต้นทุนดันราคา 1%) ระหว่าง CLOB กับ AMM ที่เวลาเดียวกัน, ดูว่าตลาดที่เปิด ADL ฟื้นช้ากว่าในระดับต่ำกว่านาทีหรือไม่ และสร้าง model เชื่อมจำนวน liquidation ที่เห็นจาก stream กับจำนวนจริง ผู้เขียนเขียนว่า *"All empirical questions above are answerable with existing public data."* นอกจากนี้ยังไม่มีการแยกส่วน spot–perp basis ออกจาก divergence และยังไม่มีการเทียบกับ cascade ครั้งอื่น
- **ข้อมูลที่รายย่อยเข้าถึงได้ (ตรวจใน environment นี้ 2026-12-10):**
  - data.binance.vision มีไฟล์ของวันที่ 10 ตุลาคม 2025 สำหรับ spot `trades` และ `aggTrades` ของ BTCUSDT รวมทั้ง futures UM `aggTrades` และ `metrics` (checksum ตอบ 200) ส่วน futures `bookTicker` และ `liquidationSnapshot` ของวันนั้นตอบ 404 ดังนั้นสร้างฝั่ง Binance แบบในงานได้ และยังทำแบบ perp–perp เพื่อตัดปัญหา spot–perp ได้ด้วย นอกจากนี้ environment นี้ดาวน์โหลด klines, funding และ metrics จาก data.binance.vision, public API ของ OKX และ Deribit และข้อมูล stablecoin ของ DefiLlama ได้ แต่ `api.binance.com` ถูกปิด (451) จึงใช้ Binance public API แบบที่งานใช้ทำ Table 2 ตรงๆ ไม่ได้
  - Hyperliquid public API (`api.hyperliquid.xyz/info`) เข้าได้ แต่ `candleSnapshot` ของ BTC ช่วง 10–11 ตุลาคม 2025 ทั้ง 1h และ 1m คืนค่าว่างเมื่อทดสอบ คือดึงแท่งย้อนหลังไกลขนาดนั้นจาก API นี้ไม่ได้ ส่วน S3 archive (`hyperliquid-archive`) ตอบ 403 เมื่อเข้าแบบไม่ยืนยันตัวตน จากความจำ ยังไม่ได้ตรวจ: archive นี้อาจเป็นแบบ requester-pays ที่ต้องมีบัญชี AWS
  - ข้อมูล on-chain ของ Aave และ Uniswap ดูได้จาก chain ฟรีแต่ต้องมี node หรือ indexer ยังไม่ได้ตรวจว่า environment นี้เข้าถึงได้
- **ความถี่เทียบกับค่าธรรมเนียม:** ปรากฏการณ์ในงานเกิดในระดับวินาทีถึงนาที และอยู่ในช่วงที่ depth เหลือน้อยมาก ช่องว่างระดับนี้เกินค่า taker มาก (0.135% ตาม Section 3.6) แต่ขนาดที่เข้าได้มีจำกัด ใช้เป็นตัวกรองหรือสัญญาณหยุดสำหรับกลยุทธ์ที่ช้ากว่าน่าจะเข้ากับรายย่อยมากกว่าการพยายามเก็บช่องว่างเอง ส่วนการฟื้นตัวรายชั่วโมงหลัง cascade (Figure 7) เป็นกรอบเวลาที่ค่าธรรมเนียมรายย่อยรับได้ แต่งานนี้มีเพียงเหตุการณ์เดียว
