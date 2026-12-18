---
title: "ออกแบบหน้า — Grid 16:9 ฟอนต์ไทย และชุดสี"
hours: 3
examples:
  - file: "drivana-layouts.html"
    label: "หน้าตัวอย่าง 5 แบบของ DRIVANA ขนาด 1920×1080 กดปุ่มเพื่อดูเส้น Grid และขอบปลอดภัย"
---

## 📅 สัปดาห์ที่ 2 — ออกแบบหน้า — Grid 16:9 ฟอนต์ไทย และชุดสี

### ⏱️ เวลาโดยประมาณ

ศึกษา 45 นาที + Workshop 1 (เคส DRIVANA) 1 ชม. 15 นาที + Workshop 2 (โจทย์ของคุณ) 1 ชม. = รวม 3 ชม.

---

### 🎯 สิ่งที่ทำได้เมื่อจบสัปดาห์นี้

- วางของบนหน้าให้ตรงกันทุกหน้า ด้วยเส้นแบ่งหน้า 12 ช่อง (Grid) และขอบที่เว้นไว้
- เลือก **Layout 5 แบบ** ที่ใช้ได้กับ deck เกือบทุกเรื่อง ให้ตรงกับหน้าที่ของแต่ละหน้า
- ตั้ง **ขนาดตัวอักษรภาษาไทย** ที่อ่านได้จากท้ายห้องประชุม
- ทำ **Design Spec** คือกติกาหน้าตาของ deck หน้าเดียว (สี ฟอนต์ ขนาด) ไว้ส่งให้ Claude ทุกครั้ง

---

### 😊 Jacky ขออธิบายเพิ่มเติมว่า

<figure class="scene-fig"><img src="/courses/interactive-presentation/images/ip-w2.webp" alt="ตั้งกติกาหน้าตาก่อนเริ่ม"><figcaption><b>ตั้งกติกาหน้าตาก่อนเริ่ม</b><span>ทุกหน้าจะออกมาเป็นชุดเดียวกัน</span></figcaption></figure>

deck ที่ดูไม่เป็นมืออาชีพ ส่วนใหญ่ไม่ได้มาจากสีไม่สวย แต่มาจาก **แต่ละหน้าไม่เหมือนกัน** หัวสไลด์หน้าหนึ่งอยู่ซ้าย อีกหน้าอยู่กลาง ตัวอักษรใหญ่บ้างเล็กบ้าง ผู้ฟังบอกไม่ได้ว่าผิดตรงไหน แต่จะรู้สึกว่าดูยาก

แก้ได้ด้วยกติกาไม่กี่ข้อที่ตั้งไว้ก่อนเริ่ม เช่น ใช้ขนาดตัวอักษรแค่ 4–5 ขนาด และใช้สีเน้นสีเดียว พอมีกติกาแล้ว เราส่งให้ Claude ทีเดียว ไม่ต้องไล่แก้ทีละหน้า

ภาษาไทยต้องระวังเพิ่ม เพราะสระบนล่างต้องการระยะบรรทัดมากกว่าภาษาอังกฤษ

---

### ⚡ Quick Win (ทดสอบก่อนเริ่ม 5 นาที)

เปิดไฟล์ตัวอย่าง `drivana-layouts.html` ด้านบน แล้วกดปุ่ม **"แสดง Grid"**

```
ตอบ 3 ข้อ:
1) หัวสไลด์ของทั้ง 5 หน้า เริ่มที่ตำแหน่งเดียวกันไหม
2) สีเน้น (สีส้ม) ใช้กับอะไรบ้างในแต่ละหน้า
3) ตัวอักษรที่เล็กที่สุดในหน้าคืออะไร
```

→ ถ้าตอบได้ว่า **หัวสไลด์เริ่มที่ขอบซ้ายของคอลัมน์แรกทุกหน้า** · **สีส้มใช้เฉพาะตัวเลขหรือแท่งที่อยากให้ดู หน้าละ 1–2 จุด** · **ตัวเล็กที่สุดคือบรรทัดที่มา** นับว่าผ่าน Quick Win แล้ว 🎉

ทั้ง 3 ข้อคือกติกาที่ทำให้ 5 หน้าดูเป็นชุดเดียวกัน

---

### 📖 เนื้อหาหลัก: กติกาไม่กี่ข้อที่ทำให้ทุกหน้าเป็นชุดเดียวกัน

#### 1. พื้นที่ 1920×1080 และ Grid 12 คอลัมน์

ออกแบบทุกหน้าบนพื้นที่กว้าง 1920 สูง 1080 จุด (px คือจุดบนจอ) เป็นสัดส่วน 16:9 แบบจอทีวี แล้วค่อยให้ย่อขยายตามจอจริงในสัปดาห์ที่ 4

**Grid** คือเส้นแบ่งหน้าแนวตั้ง 12 ช่องเท่ากัน ใช้เป็นแนวให้ของทุกชิ้นเริ่มและจบตรงกัน เส้นนี้มองไม่เห็นตอนนำเสนอ

ค่าที่ต้องจำมีข้อเดียว คือ **ทุกอย่างต้องอยู่ห่างขอบจอ** ที่เหลือส่งให้ Claude ในรูปแบบ Design Spec

| ส่วน | ค่าที่แนะนำ | เหตุผล |
| --- | --- | --- |
| ขอบซ้ายขวา | 120 px | โปรเจกเตอร์บางเครื่องตัดขอบจอ |
| ขอบบนล่าง | 96 px | เว้นที่ให้คำถามด้านบน และบรรทัดที่มาด้านล่าง |
| Grid | 12 คอลัมน์ ช่องว่างระหว่างคอลัมน์ 32 px | แบ่งได้ทั้ง 2, 3, 4 และ 6 ส่วน |
| พื้นที่เนื้อหา | 1680 × 888 px | ทุกอย่างต้องอยู่ในกรอบนี้ |

