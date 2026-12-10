---
type: paper
kind: academic
check: full
ids:
  openalex: W2332262482
  doi: 10.1111/jofi.12149
questions: [Q1, Q2, Q3]
markets: [us-equity]
mechanisms: [flow-driven-comovement]
carded: 2026-12-09
summary: >-
  ศึกษาว่าการที่หุ้นสองตัวมีกองทุนรวมเชิงรุกถือร่วมกัน (วัดด้วย FCAP)
  ทำให้ผลตอบแทนเคลื่อนไหวร่วมกันเกินกว่าพื้นฐานหรือไม่ โดยใช้เหตุการณ์อื้อฉาวกองทุนรวมปี
  2003 เป็นการทดลองธรรมชาติ ใช้หุ้นใหญ่สหรัฐฯ ช่วง 1980–2008
  ผู้เขียนรายงานว่าการถือร่วมทำนาย correlation เดือนถัดไปได้ และกลยุทธ์ cross-stock reversal
  ได้ alpha 5 ปัจจัย 0.76% ต่อเดือนก่อนหักต้นทุน
---
# Connected Stocks

- **ผู้เขียน:** Miguel Antón (IESE Business School), Christopher Polk (London School of Economics)
- **ปีและที่เผยแพร่:** มิถุนายน 2014 · The Journal of Finance เล่ม 69 ฉบับ 3 หน้า 1099–1127 (DOI 10.1111/jofi.12149) ส่งครั้งแรก 1 เมษายน 2010 ฉบับสุดท้ายรับ 12 พฤศจิกายน 2013 ไฟล์ที่อ่านเป็น **ฉบับจัดหน้าของวารสาร** ที่ Polk โพสต์ไว้บนหน้าส่วนตัว พร้อม Internet Appendix (ลงวันที่ "First draft: May 2008, This draft: May 2013")
- **ลิงก์:** https://personal.lse.ac.uk/polk/research/ConnectedStocks.pdf · Internet Appendix: https://personal.lse.ac.uk/polk/research/ConnectedStocksInternetAppendix.pdf · https://doi.org/10.1111/jofi.12149 · OpenAlex W2332262482
- **ประเภท:** เปเปอร์วิชาการ
- **ตอบคำถามใน watchlist:** Q1, Q2, Q3
- **สถานะการตรวจ:** อ่านฉบับเต็มแล้ว (ฉบับตีพิมพ์ใน JF: Section I–IV, Table I–VII, Figure 1–2 เฉพาะคำบรรยายและแกน, เชิงอรรถทั้งหมด) Internet Appendix อ่านเฉพาะ Table AVI และ AVII ส่วน Table AI–AV, AVIII–AXI (ค่าควบคุมทั้งหมด first stage ของ IV และ return decomposition) ยังไม่ได้อ่าน
- **วันที่ทำการ์ด:** 2026-12-09

## ทำอะไร
ถามว่าการที่หุ้นสองตัวมี **กองทุนรวมเชิงรุก (active mutual fund) ถือร่วมกัน** ทำให้หุ้นคู่นั้นเคลื่อนไหวไปด้วยกันมากเกินกว่าที่พื้นฐานจะอธิบายหรือไม่ ผู้เขียนพบว่าระดับการถือร่วมทำนาย correlation ของ residual หลังหัก 4 ปัจจัยในเดือนถัดไปได้ แม้คุมความคล้ายด้านอุตสาหกรรม สไตล์ การวิเคราะห์ร่วมของนักวิเคราะห์ และลักษณะคู่หุ้นอีกหลายสิบตัว และใช้ **เหตุการณ์อื้อฉาวกองทุนรวมปี 2003** เป็นการทดลองธรรมชาติเพื่อยืนยันว่าความสัมพันธ์นี้เป็นเหตุเป็นผล จากนั้นนำผลไปสร้างกลยุทธ์ **cross-stock reversal**: ซื้อหุ้นที่ลงพร้อมกับกลุ่มหุ้นที่เชื่อมกัน ขายหุ้นที่ขึ้นพร้อมกลุ่ม ได้ alpha 5 ปัจจัย 76 basis points ต่อเดือน (t = 4.96) (Table V) และพบว่าดัชนี hedge fund แบบ long-short มี loading **ติดลบ** กับกลยุทธ์นี้ (Table VII)

