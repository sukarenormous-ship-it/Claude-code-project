# แผนชุด machine learning กับการเทรด (ร่าง 3 รอเจ้าของช่อง)

2 ม.ค. 2027 · เจ้าของช่องขอให้ review paper ย้อนหลัง 5 ปี แล้วกำหนดหัวข้อและจำนวนตอนก่อน (ร่าง 1, 26 ตอน)
ร่าง 2: เจ้าของช่องขอเพิ่ม "เนื้อหาจากใน community ต่างๆ เช่น facebook, youtube และ X (twitter)" และ "ให้ครอบคลุมไปหลายๆสินทรัพย์ crypto,etf"
ร่าง 3: เจ้าของช่องส่ง roadmap ที่ research เอง (`ML_Trading_Research_Roadmap_v0.1`, 40 หัวข้อ ML01 ถึง ML40, วิดีโอ 60 ตอน) ให้ "ลองเอามาประยุกต์กับของเรา"
เสนอเป็นหมวดที่ 7 ของช่อง รหัส N: **Short 46 ตอน, คลิปยาว 9 ตอน, รวม 55** (แก่น 23, ใช้ 32) · เพิ่มจากร่าง 2 สิบเก้าตอน: N30 ถึง N46, NL8, NL9
ยังไม่ได้แก้ `videos/series-plan.md` · ถ้าผ่าน: XL14 ย้ายมาเป็น NL6 และทั้งช่องเป็น 179 ตอน (Short 133, ยาว 46 · แก่น 112, ใช้ 67)

## roadmap ของเจ้าของช่อง เอามาใช้ยังไง

ครบทั้ง 40 หัวข้อ: 19 หัวข้อได้ตอนใหม่ · 21 หัวข้อมีตอนอยู่แล้ว เติมเนื้อหาเข้าไป · ในนั้น 3 หัวข้อ (ML03, ML04, ML22) เรื่องหลักอยู่ในหมวดอื่นของช่องแล้ว จึงเล่าเต็มที่นั่นที่เดียว ตามกติกา "เรื่องเดียว เล่าที่เดียว"

| roadmap | ในแผนนี้ | หมายเหตุ |
|---|---|---|
| ML01 ใช้ทำอะไร | N1 | เติม: ทาย จัดอันดับ แบ่งเงิน ส่งคำสั่ง เป็นคนละโจทย์ |
| ML02 features, labels | N1, N2 | |
| ML03 train, test, walk-forward | N3 · เล่าเต็มที่ XL1 | ซ้ำกับ XL1 |
| ML04 accuracy กับกำไร | N5, N20 · IC เล่าเต็มที่ XL13, X8 | ซ้ำบางส่วน |
| ML05 Ridge, LASSO | **N30 ใหม่** | linear regression ธรรมดาอยู่ Q13 |
| ML06 logistic regression | **N31 ใหม่** | |
| ML07 tree, random forest | N4 | |
| ML08 XGBoost, SHAP | **N32 ใหม่** | |
| ML09 neural network | NL1 | |
| ML10 CNN | N12 | เติม paper [58][68] |
| ML11 LSTM | **N33 ใหม่** | |
| ML12 Transformer | N13 | |
| ML13 TF-IDF | **N34 ใหม่** | |
| ML14 Word2Vec | N6 | |
| ML15 BERT, cosine similarity | **N35 ใหม่** | |
| ML16 FinBERT, LLM กับข่าว | N9, N10 | เติม: พจนานุกรม เทียบ FinBERT เทียบ LLM |
| ML17 asset embeddings | NL2 | เติม: ข้อมูลพอร์ตออกช้าเป็นไตรมาส |
| ML18 business networks | **N36 ใหม่** | |
| ML19 clustering สินทรัพย์ | N7, N8 | |
| ML20 graph neural network | **NL8 ใหม่** | |
| ML21 PCA, autoencoder | **N38 ใหม่** (autoencoder) · PCA เล่าเต็มที่ X4, XL7 | ซ้ำบางส่วน |
| ML22 residual, hedge portfolio | NL5 · hedge ratio เล่าเต็มที่ A8, AL4 | ซ้ำกับหมวด A |
| ML23 attention factors | NL5 | เติม paper [63] |
| ML24 lead-lag | **N37 ใหม่** | ตลาดตามตลาดอยู่ Q14, Q16 |
| ML25 crypto factors | N24 | |
| ML26 on-chain | N25 | |
| ML27 funding, basis | **N39 ใหม่** | funding rate คืออะไร อยู่ A5 |
| ML28 order flow | **N40 ใหม่** | order book คืออะไร อยู่ XL15 · ร่าง 2 เขียนว่าไม่ทำ กลับมาทำตาม roadmap |
| ML29 ETF rotation | N27 | |
| ML30 ETF allocation, risk parity | **N41 ใหม่** | risk parity เล่าเต็มที่ XL9 |
| ML31 ดอกเบี้ย พันธบัตร FX | **N42 ใหม่** | |
| ML32 commodity | **N43 ใหม่** | |
| ML33 regime, HMM, jump model | N15 | เติม HMM กับ jump model |
| ML34 meta-labeling | N17 | |
| ML35 RL กับ execution | N18, **N44 ใหม่** | TWAP, VWAP อยู่ XL16 |
| ML36 deep hedging | **NL9 ใหม่** | ทำหลัง M18 ถึง M22 |
| ML37 foundation models | N14 | เติม paper [61][70] |
| ML38 symbolic regression | **N45 ใหม่** | |
| ML39 LLM agents | N21, N11 | เติม paper [71] |
| ML40 drift, retraining | **N46 ใหม่** · ทั้งระบบเล่าที่ XL17 | |