<!-- fig:w2-grid -->
<div class="fig-row fig-row--3"><figure class="fig"><svg viewBox="0 0 320 180" role="img" aria-label="safe" xmlns="http://www.w3.org/2000/svg"><title>safe</title><rect x="0.5" y="0.5" width="319" height="179" rx="6" fill="#F5F6F8" stroke="#D5D9DF"/><rect x="20" y="16" width="280" height="148" fill="none" stroke="#E8622C" stroke-dasharray="4 3"/><text x="10.0" y="94.0" font-size="10" fill="#5F6773" font-weight="700" text-anchor="middle">120</text><text x="310.0" y="94.0" font-size="10" fill="#5F6773" font-weight="700" text-anchor="middle">120</text><text x="160.0" y="12.0" font-size="10" fill="#5F6773" font-weight="700" text-anchor="middle">96</text><text x="160.0" y="177.0" font-size="10" fill="#5F6773" font-weight="700" text-anchor="middle">96</text></svg><figcaption><b>ขอบปลอดภัย</b><span>ซ้ายขวา 120 · บนล่าง 96</span></figcaption></figure><figure class="fig"><svg viewBox="0 0 320 180" role="img" aria-label="cols" xmlns="http://www.w3.org/2000/svg"><title>cols</title><rect x="0.5" y="0.5" width="319" height="179" rx="6" fill="#F5F6F8" stroke="#D5D9DF"/><rect x="20.0" y="16" width="18.4" height="148" fill="#2563EB1F" stroke="#2563EB66" stroke-width=".6"/><text x="29.2" y="30.0" font-size="9" fill="#2563EB" font-weight="700" text-anchor="middle">1</text><rect x="43.8" y="16" width="18.4" height="148" fill="#2563EB1F" stroke="#2563EB66" stroke-width=".6"/><text x="53.0" y="30.0" font-size="9" fill="#2563EB" font-weight="700" text-anchor="middle">2</text><rect x="67.6" y="16" width="18.4" height="148" fill="#2563EB1F" stroke="#2563EB66" stroke-width=".6"/><text x="76.8" y="30.0" font-size="9" fill="#2563EB" font-weight="700" text-anchor="middle">3</text><rect x="91.3" y="16" width="18.4" height="148" fill="#2563EB1F" stroke="#2563EB66" stroke-width=".6"/><text x="100.6" y="30.0" font-size="9" fill="#2563EB" font-weight="700" text-anchor="middle">4</text><rect x="115.1" y="16" width="18.4" height="148" fill="#2563EB1F" stroke="#2563EB66" stroke-width=".6"/><text x="124.3" y="30.0" font-size="9" fill="#2563EB" font-weight="700" text-anchor="middle">5</text><rect x="138.9" y="16" width="18.4" height="148" fill="#2563EB1F" stroke="#2563EB66" stroke-width=".6"/><text x="148.1" y="30.0" font-size="9" fill="#2563EB" font-weight="700" text-anchor="middle">6</text><rect x="162.7" y="16" width="18.4" height="148" fill="#2563EB1F" stroke="#2563EB66" stroke-width=".6"/><text x="171.9" y="30.0" font-size="9" fill="#2563EB" font-weight="700" text-anchor="middle">7</text><rect x="186.4" y="16" width="18.4" height="148" fill="#2563EB1F" stroke="#2563EB66" stroke-width=".6"/><text x="195.7" y="30.0" font-size="9" fill="#2563EB" font-weight="700" text-anchor="middle">8</text><rect x="210.2" y="16" width="18.4" height="148" fill="#2563EB1F" stroke="#2563EB66" stroke-width=".6"/><text x="219.4" y="30.0" font-size="9" fill="#2563EB" font-weight="700" text-anchor="middle">9</text><rect x="234.0" y="16" width="18.4" height="148" fill="#2563EB1F" stroke="#2563EB66" stroke-width=".6"/><text x="243.2" y="30.0" font-size="9" fill="#2563EB" font-weight="700" text-anchor="middle">10</text><rect x="257.8" y="16" width="18.4" height="148" fill="#2563EB1F" stroke="#2563EB66" stroke-width=".6"/><text x="267.0" y="30.0" font-size="9" fill="#2563EB" font-weight="700" text-anchor="middle">11</text><rect x="281.6" y="16" width="18.4" height="148" fill="#2563EB1F" stroke="#2563EB66" stroke-width=".6"/><text x="290.8" y="30.0" font-size="9" fill="#2563EB" font-weight="700" text-anchor="middle">12</text><text x="160.0" y="177.0" font-size="10" fill="#5F6773" font-weight="600" text-anchor="middle">ช่องว่าง 32 px</text></svg><figcaption><b>Grid 12 คอลัมน์</b><span>แบ่งได้ 2, 3, 4, 6 ส่วน</span></figcaption></figure><figure class="fig"><svg viewBox="0 0 320 180" role="img" aria-label="area" xmlns="http://www.w3.org/2000/svg"><title>area</title><rect x="0.5" y="0.5" width="319" height="179" rx="6" fill="#F5F6F8" stroke="#D5D9DF"/><rect x="20" y="16" width="280" height="148" fill="#E8622C22" stroke="#E8622C" stroke-dasharray="4 3"/><text x="160.0" y="97.0" font-size="22" fill="#E8622C" font-weight="700" text-anchor="middle">1680 × 888</text></svg><figcaption><b>พื้นที่เนื้อหา</b><span>ทุกอย่างต้องอยู่ในกรอบนี้</span></figcaption></figure></div>
<!-- /fig -->


#### 2. Layout 5 แบบ

| Layout | ใช้เมื่อ | วางยังไง |
| --- | --- | --- |
| **สิ่งที่ขอ** | หน้าแรก และหน้าสุดท้าย | หัวสไลด์ใหญ่ + กล่องสิ่งที่ขอ 2–3 ข้อ |
| **ตัวเลขใหญ่** | มีตัวเลขเดียวที่อยากให้จำ | ตัวเลขกินพื้นที่ 6 คอลัมน์ คำอธิบาย 1 บรรทัด |
| **กราฟ + ข้อสรุป** | มีกราฟพิสูจน์หัวสไลด์ | กราฟ 8 คอลัมน์ ข้อสรุปสั้น 4 คอลัมน์ |
| **เทียบสองฝั่ง** | เทียบทางเลือก ก่อน/หลัง | 6 + 6 คอลัมน์ หัวข้อแต่ละฝั่งตรงกัน |
| **ขั้นตอน** | แผนงาน วิธีทำ ด่านตรวจ | 3–4 กล่องเรียงซ้ายไปขวา |