## ทำที่ไหน
- **ตลาด:** หุ้นสามัญสหรัฐฯ (share code 10 และ 11) ใน NYSE, Amex และ NASDAQ เฉพาะ **หุ้นใหญ่** ที่มูลค่าตลาดสูงกว่ามัธยฐานของ NYSE ณ สิ้นแต่ละไตรมาส เหตุผลที่ให้คือ *"common ownership by active managers is not pervasive—small stocks, especially in the beginning of the sample, have little institutional ownership"* (Section II.A)
- **ช่วงเวลา:** 1980–2008 (Section II.A) กลยุทธ์เทรดวัดผล มิถุนายน 1980 ถึง ธันวาคม 2008 รวม 341 เดือน (Table VI) ส่วนการวิเคราะห์ hedge fund ใช้ มกราคม 1994 ถึง ธันวาคม 2008 รวม 182 เดือน (Table VII)
- **ขนาด:** ราว 750–900 หุ้นต่อช่วง และ 280,000–410,000 คู่ต่อไตรมาส รวม 41,374,135 pair-quarters จำนวนกองทุนเพิ่มจาก 171 กองทุน (1980) เป็นสูงสุด 1,901 (2005) และ 1,642 (2008) (Table I Panel A) คู่หุ้นกว่า 75% มีกองทุนถือร่วมอย่างน้อยหนึ่งกองทุน คู่ทั่วไปมีกองทุนถือร่วมราว 9 กองทุน (Section III.A)
- **แหล่งข้อมูล:**
  - ต้องซื้อ: การถือครองของกองทุนรวมจาก **CDA/Spectrum ของ Thomson Reuters** รวมกับ **CRSP Mutual Fund Database** ผ่านชุด **MFLINKS** ของ Russ Wermers ที่ให้บริการโดย WRDS, CRSP รายวันและรายเดือน, Compustat, I/B/E/S (สำหรับการวิเคราะห์ร่วม), ข้อมูล float (มีเฉพาะ 1991–2008) (Section II.A, III.C)
  - ฟรีหรือเปิดเผย: ปัจจัย Fama–French–Carhart และ short-term reversal จากเว็บ Ken French (เชิงอรรถ 14, 27), liquidity factor ของ Pástor–Stambaugh, ปัจจัย hedge fund ของ Fung–Hsieh (บางส่วนดาวน์โหลดจากเว็บของ David Hsieh, เชิงอรรถ 34), ดัชนี VIX
  - ดัชนี CSFB/Tremont Hedge Fund Index (ทั้งหมด และ long-short) ใช้ในการวิเคราะห์ hedge fund ยังไม่ได้ตรวจว่าปัจจุบันเข้าถึงฟรีได้หรือไม่
  - การคัดกองทุนเชิงรุก (ตัด index fund, tax-managed และกองทุนต่างประเทศ) ใช้อัลกอริทึมของ Cremers and Petajisto (2009) (เชิงอรรถ 12)

## ทำอย่างไร
**กลไกที่ผู้เขียนอ้าง:** price pressure จาก flow ของกองทุนรวม ตามแนวของ Coval and Stafford (2007) เมื่อกองทุนเจอเงินไหลเข้าหรือออกมาก ต้องซื้อหรือขายหุ้นทุกตัวที่ถือพร้อมกัน หุ้นที่มีเจ้าของร่วมจึงถูกผลักไปทางเดียวกันโดยไม่เกี่ยวกับพื้นฐาน การเคลื่อนไหวร่วมส่วนนี้ *"by definition, must eventually revert"* (เชิงอรรถ 4)

**ตัววัดความเชื่อมโยง FCAP (Section II.B):** ณ สิ้นแต่ละไตรมาส สำหรับหุ้น i และ j ให้ "กองทุนร่วม" คือกองทุนที่ถือทั้งสองตัว แล้ว

FCAP_ij,t = Σ_f (S^f_i,t·P_i,t + S^f_j,t·P_j,t) / (S_i,t·P_i,t + S_j,t·P_j,t)

คือ **มูลค่าหุ้นทั้งสองตัวที่กองทุนร่วมถืออยู่รวมกัน หารด้วยมูลค่าตลาดรวมของทั้งสองตัว** (ตัวเศษนับเฉพาะกองทุนที่ถือทั้งคู่) จากนั้นแปลงเป็นอันดับในแต่ละไตรมาสแล้ว normalize ให้ค่าเฉลี่ย 0 ส่วนเบี่ยงเบนมาตรฐาน 1 เรียกว่า FCAP* เหตุผลของการแปลงเป็นอันดับคือให้เทียบข้ามช่วงเวลาได้ เพราะจำนวนกองทุนเพิ่มขึ้นมาก ค่ามัธยฐานของ FCAP จาก 0.05% ในปี 1990 เป็น 0.88% ในปี 2008 (Section III.A, Table I Panel C) ผู้เขียนทดสอบตัววัดแบบอื่นด้วย: FCAP ที่ไม่แปลงอันดับ และ **จำนวนกองทุนร่วม (F และ F\*)** ผลยังคงอยู่ (Internet Appendix Table AVI)

**ตัวแปรตาม:** correlation ภายในเดือน t+1 ของผลตอบแทนรายวันหลังหัก Fama–French–Carhart 4 ปัจจัย ประมาณด้วย Fama–MacBeth รายเดือน Newey–West 4 lags (สมการ 1, Section II.C)

**ตัวควบคุม:** จำนวนหลัก SIC ที่ตรงกัน (NUMSIC), ความคล้ายด้าน size, B/M, momentum (SAMESIZE, SAMEBM, SAMEMOM), **จำนวนนักวิเคราะห์ที่วิเคราะห์ทั้งคู่ในรอบ 12 เดือน (A)**, ตัวแปรของ Chen, Chen and Li (2012) เช่น correlation ผลตอบแทน 5 ปี correlation ของ ROE และ volume, ผลต่างการเติบโต leverage และราคา, dummy รัฐเดียวกัน อยู่ใน S&P 500 ทั้งคู่ และตลาดเดียวกัน รวมถึง polynomial ของ size, B/M และ momentum (Section II.D)

