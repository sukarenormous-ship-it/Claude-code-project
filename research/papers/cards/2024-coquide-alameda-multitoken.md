# Inside Alameda Research: A Multi-Token Network Analysis

- **ผู้เขียน:** Célestin Coquidé, Rémy Cazabet (Univ Lyon, LIRIS), Natkamon Tovanich (CREST, École Polytechnique)
- **ปีและที่เผยแพร่:** กันยายน 2024 · arXiv 2409.10949 (หมวด cs.SI) ตาม OpenAlex ตีพิมพ์ในชุด Studies in Computational Intelligence ปี 2025 (W4403322908) ยังไม่ได้เปิดฉบับตีพิมพ์
- **ลิงก์:** https://arxiv.org/abs/2409.10949
- **ประเภท:** งานจากสาขาอื่น (network science)
- **ตอบคำถามใน watchlist:** Q1 (เครือข่ายการโอนหลาย token), Q2 (การสะสมและกระจาย token ของผู้เล่นรายใหญ่ก่อนล้ม ซึ่งเป็น flow ที่ไม่ได้มาจากพื้นฐานของ token)
- **สถานะการตรวจ:** อ่านฉบับเต็มแล้ว (12 หน้า ทุกหัวข้อ ตาราง 1 และรูป 1–5) เลขหน้าคือเลขที่พิมพ์ไว้หัวหน้า
- **วันที่ทำการ์ด:** 2026-12-10

## ทำอะไร
สร้างเครือข่ายการโอน token รอบบัญชีของกองทุนบน Ethereum โดยเน้น 27 บัญชีที่ Etherscan ติดป้ายว่าเป็นของ Alameda Research แล้วใช้ PageRank และ CheiRank ดูว่าใครเป็นผู้ "สะสม" และใครเป็นผู้ "กระจาย" token แต่ละตัว ผลหลักคือ Alameda เปลี่ยนจากผู้กระจาย (ก่อนพฤศจิกายน 2020) เป็นผู้สะสมจนถึงตุลาคม 2022 และสลับไปมาแรงช่วงล้มละลายพฤศจิกายน 2022 และสะสม FTT ตามที่สื่อรายงาน (Section 5.2, หน้า 10–11)

งานนี้ **ไม่ได้ทดสอบกับราคาหรือผลตอบแทน**

## ทำที่ไหน
- **บัญชีตั้งต้น:** 65 บัญชีที่ Etherscan ติดป้าย "fund" ในจำนวนนี้ 27 บัญชีเป็นของ Alameda (บัญชีที่ 18 และ 21 มีป้ายว่า Binance Deposit และ WBTC Merchant Deposit) (Section 3, หน้า 3)
- **รายการโอน:** ดึงจาก Alchemy Transfer API ทุกการโอนเข้าและออกจากบัญชีเหล่านี้ ถึงสิ้นมีนาคม 2023 ช่วงที่วิเคราะห์คือมกราคม 2018 ถึงมีนาคม 2023 (หน้า 3 และ 6)
- **ป้ายชื่อ:** scrape หน้า address ของ Etherscan ได้ป้าย 3,627 จาก 68,907 address (5.26%) และรู้ว่า address ไหนเป็น EOA หรือ contract รวม address เป็น entity ด้วยเครื่องหมาย ":" ในป้าย (เช่น "Uniswap V3: YFI") ได้ 1,082 entity (หน้า 3–4)
- **กรอง spam token:** ตรวจมือ 500 token ที่มีรายการมากสุด และใช้รายชื่อ token ที่ Etherscan ยืนยัน เหลือ 1,473,736 การโอน, 65,403 address, 835 token (หน้า 4)
- **ฟรีหรือเสีย:** Etherscan ดูได้ฟรีแต่ผู้เขียนใช้วิธี scrape ส่วน Alchemy มีแบบฟรีที่จำกัดปริมาณ (จากความจำ ยังไม่ได้ตรวจ)

## ทำอย่างไร
1. **Multi-token network (MTN)** (Section 4, หน้า 4) node คือคู่ (ผู้ใช้, token) ไม่ใช่ผู้ใช้อย่างเดียว เส้น (u′,t) → (u,t) มีน้ำหนักเท่าจำนวนครั้งที่ u′ ส่ง token t ให้ u เส้นจึงเชื่อมได้เฉพาะ node ของ token เดียวกัน ยืมโครงนี้มาจากเครือข่ายการค้าโลกหลายสินค้า ผู้เขียนให้เหตุผลว่า *"Due to the presence of different natures of tokens, edge weights are based on the number of transactions rather than the token’s value."* (หน้า 4)
2. **Backbone** ตัดเส้นที่ไม่สำคัญด้วยวิธี multi-scale backbone ที่ α = 0.001 (สมการ 2–5, หน้า 5)
3. **PageRank (สะสม) และ CheiRank (กระจาย)** ของแต่ละคู่ (u,t) แล้วรวมเป็นค่าต่อผู้ใช้หรือต่อ token (สมการ 6)
4. **PageRank-CheiRank Trade Balance (PCTB)** B = (p* − p)/(p* + p) โดย p* คือ CheiRank (สมการ 7–8, หน้า 6)
5. **Louvain** หากลุ่ม และวิเคราะห์แบบ snapshot รายปี รายเดือน รายวัน

## ต่างจากวิธีทั่วไปตรงไหน
- แยก node ตาม token ทำให้เห็นว่าบัญชีเดียวกันสะสม token หนึ่งแต่กระจายอีก token หนึ่งในเวลาเดียวกัน
- ใช้ป้ายชื่อจาก explorer แยก exchange, DEX pool, protocol และกองทุน ออกจากกัน ก่อนตีความ ซึ่งงานเครือข่ายการโอนส่วนใหญ่ไม่ได้ทำ
- เป็น ego network รอบผู้เล่นที่รู้ชื่อ ไม่ใช่ทั้ง chain