วิธีทำงานจาก roadmap ที่รับมาใช้กับทั้งหมวด
- ทุกตอนบอกว่า **เทียบกับอะไร** (ตัวเทียบที่ง่ายที่สุด เช่น ทายว่าเท่าเดิม ถือเฉยๆ แบ่งเท่ากัน) และมี **กรณีที่วิธีนี้พัง** หนึ่งกรณี
- แยกสามอย่างออกจากกันเสมอ: ทายแม่น · กำไรก่อนหักต้นทุน · กำไรที่ทำได้จริง
- ผลใน paper เป็นผลของผู้เขียน ไม่ใช่ผลที่เราทำซ้ำ · ไม่ยกตัวเลขจากแหล่งที่ยังไม่ได้เปิดอ่าน
- ยอดวิว ดาว ภาพหน้าจอกำไร ไม่ใช่หลักฐาน · คำอ้างเดียวกันจากหลายบัญชี ไม่ใช่หลายหลักฐาน
- การลองกับข้อมูล: ล็อกรายชื่อสินทรัพย์ ช่วงเวลา ต้นทุน และเกณฑ์ว่าแพ้ ก่อนรัน · เก็บข้อมูลชุดสุดท้ายไว้ไม่แตะ · จดทุกครั้งที่ลอง
- แบบฟอร์มรับเรื่องจาก community: ลิงก์ ผู้เขียน วันที่ · คำอ้าง · สินทรัพย์และช่วงเวลา · เทียบกับอะไร · มีโค้ดหรือข้อมูลให้ตรวจไหม

ที่ roadmap กับกติกาของช่องไม่ตรงกัน ต้องให้เจ้าของช่องเลือก
1. **จำนวนคลิปยาว** roadmap จับคู่หัวข้อเป็นคลิปยาว 20 ตอนตายตัว · ช่องทำคลิปยาวเมื่อ Short มีของที่ตัดเก็บไว้มากพอ แผนนี้จึงมี 9 ตอน เพิ่มทีหลังได้
2. **ความยาวคลิปยาว** roadmap เขียนว่าอย่างน้อย 360 วินาที · `videos/series-plan.md` เขียนว่าไม่เกิน 6 นาที ตัวเลขเดียวกันแต่คนละทิศ
3. **ชื่อตอน** roadmap ให้ชื่อเป็นหัวข้อที่สอน แล้วคำถามเป็น hook แยกกัน · แผนนี้เขียนคำถามไว้ในตาราง ชื่อตอนตั้งตอนเขียนบทได้ทั้งสองแบบ
4. **งานเดิมที่ roadmap อ้างถึง** (Filing2Vec, Form59, ตัวทดลอง funding) ไม่อยู่ใน repo นี้ ถ้าจะใช้กับ N36, N37, N39 ต้องบอกว่าอยู่ที่ไหน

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
9. **จาก roadmap ของเจ้าของช่อง (ผมยังไม่ได้เปิดเอง):** บอทคริปโตที่สอนโมเดลใหม่เองเป็นรอบ (FreqAI ของ Freqtrade) มีทั้งคลิปสอนและคนที่รายงานว่าลองแล้วขาดทุน หรือ XGBoost แพ้กติกาง่ายๆ → N32, N46 · คลิป LSTM จัดพอร์ต SPY TLT GLD → N33, N41 · โพสต์ที่เล่าว่าโมเดลพังตอนตลาดเปลี่ยน → N15, N46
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

### 1 · เครื่องเรียนจากข้อมูลยังไง (Short 8, ยาว 1)

