# ดัชนีงานวิจัย

การ์ดทั้งหมดอยู่ใน `cards/` สรุปแต่ละรอบอยู่ใน `updates/` คำถามที่ใช้คัดงานอยู่ใน `.claude/skills/paper-watch/watchlist.md`

ไอเดียต่อยอดจากทุกการ์ดอยู่ใน [สมุดไอเดีย](../ideas.md) (ไอเดียละหนึ่งไฟล์ใน `research/ideas/`) ซึ่งจัดการด้วยสกิล idea-lab

สถานะการตรวจ: **เต็ม** = อ่านฉบับเต็มแล้ว · **บางส่วน** = อ่านฉบับเต็มบางส่วน หรือคนละฉบับกับที่ตีพิมพ์ · **บทคัดย่อ** = อ่านบทคัดย่อ · **ทุติยภูมิ** = รู้จากแหล่งอื่นที่เล่าถึงงานนั้น

งานหนึ่งชิ้นอาจอยู่หลายคำถาม งานที่ยังไม่มีการ์ดแต่จดไว้แล้วอยู่ในหัวข้อ "งานที่รอทำการ์ด" ของ [updates/2026-12-09-q1-backfill.md](updates/2026-12-09-q1-backfill.md) และ [updates/2026-12-09-deep-read.md](updates/2026-12-09-deep-read.md)

## Q1 — ความสัมพันธ์ระหว่างหุ้นที่ไม่ได้มาจากราคา

| ปี | งาน | ทำอะไร (หนึ่งบรรทัด) | สถานะ | การ์ด |
|---|---|---|---|---|
| 2014 | Anton & Polk — Connected Stocks | การถือร่วมของกองทุนรวมเชิงรุกทำให้หุ้นเคลื่อนไหวร่วมเกินพื้นฐาน แล้วกลับตัว เทรดแบบ cross-stock reversal | เต็ม | [การ์ด](cards/2014-anton-connected-stocks.md) |
| 2026 | Robot Wealth (Longmore) — Statistical Arbitrage for Independent Traders (6 ตอน) | ต้นทางจริงของท่อโหวต triangulated: เลือกคู่ แปลง spread เป็นโหวตรายหุ้น ถ่วงด้วยคุณภาพ (บทความสายปฏิบัติ) | เต็ม | [การ์ด](cards/2026-robotwealth-triangulated-series.md) |
| 2026 | Donets — Institutional Co-Holdings Geometries | PCA บน active weight (w − m) ถ่วง AUM จาก 13F รายไตรมาส จัดแนวข้ามเวลาด้วย Generalized Procrustes (วิทยานิพนธ์ปริญญาตรี) | เต็ม | [การ์ด](cards/2026-donets-coholdings-geometries.md) |
| 2025 | Gabaix, Koijen, Richmond, Yogo — Asset Embeddings | เรียนรู้เวกเตอร์ของหุ้นจากการถือครองของนักลงทุน ด้วย PCA, Word2Vec และ BERT | เต็ม | [การ์ด](cards/2025-gabaix-asset-embeddings.md) |
| 2026 | Huang & Fan — Cross-Stock Predictability via LLM-Augmented Semantic Networks | ให้ LLM จัดประเภทเส้นในเครือข่าย 10-K แล้วตัดคู่แข่งออก ทำให้สัญญาณ spread ดีขึ้น | เต็ม | [การ์ด](cards/2026-huang-llm-semantic-networks.md) |
| 2026 | Yılkı — Supply Chain Propagation of Textual Signals | ส่ง embedding ของ MD&A ไปตามกราฟซัพพลายเชน แล้วทำนายผลตอบแทนรายเดือน | เต็ม | [การ์ด](cards/2026-yilki-supply-chain-text-embeddings.md) |
| 2024 | Molinari et al. — Interpretable Company Similarity with SAEs | แยก feature ภายใน LLM จาก 10-K ด้วย sparse autoencoder จัดกลุ่มได้ดีกว่า SIC และอธิบายได้ว่าทำไม | เต็ม | [การ์ด](cards/2024-molinari-sae-company-similarity.md) |
| 2023 | Vamvourellis et al. — Company Similarity using LLMs | embedding ของ 10-K Item 1 หาคู่ที่ผลตอบแทนเคลื่อนไหวร่วมกันได้ดีกว่า GICS | เต็ม | [การ์ด](cards/2023-vamvourellis-company-similarity-llm.md) |
| 2026 | Hoberg et al. — Website Text Competitor Networks | Doc2Vec บนข้อความเว็บไซต์บริษัท สร้างเครือข่ายคู่แข่งที่รวมบริษัทนอกตลาด | เต็ม | [การ์ด](cards/2026-hoberg-website-competitor-networks.md) |
| 2008 | Cohen & Frazzini — Economic Links and Predictable Returns | ผลตอบแทนของลูกค้ารายใหญ่ (จากการเปิดเผยตาม SFAS 131) ทำนายผลตอบแทนเดือนถัดไปของซัพพลายเออร์ | เต็ม | [การ์ด](cards/2008-cohen-economic-links.md) |
| 2020 | Ali & Hirshleifer — Shared Analyst Coverage | หุ้นที่มีนักวิเคราะห์ร่วมกันทำนายกันเอง และอธิบาย spillover แบบอื่นเกือบหมด (ฉบับ working paper 2019) | เต็ม | [การ์ด](cards/2020-ali-shared-analyst-coverage.md) |
| 2023 | Pinchuk — Customer Momentum | ทดสอบซ้ำถึงปี 2018: ผลอ่อนลงหลังปี 2004 และส่วนหนึ่งมาจาก lead-lag จากหุ้นใหญ่ไปหุ้นเล็ก | เต็ม | [การ์ด](cards/2023-pinchuk-customer-momentum.md) |
| 2026 | Robot Wealth (Longmore) — The Wisdom of Very Small Crowds | ท่อโหวตแบบ triangulated: ความสม่ำเสมอมีความหมายเมื่อมีความลึกพอ (บทความสายปฏิบัติ) | เต็ม | [การ์ด](cards/2026-robotwealth-small-crowds.md) |
| 2022 | Dolphin, Smyth, Dong — Stock Embeddings | Word2Vec บนหุ้นที่ผลตอบแทนใกล้กัน (ยังมาจากราคา) แต่โครงยกไปใช้กับข้อมูลนอกราคาได้ | เต็ม | [การ์ด](cards/2022-dolphin-stock-embeddings.md) |

