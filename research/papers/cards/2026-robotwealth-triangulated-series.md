---
type: paper
kind: practitioner
check: full
questions: [Q3, Q2, Q1]
markets: [us-equity]
mechanisms: []
carded: 2026-12-09
summary: >-
  ซีรีส์หกตอนที่เป็นต้นทางของกลยุทธ์ triangulated stat arb ไล่จากแนวคิด stat arb การเลือกคู่
  การยุบ spread หลายคู่เป็นสัญญาณรายหุ้น (flattening) ถึงตัวกรอง consistency และประกาศงบ
  ใช้หุ้นสหรัฐฯ หลายพันตัว กราฟช่วงราว 2020–2026 ตามที่ผู้เขียนรายงาน การเลือกคู่คือ 80-90%
  ของผลลัพธ์ การเทรดพอร์ตหุ้นรายตัวเพิ่มผลรองลงมา ตัวเลขส่วนใหญ่มาจากกราฟที่ไม่หักต้นทุน
---
# Statistical Arbitrage for Independent Traders (ซีรีส์หกตอนเรื่อง Triangulated Stat Arb)

- **ผู้เขียน:** Kris Longmore (Robot Wealth) ตอนที่ 6 กล่าวถึง Euan ว่าเทรดจริงร่วมกัน
- **ปีและที่เผยแพร่:** มกราคม ถึง พฤษภาคม 2026 · บล็อก Edge Alchemy ของ Robot Wealth (Substack) ทุกตอนขึ้นต้นด้วย "Part N of 6: Statistical Arbitrage for Independent Traders"
- **ลิงก์ (ตามลำดับตอน):**
  1. A Tale of Two Prices (23 ม.ค. 2026) https://edgealchemy.robotwealth.com/p/a-tale-of-two-prices
  2. Moneyball: Finding Undervalued Pairs Using Unconventional Metrics (24 ม.ค. 2026) https://edgealchemy.robotwealth.com/p/moneyball
  3. The Winter of our Pairs Trading Discontent (26 ม.ค. 2026) https://edgealchemy.robotwealth.com/p/the-winter-of-our-pairs-trading-discontent
  4. The Metamorphosis: From Pairs to Portfolio (2 ก.พ. 2026) https://edgealchemy.robotwealth.com/p/the-metamorphosis
  5. Treasure Island (9 ก.พ. 2026) https://edgealchemy.robotwealth.com/p/treasure-island
  6. Mise en Place: Stat arb prep matters as much as the recipe (6 พ.ค. 2026) https://edgealchemy.robotwealth.com/p/mise-en-place
- **ประเภท:** บทความสายปฏิบัติ
- **ตอบคำถามใน watchlist:** Q3 (spread ที่ชนะค่าธรรมเนียมของรายย่อย), Q2 (flow หรือพื้นฐาน: ตอนที่ 1, 5, 6), Q1 (แหล่งคู่: ตอนที่ 2 และ 6 เลือกคู่จากพฤติกรรมราคาบวกเงื่อนไขอุตสาหกรรม ไม่ใช่ข้อมูลที่ไม่ใช่ราคา แต่เป็นจุดเทียบกับ Strategy 3 ของคอร์ส)
- **สถานะการตรวจ:** อ่านฉบับเต็มแล้ว ครบทั้งหกตอน ทุกตอนเปิดให้อ่านทุกคน ทั้งใน HTML ของหน้าเว็บและใน API ของ Substack ตั้งค่า `"audience":"everyone"` จำนวนคำที่ดึงได้ใกล้เคียง wordcount ใน metadata ทุกตอน (1,587/1,602; 1,231/1,234; 1,488/1,490; 1,558/1,564; 2,005/2,011; 2,485/2,520 ส่วนต่างคือคำในรูปและสมการ) ไม่พบส่วนที่ถูก paywall ตัด

  | ตอน | สถานะ |
  |---|---|
  | 1 A Tale of Two Prices | อ่านฉบับเต็มแล้ว (public) |
  | 2 Moneyball | อ่านฉบับเต็มแล้ว (public) |
  | 3 The Winter of our Pairs Trading Discontent | อ่านฉบับเต็มแล้ว (public) |
  | 4 The Metamorphosis | อ่านฉบับเต็มแล้ว (public) |
  | 5 Treasure Island | อ่านฉบับเต็มแล้ว (public) รวมสมการ LaTeX หนึ่งชุด |
  | 6 Mise en Place | อ่านฉบับเต็มแล้ว (public) |

  ตัวเลขผลลัพธ์ส่วนใหญ่ของซีรีส์อยู่ในรูปกราฟ ไม่อยู่ในข้อความ การ์ดนี้เปิดดูกราฟหลักหกรูป (ตอน 5 ย่อหน้า 79 และ 50, ตอน 6 ย่อหน้า 26, 49, 62, 64) ค่าที่อ่านจากกราฟระบุว่า "อ่านจากกราฟโดยประมาณ" ส่วนกราฟอื่นยังไม่ได้เปิดดู ไฟล์ที่ดึงมาเก็บไว้ที่ `/tmp/claude-0/s/503049273399/scratchpad/deep/rw-series/` (ไฟล์ `.json` จาก API, `.html`, `.txt` ที่แบ่งย่อหน้าแล้ว และรูปในโฟลเดอร์ `img/`)
- **วันที่ทำการ์ด:** 2026-12-09

เลขย่อหน้าในการ์ดนี้นับตามไฟล์ `.txt` ที่ดึง: บรรทัด "Part N of 6..." เป็นย่อหน้า 1 และนับรวมบรรทัด "Previously", ลิงก์ตอนก่อนหน้า, บรรทัด "Thanks for reading..." และรูป

## ทำอะไร
ซีรีส์นี้คือ **ต้นทาง** ของกลยุทธ์ triangulated stat arb ที่โพสต์ "The Wisdom of Very Small Crowds" อ้างว่า Quantitativo นำไปสร้างใหม่ ผู้เขียนเดินจากแนวคิดพื้นฐานของ stat arb (ตอน 1) ไปสู่การเลือกคู่ (ตอน 2) ข้อจำกัดของ pairs trading สำหรับรายย่อย (ตอน 3) การยุบ spread หลายคู่เป็นสัญญาณรายหุ้น หรือ "flattening" (ตอน 4) การวัดความเห็นตรงกันด้วย consistency และการแยกการเบี่ยงจาก flow ออกจากการเบี่ยงจากข่าว (ตอน 5) และสรุปเวอร์ชันที่ใช้เทรดจริง (ตอน 6)