| รหัส | ชนิด | คำถามเดียวของคลิป | คำใหม่ | ใช้ทำอะไร (แก่น) · ต่อจากตอนไหน (ใช้) | paper |
|---|---|---|---|---|---|
| N1 | แก่น | machine learning ต่างจากสูตรที่เราตั้งเองตรงไหน | machine learning, feature | บอกได้ว่าโมเดลหนึ่งตัวเอาอะไรเข้า ให้อะไรออก และโจทย์เป็นแบบไหน: ทาย จัดอันดับ แบ่งเงิน หรือส่งคำสั่ง | [21][52] |
| N2 | แก่น | จะให้เครื่องทายอะไรดี "พรุ่งนี้ขึ้นไหม" เป็นคำถามที่ดีหรือเปล่า | label | ตั้งคำถามให้ตรงกับวิธีที่เราเทรด | [22] |
| N3 | แก่น | โมเดลแม่น 90% เพราะเก่ง หรือเพราะแอบเห็นคำตอบ | data leakage | ตรวจสามจุดที่คำตอบมักรั่วเข้าไป | [23][24] |
| N30 | แก่น | ตัวแปร 50 ตัว ใส่เส้นตรงธรรมดาแล้วพังยังไง | Ridge, LASSO | ให้โมเดลเลือกตัวแปรเอง เทียบกับเส้นตรงธรรมดาและค่าเฉลี่ยในอดีต (ต่อจาก Q13) | [59][67] |
| N31 | แก่น | โมเดลบอกว่าขึ้น 70% เชื่อเลข 70 ได้ไหม | logistic regression | ตั้งเกณฑ์ว่ามั่นใจแค่ไหนถึงเทรด เทียบกับสัดส่วนวันขึ้นตามปกติ (calibration เล่าแล้วที่ P9) | [21] |
| N4 | แก่น | ถามต้นไม้ต้นเดียว หรือถามทั้งป่า | decision tree, random forest | โมเดลตัวแรกที่ควรลองกับข้อมูลเป็นตาราง | [25][26] |
| N32 | แก่น | ต้นไม้ที่แก้ข้อผิดของต้นก่อนหน้า ดีกว่าถามทั้งป่าไหม | XGBoost, SHAP | เทียบกับเส้นตรงด้วยข้อมูลชุดเดียว และอ่านว่าตัวแปรไหนถูกใช้มาก โดยไม่สรุปว่าเป็นเหตุ | [25][53][59] |
| N5 | แก่น | เครื่องดูรูปแมวออก ทำไมดูหุ้นไม่ออก | signal, noise | รู้ว่าความแม่นแค่ไหนถึงน่าเชื่อ แค่ไหนน่าสงสัย | [27] |
| NL1 ยาว | แก่น | neural network คิดยังไง ตั้งแต่จุดเดียวจนเป็นทั้งโมเดล | neural network | อ่านผลของโมเดล deep learning ตอนต่อๆ ไปได้ | [21] |

### 2 · จากคำถึงหุ้น: embedding และเครือข่ายธุรกิจ (Short 7, ยาว 2)

| รหัส | ชนิด | คำถามเดียวของคลิป | คำใหม่ | ใช้ทำอะไร (แก่น) · ต่อจากตอนไหน (ใช้) | paper |
|---|---|---|---|---|---|
| N34 | แก่น | นับคำที่ซ้ำกัน บอกได้ไหมว่าสองบริษัททำธุรกิจคล้ายกัน | TF-IDF | วัดความคล้ายของข้อความแบบง่ายที่สุด ไว้เป็นตัวเทียบของทุกวิธีถัดไป | [54] |
| N6 | แก่น | เครื่องรู้ได้ยังไงว่าคำไหนความหมายใกล้กัน | word2vec, embedding | เห็นว่าคำกลายเป็นจุดบนแผนที่ได้ยังไง | ต้นฉบับปี 2013 |
| N35 | แก่น | คำเดียวกัน คนละความหมาย เครื่องแยกออกไหม | BERT, cosine similarity | วัดความคล้ายของทั้งประโยค และรู้ว่าคล้ายกันไม่ได้แปลว่าเกี่ยวกันทางธุรกิจ | [54][62] |
| N7 | แก่น | ถ้าเปลี่ยนคำเป็นหุ้น เครื่องจะจัดกลุ่มหุ้นเองได้ไหม | stock embedding | สร้างแผนที่จากราคาอย่างเดียว เทียบกับกลุ่มอุตสาหกรรมจริง แล้ววาง ETF กับคริปโตลงแผนที่เดียวกัน | [3][4] |
| N8 | ใช้ | หาหุ้นที่คล้ายกัน word2vec ดีกว่า correlation จริงไหม | | จากแก่น N7, Q15: แข่งกันกับข้อมูลชุดเดียว | [3][4] |
| N36 | ใช้ | ใครเป็นลูกค้า ใครเป็นคู่แข่ง ให้เครื่องอ่านจากรายงานประจำปีได้ไหม | | จากแก่น N34, N35: เทียบกับกลุ่มอุตสาหกรรม และเส้นโยงที่สุ่มขึ้นมา | [62] |
| N37 | ใช้ | ข่าวดีของลูกค้ารายใหญ่ ราคาหุ้นของคนขายของให้ ตามทันไหม | lead-lag | จากแก่น N36, Q14: เทียบกับเส้นโยงที่สลับทิศและที่สุ่ม | [62] |
| NL2 ยาว | ใช้ | กองทุนถือหุ้นอะไรคู่กัน บอกอะไรเราได้ | | จากแก่น N7: พอร์ตคือประโยค หุ้นคือคำ ดูหุ้นที่คนถือซ้ำกันมาก (ข้อมูลพอร์ตออกช้าเป็นไตรมาส ต้องใช้เฉพาะที่เปิดเผยแล้ว) | [5] |
| NL8 ยาว | ใช้ | แผนที่เส้นโยงของหุ้น ช่วยทายได้ดีกว่าดูทีละตัวไหม | graph neural network | จากแก่น N7, N36, N37: โมเดลที่เห็นเส้นโยง เทียบกับโมเดลที่ได้ข้อมูลเท่ากันแต่ไม่เห็นเส้น | [55] |