**การทดลองธรรมชาติ (Section III.B):** กันยายน 2003 มี 25 กลุ่มบริษัทจัดการกองทุนยอมความข้อกล่าวหาเรื่อง market timing และ late trading กองทุนเหล่านี้เสียเงินทุน 14.1% ในหนึ่งปีและ 24.3% ในสองปี (ตัวเลขของ Kisin 2011 ที่ผู้เขียนอ้าง) ขณะที่กลุ่มที่ไม่เกี่ยวข้องเพิ่มขึ้นเกือบ 12% เครื่องมือ (instrument) คือ RATIO = มูลค่าที่กองทุน "scandal" ถือร่วมในคู่นั้น ÷ มูลค่าที่กองทุนร่วมทั้งหมดถือ ณ สิ้นกันยายน 2003 ทำ 2SLS: ขั้นแรกทำนาย FCAP* ด้วย RATIO (คุม FCAP* ณ กันยายน 2003) ขั้นที่สองใช้ FCAP* ที่ทำนายได้ไปทำนาย correlation ช่วงหลังเหตุการณ์ถึงธันวาคม 2006

**การแยกตาม flow และ float (Section III.C):** เพิ่ม interaction ของ FCAP* กับ PFLOW (ค่าสัมบูรณ์ของผลรวม net flow ของกองทุนร่วมในไตรมาสก่อน คำนวณ flow แบบ Coval–Stafford: TNA_t − TNA_t−1·(1+R_t)) และ PFLOAT* (มูลค่า float รวมของคู่) ใช้ช่วง 1991–2008

**กลยุทธ์ cross-stock reversal (Section III.D):**
1. ทุกไตรมาส orthogonalize FCAP* กับตัวควบคุมทั้งหมดของ specification (4) ใน Table II ได้ **FCAPO\*** คือส่วนของการถือร่วมที่ "ผิดปกติ" ที่ตัวควบคุมอธิบายไม่ได้ (รวมถึงการวิเคราะห์ร่วม A* ด้วย) ผู้เขียนให้เครดิตความคิดนี้แก่ referee (เชิงอรรถ 26)
2. น้ำหนัก FCAP\*\*_ij = อันดับของ FCAPO\*_ij ถ้า FCAP_ij > 0 และเป็น 0 ถ้าไม่มีกองทุนร่วม (สมการ 4–5)
3. **connected return** ของหุ้น i = ค่าเฉลี่ยถ่วงน้ำหนักด้วย FCAP\*\*_ij,t−1 ของผลตอบแทนหุ้นที่เชื่อมกันทุกตัว (สมการ 6)
4. ทุกเดือน **จัดอันดับอิสระสองทาง** เป็น 5 กลุ่มตาม (ก) ผลตอบแทนของหุ้นเองย้อนหลัง 3 เดือน และ (ข) connected return ย้อนหลัง 3 เดือน ได้ 25 พอร์ต ใช้ 3 เดือนเพราะข้อมูลการถือครองอัปเดตรายไตรมาส
5. พอร์ตในแต่ละช่องเป็น **ถ่วงเท่ากัน (equal-weighted)**
6. **ข้ามหนึ่งเดือน** หลังจัดอันดับ แล้วถือ **ห้าเดือน** แบบ overlapping ของ Jegadeesh–Titman (1993): พอร์ตรวมแต่ละเดือนเป็นค่าเฉลี่ยเท่ากันของพอร์ตที่สร้างเมื่อ 1–5 เดือนก่อน ปรับพอร์ตรายเดือน
7. กลยุทธ์ **CS** = long ช่อง (own ต่ำ, connected ต่ำ) และ short ช่อง (own สูง, connected สูง) วัดด้วย alpha 5 ปัจจัย: Fama–French 3 ปัจจัย + UMD + short-term reversal (STR)

ข้อความในงานที่บรรยายหลักของกลยุทธ์: *"if stock i experiences a negative shock and connected stock j's price also drops, we conjecture that stock i's drop is due to price pressure, which we expect to revert. Our trading strategy is thus very simple: we buy (sell) stocks that have gone down (up) if their connected stocks have gone down (up) as well."* (Section III.D)

**Hedge fund attribution (Section III.E):** ถดถอยผลตอบแทนส่วนเกินของ CSFB/Tremont Hedge Fund Index (ทั้งหมด และ long-short) และพอร์ตถ่วงมูลค่าของกองทุนรวมเชิงรุกในตัวอย่าง กับ CS, CS × ΔVIX เดือนก่อน (demean และ standardize) และปัจจัยควบคุม 5 ตัวแบบ Table VI หรือ 8 ปัจจัย hedge fund ของ Fung–Hsieh

## ต่างจากวิธีทั่วไปตรงไหน
- ใช้ **การถือครองของกองทุน** เป็นตัวเชื่อมหุ้นรายคู่ ไม่ใช้ราคาหรือรหัสอุตสาหกรรม และไม่ต้องวัด flow โดยตรง ผู้เขียนใช้ผลตอบแทนของหุ้นที่เชื่อมกันเป็นตัวแทน price pressure แทน: *"By using the actual connected return as a measure of the price impact from mutual fund trading, we avoid having to measure the impact of flows on stock returns"* (Section III.D)
- **กลับด้านกับ pairs trading ทั่วไป** ผู้เขียนเขียนเองเพื่อแยกตัวจาก Chen, Chen and Li (2012): *"their focus is on enhancing the profitability of pairs-based trading strategies that look for divergence in the prices of a pair of similar stocks. The strategy then profits from the correction of the divergence. In contrast, our strategy identifies stocks that temporarily move together and profits from their eventual divergence."* (เชิงอรรถ 25)
- ใช้ **การทดลองธรรมชาติ** (เหตุการณ์อื้อฉาวปี 2003) แก้ปัญหาว่าผู้จัดการกองทุนเลือกถือหุ้นที่คล้ายกันเอง ผู้เขียนอ้างว่าเป็นงานแรกที่ทำเรื่องนี้ (บทนำ)
- ใช้เฉพาะ **ส่วนผิดปกติ** ของการถือร่วม (FCAPO\*) ในการสร้างสัญญาณ ซึ่งให้ผลดีกว่าใช้ FCAP* ตรงๆ (76 เทียบกับ 48 basis points, เชิงอรรถ 29)
- ใช้ **ความไม่สมมาตรระหว่างการขายบังคับกับการซื้อบังคับ** เป็นสมมติฐานล่วงหน้า: ผู้เขียนคาดว่าฝั่ง long จะให้ผลมากกว่า และพบเช่นนั้น

