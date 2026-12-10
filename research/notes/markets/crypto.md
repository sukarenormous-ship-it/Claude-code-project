---
type: market
---
# Crypto

ตลาดที่เริ่มก่อนตามแผน `research/research-graph-plan.md` ข้อมูลราคา funding และ open interest ดึงได้จาก environment นี้

<!-- backlinks:start -->
## ลิงก์ย้อนกลับ

สร้างด้วย `vault.py sync` อย่าแก้ส่วนนี้ด้วยมือ

- market ← [wallet เป็นตะกร้า: เหรียญที่มีเจ้าของกลุ่มเดียวกันถูกขายพร้อมกันในวันที่มีการบังคับปิดสถานะ แล้วส่วนที่ขยับเกินกลับ](../../ideas/I-078.md)
- market ← [Kimchi premium เป็นมาตรวัดแรงซื้อที่ติดอยู่ในประเทศ: premium สูงทำนายการกลับตัวของราคา BTC ทั่วโลกใน 2–15 วัน](../../ideas/I-079.md)
- market ← [Coinbase premium ช่วงที่ระบบโอนเงินดอลลาร์ปิด: ส่วนต่าง BTC-USD กับ BTC-USDT กว้างช่วงสุดสัปดาห์และวันหยุดธนาคารสหรัฐฯ แล้วหดเมื่อระบบเปิด](../../ideas/I-081.md)
- market ← [การ mint stablecoin หลังราคาลง: ทดสอบ push กับ pull ของ Griffin & Shams ซ้ำด้วย supply รายวันของ USDT และ USDC ช่วง 2019–2026](../../ideas/I-082.md)
- market ← [ปลายไตรมาสทุนของ arbitrageur ตึง: ส่วนเบี่ยง ρ ของ perpetual กว้างในวันท้ายไตรมาส แล้วหดต้นไตรมาสใหม่](../../ideas/I-083.md)
- market ← [ใต้ตัวเลขกลมหลังวัน mint ก้อนใหญ่: ทดสอบ discontinuity ของ Griffin & Shams ซ้ำกับ BTC ช่วงหลัง 2019](../../ideas/I-084.md)
- market ← [spot bitcoin ETF คือการพิมพ์แบบใหม่: ผู้สร้างหน่วยซื้อ BTC ในหน้าต่างราคาอ้างอิงก่อนปิดตลาดหุ้นสหรัฐฯ ราคาถูกดันในหน้าต่างนั้นแล้วกลับข้ามคืน](../../ideas/I-085.md)
- market ← [ρ ฝั่งลบค้างนานในเหรียญที่ยืม spot มา short ไม่ได้: arbitrage ของ perpetual ที่ทำได้ทางเดียว](../../ideas/I-086.md)
- market ← [ชั่วโมงที่ราคาอ้างอิงแบบมี clamp กับแบบ F = S อ่านคนละทาง: ทดสอบว่า premium เดินเข้าหาสูตรไหน](../../ideas/I-087.md)
- market ← [perpetual สองตลาดของเหรียญเดียวกัน: ส่วนต่าง Binance กับ OKX ถูกดึงด้วยผลต่างของ funding และกว้างเมื่อหลักประกันย้ายข้ามตลาดช้า](../../ideas/I-088.md)
- market ← [ส่วนร่วมของ ρ ข้ามเหรียญเป็นมาตรวัด leverage ที่แออัด: ρ ร่วมสูงทำนายการบังคับปิดสถานะและผลตอบแทนติดลบ](../../ideas/I-090.md)
- market ← [ก่อนเวลาเก็บ funding: ผู้ถือ perpetual ปิดสถานะเพื่อเลี่ยงการจ่ายแล้วเปิดใหม่ premium ขยับตามเครื่องหมายของ funding แล้วกลับหลังเวลาเก็บ](../../ideas/I-091.md)
- market ← [สัดส่วนคำสั่งเลขกลมรายวันเป็นมาตรวัดรายย่อยที่แห่เข้า: เหรียญที่สัดส่วนนี้พุ่งกลับตัวใน 2–15 วัน](../../ideas/I-093.md)
- market ← [ขอบ 15 นาทีที่ตรงกับการบังคับปิดสถานะ: imbalance ตอนเปิดแท่งทำนายการกลับตัว ไม่ใช่การไปต่อ](../../ideas/I-094.md)
- market ← [หน้าต่างหาราคาชำระของ Deribit ตอนหมดอายุ: แรงปิด hedge ดันราคาในหน้าต่างนั้นแล้วกลับ (ย้ายโครงวันหมดอายุ SET50 มา crypto)](../../ideas/I-095.md)
- market ← [เหรียญหลักประกันที่ราคาหลุดบน exchange ที่ใช้ oracle ภายใน: ผู้ถูกบังคับขายอยู่ที่เดียว ราคากลับเมื่อถอนและไถ่ถอนได้](../../ideas/I-096.md)
- market ← [ความกว้างของแถบที่ arbitrage ไม่ทำงานระหว่างสองตลาด วัดเป็นรายวัน: แถบกว้างบอกว่าทุนของ arbitrageur ตึง และทำนาย ρ ของ perpetual ที่เบี่ยงมากและหดช้า](../../ideas/I-097.md)
- market ← [วัดการบังคับปิดสถานะจากการหายไปของ open interest แทน stream ที่ถูกจำกัด แล้วทดสอบการกลับตัวหลังชั่วโมงที่ขายบังคับมาก](../../ideas/I-098.md)
- market ← [เข้าเทรดส่วนต่างข้ามตลาดเฉพาะตอนที่ช่องทางโอนกลับมาเปิด: ส่วนต่างของ CeFi ที่หยุดถอนกับตลาดอื่นหลัง cascade](../../ideas/I-100.md)
- market ← [วัน USDT mint ก้อนใหญ่เป็นสัญญาณความต้องการที่ยังไหลเข้า: ราคา BTC ขึ้นต่อหลายวันเพราะคำสั่งซื้อที่ทยอยเข้า ไม่ใช่เพราะผู้ออกพยุงราคา](../../ideas/I-101.md)
- market ← [ρ ร่วมสูงทำนายความผันผวนและหางทั้งสองฝั่ง ไม่ใช่ทิศ: leverage ที่แออัดขยายแรงกระแทกไม่ว่าทิศไหน](../../ideas/I-102.md)
- market ← [ตลาดตั้งราคาการจ่าย funding ครบไหม: premium ของ perpetual กระโดดที่เวลาเก็บเท่ากับ f หรือน้อยกว่า](../../ideas/I-103.md)
- market ← [อัตรา supply และ borrow ของ stablecoin บน Aave ย้อนหลัง](../data/aave-stablecoin-rates.md)
- market ← [ประวัติรายการเหรียญที่ยืมได้ใน margin ของ Binance](../data/binance-margin-borrowable.md)
- market ← [Binance bulk data: ราคา funding rate และ metrics ของ futures ย้อนหลัง](../data/binance-vision-bulk.md)
- market ← [Coinbase public API: รายการเหรียญที่ซื้อขายได้ (ใช้ดูวันเข้าและออกจากตลาด)](../data/coinbase-public-api.md)
- market ← [เหตุการณ์บังคับปิดสถานะ (liquidation) รายเหรียญ](../data/crypto-liquidation-events.md)
- market ← [DefiLlama: supply ของ stablecoin รายเหรียญและรายเชน (mint และ burn)](../data/defillama-stablecoins.md)
- market ← [Deribit public API: futures และ options ของ BTC และ ETH (basis, implied vol, วันหมดอายุ)](../data/deribit-public-api.md)
- market ← [ตารางเหตุการณ์หยุดและเปิดการถอนเงินของ exchange พร้อมเวลา](../data/exchange-withdrawal-events.md)
- market ← [ราคาและ L2 order book ของ Hyperliquid](../data/hyperliquid-market-data.md)
- market ← [ราคา BTC/KRW ย้อนหลังจาก exchange เกาหลี (Upbit, Bithumb)](../data/korea-crypto-prices.md)
- market ← [ราคารายนาทีของ liquid staking token บน DEX หรือ exchange อื่น](../data/liquid-staking-prices.md)
- market ← [อัตราไถ่ถอนและคิว unstake ของ liquid staking token (WBETH, BNSOL, stETH)](../data/liquid-staking-redemptions.md)
- market ← [OKX public API: funding rate history ราคา และ open interest](../data/okx-public-api.md)
- market ← [การถือครองของ wallet รายเหรียญ ณ วันหนึ่ง (on-chain)](../data/onchain-wallet-holdings.md)
- market ← [ตาราง token unlock (vesting) รายเหรียญ](../data/token-unlock-schedules.md)
- market ← [เงินไหลรายวันและวิธีสร้างหน่วยของ spot bitcoin ETF สหรัฐฯ](../data/us-spot-bitcoin-etf-flows.md)
- market ← [ค่าธรรมเนียมการโอนรายวันของ chain ที่ใช้โอน USDT (Ethereum, Tron)](../data/usdt-chain-transfer-fees.md)
- market ← [Trading and Arbitrage in Cryptocurrency Markets](../../papers/cards/2019-makarov-crypto-arbitrage.md)
- market ← [Is Bitcoin Really Untethered?](../../papers/cards/2020-griffin-tether-bitcoin.md)
- market ← [Fundamentals of Perpetual Futures](../../papers/cards/2022-he-perpetual-futures-fundamentals.md)
- market ← [The Quarter-Hour Effect: Periodic Algorithmic Trading and Return Predictability in Cryptocurrency Futures](../../papers/cards/2026-kim-quarter-hour-effect.md)
- market ← [Same Shock, Same Assets, Different Microstructure: A Comparative Analysis of CeFi and DeFi Venue Performance During the October 10, 2025 Cryptocurrency Cascade](../../papers/cards/2026-lim-october-2025-liquidation-cascade.md)
<!-- backlinks:end -->