### 3 · AI อ่านข่าว และ AI เทรดแทน (Short 7, ยาว 1)

| รหัส | ชนิด | คำถามเดียวของคลิป | คำใหม่ | ใช้ทำอะไร (แก่น) · ต่อจากตอนไหน (ใช้) | paper |
|---|---|---|---|---|---|
| N9 | แก่น | เครื่องรู้ได้ยังไงว่าข่าวนี้ดีหรือร้าย | sentiment | ให้คะแนนพาดหัวข่าวสามวิธี: พจนานุกรม, FinBERT, LLM และเห็นจุดที่เครื่องอ่านผิด | [6][20][54] |
| N10 | แก่น | ถาม AI เรื่องหุ้นปีก่อน ทำไมตอบแม่นเกินจริง | LLM, knowledge cutoff | ทดสอบ AI เฉพาะข้อมูลหลังวันที่มันหยุดเรียน | [7][8] |
| N21 | แก่น | AI หลายตัวเถียงกันก่อนเทรด ทำงานยังไง | AI agent | แยกได้ว่าส่วนไหน AI คิด ส่วนไหนเป็นโค้ดธรรมดา และ AI หลายตัวผิดพร้อมกันได้ | [40][41][71] |
| N11 | ใช้ | ให้ AI เทรดแทนเรา ชนะซื้อแล้วถือไหม | | จากแก่น N10, N21, Q3 | [9][10][28] |
| N22 | ใช้ | สั่ง AI เขียนบอทให้ใน 10 นาที เชื่อบอทตัวนั้นได้แค่ไหน | vibe trading | จากแก่น N3, Q3, Q5: ให้ AI เขียนจริงหนึ่งตัว แล้วตรวจทีละข้อ | [39][47] |
| N23 | ใช้ | AI เทรดกำไร 30 วันติด แปลว่าเก่งไหม | | จากแก่น P7, Q18: คนโยนเหรียญเทรด 30 วัน ได้กำไรแบบนี้กี่คน | [39] |
| N45 | ใช้ | ให้เครื่องคิดสูตรเองเป็นพันสูตร สูตรที่ชนะเชื่อได้ไหม | symbolic regression | จากแก่น P3, XL2: นับทุกสูตรที่ลอง และเก็บข้อมูลชุดสุดท้ายไว้ไม่แตะ | [71] |
| NL3 ยาว | ใช้ | จากพาดหัวข่าวถึงกำไรหลังหัก fee เหลือเท่าไร | | จากแก่น N9, N10, Q5 | [6][8] |

### 4 · deep learning กับราคา (Short 4, ยาว 1)

