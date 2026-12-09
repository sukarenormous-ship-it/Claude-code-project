# Cross-Stock Predictability via LLM-Augmented Semantic Networks

- **ผู้เขียน:** Yikuan Huang, Zheqi Fan (HKUST และ HKUST Guangzhou, ผู้เขียนหลักร่วม), Kaiqi Hu (Rutgers Business School), Yifan Ye (Beijing Normal–Hong Kong Baptist University)
- **ปีและที่เผยแพร่:** เมษายน 2026 · arXiv 2604.19476v2 (26 เมษายน 2026, หมวด q-fin.PM)
- **ลิงก์:** https://arxiv.org/abs/2604.19476
- **ประเภท:** working paper
- **ตอบคำถามใน watchlist:** Q1, Q3, Q4
- **สถานะการตรวจ:** อ่านฉบับเต็มแล้ว (Section 1–6, Table 1–3, Appendix prompt template, รายการอ้างอิง) Figure 1–2 เห็นเฉพาะคำบรรยายใต้ภาพ
- **วันที่ทำการ์ด:** 2026-12-09

## ทำอะไร
ถามว่าเครือข่ายหุ้นที่สร้างจากความคล้ายของ embedding ของ 10-K มีเส้นปลอมปนอยู่ (บริษัทสองแห่งเขียนถึงความเสี่ยงเรื่องเดียวกันแต่ไม่ได้เกี่ยวข้องทางธุรกิจ) และถ้าให้ LLM อ่านข้อความของทั้งสองบริษัทแล้ว **จัดประเภทความสัมพันธ์** ของแต่ละเส้น จากนั้นตัดเส้นที่เป็นคู่แข่งออก สัญญาณ mean reversion ที่รวมจากเครือข่ายจะดีขึ้นหรือไม่ ผู้เขียนรายงานว่าการกรองด้วย LLM เพิ่ม Sharpe ของพอร์ต long-short จาก 0.742 เป็น 0.820 และลด maximum drawdown จาก −10.47% เป็น −7.85% (Abstract, Table 1)

## ทำที่ไหน
หุ้นสหรัฐฯ ใน S&P 500 ผลตอบแทนรายวันจาก **CRSP** (ต้องซื้อ) ช่วงกรกฎาคม 2007 ถึง ธันวาคม 2020 ราว 605 PERMNO ที่เคยอยู่ในรายชื่อ S&P 500 (Section 5.1) มีหุ้นที่มี embedding ใช้ได้ราว 497 ตัวต่อปี Backtest แบบ out-of-sample มกราคม 2011 ถึง ธันวาคม 2019 รวม 2,210 วันทำการ (Section 5.1 และหมายเหตุใต้ Table 1)

ข้อความมาจาก 10-K (ฟรีจาก SEC EDGAR) LLM ที่ใช้จัดประเภทคือ DeepSeek-Chat ผ่าน API (เสียเงินแต่ราคาต่ำ) ส่วนโมเดลที่ใช้สร้าง embedding 768 มิติ งานระบุเพียงว่าเป็น *"a pre-trained language model"* (Section 5.1) ไม่ได้บอกชื่อ

## ทำอย่างไร
กรอบงานชื่อ **Retrieve-then-Reason** มีสามขั้น:

1. **Retrieve: สร้างกราฟผู้สมัคร (Section 4.1)** คำนวณ cosine similarity ระหว่าง embedding ของ 10-K ทุกคู่ เก็บเพื่อนบ้าน top-K ของแต่ละหุ้น (ค่าหลัก K=5) แล้วทำให้เป็นกราฟไม่มีทิศ ลดจำนวนคู่จาก O(N²) เหลือ O(NK) เพื่อให้ถาม LLM ได้ในต้นทุนที่รับไหว
2. **Reason: ให้ LLM จัดประเภทเส้น (Section 4.2 และ Appendix)** ป้อนข้อความของสองบริษัทจาก 10-K ปีงบ y−1 ได้แก่ Item 1 ราว 500 tokens แรก ประโยคเกี่ยวกับสินค้าและ segment และประโยครอบวลี "compete with" ที่ดึงด้วย regular expression **ปิดชื่อบริษัทเป็น "Firm A" และ "Firm B"** แล้วให้เลือกป้ายหนึ่งในหก: competitor, supply chain, complementary, substitute, peer, unrelated พร้อมยกข้อความที่เป็นหลักฐาน ตั้ง temperature = 0 และ cache ผลไว้ใช้ซ้ำ
   - เหตุผลของการตัดคู่แข่ง (Section 1): ในคู่แข่ง *"price divergence more likely reflects structural market-share shifts"* คือราคาที่แยกกันมักสะท้อนการแย่งส่วนแบ่งตลาดจริง ไม่ใช่ความคลาดเคลื่อนชั่วคราว
   - เส้น competitor ถูกตัดทิ้ง เส้น substitute ถูกลดน้ำหนัก (หมายเหตุใต้ Table 1)
3. **สร้างสัญญาณ (Section 4.3)** สำหรับทุกเส้นที่เหลือ คำนวณ spread ของราคาที่ normalize แล้ว (ผลคูณสะสมของ 1 + ผลตอบแทน) ในหน้าต่างฝึก 180 วันทำการ เก็บค่าเฉลี่ย ส่วนเบี่ยงเบนมาตรฐาน และ distance ของ Gatev et al. (2006) (ผลรวมกำลังสองของ spread) จากนั้นในช่วงทดสอบ 2 เดือน คำนวณ z-score ของ spread แต่ละคู่ ถ้า z > 0 หุ้น i ได้สัญญาณขาย หุ้น j ได้สัญญาณซื้อ แล้วรวมทุกคู่ของหุ้นหนึ่งตัวเป็นสัญญาณเดียวด้วยน้ำหนักแบบ softmax ของ −distance (คู่ที่เคยเดินใกล้กันได้น้ำหนักมาก) คูณน้ำหนักตามประเภทความสัมพันธ์ ω_r และคูณจำนวนเส้นของหุ้นนั้น (สมการ 6–7)
4. **พอร์ต (Section 4.4, 5.1)** เรียงหุ้นตามสัญญาณ แบ่ง 5 กลุ่ม long กลุ่มบนสุด short กลุ่มล่างสุด ถ่วงน้ำหนักเท่ากัน rebalance ทุกวัน ใช้ embedding ของปี y−1 กับหน้าต่างที่เริ่มฝึกในปี y

## ต่างจากวิธีทั่วไปตรงไหน
- ใช้ LLM เป็น **ผู้ตัดสินว่าความสัมพันธ์คืออะไร** ไม่ใช่ใช้ทายผลตอบแทนโดยตรง ผู้เขียนให้เหตุผลว่าวิธีนี้ *"circumvents the memorization problem by deploying LLMs not as direct return predictors, but as semantic reasoning agents for network refinement"* (Section 2.3)
- แยก **ประเภท** ของความสัมพันธ์ แทนการถือว่าคล้ายมากคือเกี่ยวข้องมาก ผู้เขียนเขียนว่าการรวมเส้นต่างชนิดเข้าเป็นเครือข่ายเดียว *"may therefore introduce structural noise and attenuate return predictability"* (Section 2.2)
- ข้อสรุปที่สวนความรู้สึก: **คู่แข่งโดยตรงถูกตัดออก** จาก spread trading แทนที่จะเป็นคู่ที่ดีที่สุด
- ผสมสองสาย: เครือข่ายจากข้อความ (Hoberg & Phillips) กับ distance ของ pairs trading แบบ Gatev ในสัญญาณเดียว
- ปิดชื่อบริษัทใน prompt เพื่อลดการที่ LLM ใช้ความจำเรื่องบริษัท

