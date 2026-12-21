---
title: "Data Visualization — เลือก Chart ให้ถูกประเภท"
hours: 3
---

## 📅 สัปดาห์ที่ 5 — Data Visualization — เลือก Chart ให้ถูกประเภท

### ⏱️ เวลาโดยประมาณ

ศึกษา 1 ชม. + Workshop 2 ชม. = รวม 3 ชม.

---

### ⚡ Quick Win (ทดสอบก่อนเริ่ม 5 นาที)

ดูรูปนี้แล้วบอกว่า Chart ไหนเหมาะกับข้อมูลแบบไหน:

| ข้อมูล | เรื่อง |
| --- | --- |
| A | ยอดขายรายเดือน ม.ค.–ธ.ค. |
| B | สัดส่วนลูกค้าแยกตามอายุ 4 กลุ่ม |
| C | เปรียบเทียบยอดขาย 5 ทีม |
| D | ความสัมพันธ์ระหว่างราคากับยอดขาย |

**เฉลย:** A=Line, B=Pie/Donut (ถ้า≤4), C=Bar, D=Scatter ถ้าตอบถูกหมด = พื้นฐานดีแล้ว ✅

---

### 😊 Jacky ขออธิบายเพิ่มเติมว่า

<figure class="scene-fig"><img src="/courses/data-storytelling/images/ds-5.webp" alt="เลือก Chart ให้ตรงคำถาม"><figcaption><b>เลือก Chart ให้ตรงคำถาม</b><span>แนวโน้มใช้เส้น สัดส่วนใช้วงกลม</span></figcaption></figure>

**Chart ผิดประเภท = ข้อมูลดีก็พังได้**

ลองนึกถึงเราต้องการบอกว่า "อุณหภูมิกรุงเทพเพิ่มขึ้นทุกปี" ถ้าใช้ Pie Chart คนดูจะงงทันที เพราะ Pie Chart บอกสัดส่วน ไม่ใช่แนวโน้ม Line Chart ถึงจะถูกต้องในกรณีนี้

| คำถามที่อยากตอบ | Chart |
| --- | --- |
| "มากหรือน้อยกว่า?" | Bar Chart |
| "เปลี่ยนแปลงยังไงตามเวลา?" | Line Chart |
| "คิดเป็นกี่เปอร์เซ็นต์?" | Pie / Donut Chart |
| "มีความสัมพันธ์กันไหม?" | Scatter Plot |
| "กระจายอยู่ยังไง?" | Histogram |

---

### 📊 Chart Selection Guide — เลือก Chart ให้ถูก

**กฎง่ายๆ ก่อนเลือก Chart:**

ถามตัวเองว่า "ฉันอยากให้คนดูเห็นอะไร?" แล้วเลือกตามตาราง

| อยากให้เห็น | Chart |
| --- | --- |
| เปรียบเทียบค่า | Bar Chart (แนวตั้ง/นอน) |
| แนวโน้มตามเวลา | Line Chart |
| สัดส่วน (ไม่เกิน 5 ชิ้น) | Pie / Donut Chart |
| สัดส่วน (เกิน 5 ชิ้น) | Bar Chart แทน |
| ความสัมพันธ์ | Scatter Plot |
| ส่วนประกอบเปลี่ยนตามเวลา | Stacked Area Chart |
| ตัวเลขเดียวที่สำคัญมาก | Big Number + Text |
| การจัดอันดับ | Horizontal Bar Chart |