ข้อค้นพบหลักตามที่ผู้เขียนรายงาน คือการเลือกคู่สำคัญที่สุด ตอน 6 ย่อหน้า 66: *"It's 80-90% of the game"* การเปลี่ยนจากเทรดคู่เป็นเทรดพอร์ตหุ้นรายตัวให้ผลเพิ่มมากเป็นอันดับสอง และตัวกรอง depth/consistency กับตัวกรองประกาศงบเพิ่มได้น้อยลงตามลำดับ ตอน 6 ย่อหน้า 77: *"The hierarchy is one of diminishing returns."*

## ทำที่ไหน
- **ตลาด:** หุ้นสหรัฐฯ ตัวอย่างในตอน 4–5 ใช้หุ้นพลังงาน 6 ตัว (XOM, SLB, CVX, OXY, EOG, COP) และ 8 spread (ตอน 4 ย่อหน้า 10, 13)
- **ขนาด universe:** เวอร์ชันที่ใช้จริงสร้างจักรวาลคู่รายเดือน "from a few thousand candidate stocks" ผ่าน "hundreds of thousands of candidate pairs" (ตอน 6 ย่อหน้า 69) กราฟเปรียบเทียบใช้ "top 50 pairs" แบบ rolling (ตอน 5 ย่อหน้า 78, ตอน 6 ย่อหน้า 48)
- **ช่วงเวลาในกราฟ:** ราวเมษายน 2020 ถึงต้นปี 2026 (ตอน 5) และถึงราวพฤษภาคม 2026 (ตอน 6) อ่านจากแกนเวลาของกราฟ ข้อความไม่ได้ระบุช่วง backtest
- **ข้อมูล:** ราคาปิดรายวัน ข้อมูลประกาศงบพร้อมค่า surprise ข้อมูล volume และ (ในเวอร์ชันที่ให้บริการสมาชิก) "end-of-day and hourly intraday spreads data" ผ่าน API (ตอน 6 ย่อหน้า 68) ข้อมูลและ pipeline ให้บริการแก่สมาชิก RW Pro แบบเสียเงิน ผู้เขียนบอกว่าต้นทุนข้อมูลและการคำนวณ "would cost more than a year's RW Pro subscription" (ตอน 6 ย่อหน้า 69) ซีรีส์ไม่ได้บอกชื่อผู้ให้บริการข้อมูล
- **เทรดจริง:** ตอน 6 (พฤษภาคม 2026) ย่อหน้า 14: *"Euan and I have been trading this live for a couple of months now."*

## ทำอย่างไร

### ตอน 1 — A Tale of Two Prices (แนวคิดและกลไก)
- stat arb คือเดิมพันว่าสองสิ่งที่เคยเดินด้วยกันจะกลับมาใกล้กันหลังแยกออก คำว่า "statistical" มาจากการที่ไม่มีอะไรรับประกันการกลับมา ย่อหน้า 35: *"It's because there's no guarantee the spread converges."*
- **กลไกการเบี่ยง (ย่อหน้า 54–56):** *"Most of the time, when one leg of a pair gets pushed out of line, it's because of some temporary imbalance in supply and demand. Someone needed to buy or sell for reasons that have nothing to do with the fundamental value of the asset."* ตัวอย่างคือ index rebalancing, hedging, ความต้องการสภาพคล่อง และกองทุนที่ถูกไถ่ถอน ผู้เขียนเรียกว่า "forced flows" หรือ "price-insensitive" participants
- **กลไกการกลับ (ย่อหน้า 59):** ถ้าสองหุ้นมีความเสี่ยงคล้ายกัน และตัวหนึ่งถูกดันออกไปโดยคนที่ต้องซื้อขาย ราคาควรกลับ เพราะ "The mispricing isn't fundamental. It's noise."
- ผู้เขียนเตือนเรื่องการเบี่ยงที่ไม่กลับ (ย่อหน้า 68): *"spreads diverge for fundamental reasons, too ... that sort of divergence doesn't converge."*
- ตอนนี้ไม่มีตัวเลขหรือวิธีทดสอบ เป็นการวางกรอบแนวคิด

### ตอน 2 — Moneyball (การเลือกคู่)
- ผู้เขียนปฏิเสธ cointegration, Kalman filter, OU และ hedge ratio ว่าเป็นรายละเอียดรอง (ย่อหน้า 8–11) เหตุผลเชิงปฏิบัติ: ค่า cointegration แบบ rolling ไม่เสถียร (ย่อหน้า 18) และ correlation ในอดีตไม่บอกว่า spread จะกลับในอนาคต (ย่อหน้า 20)
- **ให้วัดสิ่งที่สนใจโดยตรงสองอย่าง (ย่อหน้า 25–31):** (1) ระยะห่าง ("distance") ระหว่างราคาที่ normalise แล้วตลอดช่วง ยิ่งต่ำยิ่งดี (2) ผลตอบแทนจำลองแบบไม่มีต้นทุนจากการเทรด mean reversion บน spread ยิ่งสูงยิ่งดี ใช้ร่วมกันเพื่อตัดคู่ที่ได้กำไรจากการกลับครั้งเดียวแต่ราคาลอยห่าง (ย่อหน้า 34)
- **เงื่อนไขสำคัญคือความคงทน (ย่อหน้า 37):** *"these metrics tend to persist. Pairs that scored well in one period tend to score well in the next period, too. That persistence is the whole basis for using them as selection criteria."* และย่อหน้า 39: *"Never assume persistence… always go look in the data and see if it actually exists."*
- **ขั้นตอน (ย่อหน้า 45–49):** เริ่มจากคู่ที่สมเหตุผลเชิงโครงสร้าง (อุตสาหกรรมเดียวกัน) → กรองคู่ที่อยู่ใกล้กัน → กรองคู่ที่กลับแรง → จัดอันดับด้วยผลรวมของตัววัด → เอา top N
- ตอนนี้ไม่ได้บอกความยาวช่วงข้อมูล น้ำหนักของตัววัด หรือค่า N