| รหัส | ชนิด | คำถามเดียวของคลิป | คำใหม่ | ใช้ทำอะไร (แก่น) · ต่อจากตอนไหน (ใช้) | paper |
|---|---|---|---|---|---|
| N12 | แก่น | ให้เครื่องดูกราฟเป็นรูปภาพ มันเห็นอะไรที่เราไม่เห็น | CNN | เข้าใจว่าเครื่องหาแพทเทิร์นเองได้ โดยไม่ต้องบอกชื่อ เทียบกับโมเดลที่ได้ตัวเลขชุดเดียวกัน | [29][58][68] |
| N33 | แก่น | เครื่องที่จำเมื่อวานได้ ทายพรุ่งนี้ดีกว่าไหม | LSTM | เทียบกับเส้นตรงที่ได้ข้อมูลย้อนหลังเท่ากัน | [58] |
| N13 | แก่น | ย้อนดู 100 วัน เครื่องเลือกยังไงว่าวันไหนสำคัญ | attention, Transformer | เข้าใจหัวใจของ ChatGPT ผ่านข้อมูลราคา | [13][30] |
| N14 | ใช้ | โมเดลสำเร็จรูปที่ทายได้ทุกอย่าง ทายหุ้นได้ไหม | foundation model | จากแก่น N13, N5: แข่งกับการทายว่าราคาเท่าเดิม ใช้ Kronos ที่เรียนจากแท่งเทียน | [14][15][38][61][70] |
| NL4 ยาว | ใช้ | โมเดลยิ่งใหญ่ยิ่งดี จริงไหม | | จากแก่น NL1, Q4: สอง paper ที่เห็นไม่ตรงกัน ใครมีหลักฐานอะไร | [11][12] |

### 5 · งานที่เครื่องช่วยได้ นอกจากทายขึ้นลง (Short 4, ยาว 1)

| รหัส | ชนิด | คำถามเดียวของคลิป | คำใหม่ | ใช้ทำอะไร (แก่น) · ต่อจากตอนไหน (ใช้) | paper |
|---|---|---|---|---|---|
| N15 | แก่น | ให้เครื่องแบ่งเองว่าช่วงไหนตลาดสงบ ช่วงไหนตลาดแรง | clustering, HMM | เห็นว่าเครื่องจัดกลุ่มได้โดยไม่มีใครเฉลย และรู้ว่าป้ายที่ติดย้อนหลังสวยกว่าป้ายที่รู้ได้ในวันนั้น | [31] |
| N16 | ใช้ | ทายทิศไม่ได้ แล้วให้ทายความแรงได้ไหม | | จากแก่น X1, XL4, N4: แข่งกับวิธีเดิม ทั้งหุ้นและคริปโต | [16][17][45] |
| N17 | ใช้ | มีสูตรอยู่แล้ว ให้เครื่องช่วยบอกว่าครั้งไหนควรข้าม | meta-labeling | จากแก่น N2, N4: ลองกับสูตร moving average จาก Q8 | [32] |
| N38 | แก่น | ย่อหุ้น 100 ตัวให้เหลือ 3 ตัวเลข แล้วขยายกลับ เครื่องเรียนรู้อะไร | autoencoder | หาแรงร่วมที่ไม่เป็นเส้นตรง เทียบกับ PCA (ต่อจาก X4) | [52] |
| NL5 ยาว | ใช้ | stat arb แบบใช้ machine learning ต่างจากจับคู่หุ้นธรรมดาแค่ไหน | | จากแก่น A6 ถึง A10, X4, N13, N38: หักแรงร่วมออก ทายส่วนที่เหลือ แล้วดูผลหลังต้นทุน | [18][63][68] |

### 6 · เครื่องที่เรียนจากรางวัล (Short 3, ยาว 1)

| รหัส | ชนิด | คำถามเดียวของคลิป | คำใหม่ | ใช้ทำอะไร (แก่น) · ต่อจากตอนไหน (ใช้) | paper |
|---|---|---|---|---|---|
| N18 | แก่น | สอนเครื่องให้เทรดแบบฝึกหมา ได้ผลไหม | reinforcement learning | รู้ว่ามันเหมาะกับงานแบบไหน และทำไมจำข้อสอบง่าย | [33][34] |
| N44 | ใช้ | คำสั่งก้อนใหญ่ ให้เครื่องเรียนวิธีแบ่งส่งเอง ดีกว่าแบ่งเท่าๆ กันไหม | | จากแก่น N18, XL16: ผลขึ้นกับตลาดจำลองที่ใช้ฝึก | [64][65] |
| N19 | ใช้ | AI ที่เทรดแข่งกัน แอบฮั้วกันเองได้ไหม | | จากแก่น N18, G6 (ผลมาจากการจำลอง ไม่ใช่ตลาดจริง ต้องบอกในคลิป) | [35] |
| NL9 ยาว | ใช้ | ให้เครื่องเรียน hedge option เอง ดีกว่าทำตาม delta ไหม | deep hedging | จากแก่น M22, N18 (ทำหลัง M18 ถึง M22) | [57] |

### 7 · ลงสนามทีละสินทรัพย์ (Short 11, ยาว 1)

