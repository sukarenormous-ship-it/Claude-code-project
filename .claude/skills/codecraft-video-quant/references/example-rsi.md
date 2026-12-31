# Worked example: one topic, a long video and a Short

Read at steps 1 and 2 with [narrative.md](narrative.md). The user named this script the model for the
channel (2026-12-30). Copy the shape and the tone, never the sentences or the numbers: another topic
needs its own data and its own test. The right-hand column says what each scene is for.

Data: 8 markets, daily closes, earliest 1970, to December 2026. Entry one day after the signal, average
return of the next 20 trading days against an ordinary 20 days, pass = the same signals moved to other dates
do this well less than 5% of the time.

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
- S&P 500 ปี 1970 ถึง 2026 ถือ 20 วัน: ข้าม 70 แล้วขาย 324 ครั้ง ไม่ผ่าน · หลุด 30 แล้วซื้อ 150 ครั้ง ไม่ผ่าน (17 จาก 100 คน) [ทำเอง: data/rsi_summary.json]
- 8 ตัว 16 แบบ ผ่าน 1 แบบ [ทำเอง: data/rsi_summary.json]

ยังไม่รู้
- ทำไมฝั่ง 30 ถึงผ่านเมื่อถือ 40 กับ 60 วัน: ลองทีหลัง ยังไม่ได้ลองกับข้อมูลใหม่

## โครงเรื่อง

แก่น: ดูจบแล้ว คนดูจะบอกเพื่อนได้ว่า 70 กับ 30 เป็นแค่เส้นที่ขีดไว้ ลองกับข้อมูลจริงแล้วยังไม่เห็นว่าซื้อขายตามมันแล้วได้เปรียบ
คนดู: มีแอปเทรด เคยเห็น RSI ใต้กราฟ ไม่เคยรู้ว่าคิดยังไง

บันได
1. สิ่งที่ได้ยินกัน: เกิน 70 ให้ขาย ต่ำกว่า 30 ให้ซื้อ (คนดูเคยได้ยินแล้ว)
2. RSI คือเลข 0 ถึง 100 ที่บอกว่า 14 วันที่ผ่านมาฝั่งไหนแรงกว่า · คำใหม่: overbought, oversold
3. จะรู้ว่าจริงไหม ต้องนับทุกครั้งที่เกิด แล้วเทียบกับช่วงปกติ
4. ผลดีครั้งเดียวอาจฟลุก: คนโยนเหรียญ → 100 คนที่ไม่ดู RSI → เกณฑ์ไม่ถึง 5 คน
5. ผลฝั่ง 70 · ผลฝั่ง 30
6. ลองอีก 7 ตัว
7. สรุปได้แค่ไหน และคำถามที่เอาไปใช้ต่อ

เอา / เก็บ / ไม่เอา
- เอา: เลข 0 ถึง 100, 14 วัน, เส้น 70 กับ 30, overbought กับ oversold
- เก็บไว้คลิปยาว: สูตร RS, ที่มาจาก Wilder, divergence, 80 กับ 20
- เก็บไว้เป็นคลิปของมันเอง: ดูเทรนด์ก่อน, หาเลขเฉพาะของแต่ละตัว
- ไม่เอา: failure swing, ข้ามเส้น 50, ช่วงของ Cardwell เพราะยังไม่ได้ทดสอบ และคนดูใหม่ไม่ได้ใช้ บอกไว้ในคำอธิบายคลิป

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

## Short (2 min 18 s, longer than the preset: the user puts a complete piece before the length)

The words to learn from. The user chose this way of talking on 2026-12-30, asked for a kinder teacher, and said of the result: `ผมชอบบทคุณครูใจดีนะ เข้าใจง่ายขึ้นมาก`.