<!-- fig:ds-w5-guide -->
<div class="fig-row fig-row--4"><figure class="fig"><svg viewBox="0 0 240 140" role="img" aria-label="bar" xmlns="http://www.w3.org/2000/svg"><title>bar</title><rect x="0.0" y="0.0" width="240.0" height="140.0" rx="10" fill="#F3F4F6"/><line x1="30.0" y1="18.0" x2="30.0" y2="124.0" stroke="#C9CED6" stroke-width="1.4"/><line x1="30.0" y1="124.0" x2="222.0" y2="124.0" stroke="#C9CED6" stroke-width="1.4"/><rect x="46.0" y="54.0" width="28.0" height="70.0" rx="3" fill="#2F6BFF"/><rect x="90.0" y="32.0" width="28.0" height="92.0" rx="3" fill="#2F6BFF"/><rect x="134.0" y="68.0" width="28.0" height="56.0" rx="3" fill="#2F6BFF"/><rect x="178.0" y="44.0" width="28.0" height="80.0" rx="3" fill="#2F6BFF"/></svg><figcaption><b>เปรียบเทียบค่า</b><span>Bar Chart แนวตั้งหรือแนวนอน</span></figcaption></figure><figure class="fig"><svg viewBox="0 0 240 140" role="img" aria-label="line" xmlns="http://www.w3.org/2000/svg"><title>line</title><rect x="0.0" y="0.0" width="240.0" height="140.0" rx="10" fill="#F3F4F6"/><line x1="30.0" y1="18.0" x2="30.0" y2="124.0" stroke="#C9CED6" stroke-width="1.4"/><line x1="30.0" y1="124.0" x2="222.0" y2="124.0" stroke="#C9CED6" stroke-width="1.4"/><polyline points="40,98 65,90 90,94 115,72 140,76 165,56 190,50 215,34" fill="none" stroke="#2F6BFF" stroke-width="2.6" stroke-linejoin="round"/></svg><figcaption><b>แนวโน้มตามเวลา</b><span>Line Chart</span></figcaption></figure><figure class="fig"><svg viewBox="0 0 240 140" role="img" aria-label="pie" xmlns="http://www.w3.org/2000/svg"><title>pie</title><rect x="0.0" y="0.0" width="240.0" height="140.0" rx="10" fill="#F3F4F6"/><path d="M120 70 L120.0 16.0 A54 54 0 0 1 151.7 113.7 Z" fill="#2F6BFF" stroke="#fff" stroke-width="2"/><path d="M120 70 L151.7 113.7 A54 54 0 0 1 72.7 96.0 Z" fill="#7FA4FF" stroke="#fff" stroke-width="2"/><path d="M120 70 L72.7 96.0 A54 54 0 0 1 76.3 38.3 Z" fill="#B7CBFF" stroke="#fff" stroke-width="2"/><path d="M120 70 L76.3 38.3 A54 54 0 0 1 120.0 16.0 Z" fill="#DCE6FF" stroke="#fff" stroke-width="2"/><circle cx="120.0" cy="70.0" r="26" fill="#F3F4F6"/></svg><figcaption><b>สัดส่วนไม่เกิน 5 ชิ้น</b><span>Pie หรือ Donut Chart</span></figcaption></figure><figure class="fig"><svg viewBox="0 0 240 140" role="img" aria-label="manybar" xmlns="http://www.w3.org/2000/svg"><title>manybar</title><rect x="0.0" y="0.0" width="240.0" height="140.0" rx="10" fill="#F3F4F6"/><rect x="30.0" y="16.0" width="180.0" height="8.5" rx="2" fill="#2F6BFF"/><rect x="30.0" y="29.5" width="158.0" height="8.5" rx="2" fill="#2F6BFF"/><rect x="30.0" y="43.0" width="140.0" height="8.5" rx="2" fill="#2F6BFF"/><rect x="30.0" y="56.5" width="120.0" height="8.5" rx="2" fill="#2F6BFF"/><rect x="30.0" y="70.0" width="100.0" height="8.5" rx="2" fill="#2F6BFF"/><rect x="30.0" y="83.5" width="84.0" height="8.5" rx="2" fill="#2F6BFF"/><rect x="30.0" y="97.0" width="66.0" height="8.5" rx="2" fill="#2F6BFF"/><rect x="30.0" y="110.5" width="50.0" height="8.5" rx="2" fill="#2F6BFF"/><line x1="30.0" y1="10.0" x2="30.0" y2="126.0" stroke="#C9CED6" stroke-width="1.4"/></svg><figcaption><b>สัดส่วนเกิน 5 ชิ้น</b><span>ใช้ Bar Chart แทน Pie</span></figcaption></figure></div>
<div class="fig-row fig-row--4"><figure class="fig"><svg viewBox="0 0 240 140" role="img" aria-label="scatter" xmlns="http://www.w3.org/2000/svg"><title>scatter</title><rect x="0.0" y="0.0" width="240.0" height="140.0" rx="10" fill="#F3F4F6"/><line x1="30.0" y1="18.0" x2="30.0" y2="124.0" stroke="#C9CED6" stroke-width="1.4"/><line x1="30.0" y1="124.0" x2="222.0" y2="124.0" stroke="#C9CED6" stroke-width="1.4"/><circle cx="44.0" cy="110.0" r="4.5" fill="#2F6BFF" fill-opacity=".85"/><circle cx="58.0" cy="100.0" r="4.5" fill="#2F6BFF" fill-opacity=".85"/><circle cx="70.0" cy="106.0" r="4.5" fill="#2F6BFF" fill-opacity=".85"/><circle cx="84.0" cy="88.0" r="4.5" fill="#2F6BFF" fill-opacity=".85"/><circle cx="98.0" cy="92.0" r="4.5" fill="#2F6BFF" fill-opacity=".85"/><circle cx="110.0" cy="76.0" r="4.5" fill="#2F6BFF" fill-opacity=".85"/><circle cx="124.0" cy="80.0" r="4.5" fill="#2F6BFF" fill-opacity=".85"/><circle cx="138.0" cy="62.0" r="4.5" fill="#2F6BFF" fill-opacity=".85"/><circle cx="152.0" cy="68.0" r="4.5" fill="#2F6BFF" fill-opacity=".85"/><circle cx="166.0" cy="50.0" r="4.5" fill="#2F6BFF" fill-opacity=".85"/><circle cx="182.0" cy="54.0" r="4.5" fill="#2F6BFF" fill-opacity=".85"/><circle cx="198.0" cy="36.0" r="4.5" fill="#2F6BFF" fill-opacity=".85"/><circle cx="212.0" cy="30.0" r="4.5" fill="#2F6BFF" fill-opacity=".85"/></svg><figcaption><b>ความสัมพันธ์</b><span>Scatter Plot</span></figcaption></figure><figure class="fig"><svg viewBox="0 0 240 140" role="img" aria-label="area" xmlns="http://www.w3.org/2000/svg"><title>area</title><rect x="0.0" y="0.0" width="240.0" height="140.0" rx="10" fill="#F3F4F6"/><line x1="30.0" y1="18.0" x2="30.0" y2="124.0" stroke="#C9CED6" stroke-width="1.4"/><line x1="30.0" y1="124.0" x2="222.0" y2="124.0" stroke="#C9CED6" stroke-width="1.4"/><polygon points="30,76 68,64 106,70 144,50 182,46 222,32 222,74 182,82 144,84 106,96 68,94 30,100" fill="#B7CBFF"/><polygon points="30,100 68,94 106,96 144,84 182,82 222,74 222,124 182,124 144,124 106,124 68,124 30,124" fill="#2F6BFF"/></svg><figcaption><b>ส่วนประกอบเปลี่ยนตามเวลา</b><span>Stacked Area Chart</span></figcaption></figure><figure class="fig"><svg viewBox="0 0 240 140" role="img" aria-label="big" xmlns="http://www.w3.org/2000/svg"><title>big</title><rect x="0.0" y="0.0" width="240.0" height="140.0" rx="10" fill="#F3F4F6"/><rect x="50.0" y="26.0" width="140.0" height="54.0" rx="8" fill="#2F6BFF"/><rect x="50.0" y="94.0" width="140.0" height="7.0" rx="3.5" fill="#C9CED6"/><rect x="50.0" y="108.0" width="100.0" height="7.0" rx="3.5" fill="#C9CED6"/></svg><figcaption><b>ตัวเลขเดียวที่สำคัญมาก</b><span>Big Number + Text</span></figcaption></figure><figure class="fig"><svg viewBox="0 0 240 140" role="img" aria-label="barh8" xmlns="http://www.w3.org/2000/svg"><title>barh8</title><rect x="0.0" y="0.0" width="240.0" height="140.0" rx="10" fill="#F3F4F6"/><rect x="30.0" y="16.0" width="180.0" height="8.5" rx="2" fill="#2F6BFF"/><rect x="30.0" y="29.5" width="158.0" height="8.5" rx="2" fill="#C9CED6"/><rect x="30.0" y="43.0" width="140.0" height="8.5" rx="2" fill="#C9CED6"/><rect x="30.0" y="56.5" width="120.0" height="8.5" rx="2" fill="#C9CED6"/><rect x="30.0" y="70.0" width="100.0" height="8.5" rx="2" fill="#C9CED6"/><rect x="30.0" y="83.5" width="84.0" height="8.5" rx="2" fill="#C9CED6"/><rect x="30.0" y="97.0" width="66.0" height="8.5" rx="2" fill="#C9CED6"/><rect x="30.0" y="110.5" width="50.0" height="8.5" rx="2" fill="#C9CED6"/><line x1="30.0" y1="10.0" x2="30.0" y2="126.0" stroke="#C9CED6" stroke-width="1.4"/></svg><figcaption><b>การจัดอันดับ</b><span>Horizontal Bar Chart เรียงมากไปน้อย</span></figcaption></figure></div>
<!-- /fig -->