| รหัส | สินทรัพย์ | ชนิด | คำถามเดียวของคลิป | คำใหม่ | ใช้ทำอะไร (แก่น) · ต่อจากตอนไหน (ใช้) | paper |
|---|---|---|---|---|---|---|
| N25 | คริปโต | แก่น | ข้อมูลบน blockchain บอกอะไรที่กราฟไม่บอก | on-chain data | รู้ว่าเอาอะไรเข้าโมเดลได้อีก และทำไมผลที่สวยมากต้องตรวจก่อนเชื่อ | [43] |
| N24 | คริปโต | ใช้ | เครื่องทายคริปโตง่ายกว่าหุ้นไหม | | จากแก่น N4, N5: โมเดลเดียวกัน ลองกับเหรียญใหญ่ เหรียญเล็ก และหุ้น | [42][44][48][66] |
| N39 | คริปโต | ใช้ | funding rate วันนี้สูง พรุ่งนี้จะยังสูงไหม | | จากแก่น A5: เทียบกับการทายว่าเท่าเดิม แล้วคิดกำไรหลัง fee และเงินประกัน | [69] |
| N40 | คริปโต หุ้น | ใช้ | คำสั่งที่ต่อคิวอยู่ บอกทิศราคาในไม่กี่วินาทีข้างหน้าได้ไหม | order flow | จากแก่น XL15: ทายได้กับได้ราคานั้นจริงเป็นคนละเรื่อง (เล่าจาก paper ถ้าไม่มีข้อมูล) | [56][64] |
| N26 | ETF | ใช้ | กองทุนที่ให้ AI เลือกหุ้น ชนะดัชนีไหม | ETF | จากแก่น M13, N5 (ต้องแยกจากกองทุนที่ซื้อหุ้นบริษัท AI ซึ่งเป็นคนละเรื่อง) | [49][50] |
| N27 | ETF | ใช้ | ให้เครื่องสลับ ETF รายหมวดทุกเดือน ชนะถือเฉยๆ ไหม | sector rotation | จากแก่น N4, Q5, Q7 | [51] |
| N41 | ETF | ใช้ | หุ้น พันธบัตร ทองคำ ให้เครื่องแบ่งน้ำหนัก ชนะแบ่งเท่ากันไหม | | จากแก่น XL8, XL9, N30: วันปรับพอร์ตและต้นทุนเท่ากันทุกวิธี | [67] |
| N28 | ทองคำ | ใช้ | EA ทองที่บอกว่าใช้ AI ดูยังไงว่าเชื่อได้ | EA | จากแก่น N3, N5, Q15: กราฟทายราคาที่ทับกันสนิท หลอกตาเรายังไง (ไม่เอ่ยชื่อเพจหรือสินค้า) | [46] |
| N42 | ดอกเบี้ย ค่าเงิน | ใช้ | ดอกเบี้ยกับค่าเงิน เครื่องชนะการทายว่าเท่าเดิมไหม | | จากแก่น M14, N30: ใช้ตัวเลขเศรษฐกิจตามวันที่ประกาศจริง | [60] |
| N43 | สินค้าโภคภัณฑ์ | ใช้ | น้ำมันในคลังของอเมริกา บอกราคาน้ำมันได้ไหม | | จากแก่น M17, N32: เทียบกับฤดูกาลอย่างเดียว | [60] |
| N29 | prediction market | ใช้ | AI ทายเหตุการณ์ แม่นกว่าราคาในตลาดไหม | | จากแก่น P8, P9, N10 (ไม่บอกชื่อเว็บ ตามที่เจ้าของช่องตัดสินแล้ว) | [28] |
| NL7 ยาว | ทุกอย่าง | ใช้ | วิธีเดียวกัน ลองกับหุ้นไทย หุ้นอเมริกา ETF คริปโต ทองคำ ได้ผลที่ไหนบ้าง | | จากแก่น N1 ถึง N5, N15: ตัดสินวิธีก่อนเห็นผล แล้วโชว์ทุกช่องรวมที่ไม่ได้ผล | [1][44][46] |

### 8 · ใช้จริง (Short 2, ยาว 1)

