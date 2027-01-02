# Machine Learning for Trading — Knowledge Synthesis & Teaching Roadmap v0.2

**สถานะ:** แผนหลักสูตรฉบับแก้ไขเพื่อพิจารณา (ยังไม่เขียนบทเต็มหรือสร้างวิดีโอ) | 2 มกราคม 2027

เอกสารนี้แทนโครง v0.1 ในส่วนแผนการสอนเท่านั้น โดยเก็บ v0.1 เป็นทะเบียนค้นคว้าเดิม ไม่จัดหลักสูตรเป็นรายการรีวิว paper. ใช้ targeted narrative review จาก 36 แหล่งงานวิจัยที่คัดไว้ในช่วง 2022–2026 (28 แหล่งเดิม + 8 แหล่งที่เติมช่องว่างของหลักสูตรในรอบนี้) รวมงานฉบับก่อนพิมพ์ งานประชุม และบททบทวน (ไม่ใช่ทุกงานเป็น peer-reviewed journal), ร่วมกับ foundational papers เก่าที่จำเป็นและ community signals. ไม่ใช่ systematic review, ไม่ได้อ่านฉบับเต็มทุกแหล่งหรือทำซ้ำผลทดลอง. ข้ออ้างที่ต้องอ่าน Methods/appendix ต่อถูกระบุไว้ด้านล่าง.

## 1. วิธีสกัดองค์ความรู้

1. อ่านงานวิจัยโดยดึง **โจทย์ทางเศรษฐกิจ → ข้อมูลและบริบท → representation → model → target → signal → decision → วิธีตรวจสอบ** ออกจากกัน ไม่ยึดชื่อ model เป็นหัวข้อเสมอไป.
2. รวมสาระที่งานหลายชิ้นใช้ร่วมกันเป็นบทพื้นฐานเพียงครั้งเดียว. เช่น vector, embedding, cosine, point-in-time, baseline, factor, residual, trade cost. หาก paper B เพิ่มวิธีสร้าง context หรือ objective ให้สอนเฉพาะความแตกต่างต่อจากฐานเดิม.
3. เติม prerequisites ที่ผู้เขียน paper มักถือว่าผู้อ่านรู้แล้ว. ทำเครื่องหมายว่านี่คือความรู้พื้นฐานที่เราจัดเพิ่ม ไม่ใช่ข้อค้นพบจากงานใด. ให้คนอ่านเข้าใจตัวแปร สมการ หน่วย สมมติฐาน ผลที่วัด และวิธีที่ผลอาจผิด.
4. แยก 4 ระดับ: (a) กลไกหรือคำนิยามที่อธิบายได้ (b) ผลที่ผู้เขียนรายงานในบริบทของตน (c) แนวคิดที่จะนำไปทดสอบใหม่กับสินทรัพย์อื่น (d) community claim ที่ยังไม่ยืนยัน. ไม่ข้ามจาก similarity ไปเป็น forecast หรือกำไรโดยอัตโนมัติ.
5. ทุกบทมี **หัวข้อสอน → prerequisite → กลไกและตัวอย่างตัวเลข → จุดที่ใช้ได้/ไม่ได้ → งานที่เกี่ยวข้อง**. แนะนำ paper หลังบทเรียนเพื่ออ่านต่อโดยระบุจุดที่ควรอ่าน เช่น Methods/data/benchmark/results. ไม่แปะ paper แทนคำอธิบาย.
6. งานใหม่ในอนาคตต้องเข้าทะเบียน: ถ้าซ้ำ concept เดิมให้เพิ่ม evidence/limitation ในบทเดิม; ถ้าขยายกลไกให้เพิ่ม delta; ถ้าเป็น prerequisite หรือคำถามใหม่จริงจึงเปิดบทใหม่. บันทึกงานที่ผลไม่สนับสนุนด้วย.

### Concept map / ความสัมพันธ์ของบท

- **Problem → Data → Validation** (ML01–06): ก่อนเลือก model ต้องรู้ target, clocks, baseline, error/utility และ test protocol.
- **Input representation → Model** (ML07–15): tabular models, temporal models, text representations; ใช้สมการขั้นต่ำที่จำเป็น; ไม่ท่องรายการ algorithm.
- **Representation → Relation → Factor/Residual → Signal → Position** (ML16–24): จาก context ที่ใช้แทนสินทรัพย์ไปถึงการเลือกคู่หรือ hedge basket; similarity ไม่เท่ากับ tradability; การคุม turnover/cost เป็นส่วนของ objective.
- **Transfer to asset-specific mechanisms** (ML25–30): crypto, ETF, stocks, rates/FX, commodity futures; reuse บท model ไม่สอนซ้ำ. เพิ่มเฉพาะ features, contract, mechanics, clocks และ baseline ที่ต่าง.
- **Risk and decision loop** (ML31–36): regime, filter, drift, execution, hedging. นำผลพยากรณ์ไปตัดสินใจโดยมี risk constraint.
- **Frontier research** (ML37–39): pretraining, automated feature discovery, multi-agent research; ย้อนกลับไปใช้ validation และ experiment registry ไม่ใช่เพิ่มความซับซ้อนเพื่อหาผู้ชนะย้อนหลัง.

## 2. ตัวอย่างการสังเคราะห์จริง ไม่ใช่การย่อ paper

### A. Asset similarity: จาก Word2Vec ไปสู่ความสัมพันธ์ของสินทรัพย์
**แกนร่วม:** เราสามารถนิยามความสัมพันธ์จากบริบทที่ใช้แทนสิ่งนั้น ไม่จำเป็นต้องมาจาก price correlation. F01 อธิบายการเรียน vector จากบริบทคำ; P16 เปลี่ยนบริบทเป็น portfolio holdings; P17 เปลี่ยนเป็นคำบรรยายธุรกิจ; P05 เพิ่มโครงสร้างความสัมพันธ์แบบกลุ่ม/graph. คุณสมบัติร่วมคือ representation, similarity, และบริบท. แต่ทั้งสี่งานไม่ได้พิสูจน์ว่า neighbor ทุกคู่ทำกำไรได้.

**สอนฐานเดียว:** vector → normalized similarity → context/token → Word2Vec → contextual embedding. จากนั้นแยกว่าการใช้ holdings เรียนรู้อะไร (พฤติกรรมผู้ถือครอง), การใช้ business description เรียนรู้อะไร (ความเกี่ยวข้องของธุรกิจ), และ graph ทำอะไรเพิ่ม (ความสัมพันธ์หลาย node และทิศทาง). เนื้อหาใหม่ไม่จำเป็นต้องสอน Word2Vec ซ้ำ.

**ตัวอย่างตรวจได้ด้วยมือ:** F1,F2 ถือ A/B/C; F3 ถือ A/B; F4 ถือ B/D; F5 ถือ B/E. นับการถือร่วม A–B = 3, A–C = 2. แต่ Jaccard = จำนวนกองทุนที่ถือทั้งคู่ / จำนวนกองทุนที่ถืออย่างน้อยหนึ่งตัว. A–B = 3/5 = 0.60; A–C = 2/3 ≈ 0.67. ลำดับกลับกันเพราะ B ถูกถือกว้างกว่า. นี่เป็นเพียง simple baseline ไม่ใช่ผล Word2Vec หรือสัญญาณเทรด. P16 สอนการใช้ holdings context จากนั้นต้องเทียบการจัด token ตามน้ำหนักกับการสลับลำดับ, seed stability, control และ future outcome. R01 ย้ำว่ากำหนดส่ง 13F ไม่เท่ากับ timestamp ที่ข้อมูลเผยแพร่จริง.

**ต่อยอด:** หลัง ML13–18 อ่าน F01, P16 (Methods/representation tasks), P17 (business-link construction และ timing), P05 (graph representation). ตั้งคำถามว่าความสัมพันธ์แบบใดทำให้การเกิด mispricing หรือ lead–lag เป็นไปได้; ต้องทดสอบในอนาคตที่ยังไม่แตะและคิดต้นทุน. C02 เป็น practical implementation lead ไม่ใช่หลักฐานที่เราทำซ้ำแล้ว.