**ตัวอย่างการใช้ Chart ที่ถูกและผิด:**

| ข้อมูล | ❌ ผิด | ✅ ถูก | เพราะ |
| --- | --- | --- | --- |
| ยอดขาย 8 ทีม | Pie Chart | Horizontal Bar Chart เรียงจากมากไปน้อย | Pie 8 ชิ้นอ่านยาก ตาต้องเดา แต่ Bar เห็นทันทีว่าทีมไหนอันดับ 1 |
| อุณหภูมิ 12 เดือน | Bar Chart | Line Chart | Bar ดูเหมือนค่าแยกจากกัน ไม่เห็น Trend แต่ Line เห็นขึ้น-ลงชัด |

<!-- fig:ds-w5-wrong -->
<div class="fig-row fig-row--2"><figure class="fig"><svg viewBox="0 0 240 140" role="img" aria-label="pie8" xmlns="http://www.w3.org/2000/svg"><title>pie8</title><rect x="0.0" y="0.0" width="240.0" height="140.0" rx="10" fill="#F3F4F6"/><path d="M120 70 L120.0 16.0 A54 54 0 0 1 167.3 44.0 Z" fill="#9AA1AC" stroke="#fff" stroke-width="2"/><path d="M120 70 L167.3 44.0 A54 54 0 0 1 168.9 93.0 Z" fill="#A9AFB9" stroke="#fff" stroke-width="2"/><path d="M120 70 L168.9 93.0 A54 54 0 0 1 133.4 122.3 Z" fill="#B6BCC5" stroke="#fff" stroke-width="2"/><path d="M120 70 L133.4 122.3 A54 54 0 0 1 91.1 115.6 Z" fill="#C3C8D0" stroke="#fff" stroke-width="2"/><path d="M120 70 L91.1 115.6 A54 54 0 0 1 67.7 83.4 Z" fill="#CDD1D8" stroke="#fff" stroke-width="2"/><path d="M120 70 L67.7 83.4 A54 54 0 0 1 71.1 47.0 Z" fill="#D6DAE0" stroke="#fff" stroke-width="2"/><path d="M120 70 L71.1 47.0 A54 54 0 0 1 94.0 22.7 Z" fill="#DFE2E7" stroke="#fff" stroke-width="2"/><path d="M120 70 L94.0 22.7 A54 54 0 0 1 120.0 16.0 Z" fill="#E8EAEE" stroke="#fff" stroke-width="2"/><circle cx="222.0" cy="18.0" r="10" fill="#C81E1E"/><path d="M218 14 L226 22 M226 14 L218 22" stroke="#fff" stroke-width="2.2" stroke-linecap="round"/></svg><figcaption><b>❌ ยอดขาย 8 ทีมเป็น Pie</b><span>ชิ้นขนาดใกล้กัน ตาต้องเดาว่าทีมไหนอันดับ 1</span></figcaption></figure><figure class="fig"><svg viewBox="0 0 240 140" role="img" aria-label="barh8" xmlns="http://www.w3.org/2000/svg"><title>barh8</title><rect x="0.0" y="0.0" width="240.0" height="140.0" rx="10" fill="#F3F4F6"/><rect x="30.0" y="16.0" width="180.0" height="8.5" rx="2" fill="#2F6BFF"/><rect x="30.0" y="29.5" width="158.0" height="8.5" rx="2" fill="#C9CED6"/><rect x="30.0" y="43.0" width="140.0" height="8.5" rx="2" fill="#C9CED6"/><rect x="30.0" y="56.5" width="120.0" height="8.5" rx="2" fill="#C9CED6"/><rect x="30.0" y="70.0" width="100.0" height="8.5" rx="2" fill="#C9CED6"/><rect x="30.0" y="83.5" width="84.0" height="8.5" rx="2" fill="#C9CED6"/><rect x="30.0" y="97.0" width="66.0" height="8.5" rx="2" fill="#C9CED6"/><rect x="30.0" y="110.5" width="50.0" height="8.5" rx="2" fill="#C9CED6"/><line x1="30.0" y1="10.0" x2="30.0" y2="126.0" stroke="#C9CED6" stroke-width="1.4"/><circle cx="222.0" cy="18.0" r="10" fill="#1F9D6B"/><path d="M217 18 L220.5 21.5 L227 14.5" fill="none" stroke="#fff" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"/></svg><figcaption><b>✅ Horizontal Bar เรียงมากไปน้อย</b><span>เห็นทันทีว่าทีมไหนอันดับ 1</span></figcaption></figure></div>
<div class="fig-row fig-row--2"><figure class="fig"><svg viewBox="0 0 240 140" role="img" aria-label="bar12" xmlns="http://www.w3.org/2000/svg"><title>bar12</title><rect x="0.0" y="0.0" width="240.0" height="140.0" rx="10" fill="#F3F4F6"/><line x1="30.0" y1="18.0" x2="30.0" y2="124.0" stroke="#C9CED6" stroke-width="1.4"/><line x1="30.0" y1="124.0" x2="222.0" y2="124.0" stroke="#C9CED6" stroke-width="1.4"/><rect x="36.0" y="105.6" width="10.0" height="18.4" rx="1" fill="#C9CED6"/><rect x="51.5" y="95.3" width="10.0" height="28.7" rx="1" fill="#C9CED6"/><rect x="67.0" y="84.0" width="10.0" height="40.0" rx="1" fill="#C9CED6"/><rect x="82.5" y="72.7" width="10.0" height="51.3" rx="1" fill="#C9CED6"/><rect x="98.0" y="62.4" width="10.0" height="61.6" rx="1" fill="#C9CED6"/><rect x="113.5" y="53.8" width="10.0" height="70.2" rx="1" fill="#C9CED6"/><rect x="129.0" y="47.6" width="10.0" height="76.4" rx="1" fill="#C9CED6"/><rect x="144.5" y="44.4" width="10.0" height="79.6" rx="1" fill="#C9CED6"/><rect x="160.0" y="44.4" width="10.0" height="79.6" rx="1" fill="#C9CED6"/><rect x="175.5" y="47.6" width="10.0" height="76.4" rx="1" fill="#C9CED6"/><rect x="191.0" y="53.8" width="10.0" height="70.2" rx="1" fill="#C9CED6"/><rect x="206.5" y="62.4" width="10.0" height="61.6" rx="1" fill="#C9CED6"/><circle cx="222.0" cy="18.0" r="10" fill="#C81E1E"/><path d="M218 14 L226 22 M226 14 L218 22" stroke="#fff" stroke-width="2.2" stroke-linecap="round"/></svg><figcaption><b>❌ อุณหภูมิ 12 เดือนเป็น Bar</b><span>แท่งดูแยกจากกัน ไม่เห็น Trend</span></figcaption></figure><figure class="fig"><svg viewBox="0 0 240 140" role="img" aria-label="line12" xmlns="http://www.w3.org/2000/svg"><title>line12</title><rect x="0.0" y="0.0" width="240.0" height="140.0" rx="10" fill="#F3F4F6"/><line x1="30.0" y1="18.0" x2="30.0" y2="124.0" stroke="#C9CED6" stroke-width="1.4"/><line x1="30.0" y1="124.0" x2="222.0" y2="124.0" stroke="#C9CED6" stroke-width="1.4"/><polyline points="40.0,105.6 56.5,95.3 73.0,84.0 89.5,72.7 106.0,62.4 122.5,53.8 139.0,47.6 155.5,44.4 172.0,44.4 188.5,47.6 205.0,53.8 221.5,62.4" fill="none" stroke="#2F6BFF" stroke-width="2.6" stroke-linejoin="round"/><circle cx="40.0" cy="105.6" r="3" fill="#FFFFFF" stroke="#2F6BFF" stroke-width="1.8"/><circle cx="56.5" cy="95.3" r="3" fill="#FFFFFF" stroke="#2F6BFF" stroke-width="1.8"/><circle cx="73.0" cy="84.0" r="3" fill="#FFFFFF" stroke="#2F6BFF" stroke-width="1.8"/><circle cx="89.5" cy="72.7" r="3" fill="#FFFFFF" stroke="#2F6BFF" stroke-width="1.8"/><circle cx="106.0" cy="62.4" r="3" fill="#FFFFFF" stroke="#2F6BFF" stroke-width="1.8"/><circle cx="122.5" cy="53.8" r="3" fill="#FFFFFF" stroke="#2F6BFF" stroke-width="1.8"/><circle cx="139.0" cy="47.6" r="3" fill="#FFFFFF" stroke="#2F6BFF" stroke-width="1.8"/><circle cx="155.5" cy="44.4" r="3" fill="#FFFFFF" stroke="#2F6BFF" stroke-width="1.8"/><circle cx="172.0" cy="44.4" r="3" fill="#FFFFFF" stroke="#2F6BFF" stroke-width="1.8"/><circle cx="188.5" cy="47.6" r="3" fill="#FFFFFF" stroke="#2F6BFF" stroke-width="1.8"/><circle cx="205.0" cy="53.8" r="3" fill="#FFFFFF" stroke="#2F6BFF" stroke-width="1.8"/><circle cx="221.5" cy="62.4" r="3" fill="#FFFFFF" stroke="#2F6BFF" stroke-width="1.8"/><circle cx="222.0" cy="18.0" r="10" fill="#1F9D6B"/><path d="M217 18 L220.5 21.5 L227 14.5" fill="none" stroke="#fff" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"/></svg><figcaption><b>✅ Line Chart</b><span>เห็นขึ้นลงตลอดปีชัดเจน</span></figcaption></figure></div>
<!-- /fig -->

