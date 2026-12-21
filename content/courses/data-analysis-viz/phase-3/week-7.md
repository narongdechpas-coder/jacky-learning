---
title: "Graph แต่ละแบบใช้เมื่อไหร่ + ตัวอย่าง Interactive"
hours: 2.5
interactive: "chart-types-demo"
---

## 📅 สัปดาห์ที่ 7 — Graph แต่ละแบบใช้เมื่อไหร่ + ตัวอย่าง Interactive

### ⏱️ เวลาโดยประมาณ

ศึกษา 1.5 ชม. + Workshop 1 ชม.

### 😊 Jacky ขออธิบายเพิ่มเติมว่า

<figure class="scene-fig"><img src="/courses/data-analysis-viz/images/dv-7.webp" alt="กราฟแต่ละแบบเล่าเรื่องต่างกัน"><figcaption><b>กราฟแต่ละแบบเล่าเรื่องต่างกัน</b><span>เลือกผิดแบบ คนดูอ่านยากแม้ตัวเลขถูก</span></figcaption></figure>

ลองนึกภาพกล่องเครื่องมือ 🧰 — ไขควง ใช้กับสกรู, ค้อน ใช้กับตะปู ถ้าหยิบค้อนไปตอกสกรู มันก็พอได้ผล แต่ทำงานยากและดูแปลกๆ

กราฟก็เหมือนเครื่องมือ — แต่ละแบบถูกออกแบบมาให้ "เล่าเรื่อง" บางอย่างได้ดีที่สุด ถ้าเลือกกราฟผิดประเภท คนดูจะอ่านข้อมูลยากหรือเข้าใจผิดได้ ทั้งที่ตัวเลขถูกต้องทุกอย่าง

### 📖 เนื้อหาหลัก

#### กราฟพื้นฐาน 4 แบบที่ต้องรู้

| กราฟ | ใช้เมื่อไหร่ | ตัวอย่างจากคอร์สนี้ | ข้อควรระวัง |
| --- | --- | --- | --- |
| **Bar Chart (แท่ง)** | เปรียบเทียบค่าระหว่างหมวดหมู่ที่ไม่ต่อเนื่อง | ยอดขายแต่ละสาขา | ถ้ามีหมวดหมู่เยอะมาก ควรเรียงจากมากไปน้อยจะอ่านง่ายขึ้น |
| **Line Chart (เส้น)** | ดูแนวโน้มที่เปลี่ยนแปลงตามเวลา | ค่าใช้จ่ายรายสัปดาห์ | ใช้ได้กับข้อมูลที่เรียงตามเวลาต่อเนื่องเท่านั้น ไม่ใช่หมวดหมู่ทั่วไป |
| **Pie Chart (วงกลม)** | ดูสัดส่วนของส่วนต่างๆ เทียบกับทั้งหมด (100%) | สัดส่วนค่าใช้จ่ายแต่ละประเภท | ถ้ามีมากกว่า 5-6 ส่วน หรือสัดส่วนใกล้เคียงกันมาก จะแยกด้วยตาแทบไม่ได้ — ใช้ Bar Chart แทนจะดีกว่า |
| **Scatter Plot (จุดกระจาย)** | ดูความสัมพันธ์ระหว่างตัวเลข 2 ชุด | จำนวนบิล vs ยอดขายรวมต่อวัน | ต้องมีข้อมูลตัวเลข 2 แกน (X, Y) ถ้าแกนหนึ่งเป็นหมวดหมู่ ใช้ Bar Chart แทน |

