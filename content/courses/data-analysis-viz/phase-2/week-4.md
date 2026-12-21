---
title: "สถิติพื้นฐานที่ใช้บ่อย (ค่าเฉลี่ย, สัดส่วน, แนวโน้ม)"
hours: 2.5
---

## 📅 สัปดาห์ที่ 4 — สถิติพื้นฐานที่ใช้บ่อย (ค่าเฉลี่ย, สัดส่วน, แนวโน้ม)

### ⏱️ เวลาโดยประมาณ

ศึกษา 1.5 ชม. + Workshop 1 ชม.

### 😊 Jacky ขออธิบายเพิ่มเติมว่า

<figure class="scene-fig"><img src="/courses/data-analysis-viz/images/dv-4.webp" alt="ตัวเลขสรุปเล่าเรื่องทั้งหมดให้สั้น"><figcaption><b>ตัวเลขสรุปเล่าเรื่องทั้งหมดให้สั้น</b><span>ค่าเฉลี่ย สัดส่วน และแนวโน้ม</span></figcaption></figure>

ลองนึกภาพเพื่อนถามว่า "ช่วงนี้ใช้เงินเดือนละเท่าไหร่" 💰 ถ้าเราตอบโดยอ่านรายการ 100 บรรทัดให้ฟังทั้งหมด เพื่อนคงงง แต่ถ้าตอบว่า "เฉลี่ยเดือนละ 8,000 บาท และเดือนนี้เพิ่มขึ้น 15% จากเดือนก่อน" — เพื่อนเข้าใจภาพรวมทันที

**สถิติพื้นฐาน** คือ "ตัวเลขสรุป" ที่ช่วยเล่าเรื่องของข้อมูลทั้งหมดให้สั้น ชัด และเทียบกันได้ — โดยไม่ต้องอ่านทุกแถว

### 📖 เนื้อหาหลัก

#### 1\. ค่าเฉลี่ย (Mean) vs ค่ากลาง (Median)

| สถิติ | ความหมาย | สูตร Sheets | ใช้ตอนไหน |
| --- | --- | --- | --- |
| **Mean (ค่าเฉลี่ย)** | เอาทุกค่ามาบวกแล้วหารด้วยจำนวน | `=AVERAGE(range)` | ข้อมูลกระจายตัวสม่ำเสมอ ไม่มีค่าผิดปกติสูง/ต่ำมาก |
| **Median (ค่ากลาง)** | ค่าที่อยู่ตรงกลางเมื่อเรียงข้อมูลจากน้อยไปมาก | `=MEDIAN(range)` | มีค่าผิดปกติ (outlier) เช่น เดือนหนึ่งซื้อของแพงผิดปกติ จะทำให้ Mean เพี้ยน |

> 💡 ตัวอย่าง: ค่าใช้จ่าย 5 วัน = 100, 100, 100, 100, 5000 (ซื้อโน้ตบุ๊กวันเดียว) Mean = 1,080 บาท (ดูเหมือนใช้เงินเยอะทุกวัน ทั้งที่ไม่จริง) ส่วน Median = 100 บาท (สะท้อนค่าใช้จ่ายปกติได้ดีกว่า)