---

### ✍️ วิธีสร้าง Chart ใน Google Slides

**วิธีที่ 1: Insert จาก Google Sheets (แนะนำ)**

1. สร้างข้อมูลใน Google Sheets
2. Insert Chart ใน Sheets ก่อน
3. Copy Chart → Paste ใน Slides
4. เลือก "Link to spreadsheet" เพื่ออัพเดตอัตโนมัติ

**วิธีที่ 2: Insert โดยตรงใน Slides**

1. Insert → Chart → เลือกประเภท
2. แก้ข้อมูลใน Sheets ที่ Link มา

**วิธีที่ 3: ให้ Gemini สร้างช่วย** แก้ `[ ]` แล้ววางใน Gemini

```prompt gemini
Insert a bar chart comparing [ข้อมูล] with this data: [วางข้อมูล]
```

---

### 🎨 ปรับแต่ง Chart ให้สื่อสารได้ดีขึ้น

- ✅ ลบ Gridlines ที่ไม่จำเป็น
- ✅ ลบ Legend ถ้ามีแค่ 1 Data Series
- ✅ เพิ่ม Data Labels บนแท่งหรือจุดที่สำคัญ
- ✅ ใช้สีเน้น (Accent Color) แค่ Bar/Line ที่อยากเน้น ที่เหลือใช้สีเทา
- ✅ ชื่อแกน X และ Y ต้องชัดเจน
- ✅ ตัดทศนิยมที่ไม่จำเป็น (1,234,567 ดีกว่า 1,234,567.23)

