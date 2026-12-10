# อัปเดต 2026-12-10 — เครือข่ายระหว่าง token และ wallet สำหรับช่องที่ 7 ของบทยืม GNN มาใช้เทรด (คริปโต)

ช่วงที่ครอบคลุม: งานปี 2019 ถึง มิถุนายน 2026 | แหล่งที่ดู: arXiv (API ค้นตามผู้เขียนและคำค้น), OpenAlex (ค้นด้วยคำ 4 ชุด และไล่ผู้อ้างอิงของ Mungo et al. กับ Guo et al.) | ดูทั้งหมด 25 งาน ทำการ์ดใหม่ 8 ใบ (ทุกใบอ่านฉบับเต็มจาก arXiv) ข้าม 17 งาน

ผู้ใช้สั่งห้างานที่บท `docs/idea-part5-w2v.html` (หัวข้อ "งานวิจัยที่ค้นเจอ") อ้างไว้ระดับบทคัดย่อ และให้หาเพิ่มอีกไม่เกิน 3 งานที่ใช้ GNN หรือการส่งผ่านในเครือข่ายกับผลตอบแทนคริปโต ผู้อ่านของบทเทรดคริปโตที่กรอบ 2–15 วัน

งานที่บทอ้างไว้โดยยังไม่มีเลขอ้างอิง หาเจอแล้วทั้งสองชิ้น:
- Mungo, Bartolucci, Alessandretti (2023) คือ arXiv 2301.02027 "Cryptocurrency co-investment network: token returns reflect investment patterns" ฉบับตีพิมพ์อยู่ใน EPJ Data Science 2024
- Ma, Bao, Wen (2026) คือ arXiv 2602.23762 "One Rising Ship Sinks Other Ships: Cross-Chain Negative Spillovers in Crypto Markets" ตรงทั้งชื่อผู้เขียนสามคน ปี และเรื่องผลข้าม chain

## คำตอบของคำถามช่องว่าง

**ในงานที่ดูรอบนี้ ไม่มีงานไหนทดสอบกราฟระหว่าง token ที่สร้างจากข้อมูลบน chain (ผู้ถือร่วม การโอน หรือ VC ร่วม) กับผลตอบแทนทิศทางในอนาคตแบบนอกตัวอย่างและหักต้นทุน** งานที่เข้าใกล้ที่สุดแต่ละชิ้นขาดคนละส่วน:

| งาน | กราฟมาจาก | ทดสอบกับราคาในอนาคตไหม | นอกตัวอย่าง | ต้นทุน |
|---|---|---|---|---|
| Li et al. 2019 | กราฟการโอนรายวันของ token แต่ละตัว (ข้อมูลบน chain) | ใช่ แต่ทำนาย "ราคาเปลี่ยนเกิน 25%" ไม่ใช่ทิศทาง และเป็นราย token ไม่ใช่ข้าม token | ใช่ (1/3 หลังของแต่ละ token) | ไม่มี |
| Guo, Härdle, Tao 2021 | cross-predictability ของราคา + algorithm/proof type เดียวกัน | ใช่ ผลตอบแทนเพื่อนร่วมชุมชนทำนายวันถัดไป 1.08%/วัน | สัญญาณใช้แต่อดีต แต่ไม่มีช่วง holdout แยก | ไม่มี |
| Peng et al. 2026 (CryptoGAT) | correlation ของราคาล้วน | ใช่ top-5 รายวัน | ใช่ (20% หลัง) | มี 10–30 bps/ข้าง |
| Mungo et al. 2023 | VC/นักลงทุนร่วม (Crunchbase) | ไม่ ดูสหสัมพันธ์ในสัปดาห์เดียวกัน | ไม่ | ไม่มี |
| Ma, Bao, Wen 2026 | ห้า chain เป็นห้า node | ไม่ ถดถอยในครึ่งวันเดียวกัน | ไม่ | ไม่มี |
| Somin 2020, Mukhia 2025, Coquidé 2024 | การโอนระหว่าง wallet | ไม่แตะราคา | – | – |