<!-- fig:da-w4-mean -->
<div class="fig-row fig-row--2"><figure class="fig"><svg viewBox="0 0 360 150" role="img" aria-label="mean" xmlns="http://www.w3.org/2000/svg"><title>mean</title><rect x="0.0" y="0.0" width="360.0" height="150.0" rx="10" fill="#F3F4F6"/><line x1="30.0" y1="112.0" x2="330.0" y2="112.0" stroke="#A3AAB4" stroke-width="1.4"/><line x1="30.0" y1="108.0" x2="30.0" y2="116.0" stroke="#A3AAB4" stroke-width="1.4"/><text x="30.0" y="132.0" font-size="11" fill="#5F6773" font-weight="400" text-anchor="middle">0</text><line x1="90.0" y1="108.0" x2="90.0" y2="116.0" stroke="#A3AAB4" stroke-width="1.4"/><text x="90.0" y="132.0" font-size="11" fill="#5F6773" font-weight="400" text-anchor="middle">1,000</text><line x1="330.0" y1="108.0" x2="330.0" y2="116.0" stroke="#A3AAB4" stroke-width="1.4"/><text x="330.0" y="132.0" font-size="11" fill="#5F6773" font-weight="400" text-anchor="middle">5,000</text><circle cx="36.0" cy="100.0" r="5.5" fill="#C9CED6"/><circle cx="36.0" cy="87.0" r="5.5" fill="#C9CED6"/><circle cx="36.0" cy="74.0" r="5.5" fill="#C9CED6"/><circle cx="36.0" cy="61.0" r="5.5" fill="#C9CED6"/><circle cx="330.0" cy="100.0" r="5.5" fill="#C9CED6"/><text x="330.0" y="84.0" font-size="11" fill="#5F6773" font-weight="400" text-anchor="middle">โน้ตบุ๊ก</text><line x1="94.8" y1="22.0" x2="94.8" y2="112.0" stroke="#2F6BFF" stroke-width="2.4"/><text x="100.8" y="28.0" font-size="13" fill="#2F6BFF" font-weight="700" text-anchor="start">Mean = 1,080</text></svg><figcaption><b>Mean ถูกดึงไปทางค่าผิดปกติ</b><span>วันที่ซื้อโน้ตบุ๊ก 5,000 ทำให้ค่าเฉลี่ยเป็น 1,080 ทั้งที่วันปกติใช้ 100</span></figcaption></figure><figure class="fig"><svg viewBox="0 0 360 150" role="img" aria-label="median" xmlns="http://www.w3.org/2000/svg"><title>median</title><rect x="0.0" y="0.0" width="360.0" height="150.0" rx="10" fill="#F3F4F6"/><line x1="30.0" y1="112.0" x2="330.0" y2="112.0" stroke="#A3AAB4" stroke-width="1.4"/><line x1="30.0" y1="108.0" x2="30.0" y2="116.0" stroke="#A3AAB4" stroke-width="1.4"/><text x="30.0" y="132.0" font-size="11" fill="#5F6773" font-weight="400" text-anchor="middle">0</text><line x1="90.0" y1="108.0" x2="90.0" y2="116.0" stroke="#A3AAB4" stroke-width="1.4"/><text x="90.0" y="132.0" font-size="11" fill="#5F6773" font-weight="400" text-anchor="middle">1,000</text><line x1="330.0" y1="108.0" x2="330.0" y2="116.0" stroke="#A3AAB4" stroke-width="1.4"/><text x="330.0" y="132.0" font-size="11" fill="#5F6773" font-weight="400" text-anchor="middle">5,000</text><circle cx="36.0" cy="100.0" r="5.5" fill="#C9CED6"/><circle cx="36.0" cy="87.0" r="5.5" fill="#C9CED6"/><circle cx="36.0" cy="74.0" r="5.5" fill="#C9CED6"/><circle cx="36.0" cy="61.0" r="5.5" fill="#C9CED6"/><circle cx="330.0" cy="100.0" r="5.5" fill="#C9CED6"/><text x="330.0" y="84.0" font-size="11" fill="#5F6773" font-weight="400" text-anchor="middle">โน้ตบุ๊ก</text><line x1="36.0" y1="22.0" x2="36.0" y2="112.0" stroke="#2F6BFF" stroke-width="2.4"/><text x="42.0" y="28.0" font-size="13" fill="#2F6BFF" font-weight="700" text-anchor="start">Median = 100</text></svg><figcaption><b>Median อยู่ตรงกลางจริง</b><span>เรียง 5 วันแล้วหยิบตัวกลาง ได้ 100 ตรงกับวันปกติ</span></figcaption></figure></div>
<!-- /fig -->

#### 2\. สัดส่วน / เปอร์เซ็นต์ (Percentage / Proportion)

ใช้บอกว่า "ส่วนหนึ่งคิดเป็นกี่ % ของทั้งหมด"

```
สัดส่วน (%) = (ค่าของกลุ่มที่สนใจ ÷ ค่ารวมทั้งหมด) × 100
```

ตัวอย่าง: ค่าอาหารเดือนนี้ = 3,000 บาท, ค่าใช้จ่ายรวม = 10,000 บาท → ค่าอาหารคิดเป็น 30% ของค่าใช้จ่ายทั้งหมด