### ตอน 3 — The Winter of our Pairs Trading Discontent (ข้อจำกัดของ pairs trading)
- **ทุนไม่พอ:** บัญชี portfolio margin $100k เทรด 10 คู่ได้ราวคู่ละ $10k ขาละ $5k (ย่อหน้า 13) ถ้าลดขนาดลงจะเจอค่า commission ขั้นต่ำ (ย่อหน้า 14) คู่ดี 100 คู่จึงเทรดได้ 10 คู่ ที่เหลือเสียเปล่า (ย่อหน้า 15–17)
- **ทุนถูกใช้ไม่คุ้ม:** ย่อหน้า 20: *"typically, only one of those legs is actually mispriced."* แต่จ่ายค่าเทรดสองขา (ย่อหน้า 29–31)
- **ข้อมูลซ้อนกัน:** คู่ 100 คู่ไม่ได้มีหุ้น 200 ตัว หุ้นตัวหนึ่งอยู่ในหลายคู่ (ย่อหน้า 36–37) ถ้าหุ้น A เป็นขาถูกในห้าคู่ ก็เป็นสัญญาณแรงว่า A ถูก แต่ pairs trading แบบดั้งเดิมรวมข้อมูลนี้ไม่ได้ (ย่อหน้า 38)
- **ทางเลือก (ย่อหน้า 60–62):** *"The alternative is to go broad."* ยุบสัญญาณคู่เป็นสัญญาณรายหุ้น แล้วสร้างพอร์ตที่ exposure ต่อตลาดหักล้างกันในระดับพอร์ต
- ตอน 1 ย่อหน้า 50 สัญญาว่าตอน 3 จะเป็น "a simple implementation" แต่ตอน 3 ที่ออกมาจริงพูดถึงข้อจำกัด ไม่มีโค้ดหรือกติกาเทรด

### ตอน 4 — The Metamorphosis (flattening)
- **ตัวอย่างหุ้นพลังงาน (ย่อหน้า 13–14):** ทุก spread ที่มี XOM ยืดออก ส่วน spread ที่ไม่มี XOM อยู่ใกล้ศูนย์ เครือข่ายจึงชี้ว่า XOM คือตัวที่ราคาผิด
- ผู้เขียนให้เหตุผลว่าการดูว่า "ตัวไหนขยับ" หรือการสร้างโมเดล beta ไม่พอ เพราะ beta ไม่นิ่งและวัดผิดพลาดได้ (ย่อหน้า 17–24) ส่วนเครือข่ายของ spread เป็นข้อมูลที่ "requires little modelling skill to extract, and is relevant right at the time you measure it" (ย่อหน้า 25)
- **วิธี flatten (ย่อหน้า 47–51):** spread XOM-SLB มี z-score +2.3 → XOM ได้ +2.3 SLB ได้ −2.3 *"One spread becomes two votes."* ทำกับทุก spread แล้ว **เฉลี่ย** โหวตของแต่ละหุ้น (ย่อหน้า 54)
- **พอร์ต (ย่อหน้า 57–58):** หุ้นที่สัญญาณลบแรง (ถูกเทียบหลายคู่) เข้าฝั่ง long หุ้นที่สัญญาณบวกแรงเข้าฝั่ง short
- **การคุม exposure (ย่อหน้า 66–67):** ทำให้ net exposure ใกล้ศูนย์ได้ แต่ผู้เขียนเลือก *"I've been letting the portfolio drift net long or net short, depending on the relative magnitude of the signals in the long and short books. This tends to juice returns at the expense of some higher variance."*
- **ทางขยายที่บอกไว้ (ย่อหน้า 68):** ถ่วงน้ำหนักด้วยคุณภาพของ spread ต้นทาง และใช้จำนวนครั้งที่หุ้นปรากฏในเครือข่าย ("more votes lead to more conviction")
- ผู้เขียนเสนอให้มองสัญญาณรวมนี้เป็น factor หนึ่งในพอร์ต long/short หลาย factor ได้ (ย่อหน้า 76)

### ตอน 5 — Treasure Island (triangulation, consistency, และ regression)
- **ที่มาของชื่อ (ย่อหน้า 12–13):** มาจากการหาตำแหน่งด้วย bearing หลายเส้น *"Each spread is a bearing."* ผู้เขียนแยกไว้ในตอน 4 ย่อหน้า 39 ว่าไม่ใช่ triangular arbitrage
- **ผลส่วนใหญ่ได้จาก flattening อย่างเดียว (ย่อหน้า 28–29, 84)**
- **นิยาม consistency (ย่อหน้า 39–44):** *"it's just the absolute value of the mean of the signs."* เอกฉันท์ได้ 1, ห้าในหกได้ 0.67, สี่ในหกได้ 0.33, ครึ่งต่อครึ่งได้ 0 ผู้เขียนเตือนเอง (ย่อหน้า 45): *"a ticker that only appears in two spreads will always get either zero or one. So you need to think about how you handle that."* ใช้ consistency **ถ่วงน้ำหนัก** สัญญาณที่ flatten แล้ว (ย่อหน้า 46) และรายงานว่า (ย่อหน้า 49) *"When I tested this across different universe sizes and time periods, consistency-weighted signals outperformed simple averages."*
- **เหตุผลของ consistency (ย่อหน้า 48):** หุ้นที่สัญญาณเฉลี่ยแรงแต่ consistency ต่ำ มักเป็น "the partner of something that actually moved"
- **flow หรือข่าว (ย่อหน้า 54–66):** z-score แยกสองกรณีไม่ได้ (ย่อหน้า 58) ถ้าเลือกคู่ดี base rate อยู่ข้างเรา เพราะ "Price-insensitive flows happen more frequently than genuine repricings" (ย่อหน้า 59) ตัวช่วยที่เสนอคือ earnings surprise, ข่าวเฉพาะตัว และ volume รอบการเบี่ยง ผู้เขียนบอกว่าผลต่างกันระหว่างฝั่ง long และ short (ย่อหน้า 65)
- **ปัจจัยจาก regression (ย่อหน้า 69–77):** มองแต่ละ z-score เป็นผลต่างของ alpha รายหุ้น สมการในงาน: `z_AB = α_A − α_B`, `z_AC = α_A − α_C`, `z_BC = α_B − α_C` แล้วแก้หา α ทุกตัวพร้อมกันด้วย regression ผู้เขียนเสนอ lasso หรือ ridge เพื่อให้สัญญาณกระจุกในหุ้นน้อยตัว
- **โครงสามชิ้น (ย่อหน้า 85–93):** หาคู่ดี (สำคัญที่สุด), หาขาที่ราคาผิด (triangulation และ consistency), แยก mispricing จาก repricing (volume และข่าว) ผู้เขียนบอกเรื่องชิ้นที่สามว่า *"the juice may not be worth the squeeze. Your mileage may vary."* (ย่อหน้า 90)

