# BERT: Pre-training of Deep Bidirectional Transformers for Language Understanding

- **ผู้เขียน:** Jacob Devlin, Ming-Wei Chang, Kenton Lee, Kristina Toutanova (Google AI Language)
- **ปีและที่เผยแพร่:** arXiv 1810.04805 ส่งครั้งแรก 11 ต.ค. 2018 ฉบับที่อ่านคือ v2 (24 พ.ค. 2019) หมวด cs.CL · ตีพิมพ์ใน NAACL-HLT 2019 หน้า 4171–4186 (ตาม OpenAlex W2963341956, DOI 10.18653/v1/N19-1423)
- **ลิงก์:** https://arxiv.org/abs/1810.04805
- **ประเภท:** งานจากสาขาอื่น (การประมวลผลภาษาธรรมชาติ)
- **ตอบคำถามใน watchlist:** Q4
- **สถานะการตรวจ:** อ่านฉบับเต็มบางส่วน: บทคัดย่อ, หัวข้อ 1, 2.1, 3 (Input/Output Representations, 3.1, ต้น 3.2) และภาคผนวก A.2 (Pre-training Procedure) ยังไม่ได้อ่านผลการทดลองและ ablation
- **วันที่ทำการ์ด:** 2026-12-10

## ทำอะไร
แก้ข้อจำกัดว่าโมเดลภาษาที่ฝึกไว้ก่อน (pre-trained) รุ่นก่อนอ่านได้ทางเดียว: *"The major limitation is that standard language models are unidirectional, and this limits the choice of architectures that can be used during pre-training."* (หัวข้อ 1 หน้า 1) BERT ฝึกให้ใช้บริบททั้งซ้ายและขวาพร้อมกัน แล้วนำไปปรับ (fine-tune) กับงานเฉพาะได้ *"with just one additional output layer"* (บทคัดย่อ)

## ทำที่ไหน
ฝึกบน BooksCorpus (800 ล้านคำ) และ English Wikipedia (2,500 ล้านคำ) (หัวข้อ 3.1 หน้า 5) ทดสอบกับงานภาษาทั่วไป 11 งาน เช่น GLUE และ SQuAD ไม่เกี่ยวกับการเงิน

## ทำอย่างไร
- **Masked LM:** สุ่มปิดคำแล้วให้ทาย *"we mask 15% of all WordPiece tokens in each sequence at random"* (หัวข้อ 3.1 หน้า 4) ใช้โครงสร้าง encoder ของ [Transformer](2017-vaswani-transformer.md)
- **Next Sentence Prediction:** ฝึกให้บอกว่าประโยค B ตามหลังประโยค A จริงหรือไม่ (หัวข้อ 3.1)
- **ตัวแทนทั้งข้อความ:** ใช้ token พิเศษ [CLS] ที่ต้นข้อความ: *"The final hidden state corresponding to this token is used as the aggregate sequence representation for classification tasks."* (หัวข้อ 3 หน้า 4)
- **การเทียบสองข้อความ:** ป้อนสองข้อความต่อกันเข้าโมเดลครั้งเดียว คั่นด้วย [SEP] (หัวข้อ 3 หน้า 4) ซึ่งแม่นแต่ต้องรันโมเดลใหม่ทุกคู่ จุดนี้คือปัญหาที่ [SBERT](2019-reimers-sbert.md) มาแก้

## ต่างจากวิธีทั่วไปตรงไหน
ต่างจาก Doc2Vec ที่ให้ vector ตายตัวต่อเอกสาร BERT ให้ตัวแทนของคำที่ขึ้นกับบริบท และเปลี่ยนวิธีทำงานเป็น "ฝึกครั้งใหญ่ครั้งเดียว แล้วปรับเล็กน้อยต่อโจทย์"

## ผลและข้อจำกัด
- บทคัดย่อ (ผู้เขียนรายงาน): GLUE 80.5% (เพิ่ม 7.7 จุด), MultiNLI 86.7%, SQuAD v1.1 Test F1 93.2
- ข้อจำกัดที่ผู้เขียนระบุเอง: *"a downside is that we are creating a mismatch between pre-training and fine-tuning, since the [MASK] token does not appear during fine-tuning."* (หัวข้อ 3.1 หน้า 4)
- ความยาวจำกัด: ฝึกด้วยข้อความรวมไม่เกิน 512 tokens (ภาคผนวก A.2 หน้า 13) และ *"Longer sequences are disproportionately expensive because attention is quadratic to the sequence length."* (หน้า 13)
- งานนี้ไม่ได้อ้างว่า vector [CLS] ใช้วัดความคล้ายด้วย cosine ได้ดี ข้อนี้ [SBERT](2019-reimers-sbert.md) ทดสอบภายหลังและพบว่าไม่ดี

## สายที่มา
- ต่อยอดจาก: [Transformer](2017-vaswani-transformer.md) (อ้างหน้า 1 และ 3), Word2Vec (Mikolov et al. 2013, อ้างหน้า 2 ดู [การ์ด Word2Vec](2013-mikolov-word2vec.md)), [Doc2Vec](2014-le-doc2vec.md) (อ้าง "paragraph embeddings (Le and Mikolov, 2014)" หน้า 2)
- ผู้อ้างงานนี้ที่ตรวจแล้ว: [SBERT](2019-reimers-sbert.md) (บทคัดย่อและหน้า 2), [Vamvourellis et al. 2023](2023-vamvourellis-company-similarity-llm.md) (รายการอ้างอิง [11]), [Hoberg et al. 2026](2026-hoberg-website-competitor-networks.md) (อ้าง Devlin et al. 2019 คู่กับ RoBERTa หน้า 6 และ 15 ของ PDF)

## แปลงเป็นการเทรดได้ไหม
ตัวงานไม่เกี่ยวกับตลาด ในการ์ดการเงินรุ่นใหม่ BERT ถูกใช้เป็นฐานที่ปรับให้ทายกลุ่มอุตสาหกรรม (Vamvourellis et al. 2023) ซึ่งเป็น **ตัวหาความสัมพันธ์** แต่ขอบเขต 512 tokens ทำให้อ่าน Item 1 ของ 10-K ได้ไม่ครบในครั้งเดียว

## ช่องว่างสำหรับรายย่อย
โมเดลเปิดให้ใช้ฟรี (หน้า 2 ระบุ github.com/google-research/bert) ข้อควรระวังคือข้อมูลฝึกเป็นหนังสือและ Wikipedia ไม่ใช่เอกสารการเงิน ซึ่งเป็นปัญหาเดียวกับที่ [Loughran & McDonald (2011)](2011-loughran-liability-dictionary.md) ชี้ไว้กับพจนานุกรมทั่วไป (ข้อสังเกตของผู้ช่วยที่เชื่อมสองงาน ไม่ใช่สิ่งที่งานใดงานหนึ่งเขียน)