<!-- fig:w2-layouts -->
<div class="fig-row fig-row--5"><figure class="fig"><svg viewBox="0 0 320 180" role="img" aria-label="ask" xmlns="http://www.w3.org/2000/svg"><title>ask</title><rect x="0.5" y="0.5" width="319" height="179" rx="6" fill="#F5F6F8" stroke="#D5D9DF"/><rect x="20.0" y="16.0" width="70.0" height="5.0" rx="1.5" fill="#5F6773"/><rect x="20.0" y="27.0" width="230.0" height="8.0" rx="1.5" fill="#1B1F24"/><rect x="20.0" y="39.0" width="150.0" height="8.0" rx="1.5" fill="#1B1F24"/><rect x="20.0" y="62.0" width="89.8" height="70.0" rx="1.5" fill="#FFFFFF"/><rect x="20.0" y="62.0" width="89.8" height="3.0" rx="1.5" fill="#E8622C"/><rect x="28.0" y="76.0" width="50.0" height="6.0" rx="1.5" fill="#1B1F24"/><rect x="28.0" y="90.0" width="60.0" height="4.0" rx="1.5" fill="#C9CED6"/><rect x="28.0" y="98.0" width="45.0" height="4.0" rx="1.5" fill="#C9CED6"/><rect x="115.1" y="62.0" width="89.8" height="70.0" rx="1.5" fill="#FFFFFF"/><rect x="115.1" y="62.0" width="89.8" height="3.0" rx="1.5" fill="#C9CED6"/><rect x="123.1" y="76.0" width="50.0" height="6.0" rx="1.5" fill="#1B1F24"/><rect x="123.1" y="90.0" width="60.0" height="4.0" rx="1.5" fill="#C9CED6"/><rect x="123.1" y="98.0" width="45.0" height="4.0" rx="1.5" fill="#C9CED6"/><rect x="210.2" y="62.0" width="89.8" height="70.0" rx="1.5" fill="#FFFFFF"/><rect x="210.2" y="62.0" width="89.8" height="3.0" rx="1.5" fill="#C9CED6"/><rect x="218.2" y="76.0" width="50.0" height="6.0" rx="1.5" fill="#1B1F24"/><rect x="218.2" y="90.0" width="60.0" height="4.0" rx="1.5" fill="#C9CED6"/><rect x="218.2" y="98.0" width="45.0" height="4.0" rx="1.5" fill="#C9CED6"/><rect x="20.0" y="160.0" width="110.0" height="4.0" rx="1.5" fill="#5F6773"/><rect x="294.0" y="160.0" width="6.0" height="4.0" rx="1.5" fill="#5F6773"/></svg><figcaption><b>สิ่งที่ขอ</b><span>กล่อง 3 ข้อ</span></figcaption></figure><figure class="fig"><svg viewBox="0 0 320 180" role="img" aria-label="big" xmlns="http://www.w3.org/2000/svg"><title>big</title><rect x="0.5" y="0.5" width="319" height="179" rx="6" fill="#F5F6F8" stroke="#D5D9DF"/><rect x="20.0" y="16.0" width="70.0" height="5.0" rx="1.5" fill="#5F6773"/><rect x="20.0" y="27.0" width="230.0" height="8.0" rx="1.5" fill="#1B1F24"/><rect x="20.0" y="39.0" width="150.0" height="8.0" rx="1.5" fill="#1B1F24"/><text x="20.0" y="112.0" font-size="44" fill="#E8622C" font-weight="700" text-anchor="start">+1.98</text><rect x="20.0" y="124.0" width="110.0" height="5.0" rx="1.5" fill="#C9CED6"/><rect x="162.7" y="66.0" width="137.3" height="1.0" rx="1.5" fill="#D5D9DF"/><rect x="162.7" y="60.0" width="61.8" height="4.0" rx="1.5" fill="#C9CED6"/><rect x="270.0" y="60.0" width="30.0" height="4.0" rx="1.5" fill="#C9CED6"/><rect x="162.7" y="80.0" width="137.3" height="1.0" rx="1.5" fill="#D5D9DF"/><rect x="162.7" y="74.0" width="61.8" height="4.0" rx="1.5" fill="#C9CED6"/><rect x="270.0" y="74.0" width="30.0" height="4.0" rx="1.5" fill="#C9CED6"/><rect x="162.7" y="94.0" width="137.3" height="1.0" rx="1.5" fill="#D5D9DF"/><rect x="162.7" y="88.0" width="61.8" height="4.0" rx="1.5" fill="#C9CED6"/><rect x="270.0" y="88.0" width="30.0" height="4.0" rx="1.5" fill="#C9CED6"/><rect x="162.7" y="108.0" width="137.3" height="1.0" rx="1.5" fill="#D5D9DF"/><rect x="162.7" y="102.0" width="61.8" height="4.0" rx="1.5" fill="#C9CED6"/><rect x="270.0" y="102.0" width="30.0" height="4.0" rx="1.5" fill="#C9CED6"/><rect x="162.7" y="122.0" width="137.3" height="1.0" rx="1.5" fill="#D5D9DF"/><rect x="162.7" y="116.0" width="61.8" height="4.0" rx="1.5" fill="#C9CED6"/><rect x="270.0" y="116.0" width="30.0" height="4.0" rx="1.5" fill="#C9CED6"/><rect x="20.0" y="160.0" width="110.0" height="4.0" rx="1.5" fill="#5F6773"/><rect x="294.0" y="160.0" width="6.0" height="4.0" rx="1.5" fill="#5F6773"/></svg><figcaption><b>ตัวเลขใหญ่</b><span>ตัวเลข 6 คอลัมน์ + ตารางเล็ก</span></figcaption></figure><figure class="fig"><svg viewBox="0 0 320 180" role="img" aria-label="chart" xmlns="http://www.w3.org/2000/svg"><title>chart</title><rect x="0.5" y="0.5" width="319" height="179" rx="6" fill="#F5F6F8" stroke="#D5D9DF"/><rect x="20.0" y="16.0" width="70.0" height="5.0" rx="1.5" fill="#5F6773"/><rect x="20.0" y="27.0" width="230.0" height="8.0" rx="1.5" fill="#1B1F24"/><rect x="20.0" y="39.0" width="150.0" height="8.0" rx="1.5" fill="#1B1F24"/><rect x="28.3" y="120.4" width="29.6" height="27.6" rx="1.5" fill="#C9CED6"/><rect x="74.5" y="106.6" width="29.6" height="41.4" rx="1.5" fill="#C9CED6"/><rect x="120.8" y="56.0" width="29.6" height="92.0" rx="1.5" fill="#E8622C"/><rect x="167.0" y="125.0" width="29.6" height="23.0" rx="1.5" fill="#C9CED6"/><rect x="210.2" y="66.0" width="89.8" height="6.0" rx="1.5" fill="#1B1F24"/><rect x="210.2" y="80.0" width="71.8" height="4.0" rx="1.5" fill="#C9CED6"/><rect x="210.2" y="88.0" width="62.8" height="4.0" rx="1.5" fill="#C9CED6"/><rect x="20.0" y="160.0" width="110.0" height="4.0" rx="1.5" fill="#5F6773"/><rect x="294.0" y="160.0" width="6.0" height="4.0" rx="1.5" fill="#5F6773"/></svg><figcaption><b>กราฟ + ข้อสรุป</b><span>กราฟ 8 + ข้อสรุป 4 คอลัมน์</span></figcaption></figure><figure class="fig"><svg viewBox="0 0 320 180" role="img" aria-label="two" xmlns="http://www.w3.org/2000/svg"><title>two</title><rect x="0.5" y="0.5" width="319" height="179" rx="6" fill="#F5F6F8" stroke="#D5D9DF"/><rect x="20.0" y="16.0" width="70.0" height="5.0" rx="1.5" fill="#5F6773"/><rect x="20.0" y="27.0" width="230.0" height="8.0" rx="1.5" fill="#1B1F24"/><rect x="20.0" y="39.0" width="150.0" height="8.0" rx="1.5" fill="#1B1F24"/><rect x="20.0" y="60.0" width="60.0" height="5.0" rx="1.5" fill="#1B1F24"/><rect x="50.0" y="72.0" width="43.7" height="9.0" rx="1.5" fill="#C9CED6"/><rect x="20.0" y="74.0" width="24.0" height="4.0" rx="1.5" fill="#5F6773"/><rect x="50.0" y="88.0" width="61.1" height="9.0" rx="1.5" fill="#E8622C"/><rect x="20.0" y="90.0" width="24.0" height="4.0" rx="1.5" fill="#5F6773"/><rect x="50.0" y="104.0" width="48.0" height="9.0" rx="1.5" fill="#C9CED6"/><rect x="20.0" y="106.0" width="24.0" height="4.0" rx="1.5" fill="#5F6773"/><rect x="50.0" y="120.0" width="24.5" height="9.0" rx="1.5" fill="#C9CED6"/><rect x="20.0" y="122.0" width="24.0" height="4.0" rx="1.5" fill="#5F6773"/><rect x="162.7" y="60.0" width="60.0" height="5.0" rx="1.5" fill="#1B1F24"/><rect x="192.7" y="72.0" width="34.9" height="9.0" rx="1.5" fill="#C9CED6"/><rect x="162.7" y="74.0" width="24.0" height="4.0" rx="1.5" fill="#5F6773"/><rect x="192.7" y="88.0" width="85.6" height="9.0" rx="1.5" fill="#E8622C"/><rect x="162.7" y="90.0" width="24.0" height="4.0" rx="1.5" fill="#5F6773"/><rect x="192.7" y="104.0" width="27.1" height="9.0" rx="1.5" fill="#C9CED6"/><rect x="162.7" y="106.0" width="24.0" height="4.0" rx="1.5" fill="#5F6773"/><rect x="192.7" y="120.0" width="27.1" height="9.0" rx="1.5" fill="#C9CED6"/><rect x="162.7" y="122.0" width="24.0" height="4.0" rx="1.5" fill="#5F6773"/><rect x="20.0" y="160.0" width="110.0" height="4.0" rx="1.5" fill="#5F6773"/><rect x="294.0" y="160.0" width="6.0" height="4.0" rx="1.5" fill="#5F6773"/></svg><figcaption><b>เทียบสองฝั่ง</b><span>6 + 6 คอลัมน์ ลำดับเดียวกัน</span></figcaption></figure><figure class="fig"><svg viewBox="0 0 320 180" role="img" aria-label="steps" xmlns="http://www.w3.org/2000/svg"><title>steps</title><rect x="0.5" y="0.5" width="319" height="179" rx="6" fill="#F5F6F8" stroke="#D5D9DF"/><rect x="20.0" y="16.0" width="70.0" height="5.0" rx="1.5" fill="#5F6773"/><rect x="20.0" y="27.0" width="230.0" height="8.0" rx="1.5" fill="#1B1F24"/><rect x="20.0" y="39.0" width="150.0" height="8.0" rx="1.5" fill="#1B1F24"/><rect x="20.0" y="62.0" width="66.0" height="76.0" rx="1.5" fill="#FFFFFF"/><rect x="20.0" y="62" width="66.0" height="76" rx="2" fill="none" stroke="#E8622C" stroke-width="1.5"/><rect x="26.0" y="72.0" width="20.0" height="4.0" rx="1.5" fill="#E8622C"/><rect x="26.0" y="84.0" width="44.0" height="6.0" rx="1.5" fill="#1B1F24"/><rect x="26.0" y="96.0" width="50.0" height="4.0" rx="1.5" fill="#C9CED6"/><rect x="91.3" y="62.0" width="66.0" height="76.0" rx="1.5" fill="#FFFFFF"/><rect x="97.3" y="72.0" width="20.0" height="4.0" rx="1.5" fill="#5F6773"/><rect x="97.3" y="84.0" width="44.0" height="6.0" rx="1.5" fill="#1B1F24"/><rect x="97.3" y="96.0" width="50.0" height="4.0" rx="1.5" fill="#C9CED6"/><rect x="162.7" y="62.0" width="66.0" height="76.0" rx="1.5" fill="#FFFFFF"/><rect x="168.7" y="72.0" width="20.0" height="4.0" rx="1.5" fill="#5F6773"/><rect x="168.7" y="84.0" width="44.0" height="6.0" rx="1.5" fill="#1B1F24"/><rect x="168.7" y="96.0" width="50.0" height="4.0" rx="1.5" fill="#C9CED6"/><rect x="234.0" y="62.0" width="66.0" height="76.0" rx="1.5" fill="#FFFFFF"/><rect x="240.0" y="72.0" width="20.0" height="4.0" rx="1.5" fill="#5F6773"/><rect x="240.0" y="84.0" width="44.0" height="6.0" rx="1.5" fill="#1B1F24"/><rect x="240.0" y="96.0" width="50.0" height="4.0" rx="1.5" fill="#C9CED6"/><rect x="20.0" y="160.0" width="110.0" height="4.0" rx="1.5" fill="#5F6773"/><rect x="294.0" y="160.0" width="6.0" height="4.0" rx="1.5" fill="#5F6773"/></svg><figcaption><b>ขั้นตอน</b><span>กล่องเรียงซ้ายไปขวา</span></figcaption></figure></div>
<!-- /fig -->