### ตอน 6 — Mise en Place (เวอร์ชันที่เทรดจริง)
- ผู้เขียนบอกชัดว่าจะไม่เปิดเผยรายละเอียดการ implement (ย่อหน้า 13): *"The exact filters, scoring weights, and cutoffs are operational/implementation choices ... The implementation details don't belong in public."*
- **การเลือกคู่ในเวอร์ชันจริง (ย่อหน้า 19–24):** ตัววัดที่หนึ่งคือผลตอบแทนแบบไม่มีต้นทุนจากการเทรด mean reversion บน spread ในช่วง lookback ตัววัดที่สองคือ *"how consistently the spread tends to converge after it's diverged"* (ต่างจากตอน 2 ซึ่งตัววัดที่สองคือ distance) และย่อหน้า 24: *"We typically export the top 10% of pairs from this ranking system, provided those pairs make economic sense (broadly exposed to similar risk factors). We do this every month, based on the prior 24 months of history."*
- **ผลตามระดับคุณภาพคู่ (ย่อหน้า 25–34):** แบ่ง top 10% เป็น 5 tier เทรดคู่แบบ equal-weight ก่อนต้นทุน "you couldn't trade this" Sharpe ตามที่ผู้เขียนรายงาน: Tier 1 = 1.6, Tier 2 = 1.3, Tier 3 = 1.4, Tier 4 = 1.1, Tier 5 = 0.42 (ย่อหน้า 29–33)
- **การรวมสัญญาณในเวอร์ชันจริง (ย่อหน้า 44–45):** ไม่ใช่ค่าเฉลี่ยธรรมดา *"Production aggregation is quality-weighted: better pairs contribute more, worse pairs contribute less."* และ *"Production aggregation accounts for both depth (how many pairs is the ticker in?) and consistency (do the pairs agree on direction?), as well as source pair quality."* ผู้เขียนเตือนว่า *"A ticker in three high-quality pairs may give you a stronger signal than a ticker in twenty mediocre ones."*
- **เทรดเฉพาะหาง (ย่อหน้า 47):** *"The signal is most informative in the tails. The middle of the distribution tends to be noise. Trading the extremes, rather than every name in the universe, materially improves the result."*
- **volume ถูกพักไว้ (ย่อหน้า 59):** ผลมีจริงในระดับคู่ แต่เล็กมากเมื่อใส่ในพอร์ต triangulated เพราะงานเลือกคู่ต้นทางจับไว้แล้ว *"If I were just trading pairs, I'd definitely include our volume feature."*
- **ตัวกรองประกาศงบ (ย่อหน้า 60–61):** ถ้ามี earnings surprise ในช่วงที่ใช้คำนวณ z-score และ z-score ยืดไปทางเดียวกับ surprise การกลับใน 3 วันจะน้อยลง และที่ surprise ใหญ่จะเป็นการไปต่อ ("a manifestation of the post-earnings drift effect")
- **ตัวปรับที่สมาชิกเลือกเองได้ (ย่อหน้า 72):** "universe size, weighting scheme, no-trade buffer, signal threshold, leverage, and others" ผู้เขียนบอกว่า *"There's no canonical signal that everyone trades."*

## ต่างจากวิธีทั่วไปตรงไหน
- **เลือกคู่ด้วยพฤติกรรมที่ต้องการโดยตรง** (ผลตอบแทน mean reversion จำลองและความสม่ำเสมอของการกลับ) แทน cointegration test และให้ทดสอบว่าตัววัดนั้นคงทนข้ามช่วงเวลาก่อนใช้ (ตอน 2 ย่อหน้า 37–39)
- **มอง spread เป็นหลักฐาน ไม่ใช่การเทรด** ตอน 5 ย่อหน้า 33: *"Spreads as evidence, not trades."* แล้วเทรดหุ้นรายตัวในพอร์ต long/short
- **ยืมแนวคิดจากการเดินเรือ** (triangulation) และเสนอการแก้ระบบสมการ z = α_i − α_j ด้วย regression แบบมี regularisation เพื่อหาหุ้นที่ราคาผิด (ตอน 5)
- **ยอมให้พอร์ตเอียง net long หรือ net short** ตามขนาดสัญญาณสองฝั่ง แทนการบังคับ dollar neutral (ตอน 4 ย่อหน้า 67)
- **ใช้ข้อมูลประกาศงบเป็นตัวกรองไม่ให้เข้า** แทนการใช้เป็นสัญญาณ (ตอน 6)
- ผู้เขียนเปิดเผยลำดับความสำคัญของแต่ละชิ้นพร้อมกราฟเปรียบเทียบ และบอกตรงๆ ว่าชิ้นไหนไม่ได้ผล (volume) ซึ่งบทความสายปฏิบัติไม่ค่อยทำ

## ไอเดียต่อยอด

ไอเดียที่งานนี้จุดประกาย เขียนแบบเปิดรับและยังไม่ได้ทดสอบ แบบฟอร์มเต็ม (กลไก สิ่งที่ต้องเห็นถ้าจริง การทดสอบเล็กสุด) อยู่ในไฟล์ของแต่ละไอเดีย ดูทั้งหมดที่[สมุดไอเดีย](../../ideas.md)