## ผลและข้อจำกัด
ตัวเลขทั้งหมดเป็นของผู้เขียน
- **ขนาด (Table 1, หน้า 7):** N = 83,570 node, ผู้ใช้ 64,125, token 603, เส้น 95,465, ความหนาแน่น 1.8 × 10⁻⁴ (ตัวเลข token 603 ใน Table 1 ไม่ตรงกับ 835 หลังกรองในหน้า 4 งานไม่ได้อธิบาย)
- **โครงสร้าง (หน้า 6–7):** มี SCC 570 กลุ่ม 54% มีบัญชี Alameda อยู่ด้วย SCC ใหญ่สุดเป็นของ ETH Louvain ได้ 16 กลุ่ม modularity 0.81
- **ใครเด่น (รูป 2, หน้า 7–8):** ผู้ใช้อันดับต้นเป็นกองทุน (Alameda, Jump Trading) และ exchange (Binance, FTX) token อันดับต้นคือ ETH, USDC, USDT ส่วน token อื่นมีคะแนนต่ำกว่า 1% อันดับผู้ใช้ตาม PageRank กับ CheiRank คล้ายกันน้อย (RBO = 0.24) แต่ของ token คล้ายกันมาก (0.67)
- **Backbone (รูป 3, หน้า 7–9):** เป็นแบบ hub-and-spoke มี Alameda และ Jump Trading เป็นศูนย์กลางคนละฝั่ง บางกลุ่มทำ swap กับ DEX (Alameda 23 กับ Uniswap V2 และ SushiSwap) บางกลุ่มเชื่อมกับ exchange (Alameda 5 โอน USDC เข้า FTX Exchange)

ข้อสังเกตจากการอ่าน:
- **เครื่องหมายของ PCTB ขัดกันเองในงาน** ข้อความในหน้า 6 เขียนว่า *"A positive (resp. negative) balance score is associated with an accumulating (spreading) behavior since the Pagerank contribution is higher (lower) than the CheiRank contribution."* แต่สมการ 7 ใช้ CheiRank ลบ PageRank ซึ่งได้ค่าบวกเมื่อกระจาย และหน้า 11 เขียนว่า *"GRT, USDP, TUSD, and DAI are the tokens Alameda accumulates the most (highly negative PCTB values)"* ซึ่งตรงกับสมการ ไม่ตรงกับหน้า 6 ผู้ที่จะยกผล "สะสม/กระจาย" ไปใช้ควรยึดสมการ 7
- น้ำหนักเส้นเป็นจำนวนครั้ง ไม่ใช่มูลค่า บัญชีที่โอนก้อนใหญ่ไม่กี่ครั้งจึงดูเล็ก
- ยังไม่ได้ตรวจเรื่องความครบถ้วนของบัญชี: ใช้เฉพาะ 27 บัญชีที่ Etherscan รู้จัก บัญชีที่ไม่มีป้ายไม่อยู่ในงาน

## สายที่มา
- ต่อยอดจาก: Coquidé, Lages, Shepelyansky (2020) เรื่อง contagion ในเครือข่ายการค้าโลก (ที่มาของ PCTB), Ermann & Shepelyansky (2015) Google matrix ของเครือข่ายการค้าหลายสินค้า, Chen et al. (2020) "Traveling the token world", Conlon, Corbet, Hou (2024) เรื่อง contagion ตอน FTX ล้ม
- งานต่อของกลุ่มเดียวกัน: "Analysis of ego multi-token transfer networks: a multilayer approach" (Applied Network Science 2025, OpenAlex W4413628343) ยังไม่ได้อ่าน
- ผู้เขียนเสนอต่อเอง: community detection ตามเวลา, anomaly detection และ stream graph (Section 6)

## แปลงเป็นการเทรดได้ไหม
งานนี้ไม่ได้ทดสอบ แต่ให้เครื่องมือที่ตรงกับคำถาม flow: ค่า PCTB ราย (ผู้เล่น, token) ต่อเดือนบอกว่าผู้เล่นที่ติดป้ายกำลังสะสมหรือระบาย token ไหน ถ้าผู้เล่นนั้นถูกบังคับขาย (เช่น ใกล้ล้ม) token ที่เขาสะสมไว้มากคือ token ที่จะโดนเทขาย ซึ่งเป็นกลไก flow ไม่ใช่พื้นฐาน ยังไม่มีใครในงานนี้ทดสอบว่า PCTB นำราคาหรือไม่ ความถี่รายเดือนของงานยาวกว่ากรอบ 2–15 วันของผู้อ่าน ต้องย่อหน้าต่างเป็นรายสัปดาห์

## ช่องว่างสำหรับรายย่อย
- **ข้อมูล:** ป้ายชื่อ address จาก Etherscan หรือ Blockscout และรายการโอนจาก API ฟรีทำซ้ำได้ในระดับ ego network ของผู้เล่นไม่กี่ราย
- **ยังไม่มีใครทำ (ในงานนี้):** ใช้ PCTB ของกองทุนและ market maker ที่ติดป้ายหลายรายพร้อมกัน แล้วดูผลตอบแทน 2–15 วันถัดไปของ token ที่ถูกสะสมหรือถูกระบาย
- **ข้อควรระวัง:** การโอนเข้า exchange ไม่ได้แปลว่าขาย และการโอนออกไม่ได้แปลว่าซื้อ งานนี้ไม่ได้แยกเรื่องนี้