| รหัส | ชนิด | คำถามเดียวของคลิป | คำใหม่ | ใช้ทำอะไร (แก่น) · ต่อจากตอนไหน (ใช้) | paper |
|---|---|---|---|---|---|
| N20 | ใช้ | กำไรของโมเดล หักต้นทุนแล้วเหลือเท่าไร | turnover | จากแก่น N5, Q5 | [1][2][53] |
| N46 | ใช้ | โมเดลที่เคยแม่น เสื่อมเมื่อไร ต้องสอนใหม่บ่อยแค่ไหน | model drift | จากแก่น X2, N3: สอนครั้งเดียว เทียบกับสอนใหม่ทุกเดือน และตั้งเกณฑ์หยุดใช้ไว้ก่อน | [59] |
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
| linear regression | Q13 | N30 |
| hedge ratio, หักแรงของตลาด | A8, AL4 | NL5 |
| risk parity, shrinkage ของพอร์ต | XL9 | N41 |
| TWAP, VWAP | XL16 | N44 |
| order book | XL15 | N40 |
| ทั้งระบบหลังใช้จริง | XL17 | N46 (เล่าเฉพาะโมเดลเสื่อม) |
| กราฟราคาที่วิ่งทับกัน | Q15 | N28 (เล่าเฉพาะกราฟที่โมเดลทาย) |

ตั้งใจไม่ทำ: สอนเขียนโค้ด · สร้างระบบ high-frequency เอง (N40 เล่าเฉพาะว่าข้อมูลคำสั่งบอกอะไร และงานที่เจอบอกว่าผลตกมากกับข้อมูลใหม่ [37]) · GAN · ส่งคำสั่งจริงอัตโนมัติ

## ลำดับที่แนะนำ

1. **ชุดนำร่อง 6 ตอน: N23, N10, N26, N24, N6, N7** สองตอนแรกเกาะกระแสให้ AI เทรด แล้วพาไป ETF และคริปโต ปิดด้วย word2vec · ทุกตอนดูแยกได้
2. N21, N11, N22 ตามกระแสที่ยังแรง
3. ชุดความคล้ายของสินทรัพย์ ตรงกับ pilot ข้อ 1 ของ roadmap: N34, N35, N8, N36, N37 แล้ว NL2, NL8
4. กลุ่ม 1 (N1 ถึง N5, N30 ถึง N32, NL1)
5. N9, N12 ถึง N18, N33, N38, N20, N45, N46
6. กลุ่ม 7 ที่เหลือ: N25, N39, N27, N41, N28, N42, N43, N29, N40
7. คลิปยาว NL3 ถึง NL7, NL9 และ N19, N44 หลังตอนที่ต้องมาก่อนออกแล้ว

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
| N34 ถึง N37, NL8 (pilot 1 ของ roadmap) | มีรายงานประจำปีที่มีวันเผยแพร่ไหม · งาน Filing2Vec กับ Form59 ของเจ้าของช่องอยู่ที่ไหน | เริ่มจากบริษัทอเมริกาที่เอกสารเปิดสาธารณะ |
| N39 (pilot 2) | funding rate ย้อนหลังของหลายเหรียญและหลายตลาด · ตัวทดลอง funding เดิมของเจ้าของช่องใช้เป็นจุดเริ่มได้ แต่ไม่นับเป็นข้อมูลที่ยังไม่เคยแตะ | ใช้ BTC ตลาดเดียว |
| N27, N41 (pilot 3) | ราคารวมปันผลของ ETF และวันที่เริ่มซื้อขายของแต่ละกอง | ตัดกองที่อายุสั้น แล้วบอกในคลิป |
| N42, N43 (pilot 4) | ตัวเลขเศรษฐกิจและคลังน้ำมันตามวันที่ประกาศจริง ไม่ใช่ฉบับที่แก้ทีหลัง | เล่าจาก paper |
| N40, N44, NL9 (pilot 5) | ข้อมูลคำสั่งซื้อขายและข้อมูล option มีลิขสิทธิ์ | เล่าจาก paper พร้อมบอกว่าไม่ได้ลองเอง |
| N45, N46 (pilot 6) | จำนวนสูตรที่ลองต้องจดครบ | |
| N14, N16 | รันโมเดลบนเครื่องนี้ไหวไหม | ใช้ขนาดเล็กสุด |

## Paper ที่ใช้