- [I-003](../../ideas/I-003.md) ให้ประเภทของเส้นเชื่อมกำหนดทิศการเทรดรายคู่ · รวมสองงาน, ข้อมูลเดิม กลไกใหม่ · สถานะ: เปิด
- [I-059](../../ideas/I-059.md) นับหลักฐานแบบวงจรไฟฟ้า: แทน √depth ด้วยความแม่นจาก least squares บนกราฟคู่ (effective resistance) และใช้ส่วนที่สมการอธิบายไม่ได้เป็นตัวเตือน · ข้อจำกัดเป็นไอเดีย, ดูเฉพาะจุดที่ไม่เห็นด้วยกับวิธีเดิม, รวมสองงาน · สถานะ: เปิด
- [I-063](../../ideas/I-063.md) ขาไหนปิดช่องว่าง: ใช้การขยับตามของคู่ในวันแรกเป็นตัวแยก flow ออกจากข่าวแบบทันที · ข้อมูลเดิม กลไกใหม่, ใครถูกบังคับ ใครรู้ช้า, ข้อจำกัดเป็นไอเดีย · สถานะ: เปิด
- [I-064](../../ideas/I-064.md) กลับทิศตัวกรองประกาศงบ: ผลตอบแทนเทียบคู่ในวันประกาศงบ ใช้แทน earnings surprise ของหุ้นไทยที่ไม่มีประมาณการนักวิเคราะห์ · กลับทิศ, กลไกเดิม ข้อมูลใหม่, เปลี่ยนกรอบเวลา · สถานะ: เปิด
- [I-065](../../ideas/I-065.md) แยกโหวตตาม feature ที่ทำให้คู่เชื่อมกัน: แยกการขยับทั้งธีมออกจากการขยับรายตัว · รวมสองงาน, ดูเฉพาะจุดที่ไม่เห็นด้วยกับวิธีเดิม · สถานะ: เปิด
- [I-066](../../ideas/I-066.md) ฝั่ง long กับฝั่ง short กลับไม่เท่ากัน: ปฏิทินแรงซื้อขายบังคับของตลาดไทยบอกฝั่งที่ควรเทรด แล้ว hedge ด้วย SET50 futures · สิ่งที่ผู้เขียนวัดแต่ไม่ได้ใช้, ใครถูกบังคับ ใครรู้ช้า, กลไกเดิม ข้อมูลใหม่ · สถานะ: เปิด

## ผลและข้อจำกัด
**ตัวเลขทั้งหมดเป็นของผู้เขียนรายงานเอง ส่วนใหญ่เป็นกราฟแบบไม่หักต้นทุน:**
- **Sharpe ตาม tier ของคู่ (ตอน 6 ย่อหน้า 29–33, ก่อนต้นทุน, equal-weight, ผู้เขียนบอกว่าเทรดจริงไม่ได้):** 1.6 / 1.3 / 1.4 / 1.1 / 0.42 ผู้เขียนสรุป "About a 4x Sharpe spread between top and bottom" (ย่อหน้า 34) กราฟที่ย่อหน้า 26 (อ่านจากกราฟโดยประมาณ) cumulative log return ปลายช่วง Tier 1 ≈ 0.27, Tier 2 และ 3 ≈ 0.18, Tier 4 ≈ 0.14, Tier 5 ≈ 0.05 ผู้เขียนบอกเองว่า "total returns are low" (ย่อหน้า 34)
- **กราฟเทียบวิธี (ตอน 6 ย่อหน้า 48–49 และ 64, ชื่อกราฟ "Frictionless ... Top 50 Pairs, Indicative implementation, no costs"; อ่านจากกราฟโดยประมาณ ช่วงราว เม.ย. 2020 ถึง พ.ค. 2026):** cumulative return ปลายช่วง Pairs ≈ 0.53, Triangulated ≈ 0.99, Triangulated consistency/depth aware ≈ 1.12, Earnings aware ≈ 1.19 ข้อความในตอน 6 ย่อหน้า 50: *"A portfolio of mispriced legs vastly outperforms trading pairs. Considering consistency and depth squeezes out a bit more."*
- **กราฟเทียบ factor (ตอน 5 ย่อหน้า 78–79, "This isn't a backtest… There are no costs or frictions."; อ่านจากกราฟโดยประมาณ ถึงราว ม.ค. 2026):** Pairs ≈ 0.56, Flattened ≈ 0.96, Consistency-weighted ≈ 1.04, Vol-factor-weighted ≈ 1.15, Regression-factor ≈ 1.14, Ridge-factor ≈ 1.19 เส้น "Vol-factor-weighted" อยู่ในกราฟแต่ไม่มีคำอธิบายในข้อความ ผู้เขียนบอกเอง (ย่อหน้า 80): *"None of these factors is necessarily "better" (at least, we can't really tell from what I've shown you here)."*
- **ประกาศงบ (ตอน 6 ย่อหน้า 62, อ่านจากกราฟโดยประมาณ):** กราฟ "3-day reversion by |surprise| quintile x direction (events within 20 days)" เมื่อ z-score ไปทางเดียวกับ surprise ค่าเฉลี่ยการกลับ 3 วันที่ quintile 5 ≈ −0.10% (n=10,659) และ quintile 4 ≈ −0.07% เมื่อไปทางตรงข้าม ≈ +0.03% ถึง +0.14% ค่าเหล่านี้เป็นหน่วยต่อ 3 วันต่อเหตุการณ์ ไม่ได้บอกว่าหักต้นทุนหรือไม่
- **ไม่มี Sharpe หลังต้นทุนของพอร์ต triangulated ในซีรีส์นี้** ตัวเลข Sharpe ราว 2.7 หลังต้นทุนที่ 80 หุ้น และ Sharpe เทรดจริง "over 3" มาจากโพสต์ภายหลัง ([The Wisdom of Very Small Crowds](2026-robotwealth-small-crowds.md)) ไม่ได้อยู่ในหกตอนนี้

