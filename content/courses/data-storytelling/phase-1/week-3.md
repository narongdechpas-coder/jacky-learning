---
title: "Gemini AI เบื้องต้น + Prompt สำหรับสไลด์"
hours: 3
---

## 📅 สัปดาห์ที่ 3 — Gemini AI เบื้องต้น + Prompt สำหรับสไลด์

### ⏱️ เวลาโดยประมาณ

ศึกษา 1 ชม. + Workshop 2 ชม. = รวม 3 ชม.

---

### ⚡ Quick Win (ทดสอบก่อนเริ่ม 5 นาที)

เปิด Google Slides → ดูที่ Toolbar ว่ามีไอคอน ✨ (Gemini) หรือไม่

- เห็นไอคอน ✨ แปลว่า Gemini พร้อมใช้งาน ✅
- ไม่เห็น ต้องเปิดใช้ก่อน: Extensions → Add-ons → Get add-ons หรือไปที่ workspace.google.com/intl/th/features/gemini

---

### 😊 Jacky ขออธิบายเพิ่มเติมว่า

<figure class="scene-fig"><img src="/courses/data-storytelling/images/ds-3.webp" alt="ผู้ช่วย AI ข้างตัวตอนทำสไลด์"><figcaption><b>ผู้ช่วย AI ข้างตัวตอนทำสไลด์</b><span>สั่งเป็นภาษาไทยให้ช่วยร่างและสรุป</span></figcaption></figure>

**Gemini ใน Google Slides ทำอะไรได้บ้าง?**

ลองนึกว่า Gemini คือ "ผู้ช่วยฉลาดๆ" ที่นั่งอยู่ข้างๆ ตอนเราสร้างสไลด์ เราพูดกับมันได้เป็นภาษาไทย แล้วมันจะช่วย:

| Gemini ใน Google Slides ทำได้ ✅ | ยังทำได้ไม่ดี ❌ |
| --- | --- |
| สร้างสไลด์ใหม่จากคำอธิบาย | ออกแบบ Visual ที่สวยงามให้ทันที |
| เขียนเนื้อหาใส่สไลด์ | วิเคราะห์ข้อมูลซับซ้อน |
| สรุปข้อความที่ยาวเกินไป | รู้บริบทธุรกิจของบริษัทเรา (ต้องบอกเอง) |
| ปรับโทนการเขียน (ทางการ/ไม่ทางการ) | |
| แนะนำรูปภาพที่เหมาะสม | |
| สร้าง Speaker Notes | |

**ความต่างระหว่าง Claude Chat กับ Gemini ใน Slides:**

| | Claude Chat | Gemini ใน Slides |
| --- | --- | --- |
| ใช้เพื่อ | **คิดและวางแผน** | **ลงมือสร้าง** |
| ช่วยทำอะไร | วางโครง SCR, Key Message, Outline | สร้างสไลด์ เขียนเนื้อหา สรุปข้อความ |
| ทำงานที่ไหน | นอก Google Slides | ใน Google Slides |

วิธีที่ดีที่สุด: วางแผนใน Claude Chat ก่อน แล้วให้ Gemini ใน Slides ลงมือสร้าง

---

### 🔧 วิธีใช้ Gemini ใน Google Slides

**3 วิธีเรียก Gemini:**

| วิธี | ทำอย่างไร | ได้อะไร |
| --- | --- | --- |
| **1. ไอคอน ✨** | คลิกไอคอนใน Toolbar แล้วพิมพ์คำสั่ง | สั่งงานได้ทันที |
| **2. Extensions** | Extensions → Gemini for Workspace | เปิด Sidebar Gemini |
| **3. คลิกขวา** | คลิกขวาที่ Text Box → "Help me write" | ให้ช่วยเขียนหรือปรับข้อความ |

---

### 📝 Prompt Templates สำหรับ Gemini ใน Slides

**Prompt 1 — สร้างสไลด์ใหม่ทั้งชุด**

```prompt gemini
สร้างสไลด์สำหรับนำเสนอเรื่อง [หัวข้อ]
ต่อ [Audience]
มีทั้งหมด [X] หน้า ดังนี้:
หน้า 1: [เนื้อหา]
หน้า 2: [เนื้อหา]
หน้า 3: [เนื้อหา]
โทนการเขียน: [ทางการ/มืออาชีพ/กระชับ]
```

**Prompt 2 — ปรับข้อความที่มีอยู่**

```prompt gemini
ปรับข้อความนี้ให้:
- กระชับขึ้น ไม่เกิน 3 bullet points
- อ่านเข้าใจได้ใน 5 วินาที
- เหมาะกับผู้บริหารที่ไม่มีเวลา

ข้อความเดิม: [วางข้อความ]
```

**Prompt 3 — สร้าง Speaker Notes**