<!-- fig:ds-w5-polish -->
<div class="fig-row fig-row--3"><figure class="fig"><svg viewBox="0 0 240 170" role="img" aria-label="ปรับ Chart ขั้น 1" xmlns="http://www.w3.org/2000/svg"><title>ปรับ Chart ขั้น 1</title><rect x="0.0" y="0.0" width="240.0" height="170.0" rx="10" fill="#F3F4F6"/><line x1="36.0" y1="44.0" x2="226.0" y2="44.0" stroke="#C81E1E" stroke-width="1.2" stroke-dasharray="4 3"/><line x1="36.0" y1="76.0" x2="226.0" y2="76.0" stroke="#C81E1E" stroke-width="1.2" stroke-dasharray="4 3"/><line x1="36.0" y1="108.0" x2="226.0" y2="108.0" stroke="#C81E1E" stroke-width="1.2" stroke-dasharray="4 3"/><line x1="36.0" y1="16.0" x2="36.0" y2="140.0" stroke="#C9CED6" stroke-width="1.4"/><line x1="36.0" y1="140.0" x2="226.0" y2="140.0" stroke="#C9CED6" stroke-width="1.4"/><rect x="156.0" y="14.0" width="66.0" height="20.0" rx="4" fill="#FFFFFF" stroke="#C9CED6" stroke-width="1.2"/><rect x="162.0" y="21.0" width="8.0" height="6.0" rx="1" fill="#C9CED6"/><rect x="174.0" y="22.0" width="40.0" height="4.0" rx="2" fill="#C9CED6"/><rect x="52.0" y="40.0" width="24.0" height="100.0" rx="3" fill="#A3AAB4"/><rect x="86.0" y="56.0" width="24.0" height="84.0" rx="3" fill="#A3AAB4"/><rect x="120.0" y="70.0" width="24.0" height="70.0" rx="3" fill="#A3AAB4"/><rect x="154.0" y="84.0" width="24.0" height="56.0" rx="3" fill="#A3AAB4"/><rect x="188.0" y="98.0" width="24.0" height="42.0" rx="3" fill="#A3AAB4"/></svg><figcaption><b>1. ลบ Gridlines</b><span>เส้นแดงประคือเส้นตารางที่ลบออก กราฟโล่งขึ้น</span></figcaption></figure><figure class="fig"><svg viewBox="0 0 240 170" role="img" aria-label="ปรับ Chart ขั้น 2" xmlns="http://www.w3.org/2000/svg"><title>ปรับ Chart ขั้น 2</title><rect x="0.0" y="0.0" width="240.0" height="170.0" rx="10" fill="#F3F4F6"/><line x1="36.0" y1="16.0" x2="36.0" y2="140.0" stroke="#C9CED6" stroke-width="1.4"/><line x1="36.0" y1="140.0" x2="226.0" y2="140.0" stroke="#C9CED6" stroke-width="1.4"/><rect x="156.0" y="14.0" width="66.0" height="20.0" rx="4" fill="#FFFFFF" stroke="#C81E1E" stroke-width="1.2" stroke-dasharray="4 3"/><rect x="162.0" y="21.0" width="8.0" height="6.0" rx="1" fill="#C9CED6"/><rect x="174.0" y="22.0" width="40.0" height="4.0" rx="2" fill="#C9CED6"/><rect x="52.0" y="40.0" width="24.0" height="100.0" rx="3" fill="#A3AAB4"/><rect x="86.0" y="56.0" width="24.0" height="84.0" rx="3" fill="#A3AAB4"/><rect x="120.0" y="70.0" width="24.0" height="70.0" rx="3" fill="#A3AAB4"/><rect x="154.0" y="84.0" width="24.0" height="56.0" rx="3" fill="#A3AAB4"/><rect x="188.0" y="98.0" width="24.0" height="42.0" rx="3" fill="#A3AAB4"/></svg><figcaption><b>2. ลบ Legend</b><span>มีข้อมูลชุดเดียว Legend ไม่ได้บอกอะไรเพิ่ม</span></figcaption></figure><figure class="fig"><svg viewBox="0 0 240 170" role="img" aria-label="ปรับ Chart ขั้น 3" xmlns="http://www.w3.org/2000/svg"><title>ปรับ Chart ขั้น 3</title><rect x="0.0" y="0.0" width="240.0" height="170.0" rx="10" fill="#F3F4F6"/><line x1="36.0" y1="16.0" x2="36.0" y2="140.0" stroke="#C9CED6" stroke-width="1.4"/><line x1="36.0" y1="140.0" x2="226.0" y2="140.0" stroke="#C9CED6" stroke-width="1.4"/><rect x="52.0" y="40.0" width="24.0" height="100.0" rx="3" fill="#A3AAB4"/><rect x="86.0" y="56.0" width="24.0" height="84.0" rx="3" fill="#A3AAB4"/><rect x="120.0" y="70.0" width="24.0" height="70.0" rx="3" fill="#A3AAB4"/><rect x="154.0" y="84.0" width="24.0" height="56.0" rx="3" fill="#A3AAB4"/><rect x="188.0" y="98.0" width="24.0" height="42.0" rx="3" fill="#A3AAB4"/><rect x="50.0" y="25.0" width="28.0" height="11.0" rx="5" fill="#2F6BFF"/><rect x="84.0" y="41.0" width="28.0" height="11.0" rx="5" fill="#2F6BFF"/><rect x="118.0" y="55.0" width="28.0" height="11.0" rx="5" fill="#2F6BFF"/><rect x="152.0" y="69.0" width="28.0" height="11.0" rx="5" fill="#2F6BFF"/><rect x="186.0" y="83.0" width="28.0" height="11.0" rx="5" fill="#2F6BFF"/></svg><figcaption><b>3. เพิ่ม Data Labels</b><span>ใส่ตัวเลขบนแท่ง คนดูไม่ต้องเดาจากแกน</span></figcaption></figure><figure class="fig"><svg viewBox="0 0 240 170" role="img" aria-label="ปรับ Chart ขั้น 4" xmlns="http://www.w3.org/2000/svg"><title>ปรับ Chart ขั้น 4</title><rect x="0.0" y="0.0" width="240.0" height="170.0" rx="10" fill="#F3F4F6"/><line x1="36.0" y1="16.0" x2="36.0" y2="140.0" stroke="#C9CED6" stroke-width="1.4"/><line x1="36.0" y1="140.0" x2="226.0" y2="140.0" stroke="#C9CED6" stroke-width="1.4"/><rect x="52.0" y="40.0" width="24.0" height="100.0" rx="3" fill="#2F6BFF"/><rect x="86.0" y="56.0" width="24.0" height="84.0" rx="3" fill="#C9CED6"/><rect x="120.0" y="70.0" width="24.0" height="70.0" rx="3" fill="#C9CED6"/><rect x="154.0" y="84.0" width="24.0" height="56.0" rx="3" fill="#C9CED6"/><rect x="188.0" y="98.0" width="24.0" height="42.0" rx="3" fill="#C9CED6"/><rect x="50.0" y="25.0" width="28.0" height="11.0" rx="5" fill="#2F6BFF"/><rect x="84.0" y="41.0" width="28.0" height="11.0" rx="5" fill="#C9CED6"/><rect x="118.0" y="55.0" width="28.0" height="11.0" rx="5" fill="#C9CED6"/><rect x="152.0" y="69.0" width="28.0" height="11.0" rx="5" fill="#C9CED6"/><rect x="186.0" y="83.0" width="28.0" height="11.0" rx="5" fill="#C9CED6"/></svg><figcaption><b>4. สีเน้นแท่งเดียว</b><span>แท่งที่อยากให้เห็นใช้สีเน้น ที่เหลือเป็นสีเทา</span></figcaption></figure><figure class="fig"><svg viewBox="0 0 240 170" role="img" aria-label="ปรับ Chart ขั้น 5" xmlns="http://www.w3.org/2000/svg"><title>ปรับ Chart ขั้น 5</title><rect x="0.0" y="0.0" width="240.0" height="170.0" rx="10" fill="#F3F4F6"/><line x1="36.0" y1="16.0" x2="36.0" y2="140.0" stroke="#C9CED6" stroke-width="1.4"/><line x1="36.0" y1="140.0" x2="226.0" y2="140.0" stroke="#C9CED6" stroke-width="1.4"/><rect x="52.0" y="40.0" width="24.0" height="100.0" rx="3" fill="#2F6BFF"/><rect x="86.0" y="56.0" width="24.0" height="84.0" rx="3" fill="#C9CED6"/><rect x="120.0" y="70.0" width="24.0" height="70.0" rx="3" fill="#C9CED6"/><rect x="154.0" y="84.0" width="24.0" height="56.0" rx="3" fill="#C9CED6"/><rect x="188.0" y="98.0" width="24.0" height="42.0" rx="3" fill="#C9CED6"/><rect x="50.0" y="25.0" width="28.0" height="11.0" rx="5" fill="#2F6BFF"/><rect x="84.0" y="41.0" width="28.0" height="11.0" rx="5" fill="#C9CED6"/><rect x="118.0" y="55.0" width="28.0" height="11.0" rx="5" fill="#C9CED6"/><rect x="152.0" y="69.0" width="28.0" height="11.0" rx="5" fill="#C9CED6"/><rect x="186.0" y="83.0" width="28.0" height="11.0" rx="5" fill="#C9CED6"/><text x="131.0" y="162.0" font-size="15" fill="#2F6BFF" font-weight="700" text-anchor="middle">ทีม</text><text x="40.0" y="14.0" font-size="15" fill="#2F6BFF" font-weight="700" text-anchor="start">↑ ยอดขาย</text></svg><figcaption><b>5. ชื่อแกน X และ Y</b><span>บอกว่าแกนนอนคือทีม แกนตั้งคือยอดขาย</span></figcaption></figure><figure class="fig"><svg viewBox="0 0 240 170" role="img" aria-label="ตัดทศนิยม" xmlns="http://www.w3.org/2000/svg"><title>ตัดทศนิยม</title><rect x="0.0" y="0.0" width="240.0" height="170.0" rx="10" fill="#F3F4F6"/><text x="120.0" y="62.0" font-size="22" fill="#C81E1E" font-weight="700" text-anchor="middle">1,234,567.23</text><line x1="162.0" y1="55.0" x2="192.0" y2="55.0" stroke="#C81E1E" stroke-width="2.4"/><text x="120.0" y="122.0" font-size="26" fill="#2F6BFF" font-weight="700" text-anchor="middle">1,234,567</text></svg><figcaption><b>6. ตัดทศนิยม</b><span>1,234,567 อ่านเร็วกว่า 1,234,567.23</span></figcaption></figure></div>
<!-- /fig -->