ข้อเตือนที่ผู้เขียนเขียนไว้เอง:
- *"Stat arb is conceptually very simple. But it's not an easy trade to do well"* (ตอน 1 ย่อหน้า 43)
- การรวมสัญญาณแบบเฉลี่ยธรรมดาทำให้คู่แย่หักล้างคู่ดี (ตอน 6 ย่อหน้า 44)
- ความซับซ้อนเพิ่มขึ้นมาก ไม่แนะนำสำหรับทุกคน (ตอน 3 ย่อหน้า 67–69)
- ชิ้นที่สาม (volume/ข่าว) อาจไม่คุ้มแรง (ตอน 5 ย่อหน้า 90) และเพิ่มได้น้อยกว่าที่คาด (ตอน 6 ย่อหน้า 66)

ยังไม่ได้ตรวจ:
- ยังไม่ได้ตรวจเรื่องต้นทุน: กราฟหลักทุกรูปไม่หักต้นทุนตามชื่อกราฟเอง ไม่มีตัวเลข turnover, ค่า commission, spread หรือค่ายืมหุ้นในซีรีส์
- ยังไม่ได้ตรวจเรื่องข้อมูลรั่วจากอนาคตและอคติการอยู่รอด: ตอน 6 ย่อหน้า 36 พูดถึง "handling delistings and acquisitions" ว่าต้องระวัง แต่ไม่ได้บอกว่า universe ในกราฟเป็นแบบ point-in-time หรือไม่ การเลือก top 10% ใช้ข้อมูล 24 เดือนก่อนหน้าและรีเฟรชรายเดือน (ย่อหน้า 24) ซึ่งเป็นแบบ walk-forward ตามคำบรรยาย แต่ยังไม่ได้ตรวจว่ากราฟ tier และกราฟเทียบวิธีสร้างแบบนั้นจริง
- ยังไม่ได้ตรวจเรื่องการรวม earnings filter: กราฟ "Earnings aware" ไม่ได้บอกว่าใช้วันที่ประกาศงบและค่า surprise แบบที่รู้ได้ ณ เวลานั้นหรือไม่
- ความยาว lookback ของ z-score, เกณฑ์เข้า, ขนาดพอร์ต, เวลาส่งคำสั่ง และช่วงถือ ไม่มีในซีรีส์ (ตอน 6 ย่อหน้า 13 บอกว่าไม่เปิดเผย)
- ช่วงเวลาเทรดจริงที่บอกไว้ต่างกันระหว่างสองโพสต์: ตอน 6 (6 พ.ค. 2026) บอก "a couple of months" ส่วน The Wisdom of Very Small Crowds (22 ส.ค. 2026) บอกว่าเริ่ม "late 2025" และ "ten months or so" ยังไม่ได้ตรวจว่านับจากเวอร์ชันเดียวกันหรือไม่
- กราฟอื่นในซีรีส์ (เช่น rolling cointegration ในตอน 2, network GIF ในตอน 4, กราฟ consistency ในตอน 5 ย่อหน้า 50) ยังไม่ได้เปิดดู

## สายที่มา
- **ต้นทางที่ผู้เขียนอ้าง:** ไม่มีการอ้างงานวิชาการในซีรีส์ ผู้เขียนบอกว่าแนวคิด stat arb แบบพอร์ต "has been around for decades" (ตอน 3 ย่อหน้า 65) และพัฒนาวิธีนี้ร่วมกับสมาชิก RW Pro "over six months" (ตอน 6 ย่อหน้า 75)
- **โพสต์ต่อยอดของผู้เขียนเอง:** [The Wisdom of Very Small Crowds](2026-robotwealth-small-crowds.md) (22 ส.ค. 2026) เพิ่มเกณฑ์ consistency × √depth, depth ขั้นต่ำ 4, การกำหนดขนาดพอร์ตจาก depth และตัวเลข Sharpe หลังต้นทุน ซึ่งเป็นสิ่งที่โพสต์นั้นเรียกว่า "wasn't in the spec" ตอน 6 ของซีรีส์พูดถึง depth และ consistency แล้ว (ย่อหน้า 45) แต่ไม่ได้ให้สูตรหรือเกณฑ์
- **ผู้ต่อยอด:** Quantitativo (Carlos) สร้างใหม่จากซีรีส์นี้ https://www.quantitativo.com/p/triangulated-statistical-arbitrage ยังไม่ได้อ่าน ลิงก์ "six-part series" ในโพสต์ small crowds ชี้ไปที่ URL ของ Quantitativo แต่ซีรีส์ตัวจริงคือหกโพสต์ในการ์ดนี้ ยืนยันจากบรรทัด "Part N of 6" ของทุกตอน
- **ข้อสังเกตเรื่องบทความ "A tale of two prices":** คือตอนที่ 1 ของซีรีส์นี้ เนื้อหาเป็นกรอบแนวคิดและกลไก forced flow ไม่มีวิธีหรือตัวเลขแยกต่างหาก จึงไม่ได้ทำการ์ดแยก
- **การ์ดที่เกี่ยวข้อง:** กลไก forced flow ในตอน 1 และการแยก flow จากข่าวในตอน 5–6 คือคำถาม Q2 ซึ่ง [Da & Shive (2017)](2017-da-etf-comovement.md) มีตัววัดฝั่ง ETF แหล่งคู่ที่ไม่ใช่ราคาที่คอร์สใช้ (13F + Word2Vec) อยู่ในสาย [Asset Embeddings](2025-gabaix-asset-embeddings.md) และ [Institutional Co-Holdings Geometries](2026-donets-coholdings-geometries.md)

