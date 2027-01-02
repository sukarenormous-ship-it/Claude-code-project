# แผนชุด machine learning กับการเทรด (ร่าง 2 รอเจ้าของช่อง)

2 ม.ค. 2027 · เจ้าของช่องขอให้ review paper ย้อนหลัง 5 ปี แล้วกำหนดหัวข้อและจำนวนตอนก่อน (ร่าง 1, 26 ตอน)
ร่าง 2: เจ้าของช่องขอเพิ่ม "เนื้อหาจากใน community ต่างๆ เช่น facebook, youtube และ X (twitter)" และ "ให้ครอบคลุมไปหลายๆสินทรัพย์ crypto,etf"
เสนอเป็นหมวดที่ 7 ของช่อง รหัส N: **Short 29 ตอน, คลิปยาว 7 ตอน, รวม 36** (แก่น 16, ใช้ 20) · เพิ่มจากร่าง 1 สิบตอน: N21 ถึง N29 และ NL7
ยังไม่ได้แก้ `videos/series-plan.md` · ถ้าผ่าน: XL14 ย้ายมาเป็น NL6 และทั้งช่องเป็น 160 ตอน (Short 116, ยาว 44 · แก่น 105, ใช้ 55)

## คนใน community คุยอะไรกัน (เก็บ 2 ม.ค. 2027)

| ที่ | อ่านได้แค่ไหน |
|---|---|
| YouTube | ชื่อคลิป ช่อง และยอดดู จากหน้าค้นหา 21 คำค้น (ไทย 9, อังกฤษ 12) เฉพาะคลิปในรอบปี ไม่ได้ดูตัวคลิป เพราะ YouTube ขอให้ login |
| GitHub | จำนวนดาวจริงจาก API |
| X | เห็นแค่ข้อความย่อในผลค้นหา ตัวโพสต์เปิดไม่ได้ |
| Facebook | เจอแต่เพจขายบอทกับ EA โพสต์ในกลุ่มต้อง login มองไม่เห็น |
| Reddit | เปิดไม่ได้ |

ตัวเลขนี้บอกว่าคนสนใจอะไร ไม่ได้บอกว่าอะไรทำเงินได้จริง ผลกำไรในชื่อคลิปเป็นคำของเจ้าของคลิป ยังไม่มีใครตรวจ