| Beat | Speech | Job |
|---|---|---|
| 1 | ใครๆ ก็บอกว่า RSI เกิน 70 ให้ขาย ต่ำกว่า 30 ให้ซื้อ แล้วมันจริงเหรอครับ เดี๋ยวผมพาไปดู | The belief, the question, an offer to look together |
| 2 | รู้จัก RSI กันก่อนนะครับ มันเป็นเลข 0 ถึง 100 ดูย้อนไป 14 วันว่าฝั่งขึ้นหรือฝั่งลงแรงกว่ากัน เกิน 70 คือขึ้นมาแรง เขาเรียก overbought ต่ำกว่า 30 คือลงมาแรง เรียก oversold คนเลยเชื่อว่า ขึ้นมาขนาดนี้เดี๋ยวก็ลง ลงมาขนาดนี้เดี๋ยวก็เด้ง ฟังดูก็มีเหตุผลใช่ไหมครับ | What it is, and why the belief makes sense |
| 3 | ผมเลยเอา S&P 500 ดัชนีหุ้นของอเมริกา ตั้งแต่ปี 1970 มาลองให้ดู ว่าทุกครั้งที่ RSI ทะลุ 70 หรือหลุด 30 ผ่านไป 20 วันราคาเป็นยังไง | The test |
| 3a | แต่มีเรื่องนึงต้องระวังครับ คือมันอาจจะแค่ฟลุก เหมือนให้คนเยอะๆ มาโยนเหรียญ ก็ต้องมีบางคนได้หัวติดกันหลายที ทั้งที่ไม่ได้เก่งอะไร | Luck, with something everybody knows |
| 3a | ผมเลยสมมติคนขึ้นมา 100 คน ซื้อขายกี่ครั้งก็เท่ากัน แค่เลือกวันโดยไม่ดู RSI ต้องมีไม่ถึง 5 คนในนี้ที่ทำได้ดีเท่า RSI ผมถึงจะนับว่า RSI ผ่าน | Who it is compared with, and the pass mark |
| 3b | ลองทายเล่นๆ ดูก่อนครับ ขายตอน 70 กับซื้อตอน 30 อันไหนได้ผลกว่ากัน | The viewer guesses |
| 4 | ดูฝั่ง 70 ก่อนนะครับ ขายไปก็ไม่ได้ช่วยอะไร ผ่านไป 20 วันราคายังขึ้นต่อเฉลี่ย 0.78% ซึ่งปกติผ่านไป 20 วันมันก็ขึ้นเฉลี่ย 0.71% อยู่แล้ว เห็นไหมครับ แทบไม่ต่างกันเลย | Answer, side one: the verdict before the number |
| 5 | ส่วนฝั่ง 30 ดูดีกว่าครับ ขึ้นเฉลี่ย 1.17% แต่อย่าเพิ่งดีใจนะ เพราะ 100 คนที่ไม่ดู RSI เมื่อกี้ ก็มีราวๆ 17 คนที่ทำได้ดีเท่านี้ ผมตั้งไว้ว่าต้องไม่ถึง 5 ก็เลยยังไม่ผ่าน | Answer, side two |
| 5 | พอลองซื้อแล้วถือ 40 กับ 60 วันดู ดันผ่านเฉยเลย แต่ผมยังไม่กล้าเชื่อนะครับ เพราะมาลองตอนที่รู้แล้วว่า 20 วันไม่ผ่าน เหมือนเปลี่ยนกติกาหลังรู้ผลแล้ว อาจจะดีจริงหรือฟลุกก็ได้ ต้องไปลองกับข้อมูลใหม่ก่อน | A result that passes, and why not to trust it yet |
| 6 | ทีนี้ผมลองหลายๆ ตัวเลยครับ หุ้น ดัชนี กองทุน ทอง Bitcoin รวมแล้ว 8 ตัว ลองทั้ง 70 ทั้ง 30 ก็เป็น 16 รอบ ผ่านแค่รอบเดียว คือทองตอนหลุด 30 จำเรื่องโยนเหรียญได้ไหมครับ ลองไปตั้ง 16 รอบ ต่อให้ RSI ไม่ช่วยอะไรเลยก็น่าจะมีฟลุกผ่านสักรอบอยู่แล้ว | "What about other markets?" |
| 7 | ใครใช้ RSI อยู่ไม่ต้องตกใจนะครับ ผมไม่ได้บอกว่ามันใช้ไม่ได้ แค่ไม่ใช่ว่าเห็น 70 ปุ๊บต้องขาย เห็น 30 ปุ๊บต้องซื้อ | Look after the person who uses it |
| 7 | คราวหน้าใครบอกว่าถึงเลขนี้ให้ซื้อ เลขนี้ให้ขาย ลองถามเขากลับดูครับ ว่าเคยลองจริงๆ หรือยัง แล้วลองไปกี่รอบ แค่สองคำถามนี้ก็ช่วยเราได้เยอะแล้วครับ | Two questions to keep |

Other holding periods gave another answer for the 30 side (5 and 10 days fail, 40 and 60 pass), so the
voice says it, with the warning that it was tried afterwards: a listener never sees small print. The date range and `ไม่รวมปันผล fee และ slippage` stay on screen through every result. The pullback,
divergence and own-level tests became their own Shorts instead of being squeezed into this one.