## Q2 — การเบี่ยงของราคามาจาก flow หรือจากพื้นฐาน

| ปี | งาน | ทำอะไร (หนึ่งบรรทัด) | สถานะ | การ์ด |
|---|---|---|---|---|
| 2014 | Anton & Polk — Connected Stocks | flow ของกองทุนผู้ถือร่วมคือกลไกของการเคลื่อนไหวร่วมที่กลับตัว (ใช้กรณีอื้อฉาวกองทุนปี 2003 เป็นการทดลองธรรมชาติ) | เต็ม | [การ์ด](cards/2014-anton-connected-stocks.md) |
| 2017 | Da & Shive — ETFs and Asset Return Correlations | turnover ของ ETF ทำให้หุ้นในตะกร้าเคลื่อนไหวร่วมเกินพื้นฐาน และกลับตัวใน 1–2 วัน | เต็ม | [การ์ด](cards/2017-da-etf-comovement.md) |
| 2026 | Robot Wealth (Longmore) — The Wisdom of Very Small Crowds | ท่อโหวตแบบ triangulated: ความสม่ำเสมอมีความหมายเมื่อมีความลึกพอ (บทความสายปฏิบัติ) | เต็ม | [การ์ด](cards/2026-robotwealth-small-crowds.md) |

## Q3 — spread ที่ชนะค่าธรรมเนียมของรายย่อย

