# Universal Patterns in the Blockchain: Analysis of EOAs and Smart Contracts in ERC20 Token Networks

- **ผู้เขียน:** Kundan Mukhia, SR Luwang, Md. Nurujjaman (NIT Sikkim), Tanujit Chakraborty (Sorbonne University Abu Dhabi), Suman Saha (VIT Chennai), Chittaranjan Hens (IIIT Hyderabad)
- **ปีและที่เผยแพร่:** สิงหาคม 2025 · arXiv 2508.04671 ตาม OpenAlex มีฉบับตีพิมพ์ใน PLoS ONE ปี 2026 ชื่อ "Statistical patterns in the Ethereum blockchain: Analysis of EOAs and smart contracts in ERC20 token network" (W7215108386) ยังไม่ได้เปิดฉบับนั้น
- **ลิงก์:** https://arxiv.org/abs/2508.04671
- **ประเภท:** งานจากสาขาอื่น (ฟิสิกส์ / complex systems)
- **ตอบคำถามใน watchlist:** Q1 (วิธีแยกชนิด address ก่อนสร้างความสัมพันธ์จากข้อมูลบน chain)
- **สถานะการตรวจ:** อ่านฉบับเต็มแล้ว (ฉบับ arXiv ลงวันที่ 6 ส.ค. 2025, 25 หน้า ตาราง 1–5) เลขหน้าคือเลข x/25 ที่พิมพ์ไว้ท้ายหน้า
- **วันที่ทำการ์ด:** 2026-12-10

## ทำอะไร
แยกการโอน ERC-20 เป็นสี่ชนิดตามชนิดของผู้ส่งและผู้รับ: EOA–EOA, EOA–SC, SC–EOA และ SC–SC (EOA คือ address ที่ควบคุมด้วยกุญแจ SC คือ smart contract) แล้วดูว่ากฎการกระจายแบบ power law และ Taylor's law ถือได้ในแต่ละชนิดหรือไม่ ข้อค้นพบหลักคือการโอนที่มี EOA เป็นฝ่ายส่งมีสถิติสม่ำเสมอข้ามช่วงเวลา ส่วนการโอนที่มี contract เกี่ยวข้อง โดยเฉพาะ SC–SC เปลี่ยนไปมาและหางหนากว่า

งานนี้ **ไม่ได้แตะราคาหรือผลตอบแทน**

## ทำที่ไหน
Ethereum การโอน ERC-20 รวม 44,858,196 รายการ ช่วงกรกฎาคม 2017 ถึงมีนาคม 2018 แบ่งเป็นสามช่วง ช่วงละสามเดือน (Section 1.1, หน้า 3) ข้อมูลมาจากชุด XBlock-ETH (อ้างอิง [26] Zheng et al. 2020 IEEE OJCS และ [27] เว็บ xblock.pro) ซึ่งมีคอลัมน์ `fromIsContract` และ `toIsContract` ให้แล้ว (หน้า 4) ชุดนี้เป็นชุดข้อมูลวิชาการที่เปิดให้ดาวน์โหลด จากความจำ ยังไม่ได้ตรวจเงื่อนไขการใช้

สัดส่วนตาม Table 1 (หน้า 4): EOA–EOA 30,444,333 รายการ, SC–EOA 10,360,091, EOA–SC 2,866,259, SC–SC 1,187,513

## ทำอย่างไร
1. **แยกชนิด** ด้วยคอลัมน์ fromIsContract/toIsContract (Table 1)
2. **Scaling ระหว่างจำนวนครั้งกับจำนวนคู่ค้า** ต่อผู้ส่งแต่ละราย: V ~ N^α โดย V คือจำนวนครั้งที่ส่ง N คือจำนวนผู้รับไม่ซ้ำ fit บน log-binned 20 ช่อง (สมการ 1–2)
3. **Power law ของจำนวนครั้ง** ส่งและรับ ด้วย MLE เลือก x_min จากระยะ KS และเทียบกับ exponential ด้วย log-likelihood ratio (สมการ 3–4)
4. **Taylor's law ตามเวลา** นับจำนวนการโอนรายชั่วโมงของแต่ละ address หาค่าเฉลี่ยกับความแปรปรวน แล้ว fit σ² = aμ^β (สมการ 9–10) ก่อนนั้นตรวจ stationarity ด้วย KPSS

## ต่างจากวิธีทั่วไปตรงไหน
- งานเครือข่ายการโอนส่วนใหญ่ (เช่น Somin et al.) รวมทุก address เข้าด้วยกัน งานนี้แยกชนิดก่อนวัด ซึ่งเป็นขั้นที่สายการเงินต้องทำก่อนสร้างกราฟ token–token จากข้อมูลบน chain
- ใช้ Taylor's law จากนิเวศวิทยามาวัดความ "เป็นระบบ" ของพฤติกรรม