ข้อสังเกตเพิ่ม: 3MEthTaskforce (arXiv 2501.11906) เป็นชุดข้อมูลที่มีทั้งกราฟการโอนของ 3,880 token และราคา แต่ใช้ GNN เฉพาะงานทำนาย link ระหว่าง wallet กับ token ส่วนงานทำนายราคาใช้แต่แบบจำลองอนุกรมเวลา ไม่ได้ใส่กราฟเข้าไป (อ่านฉบับเต็มแล้ว หัวข้อ Tasks และ Table 3–4) แปลว่าแม้แต่ชุดข้อมูลที่มีของครบก็ยังไม่ได้ต่อสองส่วนนี้เข้าด้วยกัน

ข้อจำกัดของคำตอบนี้: ค้นเพียง arXiv และ OpenAlex ด้วยคำค้นภาษาอังกฤษไม่กี่ชุด และไล่ผู้อ้างอิงแค่สองงาน งานในวารสารจีนหรืองานประชุม ML ที่ไม่ขึ้น arXiv อาจตกหล่น งานที่เห็นแค่ชื่อในรายการข้ามด้านล่าง (เช่น Chen & Ng 2019 และ Ao et al. 2023 ซึ่งใช้ลักษณะของเครือข่ายผู้ลงทุนทำนายราคา token) ยังไม่ได้ตรวจว่าทดสอบนอกตัวอย่างแบบไหน

## งานใหม่ที่ทำการ์ด

เรียงจากงานที่ต่างจากวิธีทั่วไปมากที่สุด ตัวเลขทุกตัวเป็นของผู้เขียน ตรวจกับข้อความฉบับเต็มแล้ว ยังไม่ได้ทดสอบซ้ำ