| ปี | งาน | ทำอะไร (หนึ่งบรรทัด) | สถานะ | การ์ด |
|---|---|---|---|---|
| 2026 | Robot Wealth (Longmore) — Statistical Arbitrage for Independent Traders (6 ตอน) | (ดู Q1) ตัวเลขในซีรีส์ยังไม่หักต้นทุน | เต็ม | [การ์ด](cards/2026-robotwealth-triangulated-series.md) |
| 2008 | Cohen & Frazzini — Economic Links and Predictable Returns | ผลตอบแทนของลูกค้ารายใหญ่ (จากการเปิดเผยตาม SFAS 131) ทำนายผลตอบแทนเดือนถัดไปของซัพพลายเออร์ | เต็ม | [การ์ด](cards/2008-cohen-economic-links.md) |
| 2020 | Ali & Hirshleifer — Shared Analyst Coverage | หุ้นที่มีนักวิเคราะห์ร่วมกันทำนายกันเอง และอธิบาย spillover แบบอื่นเกือบหมด (ฉบับ working paper 2019) | เต็ม | [การ์ด](cards/2020-ali-shared-analyst-coverage.md) |
| 2023 | Pinchuk — Customer Momentum | ทดสอบซ้ำถึงปี 2018: ผลอ่อนลงหลังปี 2004 และส่วนหนึ่งมาจาก lead-lag จากหุ้นใหญ่ไปหุ้นเล็ก | เต็ม | [การ์ด](cards/2023-pinchuk-customer-momentum.md) |
| 2026 | Robot Wealth (Longmore) — The Wisdom of Very Small Crowds | ท่อโหวตแบบ triangulated: ความสม่ำเสมอมีความหมายเมื่อมีความลึกพอ (บทความสายปฏิบัติ) | เต็ม | [การ์ด](cards/2026-robotwealth-small-crowds.md) |
| 2026 | Huang & Fan — Cross-Stock Predictability via LLM-Augmented Semantic Networks | ให้ LLM จัดประเภทเส้นในเครือข่าย 10-K แล้วตัดคู่แข่งออก ทำให้สัญญาณ spread ดีขึ้น | เต็ม | [การ์ด](cards/2026-huang-llm-semantic-networks.md) |
| 2026 | Yılkı — Supply Chain Propagation of Textual Signals | ส่ง embedding ของ MD&A ไปตามกราฟซัพพลายเชน แล้วทำนายผลตอบแทนรายเดือน | เต็ม | [การ์ด](cards/2026-yilki-supply-chain-text-embeddings.md) |
| 2026 | Zhu, Zhu, Martin, Cucuringu — Graph-Informed Deep Factor Model | ใช้กราฟจาก residual correlation กำหนด loading ของ deep factor model สำหรับ stat arb รายวัน | เต็ม | [การ์ด](cards/2026-zhu-graph-informed-deep-factor.md) |
| 2024 | Molinari et al. — Interpretable Company Similarity with SAEs | แยก feature ภายใน LLM จาก 10-K ด้วย sparse autoencoder จัดกลุ่มได้ดีกว่า SIC และอธิบายได้ว่าทำไม | เต็ม | [การ์ด](cards/2024-molinari-sae-company-similarity.md) |

## Q4 — ML ที่อ่านข้อมูลที่ไม่ใช่ราคา

| ปี | งาน | ทำอะไร (หนึ่งบรรทัด) | สถานะ | การ์ด |
|---|---|---|---|---|
| 2013 | Mikolov et al. — Word2Vec (สองงานต้นทาง) | ให้คำกลางเดาคำข้างเคียง คำที่มีบริบทคล้ายกันได้ vector ใกล้กัน ต้นทางของเครื่องมือที่สาย 13F ยืมมา | เต็มบางส่วน | [การ์ด](cards/2013-mikolov-word2vec.md) |
| 2015 | Grbovic et al. — E-commerce in Your Inbox (prod2vec) | มองลำดับการซื้อเป็นประโยค และสินค้าเป็นคำ | เต็มบางส่วน | [การ์ด](cards/2015-grbovic-prod2vec.md) |
| 2016 | Barkan & Koenigstein — Item2Vec | ใช้กับตะกร้าที่ไม่มีลำดับ นับทุกคู่ในตะกร้า และรายงานว่าแข่งกับ SVD ได้ | เต็มบางส่วน | [การ์ด](cards/2016-barkan-item2vec.md) |
| 2026 | Gao, Jiang, Yan — Detecting Lookahead Bias in LLM Forecasts | วิธีทดสอบว่า LLM รู้อนาคตจากข้อมูลฝึกหรือไม่ ใช้ตรวจงานสาย 10-K + LLM | เต็ม | [การ์ด](cards/2026-gao-llm-lookahead-bias.md) |
| 2026 | Donets — Institutional Co-Holdings Geometries | (ดู Q1) | เต็ม | [การ์ด](cards/2026-donets-coholdings-geometries.md) |
| 2025 | Gabaix, Koijen, Richmond, Yogo — Asset Embeddings | เรียนรู้เวกเตอร์ของหุ้นจากการถือครองของนักลงทุน ด้วย PCA, Word2Vec และ BERT | เต็ม | [การ์ด](cards/2025-gabaix-asset-embeddings.md) |
| 2023 | Vamvourellis et al. — Company Similarity using LLMs | embedding ของ 10-K Item 1 หาคู่ที่ผลตอบแทนเคลื่อนไหวร่วมกันได้ดีกว่า GICS | เต็ม | [การ์ด](cards/2023-vamvourellis-company-similarity-llm.md) |
| 2024 | Molinari et al. — Interpretable Company Similarity with SAEs | แยก feature ภายใน LLM จาก 10-K ด้วย sparse autoencoder จัดกลุ่มได้ดีกว่า SIC และอธิบายได้ว่าทำไม | เต็ม | [การ์ด](cards/2024-molinari-sae-company-similarity.md) |
| 2026 | Huang & Fan — Cross-Stock Predictability via LLM-Augmented Semantic Networks | ให้ LLM จัดประเภทเส้นในเครือข่าย 10-K แล้วตัดคู่แข่งออก ทำให้สัญญาณ spread ดีขึ้น | เต็ม | [การ์ด](cards/2026-huang-llm-semantic-networks.md) |
| 2026 | Yılkı — Supply Chain Propagation of Textual Signals | ส่ง embedding ของ MD&A ไปตามกราฟซัพพลายเชน แล้วทำนายผลตอบแทนรายเดือน | เต็ม | [การ์ด](cards/2026-yilki-supply-chain-text-embeddings.md) |
| 2026 | Hoberg et al. — Website Text Competitor Networks | Doc2Vec บนข้อความเว็บไซต์บริษัท สร้างเครือข่ายคู่แข่งที่รวมบริษัทนอกตลาด | เต็ม | [การ์ด](cards/2026-hoberg-website-competitor-networks.md) |
| 2022 | Dolphin, Smyth, Dong — Stock Embeddings | Word2Vec บนหุ้นที่ผลตอบแทนใกล้กัน (ยังมาจากราคา) แต่โครงยกไปใช้กับข้อมูลนอกราคาได้ | เต็ม | [การ์ด](cards/2022-dolphin-stock-embeddings.md) |
| 2026 | Zhu, Zhu, Martin, Cucuringu — Graph-Informed Deep Factor Model | ใช้กราฟจาก residual correlation กำหนด loading ของ deep factor model สำหรับ stat arb รายวัน | เต็ม | [การ์ด](cards/2026-zhu-graph-informed-deep-factor.md) |