<!-- fig:da-w7-charts -->
<div class="fig-row fig-row--2"><figure class="fig"><svg viewBox="0 0 240 170" role="img" aria-label="bar" xmlns="http://www.w3.org/2000/svg"><title>bar</title><rect x="0.0" y="0.0" width="240.0" height="170.0" rx="10" fill="#F3F4F6"/><line x1="30.0" y1="20.0" x2="30.0" y2="146.0" stroke="#C9CED6" stroke-width="1.4"/><line x1="30.0" y1="146.0" x2="226.0" y2="146.0" stroke="#C9CED6" stroke-width="1.4"/><rect x="56.0" y="50.0" width="36.0" height="96.0" rx="3" fill="#2F6BFF"/><rect x="112.0" y="76.0" width="36.0" height="70.0" rx="3" fill="#2F6BFF"/><rect x="168.0" y="34.0" width="36.0" height="112.0" rx="3" fill="#2F6BFF"/><text x="74.0" y="162.0" font-size="11" fill="#5F6773" font-weight="400" text-anchor="middle">สาขา A</text><text x="130.0" y="162.0" font-size="11" fill="#5F6773" font-weight="400" text-anchor="middle">สาขา B</text><text x="186.0" y="162.0" font-size="11" fill="#5F6773" font-weight="400" text-anchor="middle">สาขา C</text></svg><figcaption><b>Bar Chart (แท่ง)</b><span>เทียบหมวดหมู่ เช่น ยอดขายแต่ละสาขา</span></figcaption></figure><figure class="fig"><svg viewBox="0 0 240 170" role="img" aria-label="line" xmlns="http://www.w3.org/2000/svg"><title>line</title><rect x="0.0" y="0.0" width="240.0" height="170.0" rx="10" fill="#F3F4F6"/><line x1="30.0" y1="20.0" x2="30.0" y2="146.0" stroke="#C9CED6" stroke-width="1.4"/><line x1="30.0" y1="146.0" x2="226.0" y2="146.0" stroke="#C9CED6" stroke-width="1.4"/><polyline points="42,110 67,96 92,104 117,80 142,86 167,62 192,54 217,40" fill="none" stroke="#2F6BFF" stroke-width="2.6" stroke-linejoin="round"/><circle cx="42.0" cy="110.0" r="3.5" fill="#FFFFFF" stroke="#2F6BFF" stroke-width="2"/><circle cx="67.0" cy="96.0" r="3.5" fill="#FFFFFF" stroke="#2F6BFF" stroke-width="2"/><circle cx="92.0" cy="104.0" r="3.5" fill="#FFFFFF" stroke="#2F6BFF" stroke-width="2"/><circle cx="117.0" cy="80.0" r="3.5" fill="#FFFFFF" stroke="#2F6BFF" stroke-width="2"/><circle cx="142.0" cy="86.0" r="3.5" fill="#FFFFFF" stroke="#2F6BFF" stroke-width="2"/><circle cx="167.0" cy="62.0" r="3.5" fill="#FFFFFF" stroke="#2F6BFF" stroke-width="2"/><circle cx="192.0" cy="54.0" r="3.5" fill="#FFFFFF" stroke="#2F6BFF" stroke-width="2"/><circle cx="217.0" cy="40.0" r="3.5" fill="#FFFFFF" stroke="#2F6BFF" stroke-width="2"/><text x="128.0" y="162.0" font-size="11" fill="#5F6773" font-weight="400" text-anchor="middle">สัปดาห์ที่ 1 → 8</text></svg><figcaption><b>Line Chart (เส้น)</b><span>ดูแนวโน้มตามเวลา เช่น ค่าใช้จ่ายรายสัปดาห์</span></figcaption></figure><figure class="fig"><svg viewBox="0 0 240 170" role="img" aria-label="pie" xmlns="http://www.w3.org/2000/svg"><title>pie</title><rect x="0.0" y="0.0" width="240.0" height="170.0" rx="10" fill="#F3F4F6"/><path d="M120 85 L120.0 23.0 A62 62 0 0 1 162.4 130.2 Z" fill="#2F6BFF" stroke="#fff" stroke-width="2"/><path d="M120 85 L162.4 130.2 A62 62 0 0 1 69.8 121.4 Z" fill="#7FA4FF" stroke="#fff" stroke-width="2"/><path d="M120 85 L69.8 121.4 A62 62 0 0 1 69.8 48.6 Z" fill="#B7CBFF" stroke="#fff" stroke-width="2"/><path d="M120 85 L69.8 48.6 A62 62 0 0 1 120.0 23.0 Z" fill="#DCE6FF" stroke="#fff" stroke-width="2"/></svg><figcaption><b>Pie Chart (วงกลม)</b><span>ดูสัดส่วนเทียบทั้งหมด ไม่เกิน 5–6 ส่วน</span></figcaption></figure><figure class="fig"><svg viewBox="0 0 240 170" role="img" aria-label="scatter" xmlns="http://www.w3.org/2000/svg"><title>scatter</title><rect x="0.0" y="0.0" width="240.0" height="170.0" rx="10" fill="#F3F4F6"/><line x1="30.0" y1="20.0" x2="30.0" y2="146.0" stroke="#C9CED6" stroke-width="1.4"/><line x1="30.0" y1="146.0" x2="226.0" y2="146.0" stroke="#C9CED6" stroke-width="1.4"/><line x1="42.0" y1="130.0" x2="214.0" y2="36.0" stroke="#7FA4FF" stroke-width="1.6" stroke-dasharray="4 3"/><circle cx="48.0" cy="128.0" r="4.5" fill="#2F6BFF" fill-opacity=".85"/><circle cx="62.0" cy="118.0" r="4.5" fill="#2F6BFF" fill-opacity=".85"/><circle cx="70.0" cy="122.0" r="4.5" fill="#2F6BFF" fill-opacity=".85"/><circle cx="84.0" cy="104.0" r="4.5" fill="#2F6BFF" fill-opacity=".85"/><circle cx="96.0" cy="108.0" r="4.5" fill="#2F6BFF" fill-opacity=".85"/><circle cx="108.0" cy="92.0" r="4.5" fill="#2F6BFF" fill-opacity=".85"/><circle cx="118.0" cy="96.0" r="4.5" fill="#2F6BFF" fill-opacity=".85"/><circle cx="132.0" cy="80.0" r="4.5" fill="#2F6BFF" fill-opacity=".85"/><circle cx="144.0" cy="84.0" r="4.5" fill="#2F6BFF" fill-opacity=".85"/><circle cx="156.0" cy="66.0" r="4.5" fill="#2F6BFF" fill-opacity=".85"/><circle cx="170.0" cy="70.0" r="4.5" fill="#2F6BFF" fill-opacity=".85"/><circle cx="184.0" cy="52.0" r="4.5" fill="#2F6BFF" fill-opacity=".85"/><circle cx="198.0" cy="46.0" r="4.5" fill="#2F6BFF" fill-opacity=".85"/><circle cx="210.0" cy="38.0" r="4.5" fill="#2F6BFF" fill-opacity=".85"/><circle cx="90.0" cy="124.0" r="4.5" fill="#2F6BFF" fill-opacity=".85"/><circle cx="150.0" cy="92.0" r="4.5" fill="#2F6BFF" fill-opacity=".85"/><text x="128.0" y="162.0" font-size="11" fill="#5F6773" font-weight="400" text-anchor="middle">จำนวนบิล →</text><text x="34.0" y="13.0" font-size="11" fill="#5F6773" font-weight="400" text-anchor="start">↑ ยอดขาย</text></svg><figcaption><b>Scatter Plot (จุดกระจาย)</b><span>ดูความสัมพันธ์ของตัวเลข 2 ชุด</span></figcaption></figure></div>
<!-- /fig -->