1. **Dissecting Ethereum Blockchain Analytics** (Li, Islambekov, Akcora et al., 2019, SDM 2020) ใช้ทอพอโลยี (Betti numbers) ของกราฟการโอนรายวันต่อ token ทำนายว่าจะมีวันราคาเปลี่ยนเกิน 25% ใน h วันหรือไม่ บน 31 token ปี 2015–2018 ดีที่สุดที่ h = 2 (precision เฉลี่ย 0.393) และคู่ที่รูปร่างกราฟ cointegrate ในครึ่งแรก มีราคา cointegrate ในครึ่งหลัง 15 คู่ เทียบ 9 คู่จากราคาเอง หมายเหตุ: ตัวแปรราคาหารด้วยราคาสูงสุดของทั้งประวัติ ซึ่งรวมช่วงทดสอบ และ 150 address ที่ใช้น่าจะเป็น exchange และ contract เป็นส่วนใหญ่ → [การ์ด](../cards/2019-li-ethereum-topology-price.md)
2. **Cryptocurrency co-investment network** (Mungo, Bartolucci, Alessandretti, 2023) เชื่อมเหรียญด้วย VC ร่วมจาก Crunchbase 1,767 ราย คู่ที่เชื่อมกันมีสหสัมพันธ์รายสัปดาห์สูงกว่าเครือข่ายสุ่มสามแบบ ทั้งก่อนและหลังตัด market mode (รูป 5) แต่เป็นสหสัมพันธ์ร่วมเวลา ไม่มีขนาดผลจริงในไฟล์ (รูปปรับสเกล) และเครือข่ายเป็นแบบสะสมทั้งช่วง → [การ์ด](../cards/2023-mungo-coinvestment-network.md)
3. **Inside Alameda Research** (Coquidé, Cazabet, Tovanich, 2024) ใช้ multi-token network ที่ node เป็นคู่ (ผู้ใช้, token) และ PageRank/CheiRank แยกผู้สะสมกับผู้กระจาย ใช้ป้าย Etherscan แยก exchange, DEX และกองทุน Alameda เปลี่ยนจากผู้กระจายเป็นผู้สะสมหลังพฤศจิกายน 2020 หมายเหตุ: เครื่องหมายของ PCTB ในหน้า 6 ขัดกับสมการ 7 และหน้า 11 → [การ์ด](../cards/2024-coquide-alameda-multitoken.md)
4. **One Rising Ship Sinks Other Ships** (Ma, Bao, Wen, 2026) portfolio ราย chain จากราคา DEX ในหน่วย native token สัมพันธ์ลบข้าม chain ในครึ่งวันเดียวกัน เช่น Ethereum บน Arbitrum −0.140 (Table 3 Panel C) แรงขึ้นเมื่อ chain อื่นมีผลตอบแทนสุดขั้ว หมายเหตุ: หน่วยราคาที่ต่างกันอาจทำให้เกิดสหสัมพันธ์ลบเชิงกลไกบางส่วน และไม่มีการทำนาย → [การ์ด](../cards/2026-ma-cross-chain-spillover.md)
5. **A Time-Varying Network for Cryptocurrencies** (Guo, Härdle, Tao, 2021, JBES 2022) ชุมชนจาก cross-predictability กับป้ายเทคโนโลยี ผลตอบแทนเพื่อนร่วมชุมชนทำนายวันถัดไป long-short 1.08% ต่อวัน (t = 12.24, Table 4) แต่ผลวัน t+2 ถึง t+7 ไม่มีนัย ไม่หักต้นทุน และเลือกเหรียญจาก 400 อันดับแรก ณ วันสุดท้ายของข้อมูล → [การ์ด](../cards/2021-guo-crypto-network-momentum.md)
6. **CryptoGAT** (Peng, Khushi, Poon, 2026) graph attention บนกราฟ correlation ของ 66 เหรียญ Binance ชนะแบบจำลองอนุกรมเวลา 11 แบบ Sharpe 3.128 ก่อนต้นทุน 2.759 ที่ 10 bps ต่อข้าง (Table I–II) หมายเหตุ: long อย่างเดียวไม่มีตัวเทียบถือทั้งตลาด ช่วงทดสอบราว 200 วัน และ Precision@10 ใกล้ 0.5 ทุกแบบ → [การ์ด](../cards/2026-peng-cryptogat.md)
7. **Universal Patterns in the Blockchain** (Mukhia et al., 2025, PLoS ONE 2026) แยกการโอน ERC-20 44.9 ล้านรายการเป็นสี่ชนิดตาม EOA/contract การโอนที่มี contract โดยเฉพาะ SC–SC มีสถิติไม่นิ่ง ยืนยันข้อความในบทที่ว่ารายการที่เกี่ยวกับสัญญามีลักษณะต่างจากรายการระหว่าง address แต่งานเท่ากับ EOA กับ "คน" โดยไม่แยก exchange ที่เป็น EOA → [การ์ด](../cards/2025-mukhia-eoa-contract-scaling.md)
8. **ERC20 Transactions over Ethereum Blockchain** (Somin et al., 2020) กราฟการโอนรายสัปดาห์ของทุก token γ ของ degree distribution แกว่งแบบสปริงหน่วงและพยากรณ์ได้หนึ่งปี ไม่แตะราคาและไม่แยกชนิด address → [การ์ด](../cards/2020-somin-erc20-network.md)

## ไอเดียใหม่รอบนี้

ยังไม่มี ผู้สั่งงานให้เว้นหัวข้อ "ไอเดียต่อยอด" ในการ์ดไว้ สคริปต์ `ideas_tool.py` ของ idea-lab จะเขียนให้ภายหลัง

## สิ่งที่ตรวจกับข้อความในบท `docs/idea-part5-w2v.html`

- ข้อความเรื่อง Mukhia et al. ในบท ("ศึกษาการโอนกว่า 44 ล้านรายการช่วง ก.ค. 2017 ถึง มี.ค. 2018 และรายงานว่ารายการที่เกี่ยวกับสัญญามีลักษณะทางสถิติต่างจากรายการระหว่าง address ของคน") ตรงกับฉบับเต็ม (Section 1.1 และ Conclusion) ข้อที่ควรเติม: "address ของคน" ในงานคือ EOA ซึ่งรวม hot wallet ของ exchange และ bot ด้วย
- ข้อความเรื่อง Somin et al. ("วิเคราะห์เครือข่ายการซื้อขาย ERC-20") ตรง แต่ควรรู้ว่างานเรียกทุกการโอนว่าการขาย และไม่แตะราคา
- ข้อความเรื่อง Coquidé et al. ("ดู address ของ Alameda Research ก่อนล้มละลาย") ตรง
- บทนี้ยังไม่ได้ถูกแก้ในรอบนี้ การปรับบทเป็นหน้าที่ของสกิล knowledge-book

