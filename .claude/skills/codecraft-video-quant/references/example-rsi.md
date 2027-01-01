# Worked example: one topic, a long video and a Short

Read at steps 1 and 2 with [narrative.md](narrative.md). The Short is the channel's model (owner, 2026-12-31). Copy the shape and the tone, never the sentences or the numbers: another topic
needs its own data and its own test. The right-hand column says what each scene is for.

Data: 8 markets, daily closes, earliest 1970, to December 2026. Entry one day after the signal, average
return of the next 20 trading days against an ordinary 20 days, pass = the same signals moved to other dates
do this well less than 5% of the time.

[Before the script: what is known, and the outline](#before-the-script-what-is-known-and-the-outline) · [Long (about 3 minutes)](#long-about-3-minutes) · [Short (13 scenes, about 167 s)](#short-13-scenes-about-167-s)

## Before the script: what is known, and the outline

These two blocks stand at the top of `script.md` ([narrative.md](narrative.md#know-the-whole-topic-then-choose)). The sheet holds the whole of RSI; the Short uses a third of it, and says where the rest went.

```markdown
## รู้อะไรบ้าง

คืออะไร มาจากไหน
- Welles Wilder เสนอไว้ในหนังสือปี 1978 ใช้วัดว่าช่วงที่ผ่านมา ฝั่งขึ้นหรือฝั่งลงแรงกว่ากัน [แหล่ง: https://en.wikipedia.org/wiki/Relative_strength_index]

ทำจากอะไร
- เลขเดียว วิ่งระหว่าง 0 ถึง 100 [แหล่ง: https://en.wikipedia.org/wiki/Relative_strength_index] [ทำเอง: data/gen_rsi.py]
- RS = ค่าเฉลี่ยของวันที่ขึ้น หารด้วยค่าเฉลี่ยของวันที่ลง แล้ว RSI = 100 − 100 / (1 + RS) [แหล่ง: https://chartschool.stockcharts.com/table-of-contents/technical-indicators-and-overlays/technical-indicators/relative-strength-index-rsi] [ทำเอง: data/gen_rsi.py]
- ค่าเฉลี่ยเป็นแบบถ่วงของ Wilder: เอาค่าเดิมคูณ 13 บวกค่าวันนี้ แล้วหาร 14 [แหล่ง: https://chartschool.stockcharts.com/table-of-contents/technical-indicators-and-overlays/technical-indicators/relative-strength-index-rsi] [ทำเอง: data/gen_rsi.py]
- ย้อนดู 14 วัน เป็นค่าตั้งต้นที่ Wilder แนะนำ ปรับได้ [แหล่ง: https://chartschool.stockcharts.com/table-of-contents/technical-indicators-and-overlays/technical-indicators/relative-strength-index-rsi]
- เส้น 70 กับ 30 เป็นเส้นที่ขีดไว้ บางคนใช้ 80 กับ 20 [แหล่ง: https://en.wikipedia.org/wiki/Relative_strength_index]

คนใช้ยังไง
- เกิน 70 เรียก overbought ต่ำกว่า 30 เรียก oversold แล้วซื้อขายสวนทาง [แหล่ง: https://en.wikipedia.org/wiki/Relative_strength_index] [แหล่ง: https://chartschool.stockcharts.com/table-of-contents/technical-indicators-and-overlays/technical-indicators/relative-strength-index-rsi]
- divergence: ราคากับ RSI ไปคนละทาง [แหล่ง: https://en.wikipedia.org/wiki/Relative_strength_index] [แหล่ง: https://chartschool.stockcharts.com/table-of-contents/technical-indicators-and-overlays/technical-indicators/relative-strength-index-rsi]
- failure swing และการข้ามเส้น 50 [แหล่ง: https://en.wikipedia.org/wiki/Relative_strength_index] [แหล่ง: https://chartschool.stockcharts.com/table-of-contents/technical-indicators-and-overlays/technical-indicators/relative-strength-index-rsi]
- ดูช่วงที่ RSI แกว่ง: ขาขึ้นมักอยู่ 40 ถึง 80 ขาลงมักอยู่ 20 ถึง 60 (Cardwell) [แหล่ง: https://en.wikipedia.org/wiki/Relative_strength_index]

ต้องรู้อะไรก่อน
- ค่าเฉลี่ย · ราคาปิดรายวัน · อ่านกราฟเส้นได้

เข้าใจผิดบ่อย และข้อจำกัด
- 70 กับ 30 ไม่ใช่กฎ: S&P 500 อยู่เหนือ 70 ราว 9% ของวันทั้งหมด [ทำเอง: data/rsi_summary.json]
- เลขเดียวกันแปลไม่เหมือนกันในแต่ละตัว: Bitcoin เกิน 70 ราว 12% ของวัน AOT ราว 6% [ทำเอง: data/rsi_summary.json]
- divergence หลอกได้ในเทรนด์ที่แรง [แหล่ง: https://chartschool.stockcharts.com/table-of-contents/technical-indicators-and-overlays/technical-indicators/relative-strength-index-rsi]

เราทดสอบแล้วได้อะไร
- S&P 500 ปี 1970 ถึง 2026 ถือ 20 วัน: ข้าม 70 แล้วขาย 324 ครั้ง ไม่ผ่าน · หลุด 30 แล้วซื้อ 150 ครั้ง ไม่ผ่าน (16 จาก 100 คน) [ทำเอง: data/rsi_summary.json]
- 8 ตัว 16 แบบ ผ่าน 1 แบบ [ทำเอง: data/rsi_summary.json]

ยังไม่รู้
- ทำไมฝั่ง 30 ถึงผ่านเมื่อถือ 40 กับ 60 วัน: ลองทีหลัง ยังไม่ได้ลองกับข้อมูลใหม่

## โครงเรื่อง

หกจังหวะ
1. เคยเห็นไหม: เคยได้ยินสูตร RSI เกิน 70 ให้ขาย ต่ำกว่า 30 ให้ซื้อ · ทำตามแล้วได้ผลจริงไหม
2. หลักของมัน: ดูว่า 14 วันที่ผ่านมา ฝั่งขึ้นหรือฝั่งลงแรงกว่ากัน
3. เอาไปใช้ยังไง: ขึ้นมาแรงเดี๋ยวก็ต้องลง เลยขาย ลงมาแรงเดี๋ยวก็ต้องเด้ง เลยซื้อ
4. ลองทายกัน: ข้าม 70 แล้วอีก 20 วันจะลง หรือขึ้นต่อ → ขึ้นต่อ 0.78% วันปกติ 0.71%
5. เพราะ: ปกติหุ้นก็ค่อยๆ ขึ้นอยู่แล้ว และเลขที่ดูดีก็ฟลุกได้ เหมือนเดาข้อสอบทั้งห้อง
6. พูดได้แค่ไหน: ใครใช้อยู่ไม่ต้องตกใจ · ถามกลับว่าเทียบกับวันปกติแล้วดีกว่าแค่ไหน

แก่น: ดูจบแล้ว คนดูจะบอกเพื่อนได้ว่า สูตร RSI เกิน 70 ขาย ต่ำกว่า 30 ซื้อ พอนับกับราคาจริงแล้ว ยังไม่เห็นหลักฐานที่ชัดพอว่าดีกว่าวันปกติ และเวลาใครบอกสูตรอะไร ให้ถามว่าเทียบกับวันปกติแล้วดีกว่าแค่ไหน
กี่คลิป: คลิปเดียวจบ คำถามเดียวคือสูตรนี้ได้ผลไหม (ซื้อกับขายเป็นสองด้านของคำถามเดียว) · ที่มากับวิธีคิดเลข ใส่กลับในฉบับยาว
คนดู: มีแอปเทรด เคยเห็นเส้น RSI และเคยได้ยินเลข 70 กับ 30 แต่ไม่เคยศึกษาว่ามันคืออะไร

บันได
1. สูตรที่เคยได้ยิน และคำถามว่าได้ผลจริงไหม
2. RSI คือเลข 0 ถึง 100 ที่ดูว่า 14 วันที่ผ่านมาฝั่งไหนแรงกว่า · คำใหม่: overbought, oversold
3. ทำไมคนเชื่อ: ขึ้นมาแรงเดี๋ยวก็ลง ลงมาแรงเดี๋ยวก็เด้ง
4. วิธีนับ: ทุกครั้งที่ข้าม 70 หรือหลุด 30 ดูอีก 20 วัน เทียบกับ 20 วันปกติ เพราะปกติหุ้นก็ขึ้นอยู่แล้ว
5. เลขดีอาจแค่ฟลุก เหมือนเดาข้อสอบทั้งห้อง
6. 100 คนที่ไม่ดู RSI และเกณฑ์ผ่าน ไม่ถึง 5 คน
7. คนดูทายก่อน
8. ผลฝั่ง 70
9. ผลฝั่ง 30 ดูดีกว่า แต่ยังไม่ผ่าน
10. ตลาดอื่น: 16 รอบ ผ่าน 1 ซึ่งฟลุกได้
11. 70 กับ 30 เป็นแค่เลขตั้งต้น: 80 กับ 20 ก็ไม่ผ่าน
12. พูดได้แค่ไหน และคำถามติดตัว

เอา / เก็บ / ไม่เอา
- เอา: เลข 0 ถึง 100, 14 วัน (พูดครั้งเดียว), เส้น 70 กับ 30, overbought กับ oversold, 80 กับ 20
- เก็บ → คลิปยาว: สูตร RS กับตัวอย่าง 8 บาท 2 บาท, ที่มาจาก Wilder, failure swing กับเส้น 50, ช่วงที่ RSI แกว่งในขาขึ้นกับขาลง, หาเลขเฉพาะของแต่ละตัว
- เก็บ → คลิปของมันเอง: `divergence ใช้ได้จริงไหม` (ทั้งฝั่งซื้อและฝั่งขาย)
- ไม่เอา: ตีเส้นบน RSI เพราะวัดเป็นกติกาไม่ได้ · เส้นเฉลี่ยของ RSI บน TradingView เพราะไม่เกี่ยวกับสูตร 70/30 · timeframe อื่น เพราะทดสอบแค่รายวัน (บอกบนจอทุกฉากผล)

โครง: "<คำของเจ้าของช่อง>" <วันที่>
```

## Long (about 3 minutes)

Copy its shape only. Its words are from before the user chose how the channel talks (`เฉลี่ยบวก`, `ช่วงทั่วไป`, `คนสมมติ`, `เรา`): tell it again, as in the Short, before it is voiced.

| Scene | Speech | Job |
|---|---|---|
| 1 | ใครๆ ก็บอกว่า RSI เกิน 70 ให้ขาย ต่ำกว่า 30 ให้ซื้อ แล้วมันจริงไหมครับ วันนี้เราลองกับข้อมูลจริง 8 ตัว ย้อนไปไกลสุดถึงปี 1970 | The belief, and the one question |
| 2 | RSI มาจากหนังสือของ Welles Wilder ปี 1978 มันเทียบว่าช่วงที่ผ่านมา ฝั่งขึ้นหรือฝั่งลงแรงกว่ากัน | Origin, one sentence |
| 3 | สมมติ 14 วันที่ผ่านมา วันที่ขึ้นรวมกันได้ 8 บาท วันที่ลงรวมกัน 2 บาท ฝั่งขึ้นคือ 8 จาก 10 ส่วน RSI ก็คือ 80 เพราะงั้นมันบอกว่าขึ้นแรง ไม่ได้บอกว่าแพงนะครับ | The idea with small numbers |
| 4 | พอเกิน 70 เขาเรียก overbought คือขึ้นมาแรง ต่ำกว่า 30 เรียก oversold คือลงมาแรง แต่มันเป็นแค่เส้นที่ขีดไว้นะครับ อย่าง S&P 500 แค่เปลี่ยนจาก 14 วันเป็น 7 วัน วันที่เกิน 70 ก็เพิ่มขึ้นกว่าสองเท่า | The famous number is a setting |
| 5 | แล้วแต่ละตัวก็ไม่เหมือนกันด้วย ใน Bitcoin เจอเกิน 70 ราว 12% ของวันทั้งหมด แต่ใน AOT เจอแค่ราว 6% เลขเดียวกัน แต่แปลว่าผิดปกติไม่เท่ากัน | Same number, different meaning |
| 6 | แต่คนก็เอาไปใช้กันหลายแบบครับ แบบแรกตรงตัวที่สุด ข้าม 70 ก็ขาย หลุด 30 ก็ซื้อ เพราะเชื่อว่าไปแรงแล้วเดี๋ยวราคาต้องกลับทิศ | Teach use 1, fairly |
| 7 | แบบที่สองดูเทรนด์ก่อน ถ้าราคาอยู่เหนือเส้น MA 200 คือค่าเฉลี่ย 200 วัน ก็ถือว่าเป็นขาขึ้น แล้วรอ RSI ย่อลงมาต่ำกว่า 45 ค่อยซื้อ ไม่ต้องรอถึง 30 | Teach use 2 |
| 8 | แบบที่สามเรียกว่า divergence คือราคากับ RSI ไปคนละทาง วิธีดูคือหาจุดสูงสองจุดที่อยู่ใกล้กัน ราคาจุดหลังสูงกว่า แต่ RSI จุดหลังกลับต่ำกว่า แปลว่ายังขึ้นอยู่ แต่แรงน้อยลงแล้ว คนเลยใช้เป็นสัญญาณขาย ส่วนฝั่งซื้อก็ดูกลับด้านกันที่จุดต่ำ | Teach use 3, both directions |
| 9 | อย่างรอบนี้ หลังจากนั้นตลาดลงแรงจริงๆ ดูแม่นมากเลยใช่ไหมครับ แต่ปลายปี 2023 RSI ก็เกิน 70 เหมือนกัน แล้วขึ้นต่ออีก 11% อยากเชื่อแบบไหน เราก็หาภาพมาโชว์ได้หมด | The turn: a perfect picture, then its opposite |
| 10 | เพราะงั้นอย่าดูทีละภาพครับ ต้องดูทุกครั้งที่เกิดสัญญาณ แล้วถามว่าอีก 20 วันถัดมา ต่างจากช่วงทั่วไปไหม แล้วเทียบกับคนสมมติ 100 คนที่ไม่ดู RSI ซื้อขายบ่อยเท่ากัน แค่คนละวัน ถ้ามีไม่ถึง 5 คนที่ทำได้ดีเท่า RSI ถึงจะนับว่าผ่าน | The test and its pass mark, before any result |
| 11 | เริ่มที่เกิน 70 เกิดขึ้น 324 ครั้ง อีก 20 วันถัดมาเฉลี่ยบวก 0.78% ส่วนช่วงทั่วไปบวก 0.71% ไม่ได้แย่ลงเลยครับ | Result, side one, beside its comparison |
| 12 | แล้วฝั่ง oversold ล่ะ หลุด 30 แล้วซื้อ เกิดขึ้น 150 ครั้ง เฉลี่ยบวก 1.17% ดูดีกว่าฝั่ง 70 นะครับ แต่ใน 100 คนที่ไม่ดู RSI ก็มีประมาณ 17 คนที่ทำได้เท่านี้ เลยยังไม่ผ่าน | Result, side two |
| 13 | ส่วน divergence ฝั่งขายเฉลี่ยบวก 0.48% น้อยกว่าปกติก็จริง แต่ใน 100 คนที่ไม่ดู RSI ก็มีประมาณ 25 คนที่ทำได้เท่านี้ ฝั่งซื้อก็ไม่ผ่านเหมือนกัน | Result |
| 14 | ที่น่าสนใจคือย่อในขาขึ้น เฉลี่ยบวก 1.17% เทียบกับวันขาขึ้นทั่วไป 0.77% อันนี้ผ่านครับ | A result that passes, told as plainly |
| 15 | แต่พอเอาไปลองกับอีก 7 ตัว ไม่ผ่านสักตัวเลย รวมทุกแบบทุกตัว เราทดสอบ 40 แบบ ผ่าน 3 แบบ ทั้งที่ต่อให้ไม่มีอะไรได้ผลเลย บังเอิญก็น่าจะผ่านมาราว 2 แบบอยู่แล้ว | How many tries, how many by luck |
| 16 | งั้นหาเลขเฉพาะของแต่ละตัวเลยสิ เราก็ลองครับ เอาครึ่งแรกมาหาเลขที่ดีที่สุด ทองคำได้ 80 ดูดีมาก แต่พอเอาไปใช้กับครึ่งหลังที่ยังไม่เคยเห็น หรือที่เรียกว่า out-of-sample ข้อดีนั้นหายไปเลย ตัวอื่นก็ไม่ผ่านเหมือนกัน | The viewer's objection, tested |
| 17 | แปลว่า RSI ไร้ประโยชน์ไหม ยังสรุปแบบนั้นไม่ได้ครับ พูดได้แค่ว่าทดสอบแบบนี้ กับข้อมูลชุดนี้ เรายังไม่เห็นหลักฐานว่ามันได้ผลจริง | No more than the evidence |
| 18 | เพราะงั้นครั้งหน้าใครบอกให้ซื้อขายที่เลขไหน ถามกลับไปสามข้อครับ ทดสอบกับอะไร เทียบกับอะไร แล้วลองไปกี่แบบ ถ้าตอบไม่ได้ มันก็ยังเป็นแค่ความเชื่อ แล้วคุณล่ะครับ ใช้เลขอะไรอยู่ | A tool to keep, and the question |

## Short (13 scenes, about 167 s)

The words to learn from, approved by the owner on 2026-12-31. An AI that had never seen the channel wrote it from this
skill alone, and the owner said of it: `เนื่องเรื่องน่าสนใจกว่า เข้าใจง่ายกว่า`. It keeps the kind teacher the owner had asked for the day before (`ผมชอบบทคุณครูใจดีนะ เข้าใจง่ายขึ้นมาก`).
A `script.md` table has one more column than this one, `บนจอ` (what is on screen), as the second script of [example-tool.md](example-tool.md) shows, and may have another for where each number comes from.

| ฉาก · template | เสียงพูด | Job |
|---|---|---|
| s01 · AskHook | หลายคนคงเคยได้ยินสูตรนี้ RSI เกิน 70 ให้ขาย ต่ำกว่า 30 ให้ซื้อ แต่ทำตามแล้ว มันได้ผลจริงไหม ผมเอาราคาจริง 57 ปี มานับให้ดูครับ | The belief in the words people say it, the question, and real prices |
| s02 · LevelGauge | RSI เป็นตัวเลข 0 ถึง 100 มันดูราคาช่วง 14 วันที่ผ่านมา ว่าฝั่งขึ้นหรือฝั่งลงแรงกว่ากัน ถ้าขึ้นมาแรงจนเลขเกิน 70 เขาเรียกว่า overbought ส่วนถ้าลงมาแรงจนต่ำกว่า 30 เขาเรียกว่า oversold ครับ | What it is. Both terms are explained where they are first said |
| s03 · SplitCompare | คนเลยคิดต่อว่า ขึ้นมาแรงขนาดนี้ เดี๋ยวก็ต้องลง เลยขาย ลงมาแรงขนาดนี้ เดี๋ยวก็ต้องเด้ง เลยซื้อ ฟังแล้วก็มีเหตุผลอยู่นะครับ | Why the belief makes sense, told fairly |
| s04 · FlowDiagram | ผมเลยลองนับดูครับ เอาดัชนีหุ้นอเมริกา S&P 500 ตั้งแต่ปี 1970 ทุกครั้งที่ RSI ข้าม 70 หรือหลุด 30 ก็ดูว่าอีก 20 วันทำการ ราคาไปทางไหน แล้วเทียบกับ 20 วันปกติ เพราะปกติหุ้นมันก็ค่อยๆ ขึ้นของมันอยู่แล้ว | The test, before any result, and why an ordinary 20 days is the comparison |
| s05 · AskHook | แต่ต่อให้เลขออกมาดี ผมก็ยังไม่กล้าเชื่อทันทีนะครับ เพราะมันอาจจะแค่ฟลุกก็ได้ เหมือนข้อสอบกากบาท ถ้าเดามั่วกันทั้งห้อง ก็ยังมีคนได้คะแนนดีอยู่ดี | Luck, with something everybody knows |
| s06 · HundredPeople | ผมเลยสมมติคนขึ้นมา 100 คน ซื้อขายจำนวนครั้งเท่ากับ RSI แค่เลือกวันโดยไม่ดู RSI ถ้าใน 100 คนนี้ มีคนทำได้ดีเท่า RSI ไม่ถึง 5 คน ผมถึงจะนับว่าผ่านครับ | Who it is compared with, and the pass mark |
| s07 · GuessCards | ก่อนดูผล ลองทายกันก่อนครับ หลัง RSI ข้าม 70 ผ่านไป 20 วัน ราคาจะลงอย่างที่สูตรบอก หรือว่ายังขึ้นต่อเหมือนวันปกติ | The viewer guesses |
| s08 · SignalBars | คำตอบคือยังขึ้นต่อครับ ขายไปก็ไม่ได้ช่วยอะไร ผ่านไป 20 วัน ราคายังขึ้นต่อเฉลี่ย 0.78% ซึ่งปกติผ่านไป 20 วัน มันก็ขึ้นเฉลี่ย 0.71% อยู่แล้ว แทบไม่ต่างกันเลย | Answer, side one: the verdict before the number |
| s09 · SignalBars | ส่วนฝั่ง 30 ดูดีกว่าครับ ขึ้นเฉลี่ย 1.17% ปกติก็ขึ้นแค่ 0.71% แต่อย่าเพิ่งดีใจนะ เพราะ 100 คนที่ไม่ดู RSI เมื่อกี้ ก็มีราวๆ 16 คนที่ทำได้ดีเท่านี้ ผมตั้งไว้ว่าต้องไม่ถึง 5 ก็เลยยังไม่ผ่าน | Answer, side two: it looks better, so the same comparison again |
| s10 · ResultGrid | แล้วตลาดอื่นล่ะ ผมลองเพิ่มอีก 7 ตัว มีทั้งหุ้นไทย ทองคำ แล้วก็ Bitcoin ลองทั้ง 70 ทั้ง 30 นับรวม S&P 500 ด้วยก็เป็น 16 รอบ ผ่านรอบเดียวครับ คือทองคำฝั่ง 30 แต่จำเรื่องเดาข้อสอบได้ไหม ต่อให้ RSI ไม่ได้ช่วยอะไรเลย ลองตั้ง 16 รอบ ก็มีสิทธิ์ฟลุกผ่านสักรอบได้อยู่แล้ว | "What about other markets?": how many tries, and how many pass by luck |
| s11 · MetricCallout | 70 กับ 30 เป็นแค่เลขตั้งต้นนะครับ บางคนใช้ 80 กับ 20 ผมลองแล้ว ก็ยังไม่ผ่านเลยสักรอบ | The famous numbers are settings: what the next common choice gave |
| s12 · CanSay | ใครใช้ RSI อยู่ ไม่ต้องตกใจนะ ผมไม่ได้บอกว่า RSI ใช้ไม่ได้ วิธีใช้อย่างอื่น ผมยังไม่ได้ลอง ที่พูดได้ตอนนี้ก็คือ ผมยังไม่เห็นหลักฐานที่ชัดพอว่าเห็น 70 แล้วขาย เห็น 30 แล้วซื้อ มันดีกว่าวันปกติครับ | Look after the person who uses it, and say no more than was tested |
| s13 · EndCard | คราวหน้าใครบอกสูตรอะไรมา ลองถามกลับสักคำครับ ว่าเทียบกับวันปกติแล้ว มันดีกว่ากันสักแค่ไหน | One question to keep |

What was left out, and where it went:

- Holding 40 and 60 days, the 30 side passes. It was tried after the result was known, so s12 puts it on screen with the number of tries made that way (96, of which
  4 passed, about 5 expected by luck). Spoken, the clip would run past 3 minutes; the owner chose the screen.
- The formula, the coin of the older Short, divergence and each market's own levels wait for the long video or their own Shorts. None was squeezed in.
- The date range and `ไม่รวมปันผล fee และ slippage` stay on screen through every result.