## แปลงเป็นการเทรดได้ไหม
ซีรีส์นี้เป็นกลยุทธ์เทรดอยู่แล้ว ผู้เขียนเทรดจริง ส่วนที่ใช้ได้ทันที:
- **เป็นตัวหาความสัมพันธ์:** จัดอันดับคู่ด้วยผลตอบแทน mean reversion จำลองบวกความสม่ำเสมอของการกลับ ในช่วง 24 เดือน รีเฟรชรายเดือน เอา top 10% ที่สมเหตุผลเชิงเศรษฐกิจ (ตอน 6 ย่อหน้า 19–24)
- **เป็นสัญญาณรายหุ้น:** flatten แล้วรวมแบบถ่วงคุณภาพคู่ depth และ consistency เทรดเฉพาะหาง (ตอน 6 ย่อหน้า 44–47)
- **เป็นตัวกรองไม่ให้เข้า:** ตัดกรณีที่มี earnings surprise ในช่วงคำนวณ z-score และ z-score ไปทางเดียวกับ surprise (ตอน 6 ย่อหน้า 60–61)
- **กลไกดึงราคากลับตามที่ผู้เขียนอ้าง:** forced flow หรือผู้ซื้อขายที่ไม่สนราคา (ตอน 1 ย่อหน้า 54–59) ตัวกรองประกาศงบตัดกรณีที่การเบี่ยงมาจากข้อมูลใหม่ ซึ่งผู้เขียนเชื่อมกับ post-earnings drift

### เทียบกับโค้ดในคอร์ส
ไฟล์อยู่ที่ `/tmp/claude-0/s/503049273399/scratchpad/us_arb_src/us_arbitrage-main/src/` ตัวโค้ดและ notebook ของคอร์สอ้างถึงเวอร์ชันของ **Quantitativo** เป็นแม่แบบ ไม่ได้อ้าง Longmore: `popquants_strategy2.py:4-5` *"NOT replication of the published 13F embedding / 25-long 25-short / depth>=4 model"* และ `popquants_strategy3_2026_teaching.py:6,160` *"NOT the Quantitativo replication"*, *"NOT full Quantitativo Sharpe-weighted / 25x25 methodology"* notebook `02_Triangulated_Thai.ipynb` cell 0 ระบุสิ่งที่ยังไม่มีว่า "13F/Asset Embeddings, pair-ranking ด้วย Sharpe, Depth≥4, Long/Short อย่างละ 25 ตัว" ยังไม่ได้ตรวจกับบทความ Quantitativo ว่ารายการนี้มาจากที่นั่นจริงหรือไม่

| เรื่อง | ซีรีส์ Longmore | คอร์ส | สถานะ |
|---|---|---|---|
| โครง flatten → โหวต ±z → รวมรายหุ้น | ตอน 4 ย่อหน้า 47–54 | S2 `popquants_strategy2.py:39` (`votes[a]` ได้ `z`, `votes[b]` ได้ `-z`), S3 `popquants_strategy3_2026_teaching.py:174-175` | **คงไว้** |
| วิธีรวม | เวอร์ชันจริงถ่วงคุณภาพคู่ depth และ consistency (ตอน 6 ย่อหน้า 44–45) ตอน 5 ถ่วงด้วย consistency (ย่อหน้า 46) | ค่าเฉลี่ยธรรมดา S2 `:43`, S3 `:183` notebook 02 cell 13 บอกว่าเลือก "น้ำหนักเท่ากัน" | **ตัดออก** การถ่วงน้ำหนัก ซึ่งตอน 6 ย่อหน้า 44 เรียกว่า "Naive averaging" |
| consistency | \|mean(sign)\| (ตอน 5 ย่อหน้า 39) | สูตรเดียวกัน S2 `:45`, S3 `:185` | **คงสูตร แต่เปลี่ยนบทบาท** จากตัวถ่วงน้ำหนักเป็นตัวกรองผ่าน/ไม่ผ่าน `cons > 0.5` (S2 `:50`, S3 `:186`) |
| depth | นับจำนวนคู่ ใช้ในการรวม (ตอน 6 ย่อหน้า 45) โพสต์ภายหลังใช้เกณฑ์ ≥4 | S2 ขั้นต่ำ 2 (`:48`) และ CLI จำกัดไว้ 1–3 (`:179`), S3 ขั้นต่ำ 1 (`:157`, `:460`) | **เปลี่ยน** ใน S2 จักรวาล 4 หุ้นแบบทุกคู่ทำให้ทุกหุ้นมี depth = 3 เสมอ consistency เป็นได้แค่ 1/3 หรือ 1 เกณฑ์ `> 0.5` จึงเท่ากับต้องเอกฉันท์ และตามกรอบ √depth ของโพสต์ small crowds sigma สูงสุดคือ √3 ≈ 1.7 ไม่ถึง 2 ใน S3 ที่ depth 1 consistency เป็น 1 เสมอ ตัวกรองจึงไม่ตัดอะไร |
| การเลือกคู่ | จัดอันดับด้วย reversion return + convergence consistency, 24 เดือน, รีเฟรชรายเดือน, top 10%, ต้องสมเหตุผลเชิงเศรษฐกิจ (ตอน 6 ย่อหน้า 19–24) | S2 ใช้ทุกคู่ของ 4 หุ้นที่กำหนดไว้ล่วงหน้า AMAT/LRCX/KLAC/TER (`:20`, `:33` "All predeclared within-universe pairs ... no hindsight pair selection") S3 ใช้ 13F + Word2Vec เลือกคู่ที่เป็น mutual top-20 neighbor (`:130-144`, `:460`) ฝึกใหม่รายไตรมาส ใช้ได้หลังสิ้นไตรมาส 46 วัน (`:392-393`) | **เปลี่ยนทั้งหมด** ไม่มีการจัดอันดับจากพฤติกรรม spread เลย S2 เท่ากับเงื่อนไข "อุตสาหกรรมเดียวกัน" ขั้นแรกของตอน 2 ย่อหน้า 45 เท่านั้น S3 แทนที่ด้วยแหล่งคู่ที่ไม่ใช่ราคา ซึ่งไม่มีในซีรีส์ Longmore |
| ขนาดจักรวาล | หลายพันหุ้น หลายแสนคู่ เทรดจาก top 50 คู่ขึ้นไป (ตอน 6 ย่อหน้า 48, 69) | 4 หุ้น 6 คู่ (S2 `:20`, S3 `:20`) | **ย่อลง** มาก |
| lookback ของ z-score | ไม่เปิดเผย ("rolling mean" ตอน 6 ย่อหน้า 41) | 60 วัน (S2 `:32`, `:175`; S3 `:459`) S2 ใช้ mean/std ที่รวมวัน t (`:37`) S3 ใช้ mean/std ถึงวัน t−1 (`.shift(1)` ที่ `:171-172`) และ clip ±6 (`:173`) | **กำหนดเอง** เทียบกับซีรีส์ไม่ได้ |
| การเลือกหุ้นเข้าพอร์ต | เทรดหาง ("the extremes") หลายตัว (ตอน 6 ย่อหน้า 47) | long 1 ตัวที่ติดลบที่สุด short 1 ตัวที่บวกที่สุด S2 `:55-59`, S3 `:192-195` | **คงหลักการหาง แต่เหลือ 1+1** |
| sizing / exposure | ผู้เขียนปล่อยให้ net long/short ตามขนาดสัญญาณ (ตอน 4 ย่อหน้า 67) หรือทำ net ใกล้ศูนย์ได้ (ย่อหน้า 66) | +0.5 / −0.5 dollar neutral เสมอ (S2 `:59`, S3 `:194-195`) ถ้าไม่มีทั้งสองฝั่งถือเงินสด | **เปลี่ยน** เป็นแบบ neutral เคร่งครัด |
| ต้นทุน | กราฟหลักไม่หักต้นทุน | 5 bps ต่อ turnover ทางเดียว (S2 `:48`, `:70`; S3 `:201`) ไม่มีค่ายืมหุ้น financing หรือปันผล (S2 `:139`, S3 `:268`) | **เพิ่ม** ต้นทุนแบบง่าย ซึ่งซีรีส์ไม่ได้แสดง |
| เวลาส่งคำสั่ง | ไม่เปิดเผย ข้อมูลที่ให้สมาชิกมีทั้ง EOD และรายชั่วโมง (ตอน 6 ย่อหน้า 68) กราฟประกาศงบใช้ผลตอบแทน 3 วันข้างหน้า (ย่อหน้า 61) | สัญญาณที่ราคาปิดวัน t ถือ close-to-close วัน t+1 (S2 `:64-65`, S3 `:197`) | **กำหนดเอง** |
| ตัวกรองประกาศงบ | มี และเพิ่มผลในเวอร์ชันจริง (ตอน 6 ย่อหน้า 60–64) | ไม่มีในทั้งสองไฟล์ | **ตัดออก** |
| volume | พักไว้ (ตอน 6 ย่อหน้า 59) | ไม่มี | ตรงกับเวอร์ชันจริงของซีรีส์ |
| regression / ridge factor | เสนอในตอน 5 ย่อหน้า 69–77 | ไม่มี | **ตัดออก** |