## ไอเดียต่อยอด

ไอเดียที่งานนี้จุดประกาย เขียนแบบเปิดรับและยังไม่ได้ทดสอบ แบบฟอร์มเต็ม (กลไก สิ่งที่ต้องเห็นถ้าจริง การทดสอบเล็กสุด) อยู่ในไฟล์ของแต่ละไอเดีย ดูทั้งหมดที่[สมุดไอเดีย](../../ideas.md)

- [I-001](../../ideas/I-001.md) คู่จาก 13F เทรดแบบกลับตัวข้ามหุ้น · ข้อขัดแย้งเป็นการทดสอบ, กลับทิศ · สถานะ: เปิด
- [I-003](../../ideas/I-003.md) ให้ประเภทของเส้นเชื่อมกำหนดทิศการเทรดรายคู่ · รวมสองงาน, ข้อมูลเดิม กลไกใหม่ · สถานะ: เปิด
- [I-005](../../ideas/I-005.md) หุ้นที่เพิ่งย้ายกลุ่มเพื่อนบ้านใน 13F เป็นสัญญาณ flow · สิ่งที่ผู้เขียนวัดแต่ไม่ได้ใช้, ใครถูกบังคับ ใครรู้ช้า · สถานะ: เปิด
- [I-011](../../ideas/I-011.md) เงินกองทุนลดหย่อนภาษีปลายปีของไทย: หุ้นที่กองทุนกลุ่มนี้ถือร่วมกันขึ้นด้วยกันในธันวาคมแล้วกลับในต้นปี · กลไกเดิม ข้อมูลใหม่, ใครถูกบังคับ ใครรู้ช้า, เปลี่ยนกรอบเวลา · สถานะ: เปิด
- [I-012](../../ideas/I-012.md) มุมที่ไม่ไปด้วยกัน: หุ้นที่ขยับสวนกลุ่มที่เชื่อมด้วยเจ้าของร่วม ไปต่อแทนที่จะกลับ · กลับทิศ, ดูเฉพาะจุดที่ไม่เห็นด้วยกับวิธีเดิม · สถานะ: เปิด
- [I-013](../../ideas/I-013.md) Holdings รายวันของ ETF เชิงรุก: แยกการขายตามการไถ่ถอนออกจากการขายที่ผู้จัดการเลือกเอง · กลไกเดิม ข้อมูลใหม่, เปลี่ยนกรอบเวลา, ใครถูกบังคับ ใครรู้ช้า · สถานะ: เปิด
- [I-014](../../ideas/I-014.md) ผู้จัดการดาวเด่นลาออก: แรงขายที่รู้ล่วงหน้าในหุ้นที่กองทุนถือกระจุก · ข้อจำกัดเป็นไอเดีย, ใครถูกบังคับ ใครรู้ช้า · สถานะ: เปิด
- [I-045](../../ideas/I-045.md) ความเห็นต่างของผู้จัดการเป็นตัวจับเวลาให้ cross-stock reversal · รวมสองงาน, สิ่งที่ผู้เขียนวัดแต่ไม่ได้ใช้ · สถานะ: เปิด
- [I-073](../../ideas/I-073.md) อย่าให้ factor กินแหล่งกำไร: กราฟแบบไหนควรอยู่ใน loading ระหว่างกราฟราคา กราฟการถือร่วม และกราฟนักวิเคราะห์ร่วม · กลไกเดิม ข้อมูลใหม่, ข้อขัดแย้งเป็นการทดสอบ, รวมสองงาน · สถานะ: เปิด
- [I-078](../../ideas/I-078.md) wallet เป็นตะกร้า: เหรียญที่มีเจ้าของกลุ่มเดียวกันถูกขายพร้อมกันในวันที่มีการบังคับปิดสถานะ แล้วส่วนที่ขยับเกินกลับ · กลไกเดิม ข้อมูลใหม่, ใครถูกบังคับ ใครรู้ช้า · สถานะ: เปิด

## ผลและข้อจำกัด
ตัวเลขทั้งหมดผู้เขียนรายงานเอง จากฉบับตีพิมพ์:

**การเคลื่อนไหวร่วม (Table II):**
- FCAP* อย่างเดียว: สัมประสิทธิ์ 0.00395 (t = 13.43) ค่าที่ fitted อยู่ระหว่าง −0.0007 ถึง 0.0124 รอบค่าเฉลี่ย abnormal correlation 0.0053 (Section III.A) ถ้าทำนาย correlation ของผลตอบแทนดิบแทน residual สัมประสิทธิ์เป็น 0.02118 (เชิงอรรถ 17)
- ใส่ตัวควบคุมครบ (specification 4): FCAP* 0.00184 (t = 9.85)
- **เทียบกับการวิเคราะห์ร่วม:** ใน specification (2) จำนวนนักวิเคราะห์ร่วม A* มีสัมประสิทธิ์ 0.01437 (t = 11.92) เทียบกับ FCAP* 0.00256 (t = 11.61) ทั้งสองตัวแปร normalize ให้ส่วนเบี่ยงเบนมาตรฐานเท่ากัน ต่อหนึ่งส่วนเบี่ยงเบนมาตรฐาน การวิเคราะห์ร่วมจึงทำนาย abnormal correlation ได้มากกว่าการถือร่วมราวห้าเท่าในตารางนี้ ผู้เขียนตีความว่า *"consistent with analysts choosing to cover stocks that are similar"* (Section III.A)
- ผลแรงขึ้นตามเวลา: FCAP* (specification 4) 0.00087 ในทศวรรษ 1980, 0.00197 ใน 1990s, 0.00281 ใน 2000s (Table II Panel B) trend เป็นบวกมีนัยสำคัญ (t = 3.61, Panel C)
- R² เฉลี่ยต่ำกว่า 2% ผู้เขียนเตือนว่า realized correlation มีสัญญาณรบกวนสูง ส่วนเบี่ยงเบนมาตรฐานราว 0.25 (เชิงอรรถ 20) และทดสอบเฉพาะ in-sample เท่านั้น (เชิงอรรถ 21)

**การทดลองธรรมชาติ (Table III):** FCAP* ที่ทำนายด้วย RATIO มีสัมประสิทธิ์ 0.04204 (t = 5.39) เมื่อไม่มีตัวควบคุม และ 0.02874 (t = 2.03) เมื่อมีตัวควบคุมครบ ใช้ dummy RATIO > มัธยฐานได้ใกล้เคียงกัน (0.04107, t = 5.98 ถึง 0.02826, t = 2.15) ส่วน OLS ในช่วงเดียวกันอ่อนกว่ามาก (0.00181, t = 4.43 ถึง 0.00041, t = 0.83) ผู้เขียนสรุปว่า *"the mutual fund scandal generates exogenous variation in common ownership that causes abnormal return correlation in the following month"* (Section III.B) หมายเหตุ: ข้อความในเนื้อหาระบุช่วง OLS เป็น "December 2003 to December 2006" แต่คำบรรยาย Table III เขียน "January 2004 to December 2006" ยังไม่ได้ตรวจว่าช่วงไหนถูก

**flow และ float (Table IV):** FCAP* × PFLOW เป็นบวกมีนัยสำคัญทุก specification (0.00407, t = 8.18 ถึง 0.00248, t = 6.90) triple interaction FCAP* × PFLOAT* × PFLOW เป็นลบ มีนัยสำคัญ 3 จาก 4 specification ผลจึงแรงที่สุดเมื่อกองทุนร่วมเจอ flow รุนแรงในคู่หุ้น float ต่ำ fitted values กว้างขึ้นเป็น −0.0462 ถึง 0.0291 (Section III.C) Internet Appendix รายงานว่าการเคลื่อนไหวร่วมส่วนใหญ่ที่ผูกกับ connectedness มาจาก covariance ระหว่าง cash-flow news กับ discount-rate news (Section III.C, ยังไม่ได้อ่านตารางใน appendix)

**กลยุทธ์ cross-stock reversal (Table V, VI, Figure 1):**
- CS (LL–HH): alpha 5 ปัจจัย **0.76% ต่อเดือน (t = 4.96)** ผู้เขียนแปลงเป็น *"more than 9% per year"* (บทนำและ Section IV) มากกว่า 71% ของ alpha มาจากฝั่ง long (Section III.D) ช่อง LL มี alpha 0.55% (t = 4.58) ช่อง HH −0.22% (t = −2.40) (Table V)
- ไม่ใส่ STR: 0.78% (t = 5.10) ใช้ FCAP* แทน FCAPO*: 0.48% (t = 2.76) ระยะสร้างสัญญาณ 1 เดือน: 0.45% (t = 3.77) 12 เดือน: 0.32% (t = 1.56) (เชิงอรรถ 29, Internet Appendix Table AVII)
- **connected return อย่างเดียว** (long connected ต่ำ short connected สูง เฉลี่ยข้าม 5 กลุ่มของผลตอบแทนตัวเอง): 0.36% ต่อเดือน (t = 4.13) แบบ FCAP* 0.30% (t = 2.72) (Table V คอลัมน์ Avg L–H, เชิงอรรถ 30)
- Figure 1: ผลสะสมคงอยู่ราว **หกเดือน** ผู้เขียนเขียนว่า *"compared to the standard short-term reversal effect, the misvaluation is larger and takes more time to revert"* (Section III.D)
- Loading ของ CS (Table VI คอลัมน์ 1): RMRF −0.06, SMB −0.28 (t = −5.73), HML −0.15 (t = −2.77), **UMD −0.86 (t = −23.40)**, STR 0.03 (t = 0.70) R² 67% กลยุทธ์จึงสวนทาง momentum อย่างแรง ผลตอบแทนดิบก่อนปรับปัจจัยไม่ได้แสดงในเนื้อหาหลัก
- Pástor–Stambaugh liquidity loading 0.0433 (t = 1.73) trend ไม่มีนัยสำคัญ ผลแรงที่สุดในไตรมาสที่ 4 แต่ทุกไตรมาสยังมีนัยสำคัญ (Table VI, Section III.D)