---

### 📺 วิดีโอประกอบ

**วิดีโอ 1 — เลือก Chart ยังไงให้ถูก (ภาษาไทย)**

[![Chart TH](https://img.youtube.com/vi/g4IxcYL1H4Q/0.jpg)](https://www.youtube.com/watch?v=g4IxcYL1H4Q)

🔗 [https://www.youtube.com/watch?v=g4IxcYL1H4Q](https://www.youtube.com/watch?v=g4IxcYL1H4Q)

---

**วิดีโอ 2 — Storytelling with Data Charts (English)**

[![Chart EN](https://img.youtube.com/vi/5Zg-C8AAIGg/0.jpg)](https://www.youtube.com/watch?v=5Zg-C8AAIGg)

🔗 [https://www.youtube.com/watch?v=5Zg-C8AAIGg](https://www.youtube.com/watch?v=5Zg-C8AAIGg)

> 💡 Cole Nussbaumer Knaflic เป็นผู้เชี่ยวชาญ Data Visualization ที่ดีที่สุด

---

### 📖 Further Reading

-   🔗 [datavizproject.com](https://datavizproject.com) — ดูตัวอย่าง Chart ทุกประเภท
-   🔗 [storytellingwithdata.com/chart-guide](https://www.storytellingwithdata.com/chart-guide) — คู่มือเลือก Chart

---

### 💬 Prompt สำเร็จรูป

> 🏷️ **วางแผน: ใช้ใน `Claude Chat`** 🏷️ **สร้าง Chart: ใช้ใน `Google Sheets + Slides`**

---

**Prompt 1 — ให้ AI แนะนำ Chart ที่เหมาะสม**

```prompt claude
[Context] ฉันมีข้อมูลนี้ที่ต้องนำเสนอ:
[วางข้อมูล]
Key Message ที่ต้องการสื่อ: [Key Message]
[Task] แนะนำ Chart ที่เหมาะสมที่สุด
[Spec]
- บอกว่าควรใช้ Chart ประเภทไหน
- อธิบายว่าทำไมถึงเลือก Chart นี้
- บอกว่ามีทางเลือกอื่นอีกไหมและข้อดีข้อเสียของแต่ละแบบ
- แนะนำว่าควรเน้น (Highlight) ค่าไหนด้วย Accent Color
[Constraint] อธิบายจากมุมมอง Audience ไม่ใช่แค่ความสวยงาม
```

---

**Prompt 2 — ให้ AI ช่วยเตรียมข้อมูลสำหรับ Chart**

```prompt claude
[Context] ฉันมีข้อมูลดิบนี้:
[วางข้อมูลดิบ]
[Task] ช่วยจัดเรียงข้อมูลให้พร้อมสำหรับใส่ใน Google Sheets
[Spec]
- จัดรูปแบบเป็น Table ที่ Google Sheets รับได้
- เรียงลำดับที่เหมาะสม (เช่น มากไปน้อย หรือตามเวลา)
- ระบุว่าคอลัมน์ไหนเป็น X-axis และ Y-axis
[Constraint] ให้ข้อมูลเป็น Markdown Table ที่ Copy ไปวางได้เลย
```

---

### 🛠️ Workshop — "Data Dashboard 1 หน้า"

> 🏷️ **Tool ที่ใช้:** Claude Chat + Google Sheets + Google Slides ⏱️ **เวลาโดยประมาณ:** 2 ชั่วโมง

**โจทย์:** สร้างสไลด์ 1 หน้าที่มี 2–3 Chart พร้อม Big Number แสดงสรุปข้อมูลสำคัญในหน้าเดียว

**Acceptance Criteria ✅**

| เกณฑ์ | ผ่าน ✅ | ไม่ผ่าน ❌ |
| --- | --- | --- |
| เลือก Chart ถูกประเภทกับข้อมูล | อธิบายเหตุผลได้ | เลือกตามความสวย |
| มีสีเน้นแค่ Bar/Line ที่อยากเน้น | ที่เหลือสีเทา | ทุก Bar มีสีต่างกัน |
| มี Data Labels บนจุดสำคัญ | ตัวเลขอ่านได้ทันที | ต้องอ่านจากแกน |
| ดูเข้าใจได้ใน 5 วินาที | ทดสอบกับคนอื่นแล้วผ่าน | คนดูต้องใช้เวลานาน |

---

### 🚨 Common Errors

| ปัญหาที่เจอ | สาเหตุ | วิธีแก้ |
| --- | --- | --- |
| Chart มีสีเยอะเกินไป | Google Slides ให้สีอัตโนมัติ | เปลี่ยนสีทุก Bar เป็นเทา ยกเว้นอันที่อยากเน้น |
| Pie Chart มีชิ้นเยอะเกิน 5 | ข้อมูลมีหลายหมวด | รวมหมวดเล็กๆ เป็น "อื่นๆ" หรือเปลี่ยนเป็น Bar |
| ตัวเลขบน Chart อ่านยาก | ทศนิยมเยอะเกิน | ปัดเลขให้กระชับ เช่น 1.2M แทน 1,234,567 |

---

> 🎯 ผ่านทุกข้อ → ไปสัปดาห์ 6 ได้เลย!

---

---