## Q5 — ใครถูกบังคับซื้อขายใน crypto

| ปี | งาน | ทำอะไร (หนึ่งบรรทัด) | สถานะ | การ์ด |
|---|---|---|---|---|
| 2019 | Makarov & Schoar — Trading and Arbitrage in Cryptocurrency Markets | ราคา bitcoin ต่าง exchange แยกกันได้มากและนานเมื่อข้ามประเทศ เพราะเงินข้ามพรมแดนยาก ส่วน order flow ร่วมอธิบายราคาได้ส่วนใหญ่ | เต็ม | [การ์ด](cards/2019-makarov-crypto-arbitrage.md) |
| 2020 | Griffin & Shams — Is Bitcoin Really Untethered? | การพิมพ์ Tether ไหลเข้าซื้อ Bitcoin หลังราคาลง และราคาวันก่อนสิ้นเดือนต่ำในเดือนที่มีการพิมพ์ | บางส่วน | [การ์ด](cards/2020-griffin-tether-bitcoin.md) |
| 2022 | He, Manela, Ross, von Wachter — Fundamentals of Perpetual Futures | ราคาที่ไม่มี arbitrage ของ perpetual futures และการเบี่ยงจากราคานั้นที่แคบลงตามเวลา | เต็ม | [การ์ด](cards/2022-he-perpetual-futures-fundamentals.md) |
| 2026 | Kim & Hansen — The Quarter-Hour Effect | algorithm ที่ทำงานเป็นรอบทำให้ 10 วินาทีแรกของทุก 15 นาทีบน Binance perpetual มีรูปแบบที่ทำนายได้ | เต็ม | [การ์ด](cards/2026-kim-quarter-hour-effect.md) |
| 2026 | Lim — CeFi และ DeFi ในการบังคับปิดสถานะ 10 ต.ค. 2025 | ราคาเดียวกันบน Binance กับ Hyperliquid แยกกันถึง 7% ในวินาทีเดียวระหว่างการบังคับปิดสถานะครั้งใหญ่ (preprint) | เต็ม | [การ์ด](cards/2026-lim-october-2025-liquidation-cascade.md) |

งานที่ผ่านการคัดบทคัดย่อแต่ยังไม่มีการ์ด (102 งาน) อยู่ใน [updates/2026-12-10-q5-backfill.md](updates/2026-12-10-q5-backfill.md)