#### หลักเลือกกราฟแบบเร็ว (3 คำถาม)

1.  **ข้อมูลเป็นช่วงเวลาไหม?** → ใช่ → Line Chart
2.  **อยากเทียบหมวดหมู่กันไหม?** → ใช่ → Bar Chart
3.  **อยากดูว่า "ส่วนนี้คิดเป็นกี่ % ของทั้งหมด" และมีไม่เกิน 5-6 หมวดไหม?** → ใช่ → Pie Chart (ถ้าไม่ใช่ → Bar Chart)
4.  ถ้าไม่ใช่ข้อไหนเลย และมีตัวเลข 2 ชุดที่อยากดูความสัมพันธ์ → Scatter Plot

### 🖱️ ตัวอย่าง Interactive (ด้านล่างหน้านี้)

ด้านล่างมีกราฟ Interactive ให้ลองเล่นได้เลย — ข้อมูลชุดเดียวกันแต่แสดงต่างรูปแบบ:

-   กดปุ่ม **"สุ่มข้อมูลใหม่"** เพื่อดูว่ากราฟแต่ละแบบ "อ่านง่าย/อ่านยาก" ต่างกันแค่ไหนเมื่อข้อมูลเปลี่ยน
-   เปรียบเทียบ Pie Chart ตอนมี **4 หมวด vs 10 หมวด** — จะเห็นว่าพอหมวดมากขึ้น Pie Chart อ่านยากขึ้นทันที