ถ้าหน้าไหนใช้ Layout เหล่านี้ไม่ได้ มักแปลว่าหน้านั้นมีมากกว่าหนึ่งความคิด ให้แยกเป็นสองหน้า

#### 3. ตัวอักษรภาษาไทย

| ระดับ | ขนาดบนพื้นที่ 1920×1080 | น้ำหนัก | ใช้กับ |
| --- | --- | --- | --- |
| คำถาม | 28 px | ปกติ สีรอง | บรรทัดเหนือหัวสไลด์ |
| หัวสไลด์ | 60–64 px | หนา | คำตอบ ไม่เกิน 2 บรรทัด |
| ตัวเลขใหญ่ | 160–200 px | หนา | Layout ตัวเลขใหญ่ |
| เนื้อหา | 28–32 px | ปกติ | ข้อความ ป้ายกราฟ |
| ที่มา | 20 px | ปกติ สีรอง | บรรทัดล่างสุด เล็กที่สุดในหน้า |

<!-- fig:w2-type -->
<div class="fig-row fig-row--5"><figure class="fig"><svg viewBox="0 0 320 180" role="img" aria-label="q" xmlns="http://www.w3.org/2000/svg"><title>q</title><rect x="0.5" y="0.5" width="319" height="179" rx="6" fill="#F5F6F8" stroke="#D5D9DF"/><rect x="20.0" y="16.0" width="70.0" height="5.0" rx="1.5" fill="#E8622C"/><rect x="20.0" y="27.0" width="230.0" height="9.0" rx="1.5" fill="#1B1F24"/><rect x="20.0" y="40.0" width="150.0" height="9.0" rx="1.5" fill="#1B1F24"/><text x="20.0" y="104.0" font-size="40" fill="#C9CED6" font-weight="700" text-anchor="start">+1.98</text><rect x="186.4" y="66.0" width="113.6" height="5.0" rx="1.5" fill="#C9CED6"/><rect x="186.4" y="77.0" width="102.2" height="5.0" rx="1.5" fill="#C9CED6"/><rect x="186.4" y="88.0" width="113.6" height="5.0" rx="1.5" fill="#C9CED6"/><rect x="186.4" y="99.0" width="102.2" height="5.0" rx="1.5" fill="#C9CED6"/><rect x="186.4" y="110.0" width="113.6" height="5.0" rx="1.5" fill="#C9CED6"/><rect x="20.0" y="160.0" width="110.0" height="4.0" rx="1.5" fill="#5F6773"/></svg><figcaption><b>คำถาม 28 px</b><span>ปกติ สีรอง</span></figcaption></figure><figure class="fig"><svg viewBox="0 0 320 180" role="img" aria-label="h" xmlns="http://www.w3.org/2000/svg"><title>h</title><rect x="0.5" y="0.5" width="319" height="179" rx="6" fill="#F5F6F8" stroke="#D5D9DF"/><rect x="20.0" y="16.0" width="70.0" height="5.0" rx="1.5" fill="#5F6773"/><rect x="20.0" y="27.0" width="230.0" height="9.0" rx="1.5" fill="#E8622C"/><rect x="20.0" y="40.0" width="150.0" height="9.0" rx="1.5" fill="#E8622C"/><text x="20.0" y="104.0" font-size="40" fill="#C9CED6" font-weight="700" text-anchor="start">+1.98</text><rect x="186.4" y="66.0" width="113.6" height="5.0" rx="1.5" fill="#C9CED6"/><rect x="186.4" y="77.0" width="102.2" height="5.0" rx="1.5" fill="#C9CED6"/><rect x="186.4" y="88.0" width="113.6" height="5.0" rx="1.5" fill="#C9CED6"/><rect x="186.4" y="99.0" width="102.2" height="5.0" rx="1.5" fill="#C9CED6"/><rect x="186.4" y="110.0" width="113.6" height="5.0" rx="1.5" fill="#C9CED6"/><rect x="20.0" y="160.0" width="110.0" height="4.0" rx="1.5" fill="#5F6773"/></svg><figcaption><b>หัวสไลด์ 60–64 px</b><span>หนา ไม่เกิน 2 บรรทัด</span></figcaption></figure><figure class="fig"><svg viewBox="0 0 320 180" role="img" aria-label="n" xmlns="http://www.w3.org/2000/svg"><title>n</title><rect x="0.5" y="0.5" width="319" height="179" rx="6" fill="#F5F6F8" stroke="#D5D9DF"/><rect x="20.0" y="16.0" width="70.0" height="5.0" rx="1.5" fill="#5F6773"/><rect x="20.0" y="27.0" width="230.0" height="9.0" rx="1.5" fill="#1B1F24"/><rect x="20.0" y="40.0" width="150.0" height="9.0" rx="1.5" fill="#1B1F24"/><text x="20.0" y="104.0" font-size="40" fill="#E8622C" font-weight="700" text-anchor="start">+1.98</text><rect x="186.4" y="66.0" width="113.6" height="5.0" rx="1.5" fill="#C9CED6"/><rect x="186.4" y="77.0" width="102.2" height="5.0" rx="1.5" fill="#C9CED6"/><rect x="186.4" y="88.0" width="113.6" height="5.0" rx="1.5" fill="#C9CED6"/><rect x="186.4" y="99.0" width="102.2" height="5.0" rx="1.5" fill="#C9CED6"/><rect x="186.4" y="110.0" width="113.6" height="5.0" rx="1.5" fill="#C9CED6"/><rect x="20.0" y="160.0" width="110.0" height="4.0" rx="1.5" fill="#5F6773"/></svg><figcaption><b>ตัวเลขใหญ่ 160–200 px</b><span>หนา</span></figcaption></figure><figure class="fig"><svg viewBox="0 0 320 180" role="img" aria-label="b" xmlns="http://www.w3.org/2000/svg"><title>b</title><rect x="0.5" y="0.5" width="319" height="179" rx="6" fill="#F5F6F8" stroke="#D5D9DF"/><rect x="20.0" y="16.0" width="70.0" height="5.0" rx="1.5" fill="#5F6773"/><rect x="20.0" y="27.0" width="230.0" height="9.0" rx="1.5" fill="#1B1F24"/><rect x="20.0" y="40.0" width="150.0" height="9.0" rx="1.5" fill="#1B1F24"/><text x="20.0" y="104.0" font-size="40" fill="#C9CED6" font-weight="700" text-anchor="start">+1.98</text><rect x="186.4" y="66.0" width="113.6" height="5.0" rx="1.5" fill="#E8622C"/><rect x="186.4" y="77.0" width="102.2" height="5.0" rx="1.5" fill="#E8622C"/><rect x="186.4" y="88.0" width="113.6" height="5.0" rx="1.5" fill="#E8622C"/><rect x="186.4" y="99.0" width="102.2" height="5.0" rx="1.5" fill="#E8622C"/><rect x="186.4" y="110.0" width="113.6" height="5.0" rx="1.5" fill="#E8622C"/><rect x="20.0" y="160.0" width="110.0" height="4.0" rx="1.5" fill="#5F6773"/></svg><figcaption><b>เนื้อหา 28–32 px</b><span>ข้อความ ป้ายกราฟ</span></figcaption></figure><figure class="fig"><svg viewBox="0 0 320 180" role="img" aria-label="s" xmlns="http://www.w3.org/2000/svg"><title>s</title><rect x="0.5" y="0.5" width="319" height="179" rx="6" fill="#F5F6F8" stroke="#D5D9DF"/><rect x="20.0" y="16.0" width="70.0" height="5.0" rx="1.5" fill="#5F6773"/><rect x="20.0" y="27.0" width="230.0" height="9.0" rx="1.5" fill="#1B1F24"/><rect x="20.0" y="40.0" width="150.0" height="9.0" rx="1.5" fill="#1B1F24"/><text x="20.0" y="104.0" font-size="40" fill="#C9CED6" font-weight="700" text-anchor="start">+1.98</text><rect x="186.4" y="66.0" width="113.6" height="5.0" rx="1.5" fill="#C9CED6"/><rect x="186.4" y="77.0" width="102.2" height="5.0" rx="1.5" fill="#C9CED6"/><rect x="186.4" y="88.0" width="113.6" height="5.0" rx="1.5" fill="#C9CED6"/><rect x="186.4" y="99.0" width="102.2" height="5.0" rx="1.5" fill="#C9CED6"/><rect x="186.4" y="110.0" width="113.6" height="5.0" rx="1.5" fill="#C9CED6"/><rect x="20.0" y="160.0" width="110.0" height="4.0" rx="1.5" fill="#E8622C"/></svg><figcaption><b>ที่มา 20 px</b><span>เล็กที่สุดในหน้า</span></figcaption></figure></div>
<!-- /fig -->


