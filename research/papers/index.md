# ดัชนีงานวิจัย

การ์ดทั้งหมดอยู่ใน `cards/` สรุปแต่ละรอบอยู่ใน `updates/` คำถามที่ใช้คัดงานอยู่ใน `.claude/skills/paper-watch/watchlist.md`

ไอเดียต่อยอดจากทุกการ์ดอยู่ใน [สมุดไอเดีย](../ideas.md) ซึ่งจัดการด้วยสกิล idea-lab

สถานะการตรวจ: **เต็ม** = อ่านฉบับเต็มแล้ว · **เต็ม (บางส่วน)** = ได้ฉบับเต็มแต่อ่านเฉพาะบางหัวข้อ ระบุหัวข้อไว้ในการ์ด · **บทคัดย่อ** = อ่านบทคัดย่อ · **ทุติยภูมิ** = รู้จากแหล่งอื่นที่เล่าถึงงานนั้น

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
| 1975 | Salton, Wong, Yang — A Vector Space Model for Automatic Indexing | ต้นทางของการแทนเอกสารด้วย vector ของคำ เลือกคำดัชนีให้เอกสารอยู่ห่างกันในพื้นที่ (งานจากสาขาอื่น: information retrieval) | บทคัดย่อ | [การ์ด](cards/1975-salton-vector-space.md) |
| 1990 | Deerwester et al. — Indexing by Latent Semantic Analysis | ใช้ SVD บีบตารางคำ×เอกสาร ให้เอกสารที่พูดเรื่องเดียวกันด้วยคำต่างกันอยู่ใกล้กัน (งานจากสาขาอื่น) | เต็ม (บางส่วน) | [การ์ด](cards/1990-deerwester-lsa.md) |
| 2010 | Hoberg & Phillips — Product Market Synergies and Competition in M&A: A Text-Based Analysis | ความคล้ายของคำบรรยายสินค้าใน 10-K ทำนายว่าใครควบรวมกับใคร จุดเริ่มของข้อมูล TNIC | บทคัดย่อ | [การ์ด](cards/2010-hoberg-mergers-text.md) |
| 2011 | Loughran & McDonald — When Is a Liability Not a Liability? | รายการคำจากสาขาอื่นจัดคำในเอกสารการเงินผิด สร้างรายการคำเฉพาะการเงินจาก 10-K | เต็ม (บางส่วน) | [การ์ด](cards/2011-loughran-liability-dictionary.md) |
| 2014 | Le & Mikolov — Distributed Representations of Sentences and Documents | Paragraph Vector (ที่คนเรียกกันว่า Doc2Vec): เพิ่ม token ของย่อหน้าเข้าไปใน Word2Vec ได้ vector ของทั้งเอกสาร (งานจากสาขาอื่น) | เต็ม (บางส่วน) | [การ์ด](cards/2014-le-doc2vec.md) |
| 2016 | Hoberg & Phillips — Text-Based Network Industries and Endogenous Product Differentiation | TNIC: อุตสาหกรรมที่เปลี่ยนตามปี สร้างจาก cosine ของคำนามในคำบรรยายสินค้า 10-K ของทุกคู่บริษัท | บทคัดย่อ | [การ์ด](cards/2016-hoberg-tnic.md) |
| 2017 | Vaswani et al. — Attention Is All You Need | Transformer: ใช้ attention แทนการอ่านทีละคำ ฐานของ BERT และ LLM (งานจากสาขาอื่น) | เต็ม (บางส่วน) | [การ์ด](cards/2017-vaswani-transformer.md) |
| 2018 | Devlin et al. — BERT | ฝึก Transformer ให้อ่านสองทิศด้วยการเดาคำที่ถูกปิด แล้วปรับใช้กับงานอื่น (งานจากสาขาอื่น) | เต็ม (บางส่วน) | [การ์ด](cards/2018-devlin-bert.md) |
| 2019 | Reimers & Gurevych — Sentence-BERT | ฝึก BERT ให้ได้ vector ของประโยคที่เทียบด้วย cosine ได้ทันที แทนการเทียบทีละคู่ที่ช้ามาก (งานจากสาขาอื่น) | เต็ม (บางส่วน) | [การ์ด](cards/2019-reimers-sbert.md) |
| 2020 | Cohen, Malloy, Nguyen — Lazy Prices | บริษัทที่แก้ 10-K จากปีก่อนมาก ผลตอบแทนต่ำลงในเดือนต่อมา ตลาดไม่ได้สนใจการเปลี่ยนตอนยื่น (อ่านจากฉบับร่าง 2019) | เต็ม (บางส่วน) | [การ์ด](cards/2020-cohen-lazy-prices.md) |
| 2023 | Mungo, Bartolucci, Alessandretti — Cryptocurrency Co-investment Network (คริปโต) | เชื่อมเหรียญด้วย VC/นักลงทุนสถาบันร่วมจาก Crunchbase คู่ที่เชื่อมกันมีสหสัมพันธ์ผลตอบแทนรายสัปดาห์สูงกว่าเครือข่ายสุ่ม (ร่วมเวลา ไม่ใช่ทำนาย) | เต็ม | [การ์ด](cards/2023-mungo-coinvestment-network.md) |
| 2021 | Guo, Härdle, Tao — A Time-Varying Network for Cryptocurrencies (คริปโต) | ชุมชนจาก cross-predictability + algorithm/proof type เดียวกัน ผลตอบแทนเพื่อนร่วมชุมชนทำนายวันถัดไป 1.08%/วัน ไม่หักต้นทุน | เต็ม | [การ์ด](cards/2021-guo-crypto-network-momentum.md) |
| 2019 | Li, Islambekov, Akcora et al. — Topology and Geometry of Ethereum Graph (คริปโต) | Betti numbers ของกราฟการโอนรายวันต่อ token ทำนายวันที่ราคาเปลี่ยนเกิน 25% ใน 2–7 วัน นอกตัวอย่าง (ขนาด ไม่ใช่ทิศ) | เต็ม | [การ์ด](cards/2019-li-ethereum-topology-price.md) |
| 2024 | Coquidé, Cazabet, Tovanich — Inside Alameda Research (คริปโต) | เครือข่ายการโอนหลาย token รอบบัญชีกองทุนที่ติดป้าย ใช้ PageRank/CheiRank ดูการสะสมและระบาย token ก่อนล้ม ไม่ทดสอบราคา | เต็ม | [การ์ด](cards/2024-coquide-alameda-multitoken.md) |
| 2025 | Mukhia et al. — EOAs and Smart Contracts in ERC20 Token Networks (คริปโต) | แยกการโอน ERC-20 เป็น EOA/contract สี่ชนิด สถิติต่างกันชัด แต่ EOA ไม่ได้แยก exchange ออก ไม่ทดสอบราคา | เต็ม | [การ์ด](cards/2025-mukhia-eoa-contract-scaling.md) |
| 2020 | Somin, Gordon, Pentland, Shmueli, Altshuler — ERC20 Transactions over Ethereum (คริปโต) | γ ของ degree distribution ในกราฟ wallet รายสัปดาห์แกว่งแบบสปริงหน่วง พยากรณ์ γ ได้หนึ่งปี ไม่แตะราคา | เต็ม | [การ์ด](cards/2020-somin-erc20-network.md) |
| 2026 | Ma, Bao, Wen — Cross-Chain Negative Spillovers (คริปโต) | (ดู Q2) | เต็ม | [การ์ด](cards/2026-ma-cross-chain-spillover.md) |
| 2010 | Menzly & Ozbas — Market Segmentation and Cross-predictability of Returns | อุตสาหกรรมที่เป็นซัพพลายเออร์–ลูกค้ากันตามตาราง input-output ของ BEA ทำนายผลตอบแทนกันได้ และผลอ่อนลงเมื่อมีนักวิเคราะห์หรือสถาบันมาก (ตัวเลขจาก Internet Appendix) | บทคัดย่อ | [การ์ด](cards/2010-menzly-cross-predictability.md) |
| 2018 | Chen, Wei, Huang — Incorporating Corporation Relationship via GCN | GCN บนกราฟการลงทุนระหว่างบริษัทจีน ช่วยทำนายราคา (ฉบับเต็มเข้าไม่ได้ วิธีจาก survey) | บทคัดย่อ | [การ์ด](cards/2018-chen-corporation-gcn.md) |
| 2019 | Matsunaga, Suzumura, Takahashi — GNNs for Stock Market Predictions with Rolling Window | TGC บนกราฟซัพพลายเออร์–ลูกค้าของ Nikkei Value Search ทดสอบ rolling ~20 ปี: customer-of ช่วย แต่ 5 ใน 7 ชนิดความสัมพันธ์แพ้ LSTM | เต็ม | [การ์ด](cards/2019-matsunaga-gnn-rolling-window.md) |