**Hedge fund (Table VII, Figure 2):**
- HF ทั้งหมด: loading บน CS −0.049 (t = −1.13) เมื่อคุม 5 ปัจจัย, −0.131 (t = −5.38) เมื่อคุม 8 ปัจจัย Fung–Hsieh
- **HF long-short:** −0.099 (t = −2.88) และ −0.225 (t = −9.25) interaction กับ ΔVIX −0.014 (t = −3.29) และ −0.012 (t = −2.49) คือยิ่งติดลบในช่วงที่ VIX เพิ่ม
- กองทุนรวมเชิงรุกถ่วงมูลค่า: −0.023 (t = −1.78) ติดลบน้อยกว่า hedge fund
- ข้อความของผู้เขียน: *"these results are consistent with hedge funds exacerbating rather than mitigating the price pressure patterns documented in this paper"* และตีความ Figure 2 ว่า *"hedge funds follow a momentum strategy that effectively front-runs mutual fund flows, but the typical hedge fund is unable to exit its positions in time and therefore exacerbates the price dislocation it helps initiate"* (Section III.E) ผู้เขียนเตือนเองว่าไม่เห็น holdings ของ hedge fund จึงเป็นการอนุมานจาก loading

**ข้อจำกัดและสิ่งที่ยังไม่ได้ตรวจ:**
- **ยังไม่ได้ตรวจเรื่องต้นทุน** ผู้เขียนไม่ได้หักต้นทุนและบอกตรงๆ: *"we do not analyse whether our trading strategy is costly to implement. Though the strategy is restricted to big stocks and the predictability persists for six months, we grant that the relatively high turnover of the strategy will make the performance after transaction costs less attractive."* (เชิงอรรถ 4) ไม่มีตัวเลข turnover
- **ยังไม่ได้ตรวจเรื่องข้อมูลรั่วจากอนาคต** สมการ 6 ใช้ FCAP\*\* ณ t−1 แต่งานไม่ได้บอกว่าเลื่อนข้อมูลการถือครองตามวันที่กองทุนเปิดเผยจริงหรือไม่ (holdings ณ สิ้นไตรมาสเปิดเผยหลังจากนั้นหลายสัปดาห์) และการ orthogonalize FCAP* กับตัวควบคุมทำ "each period" ใน cross section ซึ่งไม่น่าจะใช้ข้อมูลอนาคต แต่ยังไม่ได้ยืนยัน
- **alpha เทียบกับโมเดลที่มี UMD** loading −0.86 บน UMD แปลว่าในช่วงที่ momentum ทำงานดี ผลตอบแทนดิบของกลยุทธ์อาจต่ำกว่า alpha มาก ยังไม่ได้ตรวจผลตอบแทนดิบ
- ตัวอย่างจบปี 2008 ยังไม่ได้ตรวจเรื่องผลหลังปี 2008 และหลังตีพิมพ์
- พอร์ตถ่วงเท่ากันภายในหุ้นใหญ่ ไม่มีผลแบบถ่วงตามมูลค่าตลาด
- ผล return decomposition ขึ้นกับการระบุ VAR ให้ถูกต้อง ผู้เขียนเตือนเอง (เชิงอรรถ 23)

## สายที่มา
- **ต่อยอดจาก:** Barberis and Shleifer (2003) และ Barberis, Shleifer and Wurgler (2005) เรื่อง comovement จากสถาบัน, Coval and Stafford (2007) เรื่อง fire sale จาก flow ของกองทุน, Vayanos and Woolley (2013) ที่ให้ทฤษฎีว่า flow สร้าง comovement และ lead-lag, Bekaert, Harvey and Ng (2005) นิยาม contagion เป็น excess correlation, Chen, Chen and Li (2012) เรื่อง pairwise correlation, Greenwood and Thesmar (2011) เรื่อง fragility และ Lou (2012) เรื่อง flow-driven demand (Section I) งานร่วมสมัยที่ใกล้ที่สุดคือ Sun (2007) ที่จัดกลุ่มกองทุนด้วย clustering (เชิงอรรถ 9)
- **ผู้ที่นำวิธีไปใช้ต่อ ตามที่ผู้เขียนเล่า:** Jotikasthira, Lundblad and Ramadorai (2012) ในตลาดเกิดใหม่ และ Bartram, Griffin and Ng (2012) ใช้ข้อมูลการถือครองระหว่างประเทศ (Section I) งานคู่ของ Polk คือ Lou and Polk (2013) "Comomentum" ใช้ abnormal correlation วัดกิจกรรม arbitrage (เชิงอรรถ 10)
- **การ์ดที่เกี่ยวข้อง:**
  - [Ali & Hirshleifer "Shared Analyst Coverage"](2020-ali-shared-analyst-coverage.md) อ้างงานนี้เป็นคู่ตรงข้าม: ตัวเชื่อมแบบการถือร่วมพาไปสู่ reversal ส่วนตัวเชื่อมแบบนักวิเคราะห์พาไปสู่ momentum การ์ดนี้ยืนยันฝั่งของ Anton–Polk แล้ว (ดูหัวข้อถัดไป)
  - [Cohen & Frazzini "Economic Links"](2008-cohen-economic-links.md) เป็นตัวอย่างของตัวเชื่อมทางเศรษฐกิจที่ให้ผลแบบตามทิศ ตรงข้ามกับตัวเชื่อมแบบ flow ในงานนี้
  - [Gabaix et al. "Asset Embeddings"](2025-gabaix-asset-embeddings.md) ใช้วัตถุดิบเดียวกัน (การถือครองของนักลงทุน) แต่บีบอัดเป็นเวกเตอร์ด้วย Word2Vec, BERT หรือ PCA แทนการนับมูลค่าที่ถือร่วมรายคู่ งาน embeddings ไม่ได้ทดสอบว่าความใกล้นั้นพาไปสู่ reversal หรือ continuation
  - [Huang et al. "LLM-Augmented Semantic Networks"](2026-huang-llm-semantic-networks.md) สร้างเครือข่ายจากข้อความ 10-K แล้วใช้ LLM กรองเส้นปลอม แนวคิดตรงกับ FCAPO\* ที่ตัดส่วนของการถือร่วมที่อธิบายได้ด้วยความคล้ายทางพื้นฐานออก แต่ทำต่างวัตถุดิบกัน
  - [Da & Shive "ETF and asset return correlations"](2017-da-etf-comovement.md) อ้างงานนี้ และศึกษากลไกเดียวกันในฝั่ง ETF