## ผลและข้อจำกัด
ตัวเลขทั้งหมดเป็นของผู้เขียน
- **Scaling α (Table 2, หน้า 8):** EOA–EOA 1.01 / 0.98 / 1.00 ในสามช่วง ส่วน SC–SC ลดจาก 0.93 เป็น 0.78 และ 0.67
- **Power law (Table 3, หน้า 13):** ผู้ส่ง EOA–EOA γ = 2.32, 2.26 และ 1.76 ในช่วงที่ 3 (x_min กระโดดเป็น 105) ผู้เขียนโยงช่วงที่ 3 กับตลาดร่วงต้นปี 2018 SC–SC มี x_min สูงมากในช่วงที่ 3 (825 ผู้ส่ง 625 ผู้รับ) และระยะ KS สูงสุด
- **Taylor's law (Table 5, หน้า 17):** β อยู่ในช่วง 1.96 ถึง 2.51 ทุกชนิด EOA–EOA นิ่ง (ผู้ส่ง 2.35 ± 0.01) ช่วงกว้างของ SC–SC คือ 0.51 เทียบ 0.17 ของ EOA–EOA (หน้า 19)
- KPSS: มากกว่า 90% ของ address ในทุกชนิดผ่านเกณฑ์ stationary (Table 4, หน้า 17)

ข้อสังเกตจากการอ่าน:
- ตัวเลข α ของ SC–SC ในช่วงที่ 3 ไม่ตรงกันในงานเอง: Table 2 และหน้า 9 เขียน 0.67 แต่หน้า 10 เขียน "dropping from 0.93 in Period 1 to 0.62 in Period 3"
- งานเท่ากับ EOA กับคน: *"There are two types of accounts available in ERC20: one is EOAs, which are controlled by individuals using public-private key pairs, i.e., human users [12]."* (Section 1.1, หน้า 3) แต่ hot wallet ของ exchange, bot และ market maker ส่วนใหญ่ก็เป็น EOA งานไม่ได้แยกกลุ่มนี้ออก จึงยังไม่ได้ตรวจว่า "EOA–EOA" ในงานนี้มีการโอนเข้าออก exchange ปนอยู่แค่ไหน
- ช่วงข้อมูลคือยุค ICO ก่อนมี DEX แบบ AMM แพร่หลาย สัดส่วนของ SC น่าจะต่างมากในปัจจุบัน ยังไม่ได้ตรวจ

## สายที่มา
- ต่อยอดจาก: Somin et al. ([การ์ด](2020-somin-erc20-network.md)) เรื่อง power law ของเครือข่าย ERC-20, Victor & Lüders เรื่องเครือข่าย token แบบ hub-and-spoke, Victor & Weintraud (2021) เรื่อง wash trading บน DEX, Chen et al. (2020) "Traveling the token world"
- ฉบับตีพิมพ์ PLoS ONE 2026 ยังไม่ได้ตรวจว่าเปลี่ยนอะไรจากฉบับ arXiv
- ยังไม่ได้ตรวจว่ามีงานใดต่อยอดไปแล้ว

## แปลงเป็นการเทรดได้ไหม
ไม่ได้โดยตรง แต่ให้ขั้นตอนเตรียมข้อมูลที่ขาดไม่ได้: ก่อนสร้างกราฟ token–token จากการโอนหรือการถือร่วม ต้องแยก contract ออกจาก address ทั่วไป มิฉะนั้น pool ของ DEX หรือ router จะเชื่อมทุก token เข้าหากันเหมือนเป็น "ผู้ถือร่วม" รายใหญ่ งานนี้ให้หลักฐานว่าสองกลุ่มมีสถิติต่างกันจริง แต่ยังต้องแยก exchange ที่เป็น EOA ออกเองด้วยป้ายชื่อจาก explorer

## ช่องว่างสำหรับรายย่อย
- ผู้เขียนเสนอไว้ (Conclusion, หน้า 21): ขยายไป Binance Smart Chain, Solana, Avalanche หาสาเหตุของความผันผวนของ contract และใช้ ML จำแนกพฤติกรรม ไม่มีข้อเสนอเรื่องราคา
- ช่องที่เปิด: แยก EOA ต่อเป็นสามกลุ่ม (exchange ตามป้าย, bot ตามความถี่, คนทั่วไป) แล้วดูว่ากลุ่มไหนนำราคา ข้อมูลทำได้ฟรีจาก Blockscout หรือ BigQuery (จากความจำ ยังไม่ได้ตรวจ)