## ผลและข้อจำกัด
ตัวเลขที่ผู้เขียนรายงาน (Table 1, ม.ค. 2011 – ธ.ค. 2019, long-short, rebalance รายวัน):

| วิธี | ผลตอบแทนต่อปี | ความผันผวนต่อปี | Sharpe | MDD | turnover ต่อปี | t (Newey-West) |
|---|---|---|---|---|---|---|
| Semantic network (baseline) | 4.11% | 5.54% | 0.742 | −10.47% | 23.7× | 2.14 |
| + LLM filtering | 4.67% | 5.69% | 0.820 | −7.85% | 22.0× | 2.32 |
| ไม่ถ่วงด้วย distance | 5.21% | 6.58% | 0.792 | −10.61% | 16.4× | 2.19 |
| กราฟสุ่ม | 4.52% | 8.36% | 0.541 | −13.15% | 25.3× | 1.61 |
| SIC 2 หลัก | 4.60% | 5.80% | 0.792 | −9.56% | 23.0× | 2.32 |

- Quintile (Table 2): ผลตอบแทนเพิ่มจาก Q1 11.77% ถึง Q5 16.43% ทุกกลุ่มให้ผลบวกในช่วงตลาดขาขึ้นนี้ ผู้เขียนบอกว่า spread มาจากฝั่ง long เป็นหลัก (Section 5.3)
- Sensitivity (Table 3): ถือ 2 เดือนดีที่สุด ถือ 3 เดือนได้ Sharpe 0.471 และ 6 เดือนได้ 0.271 ช่วงฝึก 120 วัน Sharpe 0.845 แต่ MDD −14.56% **rebalance รายเดือนได้ Sharpe 0.502, ผลตอบแทน 2.70% ต่อปี, turnover 2.9× และ t = 1.38**
- ผู้เขียนอ้างใน Section 1 และ 6 ว่า Fama–French regression ให้ *"a positive and statistically significant daily alpha, with near-zero factor loadings"* แต่ในฉบับที่อ่าน **ไม่มีตารางหรือตัวเลขของ regression นี้**
- ข้อจำกัดที่ผู้เขียนเขียนเอง (Section 6): ใช้เฉพาะ 10-K ไม่มีข่าวหรือฐานข้อมูล supply chain, การตัดข้อความอาจทำให้ข้อมูลหาย, กราฟคงที่ทั้งปี และยังไม่ได้รวมเข้ากับโมเดลที่เรียนรู้ได้อย่าง GNN