อ่านถึงแค่ไหน: **จ** มาจาก roadmap ของเจ้าของช่อง (สถานะการอ่านของเจ้าของช่องอยู่ในไฟล์นั้น) ผมเช็กแล้วว่าฉบับนี้มีอยู่จริงและชื่อตรง ถ้ามี **บ** ต่อท้ายคือเห็น abstract ด้วย · **บ** อ่าน abstract จาก arXiv หรือ OpenAlex · **ค** เห็นแค่สรุปในผลค้นหา ยังไม่ได้เปิดเอง · ยังไม่มีฉบับไหนที่อ่านทั้งเล่ม ก่อนเขียนบทต้องเปิดฉบับเต็มของตอนนั้น · "ร่าง" คือยังไม่เห็นว่าลง journal แล้ว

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
| 52 | Giglio, Kelly, Xiu · [Factor Models, Machine Learning, and Asset Pricing](https://doi.org/10.1146/annurev-financial-101521-104735) | Annual Review of Financial Economics 2022 (งานสรุป) | จ บ |
| 53 | Azevedo, Hoegner · [Enhancing stock market anomalies with machine learning](https://doi.org/10.1007/s11156-022-01099-z) | Review of Quantitative Finance and Accounting 2022 | จ บ |
| 54 | Huang, Wang, Yang · [FinBERT](https://doi.org/10.1111/1911-3846.12832) | Contemporary Accounting Research 2023 | จ บ |
| 55 | Cui, Li, Zhang, Guan และคณะ · [Temporal-Relational hypergraph tri-Attention networks](https://doi.org/10.1016/j.patcog.2023.109759) | Pattern Recognition 2023 | จ |
| 56 | Kolm, Turiel, Westray · [Deep order flow imbalance](https://doi.org/10.1111/mafi.12413) | Mathematical Finance 2023 | จ บ |
| 57 | Mikkilä, Kanniainen · [Empirical deep hedging](https://doi.org/10.1080/14697688.2022.2136037) | Quantitative Finance 2022 | จ บ |
| 58 | Murray, Xia, Xiao · [Charting by machines](https://doi.org/10.1016/j.jfineco.2024.103791) | Journal of Financial Economics 2024 | จ |
| 59 | Mekelburg, Strauss · [Pooling and winsorizing machine learning forecasts](https://doi.org/10.1016/j.jempfin.2024.101538) | Journal of Empirical Finance 2024 | จ บ |
| 60 | Wang, Zhang · [Predictability of commodity futures returns with machine learning models](https://doi.org/10.1002/fut.22471) | Journal of Futures Markets (OpenAlex ให้ปี 2023 roadmap เขียน 2024) | จ บ |
| 61 | Ansari, Stella, Turkmen และคณะ · [Chronos](https://arxiv.org/abs/2403.07815) | arXiv 2024 | จ บ |
| 62 | Breitung, Müller · [Global Business Networks](https://doi.org/10.1016/j.jfineco.2025.104007) | Journal of Financial Economics 2025 | จ บ |
| 63 | Epstein, Wang, Choi และคณะ · [Attention Factors for Statistical Arbitrage](https://arxiv.org/abs/2510.11616) | arXiv 2025 | จ บ |
| 64 | Briola, Bartolucci, Aste · [Deep Limit Order Book Forecasting](https://arxiv.org/abs/2403.09267) | Quantitative Finance 2025 | จ บ |
| 65 | Tonkin, Gepp, Harris, Vanstone · [Benchmarking deep RL approaches to trade execution](https://doi.org/10.1016/j.pacfin.2025.102876) | Pacific-Basin Finance Journal 2025 | จ บ |
| 66 | Li, Liu, Liu, Zhu · [Predicting cryptocurrency returns with machine learning](https://doi.org/10.1016/j.pacfin.2025.103033) | Pacific-Basin Finance Journal (OpenAlex ให้ปี 2025 roadmap เขียน 2026) | จ |
| 67 | Ha, Kang, Kim, Chun · [Machine learning-based portfolio optimization: all-weather portfolio](https://doi.org/10.1186/s40854-026-00927-8) | Financial Innovation 2026 | จ บ |
| 68 | Paluszkiewicz · [From pixels to profits](https://doi.org/10.1007/s11408-026-00507-x) | Financial Markets and Portfolio Management 2026 | จ บ |
| 69 | [Predictability of funding rates](https://www.sciencedirect.com/science/article/pii/S1057521926003911) | Int. Review of Financial Analysis 2026 ตาม roadmap | จ ยังไม่ได้เช็ก |
| 70 | Noguer i Alonso, Franklin · [Pretrained Time-Series Foundation Models for Financial Return Forecasting](https://arxiv.org/abs/2606.27100) | ร่าง 2026 | จ บ |
| 71 | Li, Yang, Yang และคณะ · [R&D-Agent-Quant](https://arxiv.org/abs/2505.15155) | ร่าง 2025 | จ บ |

ข้อจำกัดของการ review นี้: paper ฝั่ง ETF และทองคำมีน้อยกว่าฝั่งหุ้นกับคริปโตมาก · ค้นจากเว็บ arXiv และ OpenAlex ไม่ได้ไล่ทุก journal แบบ systematic review · เลือกงานที่เล่าเป็นคลิปได้และที่เห็นขัดกัน · word2vec ต้นฉบับ (2013) เก่ากว่า 5 ปี ใช้เป็นพื้นฐานเท่านั้น และยังไม่ได้เปิด