<!-- fig:da-w4-share -->
<div class="fig-row fig-row--1 fig-row--narrow"><figure class="fig"><svg viewBox="0 0 360 112" role="img" aria-label="สัดส่วน" xmlns="http://www.w3.org/2000/svg"><title>สัดส่วน</title><rect x="0.0" y="0.0" width="360.0" height="112.0" rx="10" fill="#F3F4F6"/><text x="30.0" y="26.0" font-size="12" fill="#5F6773" font-weight="400" text-anchor="start">ค่าใช้จ่ายรวม 10,000 บาท</text><rect x="30.0" y="38.0" width="300.0" height="34.0" rx="4" fill="#C9CED6"/><rect x="30.0" y="38.0" width="90.0" height="34.0" rx="4" fill="#2F6BFF"/><rect x="116.0" y="38.0" width="4.0" height="34.0" rx="0" fill="#2F6BFF"/><text x="75.0" y="60.0" font-size="14" fill="#FFFFFF" font-weight="700" text-anchor="middle">30%</text><text x="30.0" y="94.0" font-size="12" fill="#2F6BFF" font-weight="700" text-anchor="start">ค่าอาหาร 3,000</text></svg><figcaption><b>ค่าอาหารคิดเป็น 30%</b><span>3,000 ÷ 10,000 × 100 = 30% ของค่าใช้จ่ายทั้งหมด</span></figcaption></figure></div>
<!-- /fig -->

#### 3\. แนวโน้ม / อัตราการเปลี่ยนแปลง (Growth Rate / Trend)

ใช้เทียบ "ตอนนี้" กับ "ช่วงก่อนหน้า" เพื่อดูว่าเพิ่มขึ้นหรือลดลง

```
% การเปลี่ยนแปลง = (ค่าใหม่ − ค่าเก่า) ÷ ค่าเก่า × 100
```

ตัวอย่าง: ยอดขายเดือนนี้ = 12,000, เดือนก่อน = 10,000 → (12,000−10,000)/10,000×100 = **เพิ่มขึ้น 20%**

<!-- fig:da-w4-growth -->
<div class="fig-row fig-row--1 fig-row--narrow"><figure class="fig"><svg viewBox="0 0 360 170" role="img" aria-label="แนวโน้ม" xmlns="http://www.w3.org/2000/svg"><title>แนวโน้ม</title><rect x="0.0" y="0.0" width="360.0" height="170.0" rx="10" fill="#F3F4F6"/><rect x="90.0" y="62.7" width="60.0" height="83.3" rx="3" fill="#C9CED6"/><text x="120.0" y="162.0" font-size="11.5" fill="#5F6773" font-weight="400" text-anchor="middle">เดือนก่อน</text><text x="120.0" y="56.7" font-size="12" fill="#1B1F24" font-weight="600" text-anchor="middle">10,000</text><rect x="210.0" y="46.0" width="60.0" height="100.0" rx="3" fill="#C9CED6"/><text x="240.0" y="162.0" font-size="11.5" fill="#5F6773" font-weight="400" text-anchor="middle">เดือนนี้</text><text x="240.0" y="40.0" font-size="12" fill="#1B1F24" font-weight="600" text-anchor="middle">12,000</text><rect x="210.0" y="46.0" width="60.0" height="16.7" rx="3" fill="#2F6BFF"/><line x1="150.0" y1="62.7" x2="286.0" y2="62.7" stroke="#2F6BFF" stroke-width="1.4" stroke-dasharray="4 3"/><text x="296.0" y="59.3" font-size="14" fill="#2F6BFF" font-weight="700" text-anchor="start">+20%</text></svg><figcaption><b>ยอดขายเพิ่มขึ้น 20%</b><span>ส่วนสีน้ำเงินคือที่เพิ่มมา 2,000 เทียบกับเดือนก่อน 10,000</span></figcaption></figure></div>
<!-- /fig -->

### ⚡ Quick Win (ทดสอบได้ใน 5 นาที)