**กติกาภาษาไทย**

| เรื่อง | ทำยังไง |
| --- | --- |
| ระยะบรรทัด | อย่างน้อย 1.4 เท่าของขนาดตัวอักษร หัวสไลด์ 1.25 |
| ฟอนต์ | เลือก 1–2 ตัวที่มีทั้งไทยและอังกฤษ เช่น Prompt (หัวข้อ) กับ Sarabun (เนื้อหา) จาก Google Fonts ซึ่งใช้ได้ฟรี |
| ตัดคำ | ภาษาไทยไม่มีช่องว่างระหว่างคำ เบราว์เซอร์อาจตัดบรรทัดกลางคำ ให้เช็คหัวสไลด์ทุกหน้าด้วยตาตัวเอง |
| ตัวเลข | ใช้เลขอารบิก ใส่จุลภาคหลักพัน และใส่หน่วยทุกครั้ง |
| ภาษาอังกฤษปน | คงศัพท์เทคนิคเป็นภาษาอังกฤษได้ แต่ทั้ง deck ต้องใช้คำเดียวกัน เช่น EV ไม่ใช่สลับกับ "รถไฟฟ้า" |

> 💡 ไฟล์ตัวอย่างสัปดาห์นี้ใช้ฟอนต์ที่มีในเครื่อง หน้าตาจึงอาจต่างกันเล็กน้อยในแต่ละเครื่อง วิธีทำให้ทุกเครื่องเห็นฟอนต์เดียวกันอยู่ในสัปดาห์ที่ 11

#### 4. ชุดสี: สีเน้นสีเดียว

| บทบาท | DRIVANA (ตัวอย่าง) | ใช้กับ |
| --- | --- | --- |
| พื้นหลัง | `#F5F6F8` | ทุกหน้า |
| ตัวอักษรหลัก | `#1B1F24` | หัวสไลด์ เนื้อหา |
| ตัวอักษรรอง | `#5F6773` | คำถาม ที่มา ป้ายกราฟ |
| ข้อมูลทั่วไป | `#C9CED6` | แท่งกราฟที่ไม่ได้เน้น |
| **สีเน้น** | `#E8622C` | **เฉพาะจุดที่อยากให้ดู หน้าละ 1–2 จุด** |
| ดี / ไม่ดี | `#1F9D6B` / `#D64545` | ผ่าน/ไม่ผ่าน เพิ่ม/ลด ใช้เมื่อจำเป็น |