## งานที่ข้าม

ตัดสินจากชื่อและบทคัดย่อ (ยกเว้นที่ระบุว่าอ่านฉบับเต็ม) ด้วยเกณฑ์ความเกี่ยวข้องกับคำถามของรอบนี้ คือ GNN หรือการส่งผ่านในเครือข่ายกับผลตอบแทนคริปโต และโควตา 3 งานที่ผู้สั่งงานกำหนด ถ้าอยากดึงชิ้นไหนกลับมา บอกรหัสได้เลย

| ชื่องาน | ปี | ลิงก์ | เหตุผลที่ข้าม |
|---|---|---|---|
| Multi-source Multi-level Multi-token Ethereum Dataset and Benchmark Platform (3MEthTaskforce) | 2025 | [arXiv 2501.11906](https://arxiv.org/abs/2501.11906) | อ่านฉบับเต็มแล้ว GNN ใช้แค่ทำนาย link wallet–token งานทำนายราคาไม่ใช้กราฟ จึงไม่ตอบคำถามกราฟกับผลตอบแทน (ข้อเท็จจริงสรุปไว้ด้านบน) และเกินโควตา 3 งาน |
| Correlation vs. Causality in Graph Neural Networks for Cryptocurrency Forecasting | 2026 | [W7215937499](https://openalex.org/W7215937499) | GNN บนกราฟจากราคา (Pearson เทียบ Granger) วัดด้วย MSE ซ้ำทางกับ CryptoGAT ที่มีทั้งพอร์ตและต้นทุน |
| Deep Learning Ethereum Token Price Prediction with Network Motif Analysis | 2019 | [W2999943251](https://openalex.org/W2999943251) | ใช้เครือข่ายผู้ลงทุนบน chain ทำนายราคา token ตรงคำถาม แต่ไม่มีฉบับเปิดใน OpenAlex และเกินโควตา ควรดึงกลับมาถ้าต้องการงานที่สองในสาย on-chain graph → ราคา |
| Deep Learning Ethereum Token Price Prediction on Dynamic Network and Time Series Analysis | 2023 | [W4320500382](https://openalex.org/W4320500382) | ทำนายราคา UNI ตัวเดียวด้วยลักษณะเครือข่าย ไม่ใช่ข้าม token วัดด้วย RMSE |
| Cryptocurrency Price Prediction via Graph-Based Representations | 2025 | [W7112814932](https://openalex.org/W7112814932) | วิทยานิพนธ์ GCN บน 4 เหรียญกับดัชนีความเครียดการเงิน กราฟจากราคา วัดด้วย MAPE |
| Forecasting cryptocurrencies' price with the financial stress index: a GNN prediction strategy | 2022 | [W4308356165](https://openalex.org/W4308356165) | GCN+LSTM บน 4 เหรียญ วัดความคลาดเคลื่อนของราคา ไม่มีพอร์ต |
| A Blockchain Transaction Graph based Machine Learning Method for Bitcoin Price Prediction | 2020 | [arXiv 2008.09667](https://arxiv.org/abs/2008.09667) | กราฟธุรกรรมของ Bitcoin ทำนายราคา BTC ตัวเดียว ไม่มีความสัมพันธ์ระหว่าง token |
| ChainNet: Learning on Blockchain Graphs with Topological Features | 2019 | [arXiv 1908.06971](https://arxiv.org/abs/1908.06971) | Bitcoin ตัวเดียว เป็นงานต้นทางของ Li et al. ที่ทำการ์ดแล้ว |
| Long-only cryptocurrency portfolio management by ranking the assets: a neural network approach | 2025 | [arXiv 2512.08124](https://arxiv.org/abs/2512.08124) | จัดอันดับ cross-section ด้วย neural network ไม่มีกราฟ |
| Decentralization Funded by Centralization: Understanding Crypto Joint-Investment Network | 2025 | [W4410486520](https://openalex.org/W4410486520) | เครือข่าย VC ร่วมลงทุน ดูโครงสร้างความรวมศูนย์ ไม่ได้ทดสอบราคาตามบทคัดย่อ ใกล้กับ Mungo et al. ที่ทำการ์ดแล้ว |
| Analysis of ego multi-token transfer networks: a multilayer approach | 2025 | [W4413628343](https://openalex.org/W4413628343) | งานต่อของ Coquidé et al. เชิงโครงสร้าง ไม่ได้ทดสอบราคาตามชื่อ |
| Forecasting cryptocurrency volatility: evolving multiscale graph neural network | 2025 | [W4407880767](https://openalex.org/W4407880767) | ทำนายความผันผวน ไม่ใช่ผลตอบแทน |
| Meta-Transferable Temporal-Fusion Network with Graph Context for Multi-Horizon Cryptocurrency Forecasting | 2026 | [W7167743095](https://openalex.org/W7167743095) | กราฟเป็นบริบทเสริมของแบบจำลองอนุกรมเวลา ไม่ใช่สัญญาณข้าม token |
| Adaptive Spatio-Temporal Graph Neural Networks for Real-Time Bitcoin Prediction and Automated Trading | 2026 | [W7140225871](https://openalex.org/W7140225871) | Bitcoin ตัวเดียว |
| Construction of Cryptocurrency Price Prediction Model Based on Graph Neural Network | 2025 | [W4415532608](https://openalex.org/W4415532608) | ไม่มีบทคัดย่อพอให้ตัดสินว่ากราฟมาจากอะไร |
| Cryptocurrency Price Movement Classification Using Technical Indicators and Graph Features | 2026 | [W7223571773](https://openalex.org/W7223571773) | ลักษณะกราฟจากตัวชี้วัดทางเทคนิค ไม่ใช่ความสัมพันธ์ระหว่าง token |
| Graph Neural Networks for Systemic Financial Risk Forecasting: Banking Systems and Cryptocurrency Markets | 2026 | [W7131247477](https://openalex.org/W7131247477) | ความเสี่ยงเชิงระบบระหว่างธนาคารกับคริปโต ไม่ใช่ผลตอบแทน token |

## เส้นทางที่น่าตามต่อ

- Chen & Ng (2019) และ Ao, Li, Yu (2023): งานสาย "เครือข่ายผู้ลงทุนบน chain → ราคา token" ที่ยังไม่ได้อ่าน ต้องหาฉบับเต็ม (ยังไม่ได้ตรวจว่ามีฉบับเปิดหรือไม่)
- Lucchini, Alessandretti et al. (2020) "From code to market: Network of developers and correlated returns of cryptocurrencies" (Science Advances) ซึ่ง Mungo et al. อ้างเป็นต้นแบบ เชื่อมเหรียญด้วยนักพัฒนาร่วม จากความจำ ยังไม่ได้ตรวจว่าทดสอบผลตอบแทนแบบไหน
- Liu & Liu (2021) "Co-investment network of ERC-20 tokens: network structure versus market performance" (Frontiers in Physics) ซึ่ง Mungo et al. อ้าง
- โค้ดของ CryptoGAT เปิดอยู่ (github.com/FanBroWell/CryptoGAT) ใช้เป็นโครงทดลองเปลี่ยนกราฟเป็นกราฟจากข้อมูลบน chain ได้

## แหล่งที่เข้าไม่ได้ในรอบนี้

- arXiv API ตอบ 429 (ถูกจำกัดความถี่) หนึ่งครั้งระหว่างค้น ลองใหม่หลังรอแล้วผ่าน
- arXiv 1802.03708 (Guo et al. ฉบับเก่า) ถูกถอนแล้ว ใช้ฉบับ 2108.11921 แทน
- ไม่ได้เปิดฉบับตีพิมพ์ของ Mungo (EPJ Data Science), Mukhia (PLoS ONE), Coquidé (Springer), Guo (JBES) การ์ดอิงฉบับ arXiv ทั้งหมด