1.  เปิดตาราง "ค่าใช้จ่ายส่วนตัว" จาก Phase 1
2.  หาผลรวมค่าใช้จ่ายของสัปดาห์ที่ 1 และสัปดาห์ที่ 2 ไว้ในเซลแยกกัน (ใช้ SUMIF ตามคอลัมน์สัปดาห์)
3.  ในเซลใหม่ พิมพ์ `=(สัปดาห์2-สัปดาห์1)/สัปดาห์1*100` เพื่อหา % การเปลี่ยนแปลง

✅ ถ้าได้ตัวเลข % ที่สมเหตุสมผล (เช่น -10% ถึง +50%) → ผ่าน! ถ้าได้ตัวเลขแปลกๆ (เช่น หลักพัน% หรือ error) → ดู Common Errors

### 💬 Prompt สำเร็จรูป

ใช้ใน **Claude Chat** ให้ช่วยตีความตัวเลขสถิติ:

```prompt claude
[Context] ค่าใช้จ่ายของฉัน: เฉลี่ย (Mean) = 1,080 บาท/วัน, ค่ากลาง (Median) = 100 บาท/วัน
[Task] ช่วยอธิบายว่าทำไม Mean กับ Median ต่างกันมาก และควรดูตัวไหนเป็นหลัก
[Spec] ข้อมูล 5 วัน คือ 100, 100, 100, 100, 5000 บาท
[Constraint] อธิบายแบบเข้าใจง่าย ไม่ใช้ศัพท์สถิติเกินจำเป็น
```

### 🛠️ Workshop + โจทย์

ใช้ตาราง "ค่าใช้จ่ายส่วนตัว" (ควรมีข้อมูลอย่างน้อย 2-3 สัปดาห์):

1.  หา Mean และ Median ของค่าใช้จ่ายต่อวัน เปรียบเทียบว่าต่างกันไหม เพราะอะไร
2.  หาสัดส่วน (%) ของค่าใช้จ่ายแต่ละประเภท (อาหาร/เดินทาง/ของใช้ ฯลฯ) เทียบกับยอดรวม
3.  หา % การเปลี่ยนแปลงของยอดใช้จ่ายรวมระหว่างสัปดาห์
4.  เขียนสรุปสั้นๆ 2-3 บรรทัด อธิบายภาพรวมค่าใช้จ่ายของตัวเอง

### ✅ Acceptance Criteria

| เกณฑ์ | ผ่าน ✅ | ไม่ผ่าน ❌ |
| --- | --- | --- |
| Mean / Median | คำนวณได้ถูกต้องทั้งสองค่า และอธิบายได้ว่าต่างกันเพราะอะไร | คำนวณได้แต่ตอบไม่ได้ว่าทำไมต่างกัน |
| สัดส่วน (%) | รวมสัดส่วนทุกประเภทแล้วได้ ~100% | รวมแล้วไม่ใกล้ 100% (แปลว่าหาร/รวมผิด) |
| % การเปลี่ยนแปลง | สูตรถูก (ค่าใหม่-ค่าเก่า)/ค่าเก่า และผลลัพธ์สมเหตุสมผล | สูตรสลับเก่า-ใหม่ หรือหารด้วย 0 |

### 🚨 Common Errors

| Error | สาเหตุ | วิธีแก้ |
| --- | --- | --- |
| `#DIV/0!` | หารด้วยเซลที่มีค่า 0 หรือว่าง (เช่น เดือนก่อนไม่มีข้อมูล) | ตรวจสอบว่าเซลตัวหารมีค่าจริง ถ้าไม่มีข้อมูลให้ใช้ `IFERROR()` ครอบสูตร |
| % การเปลี่ยนแปลงติดลบผิดที่ | สลับค่าเก่ากับค่าใหม่ในสูตร | เช็คลำดับ: `(ค่าใหม่ − ค่าเก่า) ÷ ค่าเก่า` เสมอ |
| สัดส่วนรวมกันไม่ถึง 100% | ลืมรวมบางหมวด หรือมีหมวด "อื่นๆ" ที่ไม่ได้ใส่ | เช็คว่า SUMIF ครอบคลุมทุกหมวดหมู่ที่มีในข้อมูล |

### 📖 Further Reading

-   ลองค้นคำว่า "Mean vs Median outlier" เพื่อดูตัวอย่างเพิ่มเติม

---