- OpenAlex แสดงว่าถูกอ้างถึง 447 ครั้ง ณ วันที่ทำการ์ด

### ยืนยันข้ออ้างของ Ali & Hirshleifer
ฉบับ working paper มีนาคม 2019 ของ Ali & Hirshleifer (Section 1 หน้า 9–10) เขียนว่า *"Using shared mutual fund ownership as a proxy for stock linkage, Anton and Polk (2014) use the return of connected stocks as a measure of price impact from mutual fund trading. They find that return on a connected-stock portfolio negatively forecasts future returns even after controlling for the short-term reversal effect. Our results are that past return on a portfolio of stocks connected through common analyst coverage positively forecasts future returns."*

ฝั่ง Anton–Polk **ตรงกับฉบับเต็ม**: connected return ย้อนหลัง 3 เดือนทำนายผลตอบแทนกลับทิศ ทั้งเมื่อใช้เดี่ยวๆ (Avg L–H 0.36%, t = 4.13) และเมื่อรวมกับผลตอบแทนของหุ้นเอง (CS 0.76%, t = 4.96) และ alpha วัดหลังคุม STR แล้ว (Table V) แต่มีรายละเอียดสี่ข้อที่ประโยคของ Ali & Hirshleifer ไม่ได้บอก:
1. **ระยะเวลาต่างกัน** Anton–Polk สร้างสัญญาณจาก 3 เดือน ข้าม 1 เดือน ถือ 5 เดือน ส่วน Ali & Hirshleifer ใช้ผลตอบแทนเดือนเดียว ถือหนึ่งเดือน ทั้งสองงานจึงไม่ได้ทดสอบในกรอบเวลาเดียวกัน
2. **ตัวเชื่อมของ Anton–Polk ถูกทำให้ตั้งฉากกับการวิเคราะห์ร่วมแล้ว** FCAPO\* คือส่วนของการถือร่วมที่เหลือหลังคุม A* และตัวควบคุมอื่น ข้อสรุป "holdings → reversal, analyst → momentum" จึงอ่านได้ว่าเป็นส่วนที่ไม่ซ้อนกันของสองตัวเชื่อม
3. **Anton–Polk ไม่ได้ทดสอบความสามารถทำนายผลตอบแทนของตัวเชื่อมแบบนักวิเคราะห์** ใช้ A* เป็นเพียงตัวควบคุมของ correlation ในเดือนเดียวกัน ซึ่งพบว่าทำนาย correlation ได้แรงกว่า FCAP* (Table II)
4. กลยุทธ์ CS มี loading UMD −0.86 ซึ่งสอดคล้องกับการที่ CS สวนทาง continuation

## แปลงเป็นการเทรดได้ไหม
- **เป็นสัญญาณ cross-sectional ได้โดยตรง** ตัวแปรคือ (ผลตอบแทนหุ้นเอง 3 เดือน, connected return 3 เดือน) long หุ้นที่ลงพร้อมกลุ่มที่ถือร่วม short หุ้นที่ขึ้นพร้อมกลุ่ม กลไกดึงราคากลับคือ price pressure จากการขายบังคับของกองทุนรวมที่จางลงในราวหกเดือน
- **เป็นตัวกรองสำหรับ pairs trading ที่เลือกคู่จาก holdings** ถ้าเลือกคู่หุ้นจากความใกล้ของการถือครอง (เช่น embeddings หรือ co-holding แบบ Strategy 3 ของคอร์ส) งานนี้ชี้ว่า correlation ส่วนหนึ่งของคู่เหล่านี้มาจาก flow และ *"must eventually revert"* (เชิงอรรถ 4) คือการเคลื่อนไหวร่วมเองเป็นของชั่วคราว ผลที่ได้จึงอาจตรงข้ามกับสมมติฐานของ pairs trading ที่รอให้คู่กลับมาเคลื่อนไหวด้วยกัน ยังไม่ได้ทดสอบว่าข้อนี้กระทบ Strategy 3 จริงหรือไม่
- **ใช้แยกประเภทของการเคลื่อนไหว** เมื่อหุ้นตัวหนึ่งลงพร้อมกลุ่มที่ถือร่วม (ไม่ใช่กลุ่มอุตสาหกรรม) ให้มองว่าเป็น flow มากกว่าข่าว ส่วนถ้าลงพร้อมกลุ่มที่นักวิเคราะห์วิเคราะห์ร่วม งานของ Ali & Hirshleifer ชี้ไปทาง continuation การมีตัวเชื่อมสองแบบที่ทำนายคนละทิศเป็นวัตถุดิบสำหรับ spread แบบ "ข่าวหรือ flow" ซึ่งยังไม่มีงานใดในการ์ดที่ทดสอบสองแบบพร้อมกัน
- **ข้อควรระวังด้านความเสี่ยง:** loading UMD −0.86 แปลว่าพอร์ตนี้ขาดทุนแรงในช่วงที่ momentum ทำงาน และ hedge fund long-short อยู่ฝั่งตรงข้ามโดยเฉพาะตอน VIX ขึ้น (Table VI, VII)