<!-- fig:w2-colors -->
<div class="fig-row fig-row--3"><figure class="fig"><svg viewBox="0 0 320 180" role="img" aria-label="bg" xmlns="http://www.w3.org/2000/svg"><title>bg</title><rect x="0.5" y="0.5" width="319" height="179" rx="6" fill="#F5F6F8" stroke="#E8622C" stroke-width="2"/><rect x="20.0" y="16.0" width="70.0" height="5.0" rx="1.5" fill="#E4E7EC"/><rect x="20.0" y="27.0" width="230.0" height="8.0" rx="1.5" fill="#E4E7EC"/><rect x="20.0" y="39.0" width="150.0" height="8.0" rx="1.5" fill="#E4E7EC"/><rect x="30.0" y="118.5" width="30.0" height="31.5" rx="1.5" fill="#E4E7EC"/><rect x="75.0" y="105.0" width="30.0" height="45.0" rx="1.5" fill="#E4E7EC"/><rect x="120.0" y="60.0" width="30.0" height="90.0" rx="1.5" fill="#E4E7EC"/><rect x="165.0" y="123.0" width="30.0" height="27.0" rx="1.5" fill="#E4E7EC"/><rect x="20.0" y="160.0" width="110.0" height="4.0" rx="1.5" fill="#E4E7EC"/><rect x="264" y="60" width="36" height="36" rx="6" fill="#F5F6F8" stroke="#D5D9DF"/></svg><figcaption><b>พื้นหลัง #F5F6F8</b><span>ทุกหน้า</span></figcaption></figure><figure class="fig"><svg viewBox="0 0 320 180" role="img" aria-label="ink" xmlns="http://www.w3.org/2000/svg"><title>ink</title><rect x="0.5" y="0.5" width="319" height="179" rx="6" fill="#FFFFFF" stroke="#D5D9DF" stroke-width="1"/><rect x="20.0" y="16.0" width="70.0" height="5.0" rx="1.5" fill="#E4E7EC"/><rect x="20.0" y="27.0" width="230.0" height="8.0" rx="1.5" fill="#1B1F24"/><rect x="20.0" y="39.0" width="150.0" height="8.0" rx="1.5" fill="#1B1F24"/><rect x="30.0" y="118.5" width="30.0" height="31.5" rx="1.5" fill="#E4E7EC"/><rect x="75.0" y="105.0" width="30.0" height="45.0" rx="1.5" fill="#E4E7EC"/><rect x="120.0" y="60.0" width="30.0" height="90.0" rx="1.5" fill="#E4E7EC"/><rect x="165.0" y="123.0" width="30.0" height="27.0" rx="1.5" fill="#E4E7EC"/><rect x="20.0" y="160.0" width="110.0" height="4.0" rx="1.5" fill="#E4E7EC"/><rect x="264" y="60" width="36" height="36" rx="6" fill="#1B1F24" stroke="#D5D9DF"/></svg><figcaption><b>ตัวอักษรหลัก #1B1F24</b><span>หัวสไลด์ เนื้อหา</span></figcaption></figure><figure class="fig"><svg viewBox="0 0 320 180" role="img" aria-label="ink2" xmlns="http://www.w3.org/2000/svg"><title>ink2</title><rect x="0.5" y="0.5" width="319" height="179" rx="6" fill="#FFFFFF" stroke="#D5D9DF" stroke-width="1"/><rect x="20.0" y="16.0" width="70.0" height="5.0" rx="1.5" fill="#5F6773"/><rect x="20.0" y="27.0" width="230.0" height="8.0" rx="1.5" fill="#E4E7EC"/><rect x="20.0" y="39.0" width="150.0" height="8.0" rx="1.5" fill="#E4E7EC"/><rect x="30.0" y="118.5" width="30.0" height="31.5" rx="1.5" fill="#E4E7EC"/><rect x="75.0" y="105.0" width="30.0" height="45.0" rx="1.5" fill="#E4E7EC"/><rect x="120.0" y="60.0" width="30.0" height="90.0" rx="1.5" fill="#E4E7EC"/><rect x="165.0" y="123.0" width="30.0" height="27.0" rx="1.5" fill="#E4E7EC"/><rect x="20.0" y="160.0" width="110.0" height="4.0" rx="1.5" fill="#5F6773"/><rect x="264" y="60" width="36" height="36" rx="6" fill="#5F6773" stroke="#D5D9DF"/></svg><figcaption><b>ตัวอักษรรอง #5F6773</b><span>คำถาม ที่มา ป้ายกราฟ</span></figcaption></figure><figure class="fig"><svg viewBox="0 0 320 180" role="img" aria-label="data" xmlns="http://www.w3.org/2000/svg"><title>data</title><rect x="0.5" y="0.5" width="319" height="179" rx="6" fill="#FFFFFF" stroke="#D5D9DF" stroke-width="1"/><rect x="20.0" y="16.0" width="70.0" height="5.0" rx="1.5" fill="#E4E7EC"/><rect x="20.0" y="27.0" width="230.0" height="8.0" rx="1.5" fill="#E4E7EC"/><rect x="20.0" y="39.0" width="150.0" height="8.0" rx="1.5" fill="#E4E7EC"/><rect x="30.0" y="118.5" width="30.0" height="31.5" rx="1.5" fill="#C9CED6"/><rect x="75.0" y="105.0" width="30.0" height="45.0" rx="1.5" fill="#C9CED6"/><rect x="120.0" y="60.0" width="30.0" height="90.0" rx="1.5" fill="#C9CED6"/><rect x="165.0" y="123.0" width="30.0" height="27.0" rx="1.5" fill="#C9CED6"/><rect x="20.0" y="160.0" width="110.0" height="4.0" rx="1.5" fill="#E4E7EC"/><rect x="264" y="60" width="36" height="36" rx="6" fill="#C9CED6" stroke="#D5D9DF"/></svg><figcaption><b>ข้อมูลทั่วไป #C9CED6</b><span>แท่งที่ไม่ได้เน้น</span></figcaption></figure><figure class="fig"><svg viewBox="0 0 320 180" role="img" aria-label="acc" xmlns="http://www.w3.org/2000/svg"><title>acc</title><rect x="0.5" y="0.5" width="319" height="179" rx="6" fill="#FFFFFF" stroke="#D5D9DF" stroke-width="1"/><rect x="20.0" y="16.0" width="70.0" height="5.0" rx="1.5" fill="#E4E7EC"/><rect x="20.0" y="27.0" width="230.0" height="8.0" rx="1.5" fill="#E4E7EC"/><rect x="20.0" y="39.0" width="150.0" height="8.0" rx="1.5" fill="#E4E7EC"/><rect x="30.0" y="118.5" width="30.0" height="31.5" rx="1.5" fill="#E4E7EC"/><rect x="75.0" y="105.0" width="30.0" height="45.0" rx="1.5" fill="#E4E7EC"/><rect x="120.0" y="60.0" width="30.0" height="90.0" rx="1.5" fill="#E8622C"/><rect x="165.0" y="123.0" width="30.0" height="27.0" rx="1.5" fill="#E4E7EC"/><rect x="20.0" y="160.0" width="110.0" height="4.0" rx="1.5" fill="#E4E7EC"/><rect x="264" y="60" width="36" height="36" rx="6" fill="#E8622C" stroke="#D5D9DF"/></svg><figcaption><b>สีเน้น #E8622C</b><span>หน้าละ 1–2 จุด</span></figcaption></figure><figure class="fig"><svg viewBox="0 0 320 180" role="img" aria-label="gb" xmlns="http://www.w3.org/2000/svg"><title>gb</title><rect x="0.5" y="0.5" width="319" height="179" rx="6" fill="#FFFFFF" stroke="#D5D9DF" stroke-width="1"/><rect x="20.0" y="16.0" width="70.0" height="5.0" rx="1.5" fill="#E4E7EC"/><rect x="20.0" y="27.0" width="230.0" height="8.0" rx="1.5" fill="#E4E7EC"/><rect x="20.0" y="39.0" width="150.0" height="8.0" rx="1.5" fill="#E4E7EC"/><rect x="30.0" y="118.5" width="30.0" height="31.5" rx="1.5" fill="#D64545"/><rect x="75.0" y="105.0" width="30.0" height="45.0" rx="1.5" fill="#E4E7EC"/><rect x="120.0" y="60.0" width="30.0" height="90.0" rx="1.5" fill="#1F9D6B"/><rect x="165.0" y="123.0" width="30.0" height="27.0" rx="1.5" fill="#E4E7EC"/><rect x="20.0" y="160.0" width="110.0" height="4.0" rx="1.5" fill="#E4E7EC"/><rect x="264" y="60" width="36" height="36" rx="6" fill="#1F9D6B" stroke="#D5D9DF"/><rect x="264" y="100" width="36" height="36" rx="6" fill="#D64545"/></svg><figcaption><b>ดี / ไม่ดี</b><span>#1F9D6B / #D64545 ใช้เมื่อจำเป็น</span></figcaption></figure></div>
<!-- /fig -->


**ทดสอบสี 2 ข้อ**

1. พิมพ์เป็นขาวดำแล้ว ยังเห็นจุดเน้นไหม
2. ตัวอักษรสีรอง อ่านได้ไหมจากระยะ 3 เมตร ถ้าไม่ได้ให้ใช้สีเข้มขึ้น

สีเน้นของ DRIVANA ใช้กับตัวเลขใหญ่และแท่งกราฟได้ แต่ไม่ควรใช้กับตัวอักษรขนาดเนื้อหา เพราะอ่านยากเมื่อตัวเล็ก

#### 5. Design Spec หนึ่งหน้า

รวมทุกอย่างข้างบนเป็นเอกสารหน้าเดียว ใช้ส่งให้ Claude ทุกครั้งที่สั่งสร้างหรือแก้หน้า

```
DESIGN SPEC — [ชื่อ deck]
พื้นที่: 1920×1080 · ขอบซ้ายขวา 120 · ขอบบนล่าง 96 · Grid 12 คอลัมน์ ช่องว่าง 32
ฟอนต์: หัวข้อ [ฟอนต์] หนา · เนื้อหา [ฟอนต์] ปกติ
ขนาด: คำถาม 28 · หัวสไลด์ 60 · ตัวเลขใหญ่ 180 · เนื้อหา 30 · ที่มา 20
ระยะบรรทัด: หัวสไลด์ 1.25 · อื่นๆ 1.5
สี: พื้น [ ] · ตัวหลัก [ ] · ตัวรอง [ ] · ข้อมูลทั่วไป [ ] · สีเน้น [ ] · ดี/ไม่ดี [ ]
ทุกหน้า: คำถามบนซ้าย · หัวสไลด์ใต้คำถาม · ที่มาล่างซ้าย · เลขหน้าล่างขวา
สีเน้น: หน้าละไม่เกิน 2 จุด
```

---

### 💬 Prompt สำเร็จรูป

#### Template 1: เลือก Layout ให้ทุกหน้า

```prompt claude
นี่คือ Ghost Deck ของฉัน
[วางตาราง หน้า / คำถาม / หัวสไลด์ / หลักฐาน]

ช่วยเลือก Layout ให้แต่ละหน้า จาก 5 แบบนี้เท่านั้น:
สิ่งที่ขอ · ตัวเลขใหญ่ · กราฟ + ข้อสรุป · เทียบสองฝั่ง · ขั้นตอน

ทำตาราง: หน้า / Layout / เหตุผล 1 บรรทัด / จุดที่ใช้สีเน้น (ไม่เกิน 2 จุด)
ถ้าหน้าไหนใช้ 5 แบบนี้ไม่ได้ ให้บอกว่าหน้านั้นควรแยกเป็นกี่หน้า และแยกยังไง
```