```prompt gemini
สร้าง Speaker Notes สำหรับสไลด์นี้
เนื้อหาสไลด์: [อธิบายเนื้อหา]
เวลาที่มี: [X นาที/สไลด์]
โทน: [เป็นทางการ/เป็นกันเอง]
รวม: ประเด็นที่อยากเน้น + ตัวอย่างที่อาจยก
```

**Prompt 4 — ตรวจสอบและปรับปรุง**

```prompt gemini
ตรวจสอบสไลด์นี้และบอกว่า:
1. Key Message ชัดเจนไหม?
2. มีข้อมูลมากหรือน้อยเกินไปไหม?
3. ควรปรับอะไรเพื่อให้ [Audience] เข้าใจได้ดีขึ้น?

เนื้อหาสไลด์: [อธิบายหรือวางข้อความ]
```

---

### 📺 วิดีโอประกอบ

**วิดีโอ 1 — Gemini ใน Google Slides วิธีใช้ (ภาษาไทย)**

[![Gemini Slides TH](https://img.youtube.com/vi/lagJimSSz1U/0.jpg)](https://www.youtube.com/watch?v=lagJimSSz1U)

🔗 [https://www.youtube.com/watch?v=lagJimSSz1U](https://www.youtube.com/watch?v=lagJimSSz1U)

---

**วิดีโอ 2 — Google Slides AI Features 2024 (English)**

[![Gemini Slides EN](https://img.youtube.com/vi/PIWnZkNGYDI/0.jpg)](https://www.youtube.com/watch?v=PIWnZkNGYDI)

🔗 [https://www.youtube.com/watch?v=PIWnZkNGYDI](https://www.youtube.com/watch?v=PIWnZkNGYDI)

> 💡 ดูเพื่อเห็นทุก Feature ที่ Gemini ทำได้ใน Slides

---

### 📖 Further Reading

-   🔗 [workspace.google.com/intl/th/features/gemini](https://workspace.google.com/intl/th/features/gemini) — Gemini for Workspace
-   🔗 [support.google.com/docs/answer/14275465](https://support.google.com/docs/answer/14275465) — วิธีใช้ Gemini ใน Slides

---

### 💬 Prompt สำเร็จรูป

> 🏷️ **Prompt วางแผน: ใช้ใน `Claude Chat`** 🏷️ **Prompt สร้างสไลด์: ใช้ใน `Gemini ใน Google Slides`**

---

**Prompt วางแผนก่อน (ใช้ใน Claude Chat):**

```prompt claude
[Context] ฉันต้องสร้างสไลด์นำเสนอเรื่อง [หัวข้อ]
ต่อ [Audience] ใช้เวลา [X นาที]
Key Message: [Key Message จากสัปดาห์ที่ 2]

[Task] ช่วยสร้าง Slide Outline ที่ละเอียด
[Spec]
สร้าง Outline โดยระบุทุกสไลด์:
- หมายเลขสไลด์
- ชื่อสไลด์ (Slide Title)
- เนื้อหาหลัก 2-3 ประเด็น
- ประเภทของ Visual ที่ควรใช้ (Chart/Image/Text/Data)
- เวลาที่ควรพูด

[Constraint]
- ทุกสไลด์ต้องสนับสนุน Key Message
- สไลด์แรกต้องดึงความสนใจทันที
- สไลด์สุดท้ายต้องมี Clear Call to Action
```

---

**Prompt สร้างสไลด์จริง (ใช้ใน Gemini ใน Slides):**

```prompt gemini
สร้างสไลด์นำเสนอเรื่อง [หัวข้อ]
สำหรับ [Audience]
มี [X] สไลด์ตามโครงสร้างนี้:

สไลด์ 1: [ชื่อ + เนื้อหาโดยย่อ]
สไลด์ 2: [ชื่อ + เนื้อหาโดยย่อ]
สไลด์ 3: [ชื่อ + เนื้อหาโดยย่อ]

โทนการเขียน: มืออาชีพ กระชับ อ่านง่าย
ภาษา: ภาษาไทย
```

---

### 🖼️ ไฟล์ที่ต้องเตรียมสำหรับ Workshop

| ไฟล์ | รายละเอียด |
| --- | --- |
| สไลด์จากสัปดาห์ 2 | เปิดต่อในสัปดาห์นี้ |
| Key Message สรุปแล้ว | จากสัปดาห์ 2 |
| Outline ที่วางแผน | จาก Claude Chat |

---

### 🛠️ Workshop — "สร้างสไลด์ครบชุดด้วย AI"

> 🏷️ **วางแผน: `Claude Chat`** → **สร้าง: `Gemini ใน Google Slides`** ⏱️ **เวลาโดยประมาณ:** 2 ชั่วโมง

**โจทย์ / Assignment:**

สร้างสไลด์ครบชุด 5–7 หน้า สำหรับนำเสนองานจริงๆ ของตัวเอง โดยใช้ Claude Chat วางแผนก่อน แล้วใช้ Gemini ใน Slides สร้าง

---

**Checkpoint ก่อนเริ่ม:**

- ✅ มี Key Message ที่ผ่าน 3 Tests แล้ว
- ✅ รู้ว่า Audience คือใคร
- ✅ Gemini เปิดใช้งานได้ใน Google Slides

---

**ขั้นตอนเต็ม**

1. **วางแผนใน Claude Chat (30 นาที)** ใช้ Prompt "วางแผนก่อน" ด้านบน จะได้ Outline ละเอียดทุกสไลด์
2. **สร้างใน Google Slides ด้วย Gemini (45 นาที)** เปิด Google Slides ใหม่ คลิก ✨ Gemini แล้วใช้ Prompt "สร้างสไลด์จริง" โดยใส่ Outline จากขั้นที่ 1
3. **ปรับแต่งทีละสไลด์ (30 นาที)** สไลด์ที่ยังไม่ดีพอ คลิกขวา → "Help me write" แล้วใช้ Prompt นี้

```prompt gemini
ปรับข้อความในสไลด์นี้ให้:
- กระชับ อ่านได้ใน 5 วินาที
- เน้น Key Message: [ใส่ Key Message]
- เหมาะกับ [Audience]
ข้อความเดิม: [วางข้อความ]
```

4. **สร้าง Speaker Notes (15 นาที)** แต่ละสไลด์ คลิก Speaker Notes → ✨ แล้วใช้ Prompt 3 จากด้านบน

---

**Acceptance Criteria ✅**

| เกณฑ์ | ผ่าน ✅ | ไม่ผ่าน ❌ |
| --- | --- | --- |
| สไลด์ครบ 5–7 หน้า สร้างด้วย Gemini | ใช้ Gemini จริง ไม่ได้พิมพ์เอง | พิมพ์เองทั้งหมด |
| ทุกสไลด์สนับสนุน Key Message | อ่านทุกหน้าแล้วชัดว่าเกี่ยวกัน | บางหน้าดูไม่เกี่ยวกัน |
| ใช้ทั้ง Claude Chat + Gemini Slides | วางแผนใน Claude สร้างใน Gemini | ใช้แค่ Tool เดียว |
| มี Speaker Notes ทุกหน้า | Gemini สร้าง Notes ไว้แล้ว | ไม่มี Notes |
| นำเสนอได้จริงโดยไม่ต้องอ่านสไลด์ | ทดลองพูดตาม Notes แล้วไหลลื่น | ยังต้องอ่านจากสไลด์ |

---

### 🚨 Common Errors

| ปัญหาที่เจอ | สาเหตุ | วิธีแก้ |
| --- | --- | --- |
| Gemini สร้างเนื้อหาผิดบริบท | Prompt ไม่มีบริบทพอ | เพิ่ม Audience + Key Message ใน Prompt ทุกครั้ง |
| เนื้อหาจาก Gemini ยาวเกินไป | Gemini ชอบเขียนละเอียด | เพิ่ม "ไม่เกิน 3 bullet points" ใน Prompt |
| Gemini ไม่มีในบัญชีที่ใช้ | บัญชี Google ส่วนตัวอาจไม่มี | ใช้บัญชี Workspace หรือใช้ Claude Chat แทน Gemini |

---

> 🎯 ผ่านทุกข้อ → **Phase 1 เสร็จสมบูรณ์!** พร้อมเข้า Phase 2

---

## 🏁 Phase 1 Summary — สิ่งที่ได้เรียนรู้ทั้งหมด

- ✅ เข้าใจหลักการ Data Storytelling ว่าต่างจากการนำเสนอทั่วไปยังไง
- ✅ ใช้โครงสร้าง SCR (Situation-Complication-Resolution) ได้
- ✅ วิเคราะห์ Audience ได้ด้วยคำถาม 4 ข้อ
- ✅ สร้าง Key Message ที่ผ่าน So What / Bumper Sticker / Action Tests
- ✅ รู้หลัก Pyramid Principle — บอกสรุปก่อน แล้วค่อยอธิบาย
- ✅ ใช้ Gemini ใน Google Slides สร้างสไลด์จาก Prompt ได้
- ✅ รู้ความต่างระหว่าง Claude Chat กับ Gemini ใน Slides
- ✅ สร้าง Speaker Notes ด้วย AI ได้

**Deliverables (ชิ้นงาน) จาก Phase 1:**

-   📄 **สไลด์ SCR** — 3 หน้า เล่าเรื่องจากตัวเลข (สัปดาห์ 1)
-   🎯 **สไลด์ปรับตาม Audience** — มี Key Message ที่ผ่าน 3 Tests (สัปดาห์ 2)
-   🤖 **สไลด์ครบชุด 5–7 หน้า** — สร้างด้วย Claude + Gemini (สัปดาห์ 3)

---

> ⏭️ **Phase 2 ถัดไป:** Design พื้นฐาน + Data Visualization — หลักการออกแบบสไลด์ที่สวยงาม, เลือก Chart ให้ถูกประเภท, และใช้สีอย่างมีความหมาย