## ช่องว่างสำหรับรายย่อย
- **13F จาก SEC EDGAR แทน CDA/Spectrum:** 13F ฟรี แต่ (จากความจำ ยังไม่ได้ตรวจในรอบนี้) รายงานในระดับบริษัทจัดการ (manager) ไม่ใช่รายกองทุน, ครอบคลุมเฉพาะผู้จัดการที่มีหลักทรัพย์ตาม 13(f) ตั้งแต่ $100 ล้านขึ้นไป, เฉพาะสถานะ long และรวมผู้ลงทุนทุกประเภท (index fund, pension, hedge fund) ไม่ได้แยก active mutual fund ออกมา FCAP จาก 13F จึงวัดสิ่งที่กว้างกว่าในงานนี้ และจะปนการถือของ index fund ที่ผู้เขียนตั้งใจตัดออก แนวทางที่ทำได้คือกรองผู้ยื่นที่ turnover สูงหรือ active share สูงเอง หรือตัดผู้จัดการ index ขนาดใหญ่ออก งานนี้ไม่ได้ทดสอบกับ 13F ผลจึงยังไม่รู้
- **ข้อมูลรายกองทุนที่ฟรี:** (จากความจำ ยังไม่ได้ตรวจ) ตั้งแต่ราวปี 2019 กองทุนรวมสหรัฐฯ ยื่น Form N-PORT รายเดือน และ SEC เปิดเผยข้อมูลของเดือนสุดท้ายของแต่ละไตรมาสหลังจากนั้นราว 60 วัน ถ้าใช้ได้จะใกล้กับข้อมูลระดับกองทุนของงานนี้มากกว่า 13F และมีข้อมูล flow ของกองทุนด้วย SEC ตอบ 403 จากสภาพแวดล้อมนี้ จึงยังไม่ได้ตรวจ
- **ความช้าของข้อมูลรายไตรมาส:** 13F ยื่นได้ภายใน 45 วันหลังสิ้นไตรมาส (จากความจำ ยังไม่ได้ตรวจ) แต่ข้อดีของงานนี้คือ **น้ำหนักการเชื่อมเปลี่ยนช้า** สัญญาณที่เปลี่ยนเร็วคือผลตอบแทน 3 เดือนซึ่งคำนวณได้ทันทีจากราคา การใช้ holdings ที่ช้า 1–2 ไตรมาสจึงอาจเสียไม่มาก แต่ต้องทดสอบเอง และต้องเลื่อนวันที่ของ holdings ตามวันยื่นจริงเพื่อกันข้อมูลรั่วจากอนาคต ซึ่งงานไม่ได้บอกว่าทำ
- **ความถี่การเทรดเทียบกับค่าธรรมเนียม:** กลยุทธ์ปรับพอร์ตรายเดือน แต่ละก้อนถือ 5 เดือนแบบ overlapping จึงเปลี่ยนพอร์ตราวหนึ่งในห้าต่อเดือน ผลกระจายอยู่ในหุ้นใหญ่ alpha 76 basis points ต่อเดือนถ้าเทียบกับค่าธรรมเนียมรายย่อยในหุ้นใหญ่สหรัฐฯ ดูมีที่ว่าง แต่ผู้เขียนไม่รายงาน turnover และไม่หักต้นทุน **ยังไม่ได้ตรวจเรื่องต้นทุน** และฝั่ง short (ช่อง HH) ให้ alpha เพียงราว 29% ของทั้งหมด รายย่อยที่ short ยากอาจใช้เฉพาะฝั่ง long (alpha ช่อง LL 0.55% t = 4.58) คู่กับการ hedge ด้วยดัชนี ซึ่งยังต้องจัดการ loading ติดลบบน UMD
- **สิ่งที่ผู้เขียนเปิดไว้ให้ทำต่อ:** การพยากรณ์ covariance แบบ out-of-sample ด้วย FCAP (เชิงอรรถ 21) และคำถามว่า hedge fund front-run flow ของกองทุนรวมได้คุ้มหรือไม่ (Section III.E)
- **ทดสอบคู่กับตัวเชื่อมแบบนักวิเคราะห์:** ทำ connected return สองชุด (จากการถือร่วม และจากการวิเคราะห์ร่วมหรือข้อความ 10-K) แล้วดูว่าเมื่อสองชุดชี้คนละทาง สัญญาณไหนชนะ ยังไม่พบงานที่ทำในการ์ดชุดนี้