#### Template 2: ร่าง Wireframe เป็นข้อความ

```prompt claude
ใช้ Design Spec นี้:
[วาง Design Spec]

ช่วยร่าง Wireframe ของหน้า [เลข] เป็นข้อความ บอกตำแหน่งเป็นคอลัมน์ของ Grid 12 คอลัมน์
เช่น "หัวสไลด์: คอลัมน์ 1–9 บรรทัดที่ 2" "กราฟ: คอลัมน์ 1–8" "ข้อสรุป: คอลัมน์ 9–12"
ระบุขนาดตัวอักษรของทุกข้อความ และนับว่าหัวสไลด์ที่ขนาด 60 px ใช้กี่บรรทัด
ถ้าเกิน 2 บรรทัด เสนอหัวสไลด์ที่สั้นลงโดยไม่เปลี่ยนตัวเลข
```

#### Template 3: ตรวจ Design Spec

```prompt claude
ช่วยตรวจ Design Spec นี้ สำหรับ deck ภาษาไทยที่จะฉายในห้องประชุม และเปิดบนโน้ตบุ๊ก
[วาง Design Spec]

ตรวจ: ขนาดตัวอักษรเล็กสุดอ่านได้ไหมจากระยะ 3 เมตร · ระยะบรรทัดพอสำหรับสระบนล่างไหม
· ความต่างของสีตัวอักษรกับพื้นหลังพอไหม (บอกค่า contrast ratio)
· สีเน้นกับสีดี/ไม่ดี สับสนกันไหม · พิมพ์ขาวดำแล้วยังเห็นจุดเน้นไหม
เสนอแก้เฉพาะจุดที่ไม่ผ่าน
```

---

### 💼 ทำไมเรื่องนี้สำคัญในงาน

Design Spec หน้าเดียวประหยัดเวลาได้มากที่สุดในคอร์สนี้ ทุกครั้งที่สั่ง Claude สร้างหน้าใหม่ ส่ง Spec ไปด้วย ไม่ต้องอธิบายหน้าตาใหม่ทุกรอบ

ถ้าทำ deck กันหลายคน ทุกคนใช้ Spec เดียวกัน พอรวมแล้วก็ยังดูเป็นชุดเดียว

---

### 🛠️ Workshop 1 — เคส DRIVANA: "Layout และ Design Spec ของ deck งบการตลาด"

**ใช้:** Ghost Deck 8 หน้าจากสัปดาห์ที่ 1 · ไฟล์ตัวอย่าง `drivana-layouts.html`

**ขั้นตอน:**

1.  **เลือก Layout** ใช้ Template 1 กับ Ghost Deck 8 หน้า
2.  **เขียน Design Spec** ของ DRIVANA ใช้ชุดสีในข้อ 4 และขนาดตัวอักษรในข้อ 3
3.  **ตรวจ Spec** ใช้ Template 3
4.  **ร่าง Wireframe** หน้า 3 และหน้า 5 ใช้ Template 2
5.  **วาดบนกระดาษ** แบ่งกระดาษ A4 แนวนอนเป็น 12 คอลัมน์ แล้ววาดหน้า 3 และหน้า 5 ตาม Wireframe
6.  **เทียบกับไฟล์ตัวอย่าง** และเฉลยด้านล่าง

**เฉลย** (ลองทำเองให้เสร็จก่อนอ่าน)

| หน้า | Layout | จุดที่ใช้สีเน้น |
| --- | --- | --- |
| 1 เราขออะไร | สิ่งที่ขอ | ตัวเลข "2.4 ล้าน" |
| 2 ปีนี้ขายดีขึ้นไหม | กราฟ + ข้อสรุป | แท่ง EV +240 คัน |
| 3 แล้วกำไรมาจากไหน | เทียบสองฝั่ง | ลูกค้าครอบครัว 34% → 49% |
| 4 งบการตลาดคุ้มไหม | กราฟ + ข้อสรุป | แท่ง EV 2.0 เท่า |
| 5 ย้ายงบแล้วได้อะไร | ตัวเลขใหญ่ | "+1.98 ล้าน" |
| 6 ทำไมไม่เพิ่มงบ EV | เทียบสองฝั่ง | 0.75 ล้าน เทียบ 2.28 ล้าน |
| 7 ถ้าผิดจะเป็นยังไง | ขั้นตอน | เกณฑ์ทบทวนหลังไตรมาส 1 |
| 8 ต้องทำอะไรต่อ | ขั้นตอน | "ขอมติวันนี้" |

**Wireframe หน้า 3 (ตัวอย่าง):**

```
คำถาม (28 px สีรอง)   คอลัมน์ 1–12 · "แล้วกำไรมาจากไหน"
หัวสไลด์ (60 px หนา)  คอลัมน์ 1–10 · 2 บรรทัด
                      "ลูกค้าครอบครัวมีแค่ 34% ของยอดคัน แต่ทำกำไรขั้นต้นเกือบครึ่ง"
ฝั่งซ้าย              คอลัมน์ 1–6 · "สัดส่วนยอดคัน" แท่งแนวนอน 4 segment
ฝั่งขวา              คอลัมน์ 7–12 · "สัดส่วนกำไรขั้นต้น" แท่งแนวนอน 4 segment เรียงลำดับเดียวกับฝั่งซ้าย
สีเน้น               แท่งลูกค้าครอบครัวทั้งสองฝั่ง ที่เหลือสีข้อมูลทั่วไป
ที่มา (20 px)        คอลัมน์ 1–9 ล่างสุด · "ที่มา: ระบบขาย DRIVANA ปี 2025 (ข้อมูลสมมติ)"
```