## Q2 — การเบี่ยงของราคามาจาก flow หรือจากพื้นฐาน

| ปี | งาน | ทำอะไร (หนึ่งบรรทัด) | สถานะ | การ์ด |
|---|---|---|---|---|
| 2014 | Anton & Polk — Connected Stocks | flow ของกองทุนผู้ถือร่วมคือกลไกของการเคลื่อนไหวร่วมที่กลับตัว (ใช้กรณีอื้อฉาวกองทุนปี 2003 เป็นการทดลองธรรมชาติ) | เต็ม | [การ์ด](cards/2014-anton-connected-stocks.md) |
| 2017 | Da & Shive — ETFs and Asset Return Correlations | turnover ของ ETF ทำให้หุ้นในตะกร้าเคลื่อนไหวร่วมเกินพื้นฐาน และกลับตัวใน 1–2 วัน | เต็ม | [การ์ด](cards/2017-da-etf-comovement.md) |
| 2026 | Robot Wealth (Longmore) — The Wisdom of Very Small Crowds | ท่อโหวตแบบ triangulated: ความสม่ำเสมอมีความหมายเมื่อมีความลึกพอ (บทความสายปฏิบัติ) | เต็ม | [การ์ด](cards/2026-robotwealth-small-crowds.md) |
| 2026 | Ma, Bao, Wen — One Rising Ship Sinks Other Ships: Cross-Chain Negative Spillovers (คริปโต) | portfolio ราย chain (ราคา DEX ในหน่วย native token) สัมพันธ์ลบข้าม chain ในครึ่งวันเดียวกัน แรงขึ้นเมื่อ chain อื่นได้ความสนใจ (ร่วมเวลา ไม่ใช่ทำนาย) | เต็ม | [การ์ด](cards/2026-ma-cross-chain-spillover.md) |
| 2024 | Coquidé, Cazabet, Tovanich — Inside Alameda Research (คริปโต) | (ดู Q1) การสะสมและระบาย token ของผู้เล่นที่ใกล้ล้ม | เต็ม | [การ์ด](cards/2024-coquide-alameda-multitoken.md) |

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
| 2026 | Peng, Khushi, Poon — CryptoGAT (คริปโต) | (ดู Q4) Sharpe 3.13 → 2.76 ที่ 10 bps/ข้าง turnover 35.5%/วัน long อย่างเดียว ไม่มีตัวเทียบถือทั้งตลาด | เต็ม | [การ์ด](cards/2026-peng-cryptogat.md) |
| 2021 | Guo, Härdle, Tao — A Time-Varying Network for Cryptocurrencies (คริปโต) | (ดู Q1) lead-lag ในชุมชน ผลอยู่ในวันแรกวันเดียว ไม่หักต้นทุน | เต็ม | [การ์ด](cards/2021-guo-crypto-network-momentum.md) |
| 2010 | Menzly & Ozbas — Market Segmentation and Cross-predictability of Returns | (ดู Q1) กลยุทธ์ระดับอุตสาหกรรมรายเดือน ถือ 3–12 เดือนยังได้ราว 1.2–4.1% ต่อปี ยังไม่หักต้นทุน | บทคัดย่อ | [การ์ด](cards/2010-menzly-cross-predictability.md) |
| 2026 | asif1424 — StockGraphs: leakage-free evaluation of GNNs | (ดู Q4) long–short รายสัปดาห์ทุกโมเดล Sharpe สุทธิราวศูนย์หรือติดลบหลังต้นทุน 10 bps (โครงการบน GitHub) | เต็ม | [การ์ด](cards/2026-asif1424-stockgraphs-null.md) |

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
| 1999 | Page, Brin, Motwani, Winograd — The PageRank Citation Ranking | คะแนนของหน้าเว็บคือผลรวมคะแนนที่ไหลมาจากหน้าที่ลิงก์เข้า แบ่งตามจำนวนลิงก์ออก ต้นทางของ "ค่าของโหนดมาจากเพื่อนบ้าน" (งานจากสาขาอื่น อ่านจากสำเนาฉบับร่างลงวันที่ ม.ค. 1998) | เต็ม | [การ์ด](cards/1999-page-pagerank.md) |
| 2002 | Zhu & Ghahramani — Learning from Labeled and Unlabeled Data with Label Propagation | ป้ายไหลจากจุดที่มีป้ายผ่านกราฟความใกล้ไปหาจุดที่ไม่มีป้าย โดย clamp จุดที่รู้ป้ายทุกรอบ (งานจากสาขาอื่น) | เต็ม | [การ์ด](cards/2002-zhu-label-propagation.md) |
| 2017 | Kipf & Welling — Semi-Supervised Classification with Graph Convolutional Networks (GCN) | แต่ละโหนดเฉลี่ย feature ของตัวเองกับเพื่อนบ้านแบบ normalize ด้วย degree แล้วคูณน้ำหนักที่ฝึก จัดหมวดบทความใน Cora ได้ 81.5% จากป้าย 20 ชิ้นต่อหมวด (งานจากสาขาอื่น) | เต็ม | [การ์ด](cards/2017-kipf-gcn.md) |
| 2017 | Hamilton, Ying, Leskovec — Inductive Representation Learning on Large Graphs (GraphSAGE) | เรียนฟังก์ชันที่สุ่มและสรุปเพื่อนบ้าน แทนการเรียน vector ประจำโหนด จึงใช้กับโหนดใหม่ได้ทันที ทดสอบแบบตัดตามเวลา (งานจากสาขาอื่น) | เต็ม | [การ์ด](cards/2017-hamilton-graphsage.md) |
| 2018 | Veličković et al. — Graph Attention Networks (GAT) | ให้โมเดลเรียนน้ำหนักของเพื่อนบ้านแต่ละตัวด้วย masked attention แทนน้ำหนักตาม degree ดีกว่า GCN 0–1.6 จุดบน citation graph (งานจากสาขาอื่น) | เต็ม | [การ์ด](cards/2018-velickovic-gat.md) |
| 2017 | Gilmer et al. — Neural Message Passing for Quantum Chemistry (MPNN) | รวม GNN แปดแบบเป็นกรอบ "ส่งข้อความ–อัปเดต–อ่านผล" เดียว ข้อความขึ้นกับชนิดของเส้น ทายสมบัติโมเลกุลใน QM9 (งานจากสาขาอื่น) | เต็ม | [การ์ด](cards/2017-gilmer-mpnn.md) |
| 2026 | Peng, Khushi, Poon — CryptoGAT: Are Time Series Models Effective for Cryptocurrency Forecasting? (คริปโต) | graph attention บนกราฟ correlation ของราคา 66 เหรียญ Binance ชนะแบบจำลองอนุกรมเวลา top-5 รายวัน (กราฟจากราคาล้วน) | เต็ม | [การ์ด](cards/2026-peng-cryptogat.md) |
| 2019 | Li, Islambekov, Akcora et al. — Topology and Geometry of Ethereum Graph (คริปโต) | (ดู Q1) Random Forest บนตัวแปรทอพอโลยีของกราฟการโอน | เต็ม | [การ์ด](cards/2019-li-ethereum-topology-price.md) |
| 2018 | Chen, Wei, Huang — Incorporating Corporation Relationship via GCN | (ดู Q1) หนึ่งในงานแรกที่ใช้ GCN กับเครือข่ายบริษัท | บทคัดย่อ | [การ์ด](cards/2018-chen-corporation-gcn.md) |
| 2019 | Feng et al. — Temporal Relational Ranking for Stock Prediction | LSTM + Temporal Graph Convolution บนกราฟ industry และ Wikidata จัดอันดับหุ้นรายวัน ต้นทางของชุดข้อมูล NASDAQ/NYSE ไม่หักต้นทุน กราฟเป็นภาพเดียวหลังช่วงทดสอบ | เต็ม | [การ์ด](cards/2019-feng-temporal-relational-ranking.md) |
| 2019 | Kim et al. — HATS: Hierarchical Graph Attention Network | attention สองชั้นเลือกชนิดความสัมพันธ์ Wikidata เอง ผู้เขียนพบว่าบางความสัมพันธ์ทำให้ผลแย่ลง และ LSTM ไม่มีกราฟได้ Sharpe สูงกว่า GNN แบบอื่น | เต็ม | [การ์ด](cards/2019-kim-hats.md) |
| 2019 | Matsunaga, Suzumura, Takahashi — GNNs for Stock Market Predictions with Rolling Window | (ดู Q1) | เต็ม | [การ์ด](cards/2019-matsunaga-gnn-rolling-window.md) |
| 2026 | asif1424 — StockGraphs: leakage-free evaluation of GNNs | walk-forward ไม่มีข้อมูลรั่ว มีกราฟสุ่มเป็นตัวควบคุม: ไม่มี GNN ชนะ MLP ในการทำนายผลตอบแทน และกราฟ correlation ไม่ดีกว่ากราฟสุ่ม (โครงการบน GitHub) | เต็ม | [การ์ด](cards/2026-asif1424-stockgraphs-null.md) |