สิ่งที่ยังไม่ได้ตรวจหรืองานไม่ได้ระบุ:
- **ยังไม่ได้ตรวจเรื่องต้นทุน** งานไม่ได้กล่าวถึงค่าธรรมเนียมหรือ slippage เลย ทั้งที่ turnover ราว 22 เท่าต่อปีและผลตอบแทนต่อปีราว 4.7%
- **ยังไม่ได้ตรวจเรื่องข้อมูลรั่วจากอนาคตผ่าน LLM** DeepSeek-Chat ถูกฝึกด้วยข้อมูลหลังปี 2019 (จากความจำ ยังไม่ได้ตรวจ) การปิดชื่อเป็น Firm A/B ช่วยได้บางส่วน แต่คำอธิบายธุรกิจ 500 tokens มักพอให้รู้ว่าเป็นบริษัทใด ผู้เขียนยอมรับเองว่า anonymization *"mitigates"* ไม่ได้ขจัด (Section 6) ส่วนกราฟใช้ 10-K ของปี y−1 ซึ่งผู้เขียนบอกว่า *"ensuring no look-ahead bias in graph construction"* (Section 5.1)
- **ยังไม่ได้ตรวจเรื่อง survivorship** งานใช้ "S&P 500 constituent list" (Section 5.1) แต่ไม่ได้บอกว่าเป็นรายชื่อ ณ เวลานั้นหรือรายชื่อปัจจุบัน
- **ค่าน้ำหนัก ω_r ของแต่ละประเภทไม่ได้รายงาน** และไม่ได้รายงานสัดส่วนของเส้นที่ LLM จัดเป็นแต่ละประเภท
- **ข้อความกับตารางไม่ตรงกันหลายจุด:** Section 5.5 เขียนว่า Sharpe เพิ่มจาก 0.681 (K=3) เป็น 0.929 (K=15) แต่ Table 3 แสดง 0.802 และ 0.763; Section 5.5 เขียนว่าช่วงฝึก 250 วันได้ 0.609 แต่ Table 3 แสดง 0.730; Section 5.5 เขียนว่าถือ 3–6 เดือน Sharpe ต่ำกว่า 0.30 แต่ 3 เดือนใน Table 3 คือ 0.471; และ Section 5.5 บอกว่าทดสอบ "Baseline" แต่หมายเหตุใต้ Table 3 บอกว่าทุกแถวใช้ LLM filtering
- **แหล่งข้อความไม่ตรงกัน:** Section 5.1 บอกว่า embedding มาจาก *"annual risk-factor disclosures"* ส่วน prompt ของ LLM ใช้ Item 1 (business description)
- ความต่างระหว่าง LLM filtering (0.820) กับ SIC 2 หลัก (0.792) มี t-statistic เท่ากันที่ 2.32 งานไม่ได้ทดสอบว่าความต่างของ Sharpe มีนัยสำคัญหรือไม่

## สายที่มา
- ต่อยอดจาก (อ้างในงาน): Cohen & Frazzini (2008) "Economic links and predictable returns", Menzly & Ozbas (2010), Ali & Hirshleifer (2020) "Shared analyst coverage", Hoberg & Phillips (2018) "Text-based industry momentum" (JFQA ไม่ใช่งาน 2016), Eisdorfer et al. (2022) "Competition links and stock returns", Lee et al. (2019) technological links, Lee et al. (2024) production complementarity, Parsons et al. (2020) geographic lead-lag, Yan & Yu (2023) cross-stock momentum, Li & Yan (2025), Avramov et al. (2026) dual peer effects, Gatev et al. (2006) pairs trading, Lopez-Lira et al. (2025) เรื่อง memorization ของ LLM และ Chen & Fan (2026) งานก่อนหน้าของผู้เขียนเรื่อง peer return gaps ในจีน
- **ไม่ได้อ้าง** [Vamvourellis et al. (2023)](2023-vamvourellis-company-similarity-llm.md), [Molinari et al. (2024)](2024-molinari-sae-company-similarity.md) หรือ [Asset Embeddings](2025-gabaix-asset-embeddings.md) แม้ขั้น Retrieve จะเป็นแนวเดียวกับ Vamvourellis et al. คือหาเพื่อนบ้านจาก embedding ของ 10-K
- เทียบกับการ์ดอื่นในชุดนี้: Vamvourellis และ Molinari หาว่าบริษัทไหนคล้ายกัน ส่วนงานนี้ถามต่อว่าคล้ายกัน **แบบไหน** และพบว่าบางแบบ (คู่แข่ง) ใช้ทำ spread ไม่ได้

## แปลงเป็นการเทรดได้ไหม
งานนี้เป็น **spread ที่เทรดได้** อยู่แล้ว และใช้รูปแบบเดียวกับ z-score spread engine (z-score ของ spread ราคา normalize จากหน้าต่างฝึก) ต่างกันตรงที่รวมหลายคู่เป็นสัญญาณรายหุ้นแล้วเรียงข้ามหุ้น แทนการเทรดทีละคู่ กลไกดึงราคากลับที่ผู้เขียนอ้างคือ information diffuses gradually และราคาที่แยกกันของบริษัทที่เกี่ยวข้องกันจริงเป็น *"temporary inefficiencies rather than permanent divergences"* (Section 3.2)