<!-- fig:w2-wire-p3 -->
<div class="fig-row fig-row--1"><figure class="fig"><svg viewBox="0 0 320 180" role="img" aria-label="Wireframe หน้า 3" xmlns="http://www.w3.org/2000/svg"><title>Wireframe หน้า 3</title><rect x="0.5" y="0.5" width="319" height="179" rx="6" fill="#F5F6F8" stroke="#D5D9DF"/><rect x="20.0" y="16" width="18.4" height="148" fill="#2563EB0F"/><rect x="43.8" y="16" width="18.4" height="148" fill="#2563EB0F"/><rect x="67.6" y="16" width="18.4" height="148" fill="#2563EB0F"/><rect x="91.3" y="16" width="18.4" height="148" fill="#2563EB0F"/><rect x="115.1" y="16" width="18.4" height="148" fill="#2563EB0F"/><rect x="138.9" y="16" width="18.4" height="148" fill="#2563EB0F"/><rect x="162.7" y="16" width="18.4" height="148" fill="#2563EB0F"/><rect x="186.4" y="16" width="18.4" height="148" fill="#2563EB0F"/><rect x="210.2" y="16" width="18.4" height="148" fill="#2563EB0F"/><rect x="234.0" y="16" width="18.4" height="148" fill="#2563EB0F"/><rect x="257.8" y="16" width="18.4" height="148" fill="#2563EB0F"/><rect x="281.6" y="16" width="18.4" height="148" fill="#2563EB0F"/><rect x="20.0" y="16.0" width="70.0" height="5.0" rx="1.5" fill="#5F6773"/><text x="94.0" y="21.0" font-size="6.5" fill="#2563EB" font-weight="600" text-anchor="start">คำถาม 28 px</text><rect x="20.0" y="27.0" width="232.4" height="8.0" rx="1.5" fill="#1B1F24"/><rect x="20.0" y="39.0" width="150.0" height="8.0" rx="1.5" fill="#1B1F24"/><text x="175.0" y="46.0" font-size="6.5" fill="#2563EB" font-weight="600" text-anchor="start">หัวสไลด์ คอลัมน์ 1–10</text><rect x="20.0" y="60.0" width="50.0" height="5.0" rx="1.5" fill="#1B1F24"/><rect x="48.0" y="72.0" width="49.6" height="9.0" rx="1.5" fill="#C9CED6"/><rect x="20.0" y="74.0" width="22.0" height="4.0" rx="1.5" fill="#5F6773"/><rect x="48.0" y="88.0" width="71.3" height="9.0" rx="1.5" fill="#E8622C"/><rect x="20.0" y="90.0" width="22.0" height="4.0" rx="1.5" fill="#5F6773"/><rect x="48.0" y="104.0" width="56.8" height="9.0" rx="1.5" fill="#C9CED6"/><rect x="20.0" y="106.0" width="22.0" height="4.0" rx="1.5" fill="#5F6773"/><rect x="48.0" y="120.0" width="28.9" height="9.0" rx="1.5" fill="#C9CED6"/><rect x="20.0" y="122.0" width="22.0" height="4.0" rx="1.5" fill="#5F6773"/><text x="20.0" y="146.0" font-size="6.5" fill="#2563EB" font-weight="600" text-anchor="start">สัดส่วนยอดคัน · คอลัมน์ 1–6</text><rect x="162.7" y="60.0" width="50.0" height="5.0" rx="1.5" fill="#1B1F24"/><rect x="190.7" y="72.0" width="41.3" height="9.0" rx="1.5" fill="#C9CED6"/><rect x="162.7" y="74.0" width="22.0" height="4.0" rx="1.5" fill="#5F6773"/><rect x="190.7" y="88.0" width="101.3" height="9.0" rx="1.5" fill="#E8622C"/><rect x="162.7" y="90.0" width="22.0" height="4.0" rx="1.5" fill="#5F6773"/><rect x="190.7" y="104.0" width="32.0" height="9.0" rx="1.5" fill="#C9CED6"/><rect x="162.7" y="106.0" width="22.0" height="4.0" rx="1.5" fill="#5F6773"/><rect x="190.7" y="120.0" width="32.0" height="9.0" rx="1.5" fill="#C9CED6"/><rect x="162.7" y="122.0" width="22.0" height="4.0" rx="1.5" fill="#5F6773"/><text x="162.7" y="146.0" font-size="6.5" fill="#2563EB" font-weight="600" text-anchor="start">สัดส่วนกำไร · คอลัมน์ 7–12</text><rect x="20.0" y="160.0" width="110.0" height="4.0" rx="1.5" fill="#5F6773"/><rect x="294.0" y="160.0" width="6.0" height="4.0" rx="1.5" fill="#5F6773"/></svg><figcaption><b>Wireframe หน้า 3</b><span>แท่งลูกค้าครอบครัวเป็นสีเน้นทั้งสองฝั่ง เรียงลำดับเดียวกัน</span></figcaption></figure></div>
<!-- /fig -->

**สิ่งที่ควรสังเกต:**

- หน้า 3 และหน้า 6 ใช้ "เทียบสองฝั่ง" เหมือนกัน ผู้ฟังเห็นรูปแบบนี้ครั้งแรกที่หน้า 3 พอถึงหน้า 6 ก็อ่านได้ทันที
- เรียง segment ลำดับเดียวกันทั้งสองฝั่ง ตาจะได้ไม่ต้องหาใหม่

---

### 🛠️ Workshop 2 — โจทย์ของคุณ: "Design Spec ของ deck คุณ"

**โจทย์:** ทำ Design Spec หน้าเดียวและ Wireframe ทุกหน้า จาก Ghost Deck ของคุณในสัปดาห์ที่ 1

**ขั้นตอน:**

1.  **เลือกชุดสี** ถ้าบริษัทมีสีองค์กร ให้ใช้เป็นสีเน้นหรือสีตัวอักษรหลัก แต่ต้องผ่านการทดสอบสี 2 ข้อ
2.  **เลือกฟอนต์ 1–2 ตัว** ที่มีทั้งไทยและอังกฤษ
3.  **เขียน Design Spec** ตามแบบในข้อ 5
4.  **ตรวจ Spec** ใช้ Template 3
5.  **เลือก Layout ทุกหน้า** ใช้ Template 1 แยกหน้าที่มีมากกว่าหนึ่งความคิด
6.  **ร่าง Wireframe** ใช้ Template 2 อย่างน้อย 3 หน้า แล้ววาดบนกระดาษ
7.  **เก็บไว้** สัปดาห์ที่ 3 จะเลือกกราฟให้แต่ละหน้า และสัปดาห์ที่ 4 จะใช้ Spec นี้สร้าง deck จริง

---

### ✅ Acceptance Criteria

| เกณฑ์ | ผ่าน ✅ | ไม่ผ่าน ❌ |
| --- | --- | --- |
| Quick Win | ตอบได้ทั้ง 3 ข้อจากไฟล์ตัวอย่าง | ยังไม่ได้เปิดไฟล์ |
| Layout (DRIVANA) | ทุกหน้าใช้ 1 ใน 5 แบบ สีเน้นไม่เกิน 2 จุดต่อหน้า | มีหน้าที่ใช้สีเน้นทุกแท่ง |
| Design Spec | ครบทุกบรรทัด ผ่านการตรวจขนาดตัวอักษรและสี | ไม่มีขนาดตัวอักษร หรือมีสีเน้นหลายสี |
| Wireframe | บอกตำแหน่งเป็นคอลัมน์ หัวสไลด์ไม่เกิน 2 บรรทัด | วาดลอยๆ ไม่อิง Grid |
| โจทย์ของคุณ | Spec หน้าเดียว และ Wireframe อย่างน้อย 3 หน้า | มีแต่ Spec |

---

### 🚨 Common Errors

| ปัญหาที่เจอบ่อย | สาเหตุ | วิธีแก้ทันที |
| --- | --- | --- |
| ตัวอักษรเล็กเกินบนจอโปรเจกเตอร์ | ออกแบบบนจอโน้ตบุ๊กที่นั่งใกล้ | ยึดขนาดในข้อ 3 และอย่าใช้ต่ำกว่า 20 px |
| สระบนล่างชนกัน | ระยะบรรทัดเท่ากับภาษาอังกฤษ | ตั้งอย่างน้อย 1.4 เท่า |
| สีเน้นทุกอย่าง | อยากให้ทุกตัวเลขดูสำคัญ | สีเน้นหน้าละไม่เกิน 2 จุด ที่เหลือสีข้อมูลทั่วไป |
| หัวสไลด์ยาว 3–4 บรรทัด | ใส่เหตุผลไว้ในหัว | หัวสไลด์คือคำตอบ เหตุผลย้ายไปเนื้อหา |
| ใช้สีแดง/เขียวเป็นสีเน้น | สะดวก | เก็บแดง/เขียวไว้บอกดี/ไม่ดี สีเน้นใช้สีอื่น |

---

### 🔎 อยากรู้เพิ่ม (ข้ามได้)

**วัดความชัดของสีเป็นตัวเลข** ความต่างของสีตัวอักษรกับพื้นหลังวัดได้เป็นค่า contrast ratio ตามมาตรฐาน WCAG ตัวอักษรขนาดปกติต้องได้อย่างน้อย 4.5:1 ตัวอักษรใหญ่และแท่งกราฟอย่างน้อย 3:1 ใส่รหัสสีใน WebAIM Contrast Checker ด้านล่างแล้วจะได้ค่าทันที

ชุดสี DRIVANA บนพื้นหลังได้ประมาณนี้ ตัวอักษรรอง 5.3:1 ผ่าน · สีเน้น 3.1:1 ผ่านเฉพาะตัวใหญ่และแท่งกราฟ

---

### 📖 Further Reading

- [Google Fonts — Prompt](https://fonts.google.com/specimen/Prompt) และ [Sarabun](https://fonts.google.com/specimen/Sarabun) — ฟอนต์ไทยที่ใช้ได้ฟรี
- [WebAIM Contrast Checker](https://webaim.org/resources/contrastchecker/) — ตรวจความต่างของสีตัวอักษรกับพื้นหลัง