### ⚡ Quick Win (ทดสอบได้ใน 5 นาที)

1.  เลื่อนลงดู Interactive Demo ด้านล่าง
2.  กดปุ่ม **"10 หมวด (อ่านยาก?)"** ในส่วน Pie Challenge
3.  ลองบอกว่า "หมวดไหนสัดส่วนมากที่สุด" ภายใน 5 วินาที — แล้วดู **Bar Chart ด้านข้าง** ลองบอกอีกครั้ง

✅ ถ้าสังเกตว่า Bar Chart บอกคำตอบได้เร็ว/ชัดกว่า Pie Chart เมื่อหมวดหมู่เยอะ → เข้าใจหลักการแล้ว!

### 💬 Prompt สำเร็จรูป

ใช้ใน **Claude Chat** เมื่อไม่แน่ใจว่า insight ที่มี ควรทำเป็นกราฟแบบไหน:

```prompt claude
[Context] ฉันมี insight: "ค่าอาหารคิดเป็น 30% ของค่าใช้จ่ายรวม และค่าใช้จ่ายรวมเพิ่มขึ้น 20% จากสัปดาห์ก่อน"
[Task] ช่วยแนะนำว่าควรทำกราฟแบบไหน (Bar/Line/Pie/Scatter) สำหรับ insight แต่ละข้อ
[Spec] อธิบายเหตุผลสั้นๆ ว่าทำไมเลือกกราฟแบบนั้น
[Constraint] ต้องทำได้ใน Excel/Google Sheets หรือ Looker Studio
```

### 🛠️ Workshop + โจทย์

ใช้ Insight 3 อันดับจาก Phase 2 สัปดาห์ 5:

1.  สำหรับแต่ละ insight เลือกกราฟที่เหมาะสม (ใช้หลัก 3 คำถามด้านบน)
2.  สร้างกราฟจริงใน Google Sheets (`Insert > Chart`) จากข้อมูล/Pivot Table ที่มี
3.  ลองสร้างกราฟแบบ "ผิดประเภท" 1 อัน (เช่น Pie Chart ที่มี 8+ หมวด) เทียบกับกราฟที่เลือกถูก — สังเกตความต่าง

### ✅ Acceptance Criteria

| เกณฑ์ | ผ่าน ✅ | ไม่ผ่าน ❌ |
| --- | --- | --- |
| เลือกกราฟ | กราฟที่เลือกตรงกับหลัก 3 คำถาม และอธิบายเหตุผลได้ | เลือกกราฟโดยไม่มีเหตุผล หรือเลือกผิดประเภท |
| สร้างกราฟจริง | กราฟแสดงข้อมูลถูกต้อง มีชื่อกราฟ/แกนชัดเจน | ไม่มีชื่อกราฟ/แกน หรือข้อมูลผิด |
| เปรียบเทียบกราฟผิด/ถูก | อธิบายได้ว่ากราฟแบบไหนอ่านง่ายกว่าและเพราะอะไร | ตอบแค่ "ดูดีกว่า" โดยไม่อธิบายเหตุผล |

### 🚨 Common Errors

| Error | สาเหตุ | วิธีแก้ |
| --- | --- | --- |
| Pie Chart อ่านไม่ออกว่าหมวดไหนใหญ่สุด | มีหมวดหมู่มากเกินไป หรือสัดส่วนใกล้เคียงกัน | เปลี่ยนเป็น Bar Chart เรียงจากมากไปน้อย |
| Line Chart ดูเป็นแท่งหยักๆ ไม่ต่อเนื่อง | แกน X ไม่ได้เรียงตามเวลา หรือมีช่วงเวลาขาดหาย | ตรวจสอบว่าข้อมูลเรียงตามวันที่/สัปดาห์ถูกต้องและต่อเนื่อง |
| กราฟไม่มีชื่อ/แกนไม่มีหน่วย | ลืมตั้งชื่อกราฟและแกนตอนสร้าง | คลิกกราฟ > Customize > ใส่ Chart title และ Axis title |

### 📖 Further Reading

-   เปิดไฟล์ `course-data-analysis-viz-phase3-charts-demo.html` ซ้ำได้เรื่อยๆ เพื่อฝึกสังเกตความแตกต่างของกราฟแต่ละแบบ

---