ใช้เป็น **ตัวกรองไม่ให้เข้า** ได้ชัดเจน: ป้าย competitor จาก LLM บอกว่าคู่ไหนไม่ควรเทรด spread เพราะราคาที่แยกอาจไม่กลับ ข้อนี้ใช้ได้กับ engine เดิมของผู้ใช้โดยไม่ต้องเปลี่ยนวิธีสร้างคู่

ข้อสังเกตเรื่องทิศทาง: งานอ้าง Cohen & Frazzini ซึ่งเป็นหลักฐานของ **momentum spillover** (หุ้นตามเพื่อน) แต่สัญญาณที่ใช้จริงเป็น **mean reversion** ของ spread (สมการ 6) สัญญาณแบบ "ตามเพื่อนรายเดือน" จึงไม่ได้ถูกทดสอบในงานนี้ ป้าย supply chain และ complementary ที่ LLM ให้มาเป็นวัตถุดิบสำหรับสัญญาณแบบนั้นได้ แต่งานไม่ได้ใช้ในทิศนั้น

## ช่องว่างสำหรับรายย่อย
- **ความถี่เทียบค่าธรรมเนียม:** ผลหลักใช้ rebalance รายวัน turnover 22 เท่าต่อปีเพื่อผลตอบแทนราว 4.7% ต่อปี (Table 1) ถ้า rebalance รายเดือน turnover เหลือ 2.9 เท่าแต่ Sharpe ลดเหลือ 0.502 และ t = 1.38 (Table 3) แปลว่าในรูปที่งานทดสอบ สัญญาณนี้ยังไม่ได้แสดงว่าชนะค่าธรรมเนียมของรายย่อยในความถี่ต่ำ (Q3)
- **ข้อมูลที่รายย่อยหาได้:** 10-K ฟรีจาก SEC EDGAR, ราคารายวันจากแหล่งฟรีใช้แทน CRSP ได้ในระดับแนวคิด (แต่ต้องระวังหุ้นที่ถูกถอดออก), embedding ใช้โมเดลเปิดอย่าง SBERT ได้ และ prompt ทั้งหมดอยู่ใน Appendix ของงาน จำนวนคำถามต่อปีอยู่ในระดับ N×K คือราว 500 × 5 = ไม่เกิน 2,500 คู่ (คำนวณจากตัวเลขในงาน) ซึ่งค่า API ต่ำมากสำหรับ DeepSeek หรือรันด้วยโมเดลเปิดบนเครื่องได้
- **สิ่งที่ผู้เขียนเสนอแต่ยังไม่ได้ทำ (Section 6):** เพิ่มข้อมูลจากหลายแหล่ง (ข่าว ฐานข้อมูล supply chain), กราฟที่เปลี่ยนบ่อยกว่าปีละครั้ง, และนำกราฟไปใช้ใน GNN
- **สิ่งที่งานไม่ได้ทดสอบแต่ข้อมูลมีอยู่แล้ว:**
  - ใช้เฉพาะเส้น supply chain และ complementary ทำสัญญาณ momentum spillover รายเดือนแบบ Cohen & Frazzini (ทิศตรงข้ามกับที่งานทดสอบ)
  - ใช้เส้น competitor ทำสัญญาณแยก แทนที่จะทิ้ง
  - ให้ LLM บอกทิศทาง (ใครเป็นลูกค้าใคร) เพื่อทำ lead-lag
  - หักต้นทุน และรายงาน Fama–French regression ที่อ้างไว้
- **หน้าต่างและการถือ:** งานพบว่าช่วงฝึก 120–180 วันและการถือ 2 เดือนให้ผลดีที่สุด (Table 3) ซึ่งเป็นจุดเริ่มต้นสำหรับทดสอบซ้ำ แต่ค่าเหล่านี้ถูกเลือกจากช่วงทดสอบเดียวกัน