ข้อสังเกตรวม: สิ่งที่คอร์สคงไว้คือกลไกโหวตและสูตร consistency สิ่งที่ซีรีส์บอกว่าสำคัญที่สุด (การจัดอันดับคู่ ตอน 6 ย่อหน้า 35: *"It dwarfs anything you can squeeze out of the signal-side work"*) คือส่วนที่คอร์สเปลี่ยนมากที่สุด S3 ไม่ได้ทำตามซีรีส์ในส่วนนี้ แต่ใช้แหล่งคู่จากการถือครองของกองทุนแทน ซึ่งเป็นทางที่ซีรีส์ไม่ได้ทดสอบ

## ช่องว่างสำหรับรายย่อย
- **แหล่งคู่ที่ไม่ใช่ราคายังไม่มีใครในสายนี้เทียบกับตัวจัดอันดับจากราคา:** ซีรีส์วัดคุณภาพคู่ด้วยพฤติกรรม spread ล้วน (ตอน 6) ส่วนคอร์ส S3 ใช้ 13F อย่างเดียว ยังไม่มีการทดสอบว่าการใช้ 13F หรือข้อความเป็นตัวกรอง "make economic sense" (ตอน 6 ย่อหน้า 24) แล้วจัดอันดับด้วยพฤติกรรม spread จะเปลี่ยน Sharpe ตาม tier หรือไม่ การ์ด tier ของตอน 6 ให้วิธีวัดที่ใช้ซ้ำได้ทันที
- **เกณฑ์ depth กับจักรวาลเล็ก:** จักรวาล 4 หุ้นของคอร์สไม่สามารถให้ depth ≥ 4 ได้เลย ถ้าจะใช้เกณฑ์ของโพสต์ small crowds ต้องขยายจักรวาล ข้อมูลราคาปิดรายวันของหุ้นสหรัฐฯ หาได้ฟรีหลายแหล่ง แต่ universe แบบ point-in-time และข้อมูล delisting ต้องหาเพิ่ม
- **ตัวกรองประกาศงบด้วยข้อมูลฟรี:** ปฏิทินประกาศงบหาได้ฟรี ค่า surprise ต้องการตัวเลขคาดการณ์ของนักวิเคราะห์ ซึ่งมักต้องซื้อ ทางเลี่ยงคือใช้ผลตอบแทนผิดปกติวันประกาศเป็นตัวแทน surprise ซีรีส์ไม่ได้บอกว่าตัวเองวัด surprise อย่างไร
- **ความถี่เทียบค่าธรรมเนียม:** กราฟประกาศงบแสดงการกลับเฉลี่ยในหลักไม่กี่ basis point ต่อ 3 วัน (อ่านจากกราฟ ≈ 0.03%–0.14% ฝั่งที่กลับ) ซึ่งใกล้กับค่า 5 bps ต่อทางเดียวที่คอร์สสมมติ ถ้าถือ 1 วันแล้วเปลี่ยนตัวบ่อย ต้นทุนอาจกินผลส่วนใหญ่ ต้องคำนวณ turnover จริงของ S2/S3 ก่อนสรุป ซีรีส์ไม่ได้ให้ตัวเลขผลตอบแทนต่อไม้หลังต้นทุน
- **สิ่งที่ผู้เขียนเปิดไว้แต่ไม่ได้ทำต่อ:** การเรียงหุ้นตาม "quality" ของคู่ต้นทาง (ตอน 5 ย่อหน้า 81), ตัวกรองข่าวทั่วไปนอกจากงบ (ตอน 6 ย่อหน้า 65), ผลที่ต่างกันระหว่างฝั่ง long และ short ของ volume (ตอน 5 ย่อหน้า 65)