### B. จาก asset similarity ไปสู่ Stat Arb ที่กำหนด objective
P01 ให้ภาษา factor/exposure; P23 ทำ portfolio residual → time-series signal → trading policy; P18 ต่อจากกรอบเดิมโดยเรียน factors และ policy ร่วมกันเพื่อ objective หลังต้นทุน; P24 เพิ่ม representation แบบรูปภาพให้สัญญาณ residual. ไม่สอน factor/residual ใหม่ทุกครั้ง. สอน ML19–24 ให้ครบก่อน: factor exposure, PCA, hedge portfolio, lead–lag/MR, rank-to-position และ joint optimization. อ่าน [P23 Section II และ III.J](https://arxiv.org/html/2106.04028v2) ต่อด้วย [P18 Section 3 และ 4](https://arxiv.org/html/2510.11616v1). แยกสิ่งที่อธิบายความเคลื่อนไหวราคาออกจากสิ่งที่สร้างผลลัพธ์ net หลังต้นทุน.

### C. ความซับซ้อนของโมเดลไม่เท่ากับ edge
P09 เสนอประโยชน์ของความซับซ้อนในเงื่อนไขหนึ่ง, P08 ให้กรณี simple linear baseline แข่งขันกับ Transformer ในงาน forecast ทั่วไป, P11 เสริม robust pooling, P12/P21/P22/P13 ให้บริบทสินทรัพย์ต่างกัน, และ P26 ชี้ว่า foundation-model rank ที่ดีอาจไม่ได้มี improvement ที่แข็งแรงเมื่อเทียบ random walk. สอน model selection, regularization, baseline, target metric และ economic utility แกนเดียว (ML03,06–12,37). ประเด็นร่วมคือผลขึ้นกับโจทย์/ข้อมูล/เกณฑ์; งานแต่ละชิ้นไม่ได้ขัดกันโดยตรงเพราะ universe/horizon/objective ต่างกัน. Community negative reports ใช้สร้าง failure case ไม่ใช่ยืนยันผลวิจัย.

## 3. Roadmap v0.2 — 13 modules / 39 core episodes

ข้อเสนอ **39 Shorts (ไม่เกิน 3 นาที) + 13 Longs (อย่างน้อย 6 นาที) = 52 คลิป**. Long หนึ่งตอนต่อ module เพื่อรวบแกนจากสามบทด้วย case ที่เชื่อมกัน, ไม่ใช่อ่าน Short สามอันต่อกัน. จำนวนและ grouping เป็นแผนเนื้อหา; ถ้าบท Long ยังแน่นเกินไปค่อยแตกหลังตรวจ topic sheet. ไม่เริ่มผลิตก่อนอนุมัติโครง และไม่ลดแกนความรู้เพื่อให้ได้จำนวนที่กำหนด.

รหัส P = งานวิจัยในช่วงหลัก; F = งานพื้นฐานก่อนช่วง 5 ปี; R = official rule/data source; C = practitioner/community. Source ที่ระบุใน EP คือ anchor ของแนวคิดหรือกรณีประยุกต์ ไม่จำเป็นต้องเป็นแหล่งกำเนิดวิธีทุกอย่าง. บรรทัด “สถานะ” ชี้ขอบเขต.

### Module 01 | กำหนดโจทย์ก่อนสร้างโมเดล (ML01–03)
**Learning outcome:** จากคำถามทางการเงินสู่ target และเกณฑ์ที่วัดได้
**Long 01:** สร้างกรณีเดียวกันสามโจทย์ (คาด return, rank, คุม risk) แล้วแสดงว่าคำตอบที่ดีไม่เหมือนกัน

#### ML01 Machine Learning ใช้แก้โจทย์อะไรใน Trading
- **Core:** แบ่งการเรียนรู้ supervised, unsupervised, representation และ policy; ระบุว่าเราจะทำนาย คัดสินทรัพย์ สร้าง hedge คุม risk หรือส่งคำสั่ง
- **Demo / comparison:** หุ้น/ETF/crypto: แยก fair value, expected funding และ risk forecast; ไม่ใช่ทุก output คือ buy/sell
- **ที่มาและอ่านต่อ:** P01 P23 P20 P07
- **สถานะขององค์ความรู้:** พื้นฐานการจำแนกโจทย์; งานวิจัยแสดงโจทย์ที่แตกต่าง

#### ML02 Feature, Label, Target และ Prediction Horizon
- **Core:** แยกข้อมูลที่รู้อยู่แล้วจากผลในอนาคต; point forecast, probability, ranking, residual; cross-section กับ time series
- **Demo / comparison:** ออกแบบ return 1/7 วัน, funding spread รอบถัดไป, inventory surprise; วัดคนละหน่วย
- **ที่มาและอ่านต่อ:** P02 P12 P13 P25 P23
- **สถานะขององค์ความรู้:** พื้นฐานร่วมที่ต้องมีมาก่อนโมเดล

#### ML03 Prediction Accuracy กับ Economic Value
- **Core:** MAE/MSE, calibration, rank correlation/IC, net P&L, drawdown และ turnover; เกณฑ์ต้องสอดคล้องกับ objective
- **Demo / comparison:** ตัวอย่างจำลอง 10 trades ทายถูกมากกว่าแต่แพ้หลังหักต้นทุน; long-only vs long-short
- **ที่มาและอ่านต่อ:** P09 P18 P19 P26 P22
- **สถานะขององค์ความรู้:** สังเคราะห์บทเรียนจากงานที่ต่าง metric ไม่อ้างว่าโมเดลใดชนะเสมอ

### Module 02 | ข้อมูลและการทดลองที่เชื่อถือได้ (ML04–06)
**Learning outcome:** จากข้อมูลดิบสู่หลักฐานที่ไม่เห็นอนาคต
**Long 02:** ทำ timeline และแบ่ง train/validation/test ของกลุ่มหุ้นหรือ ETF แบบเดินไปข้างหน้า

#### ML04 Point-in-time Data และ Information Availability
- **Core:** เก็บ observation, publication, processing timestamp และ revision; missingness, survivorship, corporate actions, listing/delisting
- **Demo / comparison:** 13F quarter-end ≠ วันเผยแพร่; EIA release, ETF holdings, crypto funding timestamps
- **ที่มาและอ่านต่อ:** P16 P17 P21 P22; R01
- **สถานะขององค์ความรู้:** ข้อกำหนดทางวิธีวิจัยและข้อมูล ไม่ใช่ performance จากบทความ

#### ML05 Time-series Validation และ Data Leakage
- **Core:** walk-forward, expanding/rolling, train-only scaling; purge label overlap, embargo ตามการออกแบบ; final test ใช้ครั้งเดียว
- **Demo / comparison:** split แบบสุ่มเทียบ chronological split ในข้อมูลจำลองที่ labels overlap
- **ที่มาและอ่านต่อ:** P23 P26 P11; C01
- **สถานะขององค์ความรู้:** ข้อควรระวังจากงานที่ประเมินย้อนหลัง; purge/embargo เป็นพื้นฐานเพิ่ม

#### ML06 Baseline, Ablation และ Multiple Testing
- **Core:** naive, simple rule, same-information comparator, out-of-time, seed stability, negative controls และบันทึกทุก trial
- **Demo / comparison:** โมเดล 100 ตัวต้องนับผู้แพ้ด้วย; เปรียบเทียบ random neighbor / simple rule / ML ภายใต้ข้อมูลเดียวกัน
- **ที่มาและอ่านต่อ:** P08 P09 P11 P26 P27
- **สถานะขององค์ความรู้:** แนวคิดร่วมเรื่อง benchmark + หลักความน่าเชื่อถือที่เสริม

### Module 03 | โมเดลข้อมูลแบบตาราง (ML07–09)
**Learning outcome:** เข้าใจ bias–variance และการเปรียบเทียบโมเดลก่อน deep learning
**Long 03:** forecast หรือ rank กลุ่ม ETF ด้วย features เดียวกัน: naive → linear → trees → ensemble

#### ML07 Linear Models และ Regularization
- **Core:** OLS, ridge, LASSO, elastic net; logistic / probability; scaling และ shrinkage; เหตุผลที่เริ่มโมเดลง่าย
- **Demo / comparison:** ETF features ที่สัมพันธ์กัน; regularized linear และ logistic เทียบค่าเฉลี่ย/linear ธรรมดา
- **ที่มาและอ่านต่อ:** P01 P09 P22 P08
- **สถานะขององค์ความรู้:** พื้นฐาน model family และผลที่ขึ้นกับชุดข้อมูล

#### ML08 Decision Trees, Random Forest และ Gradient Boosting
- **Core:** split และ interaction; bagging vs sequential boosting; XGBoost/LightGBM; depth และ overfit
- **Demo / comparison:** on-chain/macro features ที่มี threshold; เทียบ linear กับ tree under same split
- **ที่มาและอ่านต่อ:** P02 P12 P13 P21 P34; C01 C04
- **สถานะขององค์ความรู้:** เรียนกลไกร่วมของโมเดลแล้วจึงเลือก implementation

#### ML09 Ensemble, Robust Forecasting และ Explainability
- **Core:** average/median/weighted ensemble, winsorization จาก train; permutation/SHAP, feature ablation; ไม่เท่ากับ causality
- **Demo / comparison:** เปรียบเทียบ forecast pooling กับโมเดลเดี่ยว; สลับ feature group เพื่อตรวจ sensitivity
- **ที่มาและอ่านต่อ:** P11 P13 P21 P09 P29
- **สถานะขององค์ความรู้:** รวม forecasting stability และการตีความ ไม่ต้องสอนใหม่ทุก paper

### Module 04 | เรียนรู้ลำดับและรูปร่างของข้อมูล (ML10–12)
**Learning outcome:** ความต่างระหว่างข้อมูล vector, local pattern และความสัมพันธ์ในเวลา
**Long 04:** ทดสอบ sequence และ image inputs ที่มี information เท่ากันก่อนสรุปว่าดีกว่า

#### ML10 Neural Networks และ CNN
- **Core:** layer, activation, loss/gradient, convolution/filter, receptive field; แผนภาพราคาคือ representation ไม่ใช่เหตุผลเชิงเศรษฐศาสตร์
- **Demo / comparison:** price/volume matrix vs chart image; scaling เดียวกัน; linear baseline
- **ที่มาและอ่านต่อ:** P03 P10 P24 P09
- **สถานะขององค์ความรู้:** งานรูปภาพมีแกนร่วมคือ representation; กลไก NN เป็น prerequisite

#### ML11 RNN, LSTM และ GRU
- **Core:** hidden state, memory/gates, temporal dependence; fixed lookback vs learned memory, vanishing gradients โดยสังหรณ์
- **Demo / comparison:** ข้อมูลลำดับของ spread และ ETF returns; เทียบ lag-based linear
- **ที่มาและอ่านต่อ:** P10 P08; C05
- **สถานะขององค์ความรู้:** เพิ่มพื้นฐาน GRU/LSTM เพื่ออ่าน sequence models; ไม่ใช่หลักฐานว่าทุก architecture ทำกำไร

#### ML12 Attention และ Transformer
- **Core:** query/key/value, context, positional information; causal mask สำหรับ forecasting; temporal vs cross-sectional attention
- **Demo / comparison:** น้ำหนัก attention ในสัญญาณรายเวลา เทียบ simple lag; attention weights ไม่ใช่ causal effect
- **ที่มาและอ่านต่อ:** P08 P18 P23 P31
- **สถานะขององค์ความรู้:** แยกจาก attention factors ใน EP24 ซึ่งเป็นการออกแบบ objective

### Module 05 | Representation Learning จากข้อความ (ML13–15)
**Learning outcome:** จากคำและเอกสารเป็น vector ที่คำนวณความสัมพันธ์ได้
**Long 05:** แปลงข้อความบริษัทสมมติ แล้วเทียบ lexical baseline, Word2Vec และ contextual embedding

#### ML13 Vector Representation และ Similarity
- **Core:** one-hot, bag-of-words, TF-IDF, cosine, distance, Jaccard; normalization และ scale; vector ≠ ความจริงของโลก
- **Demo / comparison:** บริษัทพลังงานและขนส่ง: คำร่วมมาก vs ความหมายใกล้; ยืนยันด้วยตัวอย่าง counterexample
- **ที่มาและอ่านต่อ:** P16 P17 F01 F02
- **สถานะขององค์ความรู้:** พื้นฐานร่วมเพิ่มเติมก่อน embedding models

#### ML14 Word2Vec และ Distributional Learning
- **Core:** token, context, window, CBOW/skip-gram, negative sampling ในฐานะวิธีฝึก; stochastic seeds และ neighbor stability
- **Demo / comparison:** corpus ขนาดเล็ก: นับ co-occurrence ก่อนฝึก; สลับ token order/seed; เปรียบเทียบ ranking
- **ที่มาและอ่านต่อ:** F01 P16; C02
- **สถานะขององค์ความรู้:** สอน algorithm ครั้งเดียวก่อนนำไปใช้กับหุ้นและ crypto

#### ML15 Contextual Embedding, BERT และ Financial NLP
- **Core:** คำเดียวกันคนละบริบท; pooling sentence/filing; domain pretraining, sentiment vs similarity vs extraction; model-date contamination
- **Demo / comparison:** ข่าวบริษัท: sentiment ที่ดีแต่ราคาลง; เทียบ dictionary/FinBERT/contextual embeddings
- **ที่มาและอ่านต่อ:** F02 P04 P17
- **สถานะขององค์ความรู้:** เพิ่ม context-specific representation และ text tasks; ไม่ถือว่า sentiment = alpha

### Module 06 | ความสัมพันธ์ระหว่างสินทรัพย์ที่ไม่อาศัยราคาอย่างเดียว (ML16–18)
**Learning outcome:** สร้าง asset neighbors จากกลไกทางเศรษฐกิจคนละแบบ
**Long 06:** เปรียบเทียบ price/sector/co-holding/text/graph และ random control ใน universe ที่ตรึงเวลา

#### ML16 Asset Embeddings จาก Portfolio Holdings
- **Core:** fund = context, holdings = tokens; weight ordering, exposure และ degree bias; co-holding/Jaccard ก่อน Word2Vec
- **Demo / comparison:** 5 funds: A–B raw overlap 3, A–C 2 แต่ Jaccard 0.60 กับ 0.67; ยังไม่ใช่ผล train Word2Vec
- **ที่มาและอ่านต่อ:** P16 F01; C02 R01
- **สถานะขององค์ความรู้:** แกนใหม่คือบริบทผู้ถือครอง ไม่ทวนสูตร Word2Vec

#### ML17 Business Network จาก Supply Chain และ Text
- **Core:** คู่แข่ง, supplier/customer, symmetric vs directed links; identity masking, historical descriptions, link validity
- **Demo / comparison:** บริษัทน้ำมัน→ขนส่ง vs บริษัทน้ำมันอีกแห่ง; ทดลองความต่างของ lead–lag ด้วย actual availability
- **ที่มาและอ่านต่อ:** P17 P04
- **สถานะขององค์ความรู้:** ส่วนต่อยอด: ความเชื่อมโยงเชิงกลไก ไม่จำเป็นต้องเป็น co-holders

#### ML18 Clustering, Graph Embedding และ Graph Neural Network
- **Core:** node/edge, bipartite fund-stock, hyperedge, message passing; cluster กับ directed graph; degree/randomized edges
- **Demo / comparison:** กลุ่ม ETF ถือหุ้นซ้ำกัน; เปรียบเทียบ graph จาก holdings กับ mutual information / transfer entropy ของ return-volume (P33); crypto protocol/wallet graph เป็นอีกชนิด ไม่ยกความหมาย co-holding ตรง ๆ
- **ที่มาและอ่านต่อ:** P05 P16 P17 P21 P33
- **สถานะขององค์ความรู้:** รูปแบบความสัมพันธ์หลายสินทรัพย์; สร้างกราฟไม่เท่ากับเจอ trade

### Module 07 | Factor Model และ Residual (ML19–21)
**Learning outcome:** แยกผลตอบแทนที่อธิบายได้ออกจากส่วนที่เหลือ
**Long 07:** หุ้นหนึ่งตัวกับ mimicking portfolio: beta exposure, PCA factors, hedge residual

#### ML19 Factor Model และ Market Exposure
- **Core:** market/sector/style factor, beta, systematic vs idiosyncratic return; exposures ที่เปลี่ยนได้
- **Demo / comparison:** หุ้นสองตัวขึ้นพร้อมตลาด ไม่ใช่มีความสัมพันธ์เศรษฐกิจเฉพาะ; คำนวณ residual แบบ toy
- **ที่มาและอ่านต่อ:** P01 P23 P18
- **สถานะขององค์ความรู้:** พื้นฐานที่ทั้งสามงานใช้ร่วมกัน

#### ML20 Latent Factor, PCA และ Autoencoder
- **Core:** เรียนโครงสร้างที่ซ่อนใน panel; dimensionality reduction, reconstruction loss, linear PCA vs nonlinear representation; interpretability
- **Demo / comparison:** return matrix หุ้น/ETF; factor reconstruction เทียบ explicit sector exposure
- **ที่มาและอ่านต่อ:** P01 P23 P18
- **สถานะขององค์ความรู้:** PCA/latent factor เป็นแกนจากงาน; autoencoder เป็นเครื่องมือ prerequisite ต่อยอด ไม่อ้างผลทดลองจาก paper เหล่านี้

#### ML21 Residual Portfolio และ Hedge Construction
- **Core:** hedge weights แบบ ex-ante; remaining risk, beta neutrality ไม่เท่ากับ dollar neutrality; residual forecast ≠ convergence โดยอัตโนมัติ
- **Demo / comparison:** วัด spread ของหุ้นเทียบ basket; hedge cost, shortability, non-price predictors ไม่ใช่ hedge leg
- **ที่มาและอ่านต่อ:** P23 P18 P24
- **สถานะขององค์ความรู้:** การแปลง similarity เป็น trade ต้องผ่านขั้น hedge และ falsification

### Module 08 | จาก Signal สู่ Portfolio Decision (ML22–24)
**Learning outcome:** ทดสอบความสัมพันธ์ แล้วตัดสินใจด้วย objective ที่ใช้ได้จริง
**Long 08:** compare fixed spread rule, conditional forecast และ cost-aware weights โดยไม่เปลี่ยน test set

#### ML22 Lead–Lag, Information Spillover และ Mean Reversion
- **Core:** lagged relationship, transfer entropy (nonlinear directional dependence), benchmark, reversed/randomized links; persistence vs convergence; ไม่สรุป causality จาก correlation
- **Demo / comparison:** supplier กับ customer return หลังข่าว; oil inventory surprise → futures return; native timestamps
- **ที่มาและอ่านต่อ:** P17 P23 P16 P33 P35
- **สถานะขององค์ความรู้:** แยกวิธีตรวจจากขั้นสร้างเครือข่าย EP17

#### ML23 Cross-sectional Ranking และ Signal-to-Position
- **Core:** rank/score, calibrated confidence, exposure/position constraints, threshold; equal weight vs score weight
- **Demo / comparison:** crypto หรือ sector ETF rank; วัด IC และ turnover; แยก long-short กับ long-only
- **ที่มาและอ่านต่อ:** P02 P12 P22 P21 P34 P35
- **สถานะขององค์ความรู้:** เน้นแปลงผลพยากรณ์เป็นขนาด position ไม่ใช่พัฒนาโมเดลใหม่

#### ML24 Cost-aware Portfolio Optimization และ Joint Learning
- **Core:** objective net reward − risk penalty/constraints; sequential factors→signal→allocation กับ joint factors+policy; weak factors/turnover tradeoff
- **Demo / comparison:** fixed PCA hedge เทียบ learn-for-trading factors; คิด gross/net และ capacity ในเงื่อนไขเดียวกัน
- **ที่มาและอ่านต่อ:** P18 P23 P22
- **สถานะขององค์ความรู้:** ส่วนใหม่ของ Attention Factors คือ objective ร่วม ไม่ใช่แค่ Transformer อีกตัว

### Module 09 | Crypto: ข้อมูลและกลไกเฉพาะตลาด (ML25–27)
**Learning outcome:** นำแกนเดิมไปทดสอบกับข้อมูล crypto โดยไม่หลงตัวแปรราคาล้วน
**Long 09:** วิจัย altcoin vs BTC/ETH ด้วย point-in-time cohorts; แยก funding, price และ execution

#### ML25 Crypto Factors และ On-chain Features
- **Core:** cross-sectional characteristic, activity, address/entity uncertainty, exchange/wallet flow; feature availability
- **Demo / comparison:** liquid alts vs BTC/ETH; momentum/liquidity baseline vs เติม on-chain features; delisted assets
- **ที่มาและอ่านต่อ:** P12 P21
- **สถานะขององค์ความรู้:** ส่วนต่อยอดคือ network data และตลาด 24/7 ไม่ทวน tree/regression

#### ML26 Funding Rate, Basis และ Carry Modeling
- **Core:** actual settlement vs forecast, cross-venue spread, native clocks, inventory of collateral, funding reversal/first margin breach
- **Demo / comparison:** BTC และ altcoins 14/30/60/90 วัน; no-change/DAR baseline vs ML; gross funding ไม่ใช่ net return
- **ที่มาและอ่านต่อ:** P25; P23 (กรอบเปรียบเทียบ ไม่ใช่งาน funding)
- **สถานะขององค์ความรู้:** DAR เป็น statistical benchmark; holding horizons เป็นโจทย์เราต่อยอด ไม่ใช่คำแนะนำจาก paper

#### ML27 Order Book, Order Flow และ Execution Risk
- **Core:** quote, trade imbalance, order-flow imbalance, spread, queue, fill/slippage/adverse selection; forecast horizon
- **Demo / comparison:** สอง snapshot เหมือนกันแต่อัตราไหลต่างกัน; maker fill ต้องวัดจริง ไม่อนุมานจาก OHLCV
- **ที่มาและอ่านต่อ:** P06 P19
- **สถานะขององค์ความรู้:** microstructure เป็นฐาน EP35; ไม่บังคับ HFT

### Module 10 | ETF, Macro และ Physical Economy (ML28–30)
**Learning outcome:** โอนหลักวิชาไปสู่สินทรัพย์และความถี่ต่างกัน
**Long 10:** ETF sector/rates/commodity: จัดข้อมูล release-time และเปรียบเทียบ simple portfolio

#### ML28 ETF Rotation และ Relative Value
- **Core:** holdings overlap, sector/country exposure, stock-to-ETF transfer learning (P34), rank, rebalance, investable universe, total return; tracking difference
- **Demo / comparison:** predefined sector ETFs, simple momentum/equal weight vs ML score; timing และ ETF turnover
- **ที่มาและอ่านต่อ:** P22 P16 P33 P34 P36; C05 C06
- **สถานะขององค์ความรู้:** P34 ศึกษา stock-to-equity ETF ranking และ turnover; P33 ใช้ graph features กับ US sector ETF; P36 เป็น sector-allocation comparator ที่ไม่ใช่ ML โดยตรง; P22 เน้น all-weather allocation; ไม่การันตีผลสุทธิของ sector rotation

#### ML29 Asset Allocation และ Risk-based Portfolio
- **Core:** covariance, diversification, inverse-vol/risk parity, mean-variance constraints; cash/rates sensitivity
- **Demo / comparison:** SPY/TLT/GLD equal weight/static vs forecast-driven weights; long-only risk budget and costs
- **ที่มาและอ่านต่อ:** P22 P01 P36
- **สถานะขององค์ความรู้:** เน้นจัดพอร์ตหลายประเภท ไม่ใช่บท model ranking ซ้ำ

#### ML30 Macro, Rates, FX และ Commodity Features
- **Core:** yield curve, currency exposure, carry, inventory/seasonality and surprise; release-time vintage, commodity contract/roll; target ต้อง tradable
- **Demo / comparison:** EIA surprise และ WTI returns; bond ETF/yield change; FX carry baseline; อธิบายว่าผลิตภัณฑ์มี clocks ต่างกัน
- **ที่มาและอ่านต่อ:** P13 P22 P35
- **สถานะขององค์ความรู้:** P35 เติมหลักฐาน FX: textual news และ forward discount ใน LASSO; physical economy เป็น extension ที่ต้องทดสอบ release data โดยเฉพาะ

### Module 11 | ความเสี่ยงและการเลือกใช้สัญญาณ (ML31–33)
**Learning outcome:** โมเดลไม่ต้องเทรดทุกครั้งและต้องรู้เมื่อเสื่อม
**Long 11:** กลยุทธ์เดียวกันผ่านตลาดปกติและ shock; compare unfiltered vs gated

#### ML31 Market Regime Detection
- **Core:** hidden-state models, HMM, jump model, filtered vs smoothed state; regime label ไม่ได้รู้ล่วงหน้า
- **Demo / comparison:** ETF equity/bond switching, volatility state vs fixed cutoff; sensitivity ต่อ delayed switch
- **ที่มาและอ่านต่อ:** P14 P22
- **สถานะขององค์ความรู้:** เพิ่มเติม regime-specific behavior ไม่จำเป็นต้อง predict price

#### ML32 Meta-labeling และ Trade/No-Trade Decision
- **Core:** primary rule ระบุ side, secondary model ให้ probability/size/skip; calibrated threshold และผลเสียจาก false negatives
- **Demo / comparison:** grid/arb rule ก่อนและหลัง filter; วัด opportunity cost, trades skipped และ net return
- **ที่มาและอ่านต่อ:** P29 P30; P02 P09 P14 (กรอบเปรียบเทียบ); C01
- **สถานะขององค์ความรู้:** P30 เติมกรอบ primary strategy + secondary filter/size; P29 เพิ่ม ensemble ใน nonlinearity/multiple regimes; ต้องอ่าน Methods ก่อนกล่าวอ้างผล

#### ML33 Model Drift, Retraining และ Lifecycle
- **Core:** data drift vs concept drift, monitoring, frozen model vs rolling update, rollback, forward/paper testing
- **Demo / comparison:** จำลอง regime shift แล้วตรวจ drift; บันทึกทั้ง model ผ่านและ model เสื่อม
- **ที่มาและอ่านต่อ:** P11 P14 P26; C01 C04
- **สถานะขององค์ความรู้:** เสริมการใช้งานจาก community docs ไม่ถือว่า retrain เป็นประโยชน์เสมอ

### Module 12 | Sequential Decision, Execution และ Hedging (ML34–36)
**Learning outcome:** เมื่อ objective เป็นการเลือกลำดับการกระทำ ไม่ใช่การทายราคา
**Long 12:** ศูนย์กลางคือ state/action/reward และ frictions: execution กับ option hedging เป็นคนละ environment

#### ML34 Reinforcement Learning และ Sequential Decision
- **Core:** state/action/reward, policy, transition, exploration, offline simulation; supervised forecast vs RL; reward hacking
- **Demo / comparison:** toy inventory control: รางวัลเมื่อ fill vs net reward พร้อม penalty
- **ที่มาและอ่านต่อ:** P07 P20
- **สถานะขององค์ความรู้:** พื้นฐานสำหรับ RL ที่ใช้ในสองงาน

#### ML35 Execution Optimization และ Market Making
- **Core:** TWAP/VWAP benchmark, timing/sizing, inventory, queue and adverse selection; reward net after costs
- **Demo / comparison:** เทียบ passive market order schedule กับ policy; realistic fill assumptions ห้ามรับประกัน fill
- **ที่มาและอ่านต่อ:** P20 P06 P19
- **สถานะขององค์ความรู้:** RL execution/LOB evidence; market making เป็นการประยุกต์ที่ต้องมี simulator/ข้อมูลเพิ่ม

#### ML36 Deep Hedging สำหรับ Options
- **Core:** delta hedge vs learned dynamic policy; Greeks, rebalancing, cost, tail-loss objective; contract liquidity
- **Demo / comparison:** short-option toy scenarios: delta hedging กับ policy ภายใต้ cost/shock; ไม่ตีความว่าเป็น arbitrage
- **ที่มาและอ่านต่อ:** P07
- **สถานะขององค์ความรู้:** ส่วนใหม่คือ risk control ของ derivative ไม่ใช่ return prediction

### Module 13 | Frontier Models และการทำวิจัยด้วย AI (ML37–39)
**Learning outcome:** อ่านเทรนด์ใหม่อย่างมีหลัก ไม่ใช้ผล ranking เป็นหลักฐานกำไร
**Long 13:** fixed research budget + naive benchmark + sealed evaluation; แยกตัวสร้าง hypothesis จากตัวทดสอบ

#### ML37 Time-Series Foundation Models
- **Core:** pretraining, zero-shot/fine-tune, probabilistic prediction, prior and contamination; random walk benchmark
- **Demo / comparison:** Chronos/TimesFM vs seasonal/naive/linear; asset-specific failure และ sparse predictability
- **ที่มาและอ่านต่อ:** P15 P26 P08
- **สถานะขององค์ความรู้:** หลักฐานล่าสุดที่ทดสอบเฉพาะงานการเงินช่วยจำกัดข้ออ้างของ general foundation model

#### ML38 Automated Factor Discovery และ Symbolic Regression
- **Core:** symbolic expression, feature generation, grammar/units, genetic programming vs RL program construction vs pre-trained Transformer, complexity penalty, multiple testing และ fixed search budget
- **Demo / comparison:** inventory/price variables; จำกัดสูตรก่อน search และนับทุก hypothesis; เลือกจาก validation ไม่ใช่ final test
- **ที่มาและอ่านต่อ:** P27 P31 P32 P02; P01
- **สถานะขององค์ความรู้:** P27 เกี่ยวกับ agent factor/model discovery; P31 เรียน expression generation จาก pretraining และ P32 ใช้ DRL สร้างโปรแกรม; ไม่สรุปว่าทุก search method ชนะ simple baseline

#### ML39 LLM Agents และ Multi-Agent Quant Research
- **Core:** LLM proposes, deterministic evaluator tests; researcher/skeptic/risk/operator; correlated errors, versioned registry, veto/approval
- **Demo / comparison:** เปรียบเทียบ human-defined search กับ agent search ภายใต้งบเท่ากัน; audit rejected hypotheses
- **ที่มาและอ่านต่อ:** P27 P28 P31 P32; C03
- **สถานะขององค์ความรู้:** แนวคิด frontier ไม่ใช่หลักฐาน live alpha; แยกออกจาก EP06 experiment controls

## 4. Paper-to-Concept crosswalk (แหล่งที่มาและ contribution ที่ไม่ซ้ำ)

ตารางนี้ใช้หลังบทเรียนหรือสำหรับคนผลิตวิดีโอ: ระบุว่างานนั้นเติมส่วนใด และสอนได้แล้วในบทไหน. ไม่ใช้เป็นโครงสอนตามชื่อ paper. ระดับ access สืบทอดจากการทบทวน v0.1; ยังต้องเปิด Methods/appendix ฉบับเต็มก่อนเขียน claim เชิงผลลัพธ์. P23 author manuscript ที่ตรวจซ้ำคือ v2 ต.ค. 2022 ไม่ใช่ revised 2026 (แยกฉบับ journal ที่อ้างใน v0.1).

| ID / แหล่งอ่านต่อ | หลักฐานและระดับ access | แกนที่งานเติม | ข้อจำกัดที่ต้องคงไว้ | บทที่เชื่อมโยง |
|---|---|---|---|---|
| P01 [Giglio, Kelly & Xiu, Factor Models, Machine Learning, and Asset Pricing](https://doi.org/10.1146/annurev-financial-101521-104735), 2022 | Annual Review; abstract read | Organizes ML by purpose: expected returns, factors, exposure, risk premia, model comparison | Background framework, not strategy evidence | ML01, ML07, ML19, ML20, ML29, ML38 |
| P02 [Azevedo & Hoegner, Enhancing stock market anomalies with machine learning](https://doi.org/10.1007/s11156-022-01099-z), 2022 online/2023 issue | Journal; article landing/abstract | Many methods evaluated across historical equity anomalies | Baseline construction, costs, and publication-time discipline matter; not future alpha | ML02, ML08, ML23, ML32, ML38 |
| P03 [Jiang, Kelly & Xiu, (Re-)Imag(in)ing Price Trends](https://doi.org/10.1111/jofi.13268), 2023 | Journal of Finance; author institution summary | Learn patterns in stock price-chart images | Same inputs/numeric baseline and image scaling; not every named TA pattern validated | ML10 |
| P04 [Huang, Wang & Yang, FinBERT](https://doi.org/10.1111/1911-3846.12832), 2023 | Contemporary Accounting Research; primary abstract/summary | Domain-specific language sentiment classification improves over several older baselines in authors' samples | Sentiment classification is not equivalent to trading profit | ML15, ML17 |
| P05 [Cui et al., Temporal-Relational hypergraph tri-Attention networks](https://doi.org/10.1016/j.patcog.2023.109759), 2023 | Pattern Recognition; article sections | Industry and fund-holding groups support graph learning | Time-varying membership, ablation/randomized graph, trading frictions | ML18 |
| P06 [Kolm, Turiel & Westray, Deep order flow imbalance](https://doi.org/10.1111/mafi.12413), 2023 | Mathematical Finance; abstract | OFI-like stationary inputs can be more predictive than raw book snapshots; very short forecast horizon | No inference of attainable fills; proprietary underlying data | ML27, ML35 |
| P07 [Mikkilä & Kanniainen, Empirical deep hedging](https://doi.org/10.1080/14697688.2022.2136037), 2023 | Quantitative Finance; primary excerpts | Empirical and model-generated data for RL option hedge policy | Historical options data licensed; replicate only with authorized data | ML01, ML34, ML36 |
| P08 [Zeng et al., Are Transformers Effective for Time Series Forecasting?](https://arxiv.org/abs/2205.13504), AAAI 2023 | Conference paper; abstract | Simple linear baseline outperformed selected Transformer forecasts in general benchmarks | Not a direct financial P&L result; test task-specific comparison | ML06, ML07, ML11, ML12, ML37 |
| P09 [Kelly, Malamud & Zhou, Virtue of Complexity in Return Prediction](https://doi.org/10.1111/jofi.13298), 2024 | Journal of Finance; article sections | Complexity with appropriate shrinkage can improve results under assumptions; R² need not reflect investment utility | Not a universal rule to make networks larger | ML03, ML06, ML07, ML09, ML10, ML32 |
| P10 [Charting by machines](https://doi.org/10.1016/j.jfineco.2024.103791), 2024 | JFE; accessible introduction/sections | CNN/LSTM using past-return patterns for cross-sectional forecasting | Historical US evidence, negative subperiods and costs need care | ML10, ML11 |
| P11 [Mekelburg & Strauss, Pooling and winsorizing machine learning forecasts](https://doi.org/10.1016/j.jempfin.2024.101538), 2024 | Journal of Empirical Finance; sections read | Ensemble and robust pooling mitigate unstable single-model forecasts | Train-only clipping, compare across periods and economies | ML05, ML06, ML09, ML33 |
| P12 [Machine learning and the cross-section of cryptocurrency returns](https://doi.org/10.1016/j.irfa.2024.103244), 2024 | IRFA; primary article/author abstract | Simpler characteristics drive much of crypto ranking; limited benefit from complexity in study | Illiquidity/long-side beta exposure, actual costs and short legs | ML02, ML08, ML23, ML25 |
| P13 [Wang et al., Predictability of commodity futures returns with machine learning models](https://doi.org/10.1002/fut.22471), 2024 | Journal of Futures Markets; abstract | Commodity-specific and macro features, boosting and Shapley explanations | Bloomberg licensed data; contract roll required | ML02, ML08, ML09, ML30 |
| P14 [Downside risk reduction using regime-switching signals](https://doi.org/10.1057/s41260-024-00376-x), 2024 | Journal of Asset Management; author preprint abstract | Statistical jump model tradeoff with HMM/buy-and-hold | Filtered known states, transaction delays and persistence | ML31, ML32, ML33 |
| P15 [Chronos: Learning the Language of Time Series](https://arxiv.org/abs/2403.07815), 2024 | TMLR/arXiv; abstract | Pretraining and probabilistic zero-shot time series forecasts | Generic forecasting performance is not a claim of financial alpha | ML37 |
| P16 [Gabaix, Koijen, Richmond & Yogo, Asset Embeddings](https://www.nber.org/system/files/working_papers/w33651/w33651.pdf), 2025 | NBER working paper; PDF sections read | Portfolio holdings as context; models include Word2Vec/BERT and recommender approaches; valuation/comovement/investor choices | Holdings release delay, same-quarter explanation vs forward prediction and economic risk; not proof of profitable pairs | ML04, ML13, ML14, ML16, ML18, ML22, ML28 |
| P17 [Breitung & Müller, Global Business Networks](https://doi.org/10.1016/j.jfineco.2025.104007), 2025 | JFE; article abstract and accessible sections | Text embeddings to time-varying business links; lead–lag and differentiated supplier/customer/competition | Historical text generated with newer model risks future knowledge; identity masking reduces but does not guarantee removal | ML04, ML13, ML15, ML17, ML18, ML22 |
| P18 [Attention Factors for Statistical Arbitrage](https://arxiv.org/abs/2510.11616), 2025 | ACM ICAIF proceedings, author version sections | Jointly learn factor embeddings and residual trading policy with costs | Large liquid US universe, demanding data and assumptions; no transfer of author-reported Sharpe | ML03, ML12, ML19, ML20, ML21, ML24 |
| P19 [Briola, Bartolucci & Aste, Deep Limit Order Book Forecasting](https://arxiv.org/abs/2403.09267), journal 2025 | Quantitative Finance; accessible author manuscript | LOBFrame and practical gap between forecast and executable transaction | Fill/queue impact and latency; no assumption of maker fills | ML03, ML27, ML35 |
| P20 [Tonkin et al., Benchmarking deep RL approaches to trade execution](https://doi.org/10.1016/j.pacfin.2025.102876), 2025 | Pacific-Basin Finance Journal; methods excerpt | Modular comparison of RL execution methods | ASX simulator with specific institutional assumptions; no direct live performance | ML01, ML34, ML35 |
| P21 [Li et al., Predicting cryptocurrency returns with machine learning](https://doi.org/10.1016/j.pacfin.2025.103033), 2026 | Pacific-Basin Finance Journal; article abstract | Macro/on-chain factors, trees vs neural networks and interpretation | Point-in-time on-chain data and after-cost tradability | ML04, ML08, ML09, ML18, ML23, ML25 |
| P22 [Machine learning-based portfolio optimization: all-weather portfolio](https://doi.org/10.1186/s40854-026-00927-8), 2026 | Financial Innovation; sections/tables read | SPY/TLT/GLD; regularized regression often strong vs more complex alternatives | Sample static benchmarks and costs; not universally best nor guaranteed return | ML03, ML04, ML07, ML23, ML24, ML28, ML29, ML30, ML31 |
| P23 [Guijarro-Ordonez, Pelger & Zanotti, Deep Learning Statistical Arbitrage](https://doi.org/10.1287/mnsc.2022.03132), 2026 issue; [author manuscript v2, Oct 2022](https://arxiv.org/abs/2106.04028) | Management Science; author manuscript sections | Factor residual portfolios, convolutional Transformer, constrained trading policy | Prior versions predate 2022; cite final version; explicit net-vs-gross costs | ML01, ML02, ML05, ML12, ML19, ML20, ML21, ML22, ML24, ML26 |
| P24 [From pixels to profits](https://doi.org/10.1007/s11408-026-00507-x), 2026 | Financial Markets and Portfolio Management; sections read | Images encode stock, hedge and residual; compare numeric TA baselines | Gross evidence, sensitivity to hedge/beta and costs | ML10, ML21 |
| P25 [Predictability of funding rates](https://www.sciencedirect.com/science/article/pii/S1057521926003911), 2026 | IRFA; primary indexed abstract, full article unavailable in this pass | DAR forecasts of BTC Binance/Bybit funding; variation over time | DAR is statistical benchmark, not itself proof of ML edge or altcoin persistence | ML02, ML26 |
| P26 [Pretrained Time-Series Foundation Models for Financial Return Forecasting](https://arxiv.org/abs/2606.27100), 2026 | arXiv preprint; sections read | Many foundation-model ranking wins but weak evidence versus random walk on five stocks | Small task set, unreviewed; no economic alpha claim | ML03, ML05, ML06, ML33, ML37 |
| P27 [R&D-Agent-Quant](https://arxiv.org/abs/2505.15155), 2025 | research preprint; abstract | Agent-driven factor and model co-optimization | Search budget, independent tests, multiple comparisons, negative history | ML06, ML38, ML39 |
| P28 [TradingAgents](https://arxiv.org/abs/2412.20138), 2024 | research preprint; abstract | Multi-agent analysis roles and debate | Correlated agent errors and evolving inputs; no authorization to trade | ML39 |

| P29 | [Thumm, Barucca & Joubert, Ensemble Meta-Labeling](https://discovery.ucl.ac.uk/id/eprint/10169066/), 2023 | JFDS; university repository metadata/abstract verified; PDF restricted | การรวม secondary classifiers สำหรับข้อมูลหลาย regime/nonlinearity; เชื่อมการเลือก ensemble กับ trade filter | ยังไม่ตรวจ full experiments; ผลไม่ได้บอกว่า ensemble ชนะทุก regime | ML09, ML32 |
| P30 | [Meta-Labeling: Theory and Framework](https://papers.ssrn.com/sol3/papers.cfm?abstract_id=4032018), 2022 | author SSRN abstract; paper details require full read | secondary ML layer เพื่อ filter false positives และ size primary signal; component decomposition | ไม่ยืนยันผลกับกลยุทธ์ grid/arb ของเรา | ML32 |
| P31 | [Huang et al., AlphaFormer](https://proceedings.mlr.press/v328/huang26a.html), 2026 | PMLR conference; abstract directly read | encoder-decoder Transformer เรียนสร้าง expression ผ่าน synthetic pretraining; transfer prior to unseen dataset | คุณภาพ synthetic time series, search budget, costed backtest; author results not replication | ML12, ML38, ML39 |
| P32 | [Xu et al., Alpha²: Discovering Logical Formulaic Alphas using Deep Reinforcement Learning](https://arxiv.org/abs/2406.16505), 2024 | arXiv abstract; preprint in this review | formula discovery ในรูป sequential program construction; validity/correlation of factors | ต้องตรึง grammar/compute budgets/all trials; ไม่ยืนยัน live performance | ML38, ML39 |
| P33 | [Choi & Kim, Enhancing Exchange-Traded Fund Price Predictions](https://www.mdpi.com/1099-4300/26/1/70), 2024 | Entropy; abstract and article landing directly read | สร้าง graph จาก mutual information และ transfer entropy ของ return/volume; centrality/node embeddings เป็น features ของ boosting | predictive accuracy ไม่ยืนยัน economic P&L; threshold, causality และ out-of-time check | ML18, ML22, ML28 |
| P34 | [Gong & Müller, On the predictability of ETF returns with technical predictors](https://www.sciencedirect.com/science/article/pii/S0927539826000447), 2026 | Journal of Empirical Finance; abstract/introduction directly read | train บนข้อมูลหุ้นที่มีประวัติยาวกว่า แล้วประยุกต์ RF ranking กับ equity ETF; partial retention ลด turnover | ผล spread ที่ abstract รายงานเป็น gross of cost; liquidity and transfer assumptions; not all ETF types | ML08, ML23, ML28 |
| P35 | [Jia et al., Information spillover and cross-predictability of currency returns](https://www.sciencedirect.com/science/article/pii/S0378426624002279), 2024 | Journal of Banking & Finance; primary abstract/index excerpt | ใช้ news variables กับ forward discounts ใน LASSO เพื่อศึกษาการส่งผ่านข้อมูลข้าม FX | ต้องตรวจ timing และ transaction-cost assumptions ก่อนกล่าวอ้าง performance | ML22, ML23, ML30 |
| P36 | [Conlon et al., A financial modeling approach to industry exchange-traded funds selection](https://www.sciencedirect.com/science/article/abs/pii/S0927539823001081), 2023 | Journal of Empirical Finance; primary abstract/index excerpt (non-ML comparator) | แยก joint distribution เป็น marginal/dependence; options-implied distribution, copula และ risk constraints สำหรับ sector ETF allocation | model risk, option data, cost; ไม่ใช่หลักฐาน ML เหนือ portfolio optimization แบบอื่น | ML28, ML29 |

### Foundational / primary sources นอกช่วง 5 ปี (อธิบายหลักการที่ต้องรู้ก่อน)
- F01 Mikolov et al., [Efficient Estimation of Word Representations in Vector Space](https://arxiv.org/abs/1301.3781), 2013, original method; abstract verified. ML13,14,16. CBOW/skip-gram และ continuous word vectors; negative sampling เป็นรายละเอียดของงานต่อเนื่อง ต้องตรวจ primary methods ก่อนอ้างรายละเอียดในบทจริง.
- F02 Devlin et al., [BERT](https://arxiv.org/abs/1810.04805), 2018/2019; original method, abstract verified. ML13,15. Contextual language representation; ไม่ใช่ paper trading.
- R01 [SEC Form 13F FAQ](https://www.sec.gov/rules-regulations/staff-guidance/frequently-asked-questions-about-form-13f), official guidance, checked today. ML04,16. Filing deadline ไม่ใช่เวลาที่ dataset พร้อมสำหรับตัดสินใจ. เก็บ amended/released time.

### Community-to-concept crosswalk (แยกประเภทหลักฐาน)
- C01 [FreqAI documentation](https://www.freqtrade.io/en/2026.8/freqai/), primary tool documentation, rolling retraining/feature pipeline. ML04–09,32–33. ตัวอย่างระบบไม่ใช่ live result.
- C02 [Quantitativo: Asset Embeddings](https://www.quantitativo.com/p/asset-embeddings), 12 Oct 2025, practitioner walkthrough opened. ML14,16. ใช้เป็น implementation idea; เปรียบเทียบ fixed 45-day shortcut กับ actual public timestamp จาก R01. ผลที่ผู้เขียนรายงานยังไม่ได้ทำซ้ำ; ระวังการขายคอร์สและ data assumptions.
- C03 [FinRL-X repository](https://github.com/AI4Finance-Foundation/FinRL-Trading), README inspected in previous pass; modular selection/allocation/execution separation. ML34–39. ไม่รับรองผลการเทรด.
- C04 [Freqtrade strategy research](https://github.com/BenPortz/freqtrade-strategy-research), practitioner report on underperformance versus simple rules, not rerun. ML06,08,33. เป็นตัวอย่าง negative hypothesis.
- C05 [ETF LSTM rebalance example](https://www.youtube.com/watch?v=nD-5GKkpvpM) และ [crypto LightGBM](https://www.youtube.com/watch?v=f4HoOeE3-Zk), indexed descriptions only, ไม่ได้ดู/transcribe ตลอดคลิป. ML11,25,28–29. ใช้เป็น lead for later verification.
- C06 [QuantConnect Strategy Discussion 245](https://www.quantconnect.com/forum/discussion/20149/strategy-discussion-245/), forum lead on universe selection. ML04–06,28; not research proof.
- Facebook/X: ยังไม่ได้ยืนยันต้นฉบับ (access restrictions ในการค้นรอบก่อน); ห้ามนำคำกล่าวอ้างจาก repost มาเป็นผลวิจัย. Community intake: link/date/author, original accessible?, claim, method, assumptions, data and baseline, code available?, replication status, mapped existing EP or genuinely novel concept. เมื่อเข้าถึงจริงค่อยเติมสิ่งที่ paper ไม่มีโดยไม่เพิ่มบทซ้ำ.

## 4A. Deduplication map — สิ่งที่รวมกันและส่วนที่ขยาย

| กลุ่มความรู้ | แหล่งที่ซ้อนกัน/ต่อกัน | บทเจ้าของฐาน | ส่วนเพิ่มที่ไม่ควรกลืนหาย |
|---|---|---|---|
| ข้อมูล → target → split → benchmark | P01 P02 P08 P09 P11 P12 P13 P21 P22 P26 | ML01–06 | objective/metric/split สอนครั้งเดียว; งานแต่ละกลุ่มเพิ่มเฉพาะ data and evaluation geometry (cross-section/time sequence, crypto/ETF/futures) |
| Forecast model complexity | P02 P08 P09 P11 P12 P21 P22 P26 P29 | ML07–12 | เรียน regularization ก่อน; pooling เพิ่มวิธีลด forecast instability; P29 เพิ่ม ensemble บนตัวกรอง signal; P26 เพิ่ม transfer prior และ naive comparison |
| Financial representation: price patterns/images | P03 P10 P24 | ML10–12 | สอน CNN/sequence และ control ที่ input information เท่ากันเพียงครั้งเดียว; P24 เพิ่ม hedge/residual เป็น object ที่ encode |
| Text representation and asset similarity | F01 F02 P04 P05 P16 P17 P33 | ML13–18 | P04 เพิ่ม financial language context, P16 เพิ่ม portfolio context, P17 เพิ่ม business links, P05 เพิ่ม hypergraph, P33 เพิ่ม information-theoretic edges; ไม่สอน cosine/model ซ้ำ |
| Factor/residual → net trading objective | P01 P18 P23 P24 | ML19–24 | P23 factor–residual–signal–policy; P18 เพิ่ม joint objective/cost; P24 เปลี่ยน representation ของ residual; ใช้ hedge basics เดียวกัน |
| Lead–lag / information transfer | P17 P33 P35 | ML22 | P17 text/economic directional link; P33 nonlinear statistical relation; P35 macro/news cross-market; แต่ละ context ไม่ได้พิสูจน์ causality |
| Ranking & investment vehicles | P02 P12 P21 P22 P33 P34 P35 P36 | ML23,25,28–30 | เพิ่มสินทรัพย์และ native constraints: P34 transfer learning stock→ETF; P36 distribution + allocation constraint เป็น non-ML comparator; P35 FX forward discounts |
| Funding & physical flow | P13 P25 | ML26,30 | P25 forecast funding เป็น native settlement/rate; P13 macro/commodity futures; เสริม carry, release clocks และ roll แยกกัน |
| Microstructure & execution | P06 P19 P20 | ML27,34–35 | P06 input OFI, P19 practical forecasting-fill gap, P20 sequential execution benchmark; เพิ่ม policy โดยไม่ทวน LOB |
| Regime + adaptive decision | P07 P14 P29 P30 | ML31–36 | P14 regime signal, P30 meta decision layer, P29 ensemble extension, P07 loss-driven hedge policy; ไม่สับสนกับ directional forecast |
| Foundation / automated search / agent pipeline | P15 P26 P27 P28 P31 P32 | ML37–39 | P15 pretrain forecaster; P26 finance-specific benchmark; P31 pretrain generator of expressions; P32 formulate discovery as sequential program; P27 research automation and P28 roles; registry/holdout ร่วมกัน |

## 5. การประยุกต์ข้ามสินทรัพย์ — ใช้บทเดียวกัน แต่ไม่ใช้สูตรเดียวกันอย่างไร้เงื่อนไข

| สินทรัพย์ | Context / data | Target / ตัวเปรียบเทียบ | ข้อแตกต่างที่ต้องสอน | EP |
|---|---|---|---|---|
| Stocks (US/TH/global) | Filings, ownership, business network, factor/price | future residual/rank; sector, co-holding, random neighbors | actual release/amendments, corporate actions, shortability; 13F vs Form59 คนละ reporting behavior | 04,13–24 |
| ETFs | historical holdings, factor/currency exposures, total returns | rank, relative value, allocation; equal weight, momentum, static | listed universe/time, holdings overlap, distributions, rebalance costs | 16,19–24,28–29 |
| Crypto spot/perps | trade, funding, basis, OI, on-chain, liquidations | net carry, rank, risk, fill; no-change/carry baseline | delisting, venue/funding clocks, margin and collateral, 24/7; do not assume same short mechanics | 25–27,35 |
| Commodities/futures | EIA etc inventory/seasonal, curve/roll | return after release, term carry; naive seasonal | vintage, futures contract not spot, rollover, units and seasonality | 04,22,30 |
| Rates/bonds/FX | yield curve, currency risk and policy releases | return/vol/relative yield and risk; static/naive/carry | duration, currency conversion, market hours; extra market-specific validation needed | 29–30 |
| Options | vol surface, Greeks, quotes, expiries | hedge loss/cost/risk; delta hedge | payoff, option liquidity, margin, settlement, nonlinear risk | 34–36 |

## 6. รูปแบบตอนจริงและเกณฑ์ผ่านก่อนทำคลิป

- ทุก episode สอนสิ่งที่ควรรู้ก่อนเจอชื่อ paper: นิยาม/กลไก, ทำไมต้องใช้, สูตร (อ่านสัญลักษณ์ หน่วย และตัวอย่าง), ตัวอย่างสำเร็จ/ล้มเหลว, เลือกใช้เมื่อใด, แนวคิดต่อยอด. ชื่อเรื่องเป็นหัวข้อที่สอน; hook แยกจากชื่อ.
- ในตอน Long ให้มี worked example และอธิบาย baseline, assumption, limitations และ what to read next. Short แยกหนึ่งคำถามให้จบ; ไม่ใส่ paper citations แทนเนื้อหา. ใช้ source card ตอนจบหรือ description ที่มี paper title, year, section และ DOI/URL ที่ตรวจแล้ว.
- ก่อนนับบทสำเร็จ ทำ check ว่า prerequisite อยู่ก่อน; concept ที่ซ้ำมีบทเจ้าของ; ถ้าพูดถึง concept เดิมใน asset-specific module ให้ recap หนึ่งบรรทัดแล้วสอนเฉพาะ delta. พบผลที่ขัดกันต้องแยก task/asset/sample/horizon/baseline ไม่เลือกเฉพาะผลที่ชอบ.
- ก่อนสร้าง script ใด ๆ ตรวจ primary source/versions, data time, universe, metric and cost; ทำ toy arithmetic independently; หากเสนอ signal หรือผลกำไร ต้องมี fixed test และ comparison จริงก่อนอ้างผล. ประสบการณ์จาก community ไม่ใช่ peer review.
- หลายหัวข้อเป็นพื้นฐานการเรียนที่สังเคราะห์ขึ้นเพื่อเติมช่องว่าง; รายการแหล่งที่มาระบุว่าจุดไหนเป็น paper contribution, จุดไหนเป็น extension. งานที่ยังอ่านได้เพียง abstract/metadata ต้องตรวจ full methods ก่อนเขียน claims; หากไม่เข้าถึงให้สอนหลักการโดยไม่กล่าวอ้างผลเชิงตัวเลข.
- ใช้ Original v54 GPT สำหรับตอนที่อนุมัติภายหลัง; ไม่เปลี่ยน skill หรือสร้าง render ในช่วงกำหนดหัวข้อ. จัดลำดับผลิตหลังผู้ใช้เลือกความลึกและเนื้อหาเท่านั้น.