1. **ให้ AI เทรดแทน คือเรื่องที่ดังที่สุดตอนนี้ ทั้งไทยและต่างประเทศ** ไทย: [ชุดให้ Claude เทรด 30 วัน](https://www.youtube.com/watch?v=PS-AoPdw3Hw) ตอนแรก 229,011 วิว [ตอนรวม](https://www.youtube.com/watch?v=gliGJxErts4) 208,153 วิวใน 13 วัน · ต่างประเทศ: [สอน Claude กับ TradingView](https://www.youtube.com/watch?v=54i7wfbuCQA) 1,420,427 วิว [CNBC เรื่องบริษัทที่ใช้ AI agent](https://www.youtube.com/watch?v=cq2ZF8nv-ik) 669,300 วิว → N11, N21, N23
2. **vibe trading: สั่ง AI เป็นภาษาคนให้เขียนบอท** [HKUDS/Vibe-Trading](https://github.com/HKUDS/Vibe-Trading) เปิดเมื่อ เม.ย. 2026 มี 45,157 ดาวแล้ว · [TradingAgents](https://github.com/TauricResearch/TradingAgents) ที่ให้ AI หลายตัวเถียงกันก่อนเทรด มี 128,211 ดาว → N21, N22
3. **AI แข่งกันเทรดด้วยเงินจริง** Alpha Arena ให้ AI 6 ตัวถือเงินตัวละ 10,000 ดอลลาร์ เทรดคริปโตราวสองสัปดาห์ ปลายปี 2025 สื่อรองรายงานว่า 4 ใน 6 ขาดทุน [(สรุปจากบริษัทขายบริการ)](https://senpi.ai/resources/learn/ai-trading-competitions) → N23
4. **โมเดลที่อ่านแท่งเทียนเหมือนอ่านภาษา** Kronos เรียนจากแท่งเทียน 12 พันล้านแท่ง 45 ตลาด [38] [คลิปที่เอาไปลองกับทอง](https://www.youtube.com/watch?v=xH9U6XyUrO8) 152,007 วิว → N14
5. **บอทใน prediction market** [คลิปแกะบอท](https://www.youtube.com/watch?v=LgarA3zdif4) 355,156 วิว → N29
6. **EA ทองคำที่บอกว่าใช้ AI** เพจไทยใน Facebook ขายกันเยอะ ส่วนใหญ่โชว์กำไรโดยไม่มีผลที่คนนอกตรวจได้ → N28
7. **word2vec กับหุ้น แทบไม่มีคนค้น** คลิปที่เจอมีคนดูมากสุด 137 วิว แปลว่ายังไม่มีใครสอนดีๆ และแปลว่าถ้าตั้งชื่อคลิปว่า word2vec คนอาจไม่กด → ตั้งชื่อ N7 ด้วยภาพแผนที่หุ้นแทน
8. **ETF กับ machine learning ก็เงียบ** คนดูคลิปแนะนำกองทุนมากกว่า แต่ไทยมีคลิป [ลงทุน ETF เอง เทียบกับให้ AI ลงทุน](https://www.youtube.com/watch?v=VY9qijs5qkk) 15,297 วิว จากบริษัทที่ขายบริการนี้ → N26, N27

**กระแสกับ paper ชนกันตรงไหน** (คือเรื่องที่ช่องเราเล่าได้ดีที่สุด)
- คลิปโชว์กำไร 1 วันถึง 30 วัน · งานวิจัยเองก็สั้น: ตรวจ 91 ฉบับ ใน 75 ฉบับที่มีการทดสอบเทรด ครึ่งหนึ่ง (51%) ไม่หักต้นทุนเลย และช่วงทดสอบค่ากลางแค่ 12 เดือน [39]
- paper หนึ่งรายงานว่าทาย Bitcoin ถูก 82.44% กำไรปีละ 6,654% [43] · งานที่ไล่อ่าน paper ทั้งวงการบอกว่า ในช่วงสั้นถึงกลาง ยังไม่มีฉบับไหนชนะการทายว่าราคาเท่าวันนี้ได้ทุกสภาพตลาด [42] → N24, N25
- โมเดลทายราคาทองดูแม่นเกือบสมบูรณ์เมื่อเทียบเป็นราคา แต่พอเทียบเป็น % ต่อวัน ไม่ชนะการเดาว่าราคาเท่าเดิม [46] → N28

## Paper 5 ปีหลังบอกอะไร

1. **กำไรบนกระดาษมีจริง แต่หายไปมากเมื่อใช้จริง** กำไรมาจากหุ้นเล็กและหุ้นที่เทรดยากเป็นส่วนใหญ่ และต้นทุนกินต่อ [1] ทางแก้คือให้โมเดลรู้ต้นทุนตั้งแต่ตอนเรียน [2]
2. **word2vec ใช้กับหุ้นได้** คำที่อยู่ในประโยคคล้ายกันมีความหมายใกล้กัน หุ้นก็คิดแบบเดียวกันได้ จากราคา [3][4] หรือจากพอร์ตที่กองทุนถือ [5] จุดแข็งคือหาว่าหุ้นไหนคล้ายกัน ไม่ใช่ทายว่าพรุ่งนี้ขึ้นหรือลง
3. **AI อ่านข่าวได้ดี แต่ทดสอบย้อนหลังเชื่อยาก** มีงานที่พบว่าคะแนนข่าวจาก GPT-4 ทายราคาหลังข่าวได้ แม้ใช้ข่าวหลังวันที่โมเดลหยุดเรียน [6] แต่โมเดลจำราคาในอดีตได้ และสั่งให้ลืมก็ไม่ได้ผล [7][8]
4. **ให้ AI เทรดเอง ส่วนใหญ่ยังไม่ชนะซื้อแล้วถือ** [9] พอทดสอบ 20 ปีกับหุ้นกว่า 100 ตัว ข้อดีที่เคยรายงานลดลงมาก [10]
5. **โมเดลใหญ่กว่าไม่ได้แปลว่าดีกว่า** ยังเถียงกันอยู่ [11] กับ [12] · เส้นตรงชั้นเดียวเคยชนะ Transformer ในงานพยากรณ์ทั่วไป [13] · โมเดลสำเร็จรูปส่วนใหญ่ทายผลตอบแทนได้ไม่ดี [14][15]
6. **ที่ได้ผลชัดกว่าการทายทิศ** คือทาย volatility [16][17] และหาส่วนต่างระหว่างหุ้นที่คล้ายกัน [18]
7. **หุ้นไทยยังมีงานน้อย** ที่เจอเป็นงานจากอินดิเคเตอร์กับ Google Trends [19] และข่าวไทยกับ TFEX [20] ตอนที่ลองกับหุ้นไทยเองจึงเป็นของใหม่สำหรับคนดู

แนวของทั้งหมวด: สอนว่าเครื่องคิดยังไง แล้วลองกับข้อมูลจริง ไม่ขายฝันว่า AI ทำเงินให้

## หัวข้อ

### 1 · เครื่องเรียนจากข้อมูลยังไง (Short 5, ยาว 1)

| รหัส | ชนิด | คำถามเดียวของคลิป | คำใหม่ | ใช้ทำอะไร (แก่น) · ต่อจากตอนไหน (ใช้) | paper |
|---|---|---|---|---|---|
| N1 | แก่น | machine learning ต่างจากสูตรที่เราตั้งเองตรงไหน | machine learning, feature | บอกได้ว่าโมเดลหนึ่งตัวเอาอะไรเข้า ให้อะไรออก | [21] |
| N2 | แก่น | จะให้เครื่องทายอะไรดี "พรุ่งนี้ขึ้นไหม" เป็นคำถามที่ดีหรือเปล่า | label | ตั้งคำถามให้ตรงกับวิธีที่เราเทรด | [22] |
| N3 | แก่น | โมเดลแม่น 90% เพราะเก่ง หรือเพราะแอบเห็นคำตอบ | data leakage | ตรวจสามจุดที่คำตอบมักรั่วเข้าไป | [23][24] |
| N4 | แก่น | ถามต้นไม้ต้นเดียว หรือถามทั้งป่า | decision tree, random forest | โมเดลตัวแรกที่ควรลองกับข้อมูลเป็นตาราง | [25][26] |
| N5 | แก่น | เครื่องดูรูปแมวออก ทำไมดูหุ้นไม่ออก | signal, noise | รู้ว่าความแม่นแค่ไหนถึงน่าเชื่อ แค่ไหนน่าสงสัย | [27] |
| NL1 ยาว | แก่น | neural network คิดยังไง ตั้งแต่จุดเดียวจนเป็นทั้งโมเดล | neural network | อ่านผลของโมเดล deep learning ตอนต่อๆ ไปได้ | [21] |

### 2 · word2vec กับหุ้น (Short 3, ยาว 1)

| รหัส | ชนิด | คำถามเดียวของคลิป | คำใหม่ | ใช้ทำอะไร (แก่น) · ต่อจากตอนไหน (ใช้) | paper |
|---|---|---|---|---|---|
| N6 | แก่น | เครื่องรู้ได้ยังไงว่าคำไหนความหมายใกล้กัน | word2vec, embedding | เห็นว่าคำกลายเป็นจุดบนแผนที่ได้ยังไง | ต้นฉบับปี 2013 |
| N7 | แก่น | ถ้าเปลี่ยนคำเป็นหุ้น เครื่องจะจัดกลุ่มหุ้นเองได้ไหม | stock embedding | สร้างแผนที่จากราคาอย่างเดียว เทียบกับกลุ่มอุตสาหกรรมจริง แล้ววาง ETF กับคริปโตลงแผนที่เดียวกัน | [3][4] |
| N8 | ใช้ | หาหุ้นที่คล้ายกัน word2vec ดีกว่า correlation จริงไหม | | จากแก่น N7, Q15: แข่งกันกับข้อมูลชุดเดียว | [3][4] |
| NL2 ยาว | ใช้ | กองทุนถือหุ้นอะไรคู่กัน บอกอะไรเราได้ | | จากแก่น N7: พอร์ตคือประโยค หุ้นคือคำ และดูหุ้นที่คนถือซ้ำกันมาก | [5] |

### 3 · AI อ่านข่าว และ AI เทรดแทน (Short 6, ยาว 1)

| รหัส | ชนิด | คำถามเดียวของคลิป | คำใหม่ | ใช้ทำอะไร (แก่น) · ต่อจากตอนไหน (ใช้) | paper |
|---|---|---|---|---|---|
| N9 | แก่น | เครื่องรู้ได้ยังไงว่าข่าวนี้ดีหรือร้าย | sentiment | ให้คะแนนพาดหัวข่าว และเห็นจุดที่เครื่องอ่านผิด | [6][20] |
| N10 | แก่น | ถาม AI เรื่องหุ้นปีก่อน ทำไมตอบแม่นเกินจริง | LLM, knowledge cutoff | ทดสอบ AI เฉพาะข้อมูลหลังวันที่มันหยุดเรียน | [7][8] |
| N21 | แก่น | AI หลายตัวเถียงกันก่อนเทรด ทำงานยังไง | AI agent | แยกได้ว่าส่วนไหน AI คิด ส่วนไหนเป็นโค้ดธรรมดา | [40][41] |
| N11 | ใช้ | ให้ AI เทรดแทนเรา ชนะซื้อแล้วถือไหม | | จากแก่น N10, N21, Q3 | [9][10][28] |
| N22 | ใช้ | สั่ง AI เขียนบอทให้ใน 10 นาที เชื่อบอทตัวนั้นได้แค่ไหน | vibe trading | จากแก่น N3, Q3, Q5: ให้ AI เขียนจริงหนึ่งตัว แล้วตรวจทีละข้อ | [39][47] |
| N23 | ใช้ | AI เทรดกำไร 30 วันติด แปลว่าเก่งไหม | | จากแก่น P7, Q18: คนโยนเหรียญเทรด 30 วัน ได้กำไรแบบนี้กี่คน | [39] |
| NL3 ยาว | ใช้ | จากพาดหัวข่าวถึงกำไรหลังหัก fee เหลือเท่าไร | | จากแก่น N9, N10, Q5 | [6][8] |

### 4 · deep learning กับราคา (Short 3, ยาว 1)

| รหัส | ชนิด | คำถามเดียวของคลิป | คำใหม่ | ใช้ทำอะไร (แก่น) · ต่อจากตอนไหน (ใช้) | paper |
|---|---|---|---|---|---|
| N12 | แก่น | ให้เครื่องดูกราฟเป็นรูปภาพ มันเห็นอะไรที่เราไม่เห็น | CNN | เข้าใจว่าเครื่องหาแพทเทิร์นเองได้ โดยไม่ต้องบอกชื่อ | [29] |
| N13 | แก่น | ย้อนดู 100 วัน เครื่องเลือกยังไงว่าวันไหนสำคัญ | attention, Transformer | เข้าใจหัวใจของ ChatGPT ผ่านข้อมูลราคา | [13][30] |
| N14 | ใช้ | โมเดลสำเร็จรูปที่ทายได้ทุกอย่าง ทายหุ้นได้ไหม | foundation model | จากแก่น N13, N5: แข่งกับการทายว่าราคาเท่าเดิม ใช้ Kronos ที่เรียนจากแท่งเทียน | [14][15][38] |
| NL4 ยาว | ใช้ | โมเดลยิ่งใหญ่ยิ่งดี จริงไหม | | จากแก่น NL1, Q4: สอง paper ที่เห็นไม่ตรงกัน ใครมีหลักฐานอะไร | [11][12] |

### 5 · งานที่เครื่องช่วยได้ นอกจากทายขึ้นลง (Short 3, ยาว 1)

| รหัส | ชนิด | คำถามเดียวของคลิป | คำใหม่ | ใช้ทำอะไร (แก่น) · ต่อจากตอนไหน (ใช้) | paper |
|---|---|---|---|---|---|
| N15 | แก่น | ให้เครื่องแบ่งเองว่าช่วงไหนตลาดสงบ ช่วงไหนตลาดแรง | clustering | เห็นว่าเครื่องจัดกลุ่มได้โดยไม่มีใครเฉลย | [31] |
| N16 | ใช้ | ทายทิศไม่ได้ แล้วให้ทายความแรงได้ไหม | | จากแก่น X1, XL4, N4: แข่งกับวิธีเดิม ทั้งหุ้นและคริปโต | [16][17][45] |
| N17 | ใช้ | มีสูตรอยู่แล้ว ให้เครื่องช่วยบอกว่าครั้งไหนควรข้าม | meta-labeling | จากแก่น N2, N4: ลองกับสูตร moving average จาก Q8 | [32] |
| NL5 ยาว | ใช้ | stat arb แบบใช้ machine learning ต่างจากจับคู่หุ้นธรรมดาแค่ไหน | | จากแก่น A6 ถึง A10, X4, N13 | [18] |

### 6 · เครื่องที่เรียนจากรางวัล (Short 2)

| รหัส | ชนิด | คำถามเดียวของคลิป | คำใหม่ | ใช้ทำอะไร (แก่น) · ต่อจากตอนไหน (ใช้) | paper |
|---|---|---|---|---|---|
| N18 | แก่น | สอนเครื่องให้เทรดแบบฝึกหมา ได้ผลไหม | reinforcement learning | รู้ว่ามันเหมาะกับงานแบบไหน และทำไมจำข้อสอบง่าย | [33][34] |
| N19 | ใช้ | AI ที่เทรดแข่งกัน แอบฮั้วกันเองได้ไหม | | จากแก่น N18, G6 (ผลมาจากการจำลอง ไม่ใช่ตลาดจริง ต้องบอกในคลิป) | [35] |

### 7 · ลงสนามทีละสินทรัพย์ (Short 6, ยาว 1)

| รหัส | สินทรัพย์ | ชนิด | คำถามเดียวของคลิป | คำใหม่ | ใช้ทำอะไร (แก่น) · ต่อจากตอนไหน (ใช้) | paper |
|---|---|---|---|---|---|---|
| N25 | คริปโต | แก่น | ข้อมูลบน blockchain บอกอะไรที่กราฟไม่บอก | on-chain data | รู้ว่าเอาอะไรเข้าโมเดลได้อีก และทำไมผลที่สวยมากต้องตรวจก่อนเชื่อ | [43] |
| N24 | คริปโต | ใช้ | เครื่องทายคริปโตง่ายกว่าหุ้นไหม | | จากแก่น N4, N5: โมเดลเดียวกัน ลองกับเหรียญใหญ่ เหรียญเล็ก และหุ้น | [42][44][48] |
| N26 | ETF | ใช้ | กองทุนที่ให้ AI เลือกหุ้น ชนะดัชนีไหม | ETF | จากแก่น M13, N5 (ต้องแยกจากกองทุนที่ซื้อหุ้นบริษัท AI ซึ่งเป็นคนละเรื่อง) | [49][50] |
| N27 | ETF | ใช้ | ให้เครื่องสลับ ETF รายหมวดทุกเดือน ชนะถือเฉยๆ ไหม | sector rotation | จากแก่น N4, Q5, Q7 | [51] |
| N28 | ทองคำ | ใช้ | EA ทองที่บอกว่าใช้ AI ดูยังไงว่าเชื่อได้ | EA | จากแก่น N3, N5, Q15: กราฟทายราคาที่ทับกันสนิท หลอกตาเรายังไง (ไม่เอ่ยชื่อเพจหรือสินค้า) | [46] |
| N29 | prediction market | ใช้ | AI ทายเหตุการณ์ แม่นกว่าราคาในตลาดไหม | | จากแก่น P8, P9, N10 (ไม่บอกชื่อเว็บ ตามที่เจ้าของช่องตัดสินแล้ว) | [28] |
| NL7 ยาว | ทุกอย่าง | ใช้ | วิธีเดียวกัน ลองกับหุ้นไทย หุ้นอเมริกา ETF คริปโต ทองคำ ได้ผลที่ไหนบ้าง | | จากแก่น N1 ถึง N5, N15: ตัดสินวิธีก่อนเห็นผล แล้วโชว์ทุกช่องรวมที่ไม่ได้ผล | [1][44][46] |

### 8 · ใช้จริง (Short 1, ยาว 1)

| รหัส | ชนิด | คำถามเดียวของคลิป | คำใหม่ | ใช้ทำอะไร (แก่น) · ต่อจากตอนไหน (ใช้) | paper |
|---|---|---|---|---|---|
| N20 | ใช้ | กำไรของโมเดล หักต้นทุนแล้วเหลือเท่าไร | turnover | จากแก่น N5, Q5 | [1][2] |
| NL6 ยาว | ใช้ | machine learning ทายหุ้นไทยได้แค่ไหน ทำให้ดูตั้งแต่ต้นจนจบ | | จากแก่น N1 ถึง N5, XL1, XL13 (คือ XL14 เดิม) | [1][19][36] |

## หลายสินทรัพย์ ทำยังไง

ไม่ทำตอนเดิมซ้ำทีละสินทรัพย์ · ทุกตอนที่ลองกับราคาจริงใช้ **สนาม 5 อย่างชุดเดียวกัน** แล้วโชว์ผลครบทุกอย่างในตารางเดียว: หุ้นไทย · หุ้นอเมริกา · ETF · คริปโต · ทองคำ
กลุ่ม 7 เก็บเฉพาะคำถามที่เป็นของสินทรัพย์นั้นจริงๆ

| สนาม | ลองดึงราคาแล้ว มีตั้งแต่ | ต้องระวัง |
|---|---|---|
| หุ้นไทย | 2001 (PTT) | หุ้นที่ถูกถอดจากตลาดหายไปจากข้อมูล |
| ETF | 1993 (SPY), 1999 (ETF หมวดเทคโนโลยี), 2008 (TDEX ของไทย) | ETF ไทยมีน้อย และคนซื้อขายน้อย |
| คริปโต | 2014 (BTC), 2017 (ETH) | ประวัติสั้น · เทรดเสาร์อาทิตย์ จำนวนวันต่อปีไม่เท่าหุ้น · เหรียญที่ตายแล้วหายไป |
| ทองคำ | 2000 (futures), 2004 (GLD) | ทองไทยต้องคิดค่าเงินบาทด้วย |

## ไม่ให้ซ้ำกับหมวดอื่น

| เรื่อง | เล่าเต็มที่ | ในหมวด N พูดประโยคเดียว |
|---|---|---|
| Overfitting, แบ่งข้อมูลสองช่วง | Q4 | N3, NL4 |
| look-ahead bias ในข้อมูลราคา | Q6 | N3 เล่าเฉพาะที่รั่วตอนเตรียมข้อมูลให้โมเดล · N10 เล่าเฉพาะที่ AI จำได้ |
| walk-forward, purged cross-validation | XL1 | NL6 |
| correlation | Q15 | N8 |
| ทายถูก 51% พอทำเงินไหม | X8 | N5 (เล่าแค่ว่าทำไมแม่นได้ไม่มาก) |
| GARCH | XL4 | N16 |
| PCA | X4, XL7 | NL5 |
| สูตรเลิกได้ผล | G10, X2 | NL3 |
| ลองกี่ครั้งถึงรู้ว่าไม่ฟลุก | P7 | N23 (เล่าเฉพาะ 30 วันของ AI) |
| prediction market คืออะไร ราคาแม่นไหม | P8, P9 | N29 |
| funding rate, perpetual | A5 | N24 |
| กราฟราคาที่วิ่งทับกัน | Q15 | N28 (เล่าเฉพาะกราฟที่โมเดลทาย) |

ตั้งใจไม่ทำ: สอนเขียนโค้ด · order book ระดับวินาที (ช่องไม่ทำ high-frequency และงานที่เจอบอกว่าผลตกมากกับข้อมูลใหม่ [37]) · deep hedging และ machine learning กับ option (ต้องมีข้อมูล option รอหมวด M ก่อน) · GAN

## ลำดับที่แนะนำ

1. **ชุดนำร่อง 6 ตอน: N23, N10, N26, N24, N6, N7** สองตอนแรกเกาะกระแสให้ AI เทรด แล้วพาไป ETF และคริปโต ปิดด้วย word2vec ที่ยังไม่มีใครเล่า · เปลี่ยนจากร่าง 1 ที่เปิดด้วย word2vec เพราะยอดค้นบอกว่าคนยังไม่รู้จักคำนี้ · ทุกตอนดูแยกได้ ถ้าตอนที่ต้องมาก่อนยังไม่ออก ให้พูดเรื่องนั้นสั้นๆ ในคลิป
2. N21, N11, N22 ตามกระแสที่ยังแรง แล้ว N8
3. กลุ่ม 1 (N1 ถึง N5, NL1)
4. N9, N12 ถึง N18, N20 และกลุ่ม 7 ที่เหลือ (N25, N27, N28, N29)
5. คลิปยาว NL2 ถึง NL7 และ N19 หลังตอนที่ต้องมาก่อนออกแล้ว

เรื่องกระแสเก่าเร็ว: ก่อนเขียนบท N11, N14, N21, N22, N23 ให้ดูยอดและข่าวใหม่อีกรอบ

## ต้องลองก่อนเขียนบท

| ตอน | ต้องเช็กอะไร | ถ้าไม่ผ่าน |
|---|---|---|
| N7, N8 | ราคารายวันของหุ้นไทยหลายสิบตัวพอให้ word2vec เรียนไหม · เทียบกับ correlation และกลุ่มอุตสาหกรรมของตลาด | ใช้หุ้นอเมริกาที่มีจำนวนตัวมากกว่า · ถ้า correlation ชนะ นั่นคือคำตอบของ N8 |
| N9, NL3 | มีพาดหัวข่าวไทยที่มีวันเวลา และใช้ได้ตามสิทธิ์ไหม | ใช้ข่าวอังกฤษ |
| N10 | ถาม LLM จริงมีค่าใช้จ่าย | ต้องขอยืนยันก่อน หรือใช้ผลจาก paper |
| NL2 | มีข้อมูลพอร์ตกองทุนที่เปิดเผยไหม | ใช้ข้อมูลกองทุนอเมริกา หรือเล่าจาก paper |
| N21, N22 | ให้ AI ทำงานจริงมีค่าใช้จ่าย | ขอยืนยันก่อน · ใช้เงินจำลองเท่านั้น ไม่เทรดเงินจริง |
| N24, NL7 | มีราคาเหรียญเล็กและเหรียญที่ตายแล้วไหม | บอกในคลิปว่าขาดเหรียญที่ตายแล้ว ผลจึงดีเกินจริง |
| N25 | ข้อมูล on-chain ฟรีและใช้ได้ตามสิทธิ์ไหม | ใช้เฉพาะตัวที่เปิดสาธารณะ |
| N26 | รายชื่อกองทุนที่ AI เลือกหุ้นจริง รวมกองที่ปิดไปแล้ว | เล่าจากจำนวนที่ Morningstar นับ |
| N29 | ราคา prediction market ย้อนหลัง | เล่าจาก paper |
| N14, N16 | รันโมเดลบนเครื่องนี้ไหวไหม | ใช้ขนาดเล็กสุด |

## Paper ที่ใช้

อ่านถึงแค่ไหน: **บ** อ่าน abstract จาก arXiv หรือ OpenAlex · **ค** เห็นแค่สรุปในผลค้นหา ยังไม่ได้เปิดเอง · ยังไม่มีฉบับไหนที่อ่านทั้งเล่ม ก่อนเขียนบทต้องเปิดฉบับเต็มของตอนนั้น · "ร่าง" คือยังไม่เห็นว่าลง journal แล้ว

| # | Paper | ที่ลง | อ่าน |
|---|---|---|---|
| 1 | Avramov, Cheng, Metzker · [Machine Learning vs. Economic Restrictions](https://doi.org/10.1287/mnsc.2022.4449) | Management Science 2023 | บ |
| 2 | Jensen, Kelly, Malamud, Pedersen · [Machine Learning and the Implementable Efficient Frontier](https://doi.org/10.1093/rfs/hhag022) | Review of Financial Studies 2026 | บ |
| 3 | Dolphin, Smyth, Dong · [Stock Embeddings](https://arxiv.org/abs/2202.08968) | ร่าง 2022 | บ |
| 4 | Dolphin, Smyth, Dong · [Contrastive Learning of Asset Embeddings](https://arxiv.org/abs/2407.18645) | ร่าง 2024 | บ |
| 5 | Gabaix, Koijen, Richmond, Yogo · [Asset Embeddings](https://doi.org/10.3386/w33651) | ร่าง NBER 2025 | บ |
| 6 | Lopez-Lira, Tang · [Can ChatGPT Forecast Stock Price Movements?](https://arxiv.org/abs/2304.07619) | ร่าง 2023 แก้ 2025 | บ |
| 7 | Lopez-Lira, Tang, Zhu · [The Memorization Problem](https://arxiv.org/abs/2504.14765) | ร่าง 2025 | บ |
| 8 | Gao, Jiang, Yan · [Detecting Lookahead Bias in LLM Forecasts](https://arxiv.org/abs/2512.23847) | ร่าง 2025 แก้ 2026 | บ |
| 9 | Chen และคณะ · [StockBench](https://arxiv.org/abs/2510.02209) | ร่าง 2025 แก้ 2026 | บ |
| 10 | Li, Kim, Cucuringu, Ma · [Can LLM-based Investing Strategies Outperform the Market in Long Run?](https://arxiv.org/abs/2505.07078) | KDD 2026 | บ |
| 11 | Kelly, Malamud, Zhou · [The Virtue of Complexity in Return Prediction](https://doi.org/10.1111/jofi.13298) | Journal of Finance 2024 | บ |
| 12 | Nagel · [Seemingly Virtuous Complexity in Return Prediction](https://doi.org/10.3386/w34104) | ร่าง NBER 2025 | บ |
| 13 | Zeng, Chen, Zhang, Xu · [Are Transformers Effective for Time Series Forecasting?](https://arxiv.org/abs/2205.13504) | arXiv 2022 | บ |
| 14 | Rahimikia, Ni, Wang · [Re(Visiting) Time Series Foundation Models in Finance](https://arxiv.org/abs/2511.18578) | ร่าง 2025 แก้ 2026 | บ |
| 15 | Upadhyay · [Do Time-Series Foundation Models Forecast Index-Futures Returns?](https://arxiv.org/abs/2611.12141) | ร่าง 2026 | บ |
| 16 | Christensen, Siggaard, Veliyev · [A Machine Learning Approach to Volatility Forecasting](https://doi.org/10.1093/jjfinec/nbac020) | Journal of Financial Econometrics 2023 | บ |
| 17 | Zhang, Zhang, Cucuringu, Qian · [Volatility Forecasting with Machine Learning and Intraday Commonality](https://doi.org/10.1093/jjfinec/nbad005) | Journal of Financial Econometrics 2023 | บ |
| 18 | Guijarro-Ordonez, Pelger, Zanotti · [Deep Learning Statistical Arbitrage](https://doi.org/10.1287/mnsc.2022.03132) | Management Science 2025 | บ |
| 19 | Saetia, Yokrattanasak · [Stock Movement Prediction … in Thailand](https://doi.org/10.3390/ijfs11010005) | Int. Journal of Financial Studies 2022 | บ |
| 20 | Prachyachuwong, Vateekul · [Stock Trend Prediction Using Deep Learning …](https://doi.org/10.3390/info12060250) | Information 2021 (เกิน 5 ปีเล็กน้อย) | บ |
| 21 | Kelly, Xiu · [Financial Machine Learning](https://doi.org/10.3386/w31502) | NBER 2023 (งานสรุปภาพรวม) | บ |
| 22 | Lee · [Price predictability in limit order book with deep learning model](https://arxiv.org/abs/2409.14157) | ร่าง 2024 | บ |
| 23 | Arian, Norouzi Mobarekeh, Seco · [Backtest overfitting in the machine learning era](https://doi.org/10.1016/j.knosys.2024.112477) | Knowledge-Based Systems 2024 | ค |
| 24 | Nikolopoulos · [Spurious Predictability in Financial Machine Learning](https://doi.org/10.48550/arxiv.2604.15531) | ร่าง 2026 | บ |
| 25 | Grinsztajn, Oyallon, Varoquaux · [Why do tree-based models still outperform deep learning on tabular data?](https://arxiv.org/abs/2207.08815) | arXiv 2022 | บ |
| 26 | Bryzgalova, Pelger, Zhu · [Forest through the Trees](https://doi.org/10.1111/jofi.13477) | Journal of Finance 2025 | บ |
| 27 | Shen, Xiu · [Can Machines Learn Weak Signals?](https://doi.org/10.3386/w33421) | ร่าง NBER 2025 | บ |
| 28 | Yu, Li, You · [LiveTradeBench](https://arxiv.org/abs/2511.03628) | ร่าง 2025 | บ |
| 29 | Jiang, Kelly, Xiu · [(Re-)Imag(in)ing Price Trends](https://doi.org/10.1111/jofi.13268) | Journal of Finance 2023 | บ |
| 30 | Wood, Giegerich, Roberts, Zohren · [Trading with the Momentum Transformer](https://arxiv.org/abs/2112.08534) | ร่าง 2021 แก้ 2022 | บ |
| 31 | Shu, Yu, Mulvey · [Downside risk reduction using regime-switching signals](https://doi.org/10.1057/s41260-024-00376-x) | Journal of Asset Management 2024 | เห็นแค่ชื่อ |
| 32 | Joubert · [Meta-Labeling: Theory and Framework](https://doi.org/10.3905/jfds.2022.1.098) | Journal of Financial Data Science 2022 | บ |
| 33 | Pippas, Ludvig, Turkay · [The Evolution of Reinforcement Learning in Quantitative Finance](https://arxiv.org/abs/2408.10932) | ACM Computing Surveys 2025 (งานสรุป 167 ฉบับ) | บ |
| 34 | Gort และคณะ · [Deep Reinforcement Learning for Cryptocurrency Trading: Address Backtest Overfitting](https://arxiv.org/abs/2209.05559) | ร่าง 2022 (ทดสอบจริงไม่ถึง 2 เดือน) | บ |
| 35 | Dou, Goldstein, Ji · [AI-Powered Trading, Algorithmic Collusion, and Price Efficiency](https://doi.org/10.3386/w34054) | ร่าง NBER 2025 | บ |
| 36 | Leippold, Wang, Zhou · [Machine learning in the Chinese stock market](https://doi.org/10.1016/j.jfineco.2021.08.017) | Journal of Financial Economics ออนไลน์ 2021 (ตลาดที่รายย่อยเยอะ) | บ |
| 37 | Prata และคณะ · [LOB-Based Deep Learning Models: A Benchmark Study](https://arxiv.org/abs/2308.01915) | ร่าง 2023 | บ |
| 38 | Shi, Fu, Chen, Zhao และคณะ · [Kronos](https://arxiv.org/abs/2508.02739) | ร่าง 2025 (X อ้างว่ารับใน AAAI 2026 ยังไม่ได้เช็ก) | บ |
| 39 | Zhang · [Evidence Audit of 91 LLM Trading Papers](https://arxiv.org/abs/2611.18934) | ร่าง 2026 | บ |
| 40 | Xiao, Sun, Luo, Wang · [TradingAgents](https://arxiv.org/abs/2412.20138) | ร่าง 2024 แก้ 2025 | บ |
| 41 | Xia และคณะ · [Agentic Trading](https://arxiv.org/abs/2605.19337) | ร่าง 2026 (งานสรุป 185 ฉบับ) | บ |
| 42 | Baquero · [Bitcoin Price Prediction: Peer-Reviewed Evidence and Social Media Discourse](https://arxiv.org/abs/2606.00071) | ร่าง 2026 (เทียบ paper กับที่คุยกันบน X) | บ |
| 43 | Omole, Enke · [Deep learning for Bitcoin price direction prediction](https://doi.org/10.1186/s40854-024-00643-1) | Financial Innovation 2024 | บ |
| 44 | Fieberg, Liedtke, Poddig และคณะ · [A Trend Factor for the Cross Section of Cryptocurrency Returns](https://doi.org/10.1017/s0022109024000747) | Journal of Financial and Quantitative Analysis 2025 | บ |
| 45 | Dudek, Fiszeder, Kobus และคณะ · [Forecasting cryptocurrencies volatility](https://doi.org/10.1016/j.asoc.2023.111132) | Applied Soft Computing 2023 | บ |
| 46 | Aldemir, Korkmaz, Akin · [Financial Resilience Under a Major Gold-Price Regime Shift](https://doi.org/10.3390/math14203708) | Mathematics 2026 | บ |
| 47 | Tian และคณะ · [Vibe Trading Agent OS](https://arxiv.org/abs/2612.48039) | ร่าง 2026 | บ |
| 48 | Cakici, Shahzad, Będowska-Sójka, Zaremba · [Machine learning and the cross-section of cryptocurrency returns](https://doi.org/10.1016/j.irfa.2024.103244) | Int. Review of Financial Analysis 2024 | ค |
| 49 | Riddle · [AI-Powered ETFs Aren't Living Up to Investor Expectations](https://finance.yahoo.com/news/ai-powered-etfs-aren-t-100000600.html) | ข่าว ต.ค. 2025 (Morningstar นับ 12 กอง ปิดไปแล้ว 7) | อ่านทั้งข่าว |
| 50 | Rompotis · [Actively and Passively Managed Artificial Intelligence ETFs](https://doi.org/10.3390/jrfm19040267) | JRFM 2026 (กองทุนที่ซื้อหุ้นกลุ่ม AI ไม่ใช่กองที่ AI เลือกหุ้น) | บ |
| 51 | Miao, Polak · [Online Ensemble Learning for Sector Rotation](https://arxiv.org/abs/2304.09947) | ร่าง 2023 แก้ 2025 | บ |

ข้อจำกัดของการ review นี้: paper ฝั่ง ETF และทองคำมีน้อยกว่าฝั่งหุ้นกับคริปโตมาก · ค้นจากเว็บ arXiv และ OpenAlex ไม่ได้ไล่ทุก journal แบบ systematic review · เลือกงานที่เล่าเป็นคลิปได้และที่เห็นขัดกัน · word2vec ต้นฉบับ (2013) เก่ากว่า 5 ปี ใช้เป็นพื้นฐานเท่านั้น และยังไม่ได้เปิด
