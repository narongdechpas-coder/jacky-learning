---
title: "Deck HTML แรก — หน้า 16:9 ที่ย่อขยายตามจอ"
hours: 3
examples:
  - file: "drivana-deck.html"
    label: "Deck DRIVANA 8 หน้า ไฟล์ HTML ไฟล์เดียว กดลูกศรซ้ายขวาเพื่อเปลี่ยนหน้า ลองย่อขยายหน้าต่างดู"
---

## 📅 สัปดาห์ที่ 4 — Deck HTML แรก — หน้า 16:9 ที่ย่อขยายตามจอ

### ⏱️ เวลาโดยประมาณ

ศึกษา 45 นาที + Workshop 1 (เคส DRIVANA) 1 ชม. 15 นาที + Workshop 2 (โจทย์ของคุณ) 1 ชม. = รวม 3 ชม.

---

### 🎯 สิ่งที่ทำได้เมื่อจบสัปดาห์นี้

- เข้าใจว่า deck HTML ไฟล์เดียวมี **4 ส่วน** อะไรบ้าง และแต่ละส่วนทำหน้าที่อะไร
- สั่ง Claude สร้าง deck จาก **Design Spec + Visual Plan** ที่ทำไว้ใน Phase 1 โดยไม่ต้องอธิบายหน้าตาใหม่
- ทำให้หน้า 1920×1080 **ย่อขยายตามจอ** ได้ทุกขนาด โดยตัวอักษรไม่ล้นกรอบ
- ตรวจ deck ด้วย **Checklist 8 ข้อ** ก่อนส่งให้คนอื่นเปิด

---

### 😊 Jacky ขออธิบายเพิ่มเติมว่า

ถ้าสั่ง Claude ว่า "ทำ presentation เรื่องงบการตลาดให้หน่อย" Claude จะทำให้ได้ แต่ได้หน้าตาที่ Claude เลือกเอง เรื่องที่ Claude เรียงเอง และตัวเลขที่อาจเติมเอง เราจะเสียเวลาแก้มากกว่าทำเอง

สามสัปดาห์ที่ผ่านมาเราเตรียมของไว้ครบแล้ว Ghost Deck บอกว่าแต่ละหน้าพูดอะไร Design Spec บอกว่าหน้าตาเป็นยังไง Visual Plan บอกว่าแต่ละหน้าใช้กราฟอะไรและที่มาคืออะไร สัปดาห์นี้แค่ส่งทั้งสามอย่างให้ Claude แล้วสั่งเป็นรอบ ไม่สั่งรวดเดียวทั้ง deck

อีกเรื่องที่ต่างจาก PowerPoint คือ deck HTML ไม่รู้ล่วงหน้าว่าจะถูกเปิดบนจอขนาดไหน เราจึงออกแบบบนพื้นที่ 1920×1080 ที่เดียว แล้วให้โค้ดย่อขยายทั้งหน้าให้พอดีจอ ตัวอักษรและกราฟจะอยู่ตำแหน่งเดิมเสมอ

---

### ⚡ Quick Win (ทดสอบก่อนเริ่ม 5 นาที)

เปิดไฟล์ตัวอย่าง `drivana-deck.html` ด้านบน แล้วลอง 3 อย่าง

1. กดลูกศรขวาไปจนถึงหน้า 8 สังเกตว่าบางหน้าต้องกด 2–3 ครั้ง
2. ย่อหน้าต่างเบราว์เซอร์ให้แคบ แล้วขยายกลับ
3. กดปุ่ม `F` เพื่อเต็มจอ แล้วกด `F` อีกครั้งเพื่อออก

→ ถ้าหน้าทั้งหน้าย่อขยายพร้อมกัน ตัวอักษรไม่ตกบรรทัดใหม่ และมีแถบมืดเติมช่องที่เหลือ นับว่าผ่าน Quick Win แล้ว 🎉 นี่คือสิ่งที่เราจะสร้างในสัปดาห์นี้

---

### 📖 เนื้อหาหลัก: ไฟล์เดียว เปิดได้ทุกจอ

#### 1. ไฟล์ deck มี 4 ส่วน

| ส่วน | ทำอะไร | มาจากไหน |
| --- | --- | --- |
| **Design Spec** | ตัวแปร CSS ของสี ฟอนต์ ขนาดตัวอักษร ขอบ | Design Spec สัปดาห์ที่ 2 |
| **เวที 1920×1080** | กรอบเดียวที่ทุกหน้าวางอยู่ข้างใน | Grid สัปดาห์ที่ 2 |
| **หน้า** | หนึ่งหน้าคือหนึ่ง `<section>` มีคำถาม หัวสไลด์ เนื้อหา ที่มา | Ghost Deck และ Visual Plan |
| **Script** | ย่อขยายเวที เปลี่ยนหน้าด้วยคีย์บอร์ด แสดงเลขหน้า | Claude เขียนให้ |

<!-- fig:w4-parts -->
<div class="fig-row fig-row--4"><figure class="fig"><svg viewBox="0 0 320 180" role="img" aria-label="style" xmlns="http://www.w3.org/2000/svg"><title>style</title><rect x="0.5" y="0.5" width="319" height="179" rx="6" fill="#FFFFFF" stroke="#D5D9DF"/><rect x="20" y="16" width="280" height="148" rx="6" fill="#1E232A"/><rect x="34.0" y="26.0" width="150.0" height="6.0" rx="1.5" fill="#E8622C"/><rect x="46.0" y="37.0" width="130.0" height="6.0" rx="1.5" fill="#E8622C"/><rect x="46.0" y="48.0" width="110.0" height="6.0" rx="1.5" fill="#E8622C"/><rect x="34.0" y="62.0" width="120.0" height="6.0" rx="1.5" fill="#3A414B"/><rect x="34.0" y="80.0" width="120.0" height="6.0" rx="1.5" fill="#3A414B"/><rect x="46.0" y="91.0" width="100.0" height="6.0" rx="1.5" fill="#3A414B"/><rect x="46.0" y="102.0" width="80.0" height="6.0" rx="1.5" fill="#3A414B"/><rect x="34.0" y="126.0" width="120.0" height="6.0" rx="1.5" fill="#3A414B"/><rect x="46.0" y="137.0" width="100.0" height="6.0" rx="1.5" fill="#3A414B"/><rect x="46.0" y="148.0" width="80.0" height="6.0" rx="1.5" fill="#3A414B"/><rect x="220" y="26" width="14" height="14" rx="3" fill="#F5F6F8"/><rect x="238" y="26" width="14" height="14" rx="3" fill="#1B1F24"/><rect x="256" y="26" width="14" height="14" rx="3" fill="#C9CED6"/><rect x="274" y="26" width="14" height="14" rx="3" fill="#E8622C"/></svg><figcaption><b>1 Design Spec</b><span>สีและตัวอักษรเป็นตัวแปร CSS ชุดเดียว</span></figcaption></figure><figure class="fig"><svg viewBox="0 0 320 180" role="img" aria-label="stage" xmlns="http://www.w3.org/2000/svg"><title>stage</title><rect x="0.5" y="0.5" width="319" height="179" rx="6" fill="#FFFFFF" stroke="#D5D9DF"/><rect x="20" y="16" width="280" height="148" rx="6" fill="#1E232A"/><rect x="34.0" y="26.0" width="120.0" height="6.0" rx="1.5" fill="#3A414B"/><rect x="46.0" y="37.0" width="100.0" height="6.0" rx="1.5" fill="#3A414B"/><rect x="46.0" y="48.0" width="80.0" height="6.0" rx="1.5" fill="#3A414B"/><rect x="34.0" y="62.0" width="150.0" height="6.0" rx="1.5" fill="#E8622C"/><rect x="34.0" y="80.0" width="120.0" height="6.0" rx="1.5" fill="#3A414B"/><rect x="46.0" y="91.0" width="100.0" height="6.0" rx="1.5" fill="#3A414B"/><rect x="46.0" y="102.0" width="80.0" height="6.0" rx="1.5" fill="#3A414B"/><rect x="34.0" y="126.0" width="120.0" height="6.0" rx="1.5" fill="#3A414B"/><rect x="46.0" y="137.0" width="100.0" height="6.0" rx="1.5" fill="#3A414B"/><rect x="46.0" y="148.0" width="80.0" height="6.0" rx="1.5" fill="#3A414B"/><rect x="216" y="52" width="72" height="40.5" fill="#F5F6F8" stroke="#E8622C" stroke-width="1.5"/><text x="252.0" y="76.0" font-size="9" fill="#E8622C" font-weight="700" text-anchor="middle">1920×1080</text></svg><figcaption><b>2 เวที 1920×1080</b><span>กรอบเดียวที่ย่อขยายตามจอ</span></figcaption></figure><figure class="fig"><svg viewBox="0 0 320 180" role="img" aria-label="slides" xmlns="http://www.w3.org/2000/svg"><title>slides</title><rect x="0.5" y="0.5" width="319" height="179" rx="6" fill="#FFFFFF" stroke="#D5D9DF"/><rect x="20" y="16" width="280" height="148" rx="6" fill="#1E232A"/><rect x="34.0" y="26.0" width="120.0" height="6.0" rx="1.5" fill="#3A414B"/><rect x="46.0" y="37.0" width="100.0" height="6.0" rx="1.5" fill="#3A414B"/><rect x="46.0" y="48.0" width="80.0" height="6.0" rx="1.5" fill="#3A414B"/><rect x="34.0" y="62.0" width="120.0" height="6.0" rx="1.5" fill="#3A414B"/><rect x="34.0" y="80.0" width="150.0" height="6.0" rx="1.5" fill="#E8622C"/><rect x="46.0" y="91.0" width="130.0" height="6.0" rx="1.5" fill="#E8622C"/><rect x="46.0" y="102.0" width="110.0" height="6.0" rx="1.5" fill="#E8622C"/><rect x="34.0" y="126.0" width="120.0" height="6.0" rx="1.5" fill="#3A414B"/><rect x="46.0" y="137.0" width="100.0" height="6.0" rx="1.5" fill="#3A414B"/><rect x="46.0" y="148.0" width="80.0" height="6.0" rx="1.5" fill="#3A414B"/><rect x="214" y="78" width="56" height="31.5" fill="#F5F6F8" stroke="#C9CED6"/><rect x="223" y="84" width="56" height="31.5" fill="#F5F6F8" stroke="#C9CED6"/><rect x="232" y="90" width="56" height="31.5" fill="#F5F6F8" stroke="#E8622C"/></svg><figcaption><b>3 หน้า</b><span>หนึ่งหน้าคือหนึ่ง section</span></figcaption></figure><figure class="fig"><svg viewBox="0 0 320 180" role="img" aria-label="script" xmlns="http://www.w3.org/2000/svg"><title>script</title><rect x="0.5" y="0.5" width="319" height="179" rx="6" fill="#FFFFFF" stroke="#D5D9DF"/><rect x="20" y="16" width="280" height="148" rx="6" fill="#1E232A"/><rect x="34.0" y="26.0" width="120.0" height="6.0" rx="1.5" fill="#3A414B"/><rect x="46.0" y="37.0" width="100.0" height="6.0" rx="1.5" fill="#3A414B"/><rect x="46.0" y="48.0" width="80.0" height="6.0" rx="1.5" fill="#3A414B"/><rect x="34.0" y="62.0" width="120.0" height="6.0" rx="1.5" fill="#3A414B"/><rect x="34.0" y="80.0" width="120.0" height="6.0" rx="1.5" fill="#3A414B"/><rect x="46.0" y="91.0" width="100.0" height="6.0" rx="1.5" fill="#3A414B"/><rect x="46.0" y="102.0" width="80.0" height="6.0" rx="1.5" fill="#3A414B"/><rect x="34.0" y="126.0" width="150.0" height="6.0" rx="1.5" fill="#E8622C"/><rect x="46.0" y="137.0" width="130.0" height="6.0" rx="1.5" fill="#E8622C"/><rect x="46.0" y="148.0" width="110.0" height="6.0" rx="1.5" fill="#E8622C"/><text x="256.0" y="140.0" font-size="16" fill="#E8622C" font-weight="700" text-anchor="middle">← →</text></svg><figcaption><b>4 Script</b><span>ย่อขยาย เปลี่ยนหน้า เลขหน้า</span></figcaption></figure></div>
<!-- /fig -->

ไฟล์เดียวแปลว่าส่งทางอีเมลหรือ LINE ได้ทันที ผู้รับดับเบิลคลิกเปิดในเบราว์เซอร์ได้เลย ไม่ต้องติดตั้งโปรแกรม เรื่องส่งมอบไฟล์จะเรียนละเอียดใน Phase 4

#### 2. ย่อขยายทั้งเวที ไม่ย่อขยายทีละชิ้น

หลักการมีข้อเดียว: **คำนวณว่าเวที 1920×1080 ต้องย่อกี่เท่าถึงจะพอดีจอ แล้วย่อทั้งเวทีเท่ากันทั้งสองด้าน** ช่องที่เหลือเป็นแถบสีมืด

<!-- fig:w4-scale -->
<div class="fig-row fig-row--3"><figure class="fig"><svg viewBox="0 0 320 180" role="img" aria-label="laptop" xmlns="http://www.w3.org/2000/svg"><title>laptop</title><rect x="0.5" y="0.5" width="319" height="179" rx="6" fill="#FFFFFF" stroke="#D5D9DF"/><rect x="64" y="16" width="192" height="124" rx="6" fill="#1B1F24"/><rect x="40" y="140" width="240" height="10" rx="4" fill="#5F6773"/><rect x="70" y="22" width="180" height="112" fill="#111418"/><rect x="70.0" y="27.4" width="180.0" height="101.2" fill="#F5F6F8" stroke="#E8622C" stroke-width="1.5"/><rect x="83.5" y="38.6" width="56.2" height="5.6" rx="1.5" fill="#1B1F24"/><rect x="83.5" y="48.8" width="90.0" height="5.6" rx="1.5" fill="#1B1F24"/><rect x="88.1" y="94.4" width="16.2" height="20.7" rx="1.5" fill="#C9CED6"/><rect x="113.4" y="86.7" width="16.2" height="28.5" rx="1.5" fill="#C9CED6"/><rect x="138.7" y="63.4" width="16.2" height="51.8" rx="1.5" fill="#E8622C"/><rect x="164.0" y="99.6" width="16.2" height="15.5" rx="1.5" fill="#C9CED6"/></svg><figcaption><b>โน้ตบุ๊ก 16:10</b><span>เหลือแถบมืดบนล่างเล็กน้อย</span></figcaption></figure><figure class="fig"><svg viewBox="0 0 320 180" role="img" aria-label="wide" xmlns="http://www.w3.org/2000/svg"><title>wide</title><rect x="0.5" y="0.5" width="319" height="179" rx="6" fill="#FFFFFF" stroke="#D5D9DF"/><rect x="20" y="34" width="280" height="127" rx="6" fill="#1B1F24"/><rect x="150" y="161" width="20" height="12" fill="#5F6773"/><rect x="26" y="40" width="268" height="115" fill="#111418"/><rect x="57.8" y="40.0" width="204.4" height="115.0" fill="#F5F6F8" stroke="#E8622C" stroke-width="1.5"/><rect x="73.1" y="52.8" width="63.9" height="6.4" rx="1.5" fill="#1B1F24"/><rect x="73.1" y="64.3" width="102.2" height="6.4" rx="1.5" fill="#1B1F24"/><rect x="78.3" y="116.2" width="18.4" height="23.5" rx="1.5" fill="#C9CED6"/><rect x="107.0" y="107.3" width="18.4" height="32.3" rx="1.5" fill="#C9CED6"/><rect x="135.8" y="80.9" width="18.4" height="58.8" rx="1.5" fill="#E8622C"/><rect x="164.5" y="122.0" width="18.4" height="17.6" rx="1.5" fill="#C9CED6"/></svg><figcaption><b>จอกว้าง 21:9</b><span>เหลือแถบมืดซ้ายขวา</span></figcaption></figure><figure class="fig"><svg viewBox="0 0 320 180" role="img" aria-label="phone" xmlns="http://www.w3.org/2000/svg"><title>phone</title><rect x="0.5" y="0.5" width="319" height="179" rx="6" fill="#FFFFFF" stroke="#D5D9DF"/><rect x="123" y="8" width="74" height="152" rx="10" fill="#1B1F24"/><rect x="128" y="14" width="64" height="140" fill="#111418"/><rect x="128.0" y="66.0" width="64.0" height="36.0" fill="#F5F6F8" stroke="#E8622C" stroke-width="1.5"/><rect x="132.8" y="70.0" width="20.0" height="2.0" rx="1.5" fill="#1B1F24"/><rect x="132.8" y="73.6" width="32.0" height="2.0" rx="1.5" fill="#1B1F24"/><rect x="134.4" y="89.8" width="5.8" height="7.4" rx="1.5" fill="#C9CED6"/><rect x="143.4" y="87.1" width="5.8" height="10.1" rx="1.5" fill="#C9CED6"/><rect x="152.4" y="78.8" width="5.8" height="18.4" rx="1.5" fill="#E8622C"/><rect x="161.4" y="91.7" width="5.8" height="5.5" rx="1.5" fill="#C9CED6"/></svg><figcaption><b>มือถือแนวตั้ง</b><span>หน้าเล็กมาก ให้หมุนจอเป็นแนวนอน</span></figcaption></figure></div>
<!-- /fig -->

ถ้าใช้วิธีให้แต่ละชิ้นปรับขนาดเอง (responsive แบบเว็บไซต์) หัวสไลด์ภาษาไทยจะตกบรรทัดไม่เหมือนกันในแต่ละจอ กราฟจะเลื่อนไปอยู่ใต้ข้อความ สิ่งที่วางแผนใน Wireframe จะหายไป deck จึงใช้วิธีย่อทั้งเวทีแทน

โค้ดย่อขยายมีแค่นี้ Claude จะเขียนให้เอง แต่ควรอ่านออกว่าทำอะไร

```code JavaScript
function fit() {
  // ย่อเท่าไหร่ถึงจะพอดีทั้งกว้างและสูง เลือกค่าที่น้อยกว่า
  var s = Math.min(innerWidth / 1920, innerHeight / 1080);
  // เลื่อนเวทีมาไว้กลางจอ
  var x = (innerWidth - 1920 * s) / 2;
  var y = (innerHeight - 1080 * s) / 2;
  stage.style.transform = 'translate(' + x + 'px,' + y + 'px) scale(' + s + ')';
}
addEventListener('resize', fit);
fit();
```

> 💡 บนมือถือแนวตั้ง หน้าจะเล็กมาก เพราะจอแคบกว่า 16:9 เยอะ ให้บอกผู้ชมว่าหมุนจอเป็นแนวนอน ถ้าต้องการให้อ่านบนมือถือแนวตั้งได้จริง ต้องออกแบบอีกแบบ ซึ่งอยู่นอกขอบเขตคอร์สนี้

#### 3. ปุ่มที่ deck ทุกไฟล์ควรมี

| ปุ่ม | ทำอะไร | ทำไมต้องมี |
| --- | --- | --- |
| `→` `Space` | ถัดไป | ใช้กับรีโมตพรีเซนต์ได้ เพราะรีโมตส่วนใหญ่ส่งปุ่มลูกศรหรือ Page Down |
| `←` | ย้อนกลับ | ผู้บริหารมักขอดูหน้าก่อนหน้า |
| `Home` `End` | หน้าแรก หน้าสุดท้าย | กลับไปหน้าสิ่งที่ขอตอนปิดการประชุม |
| `F` | เต็มจอ | ซ่อนแถบเบราว์เซอร์ตอนฉาย |
| `#3` ท้ายลิงก์ | เปิดที่หน้า 3 | ส่งลิงก์ให้คนอื่นเปิดหน้าที่ต้องการได้ทันที |
| ปัดจอ | เปลี่ยนหน้าบนมือถือ | ผู้บริหารหลายคนเปิดไฟล์บนมือถือ |
| พิมพ์ | ได้ทุกหน้า หน้าละแผ่น | บางคนยังอยากได้กระดาษก่อนประชุม |

#### 4. ฟอนต์

ไฟล์ตัวอย่างใช้ฟอนต์ที่มีในเครื่อง ถ้าอยากให้ทุกเครื่องเห็นฟอนต์เดียวกัน ให้โหลดจาก Google Fonts โดยใส่บรรทัดนี้ในส่วน `<head>` ของไฟล์

```code HTML
<link href="https://fonts.googleapis.com/css2?family=Prompt:wght@600;700&family=Sarabun:wght@400;600&display=swap" rel="stylesheet">
```

วิธีนี้ต้องต่ออินเทอร์เน็ตตอนเปิดไฟล์ ถ้าไม่มีอินเทอร์เน็ต เบราว์เซอร์จะใช้ฟอนต์สำรองแทน หน้าตาจะต่างไปเล็กน้อยแต่ยังอ่านได้ การฝังฟอนต์ไว้ในไฟล์เพื่อเปิดแบบ offline จะทำในสัปดาห์ที่ 11

#### 5. สั่ง Claude เป็น 3 รอบ

<!-- fig:w4-rounds -->
<div class="fig-row fig-row--3"><figure class="fig"><svg viewBox="0 0 320 180" role="img" aria-label="รอบ 1" xmlns="http://www.w3.org/2000/svg"><title>รอบ 1</title><rect x="0.5" y="0.5" width="319" height="179" rx="6" fill="#FFFFFF" stroke="#D5D9DF"/><rect x="22" y="34" width="50" height="28" rx="2" fill="#F5F6F8" stroke="#E8622C" stroke-width="1.5"/><rect x="26.0" y="38.0" width="30.0" height="3.0" rx="1.5" fill="#1B1F24"/><rect x="26.0" y="46.0" width="40.0" height="12.0" rx="1.5" fill="#F3C9B4"/><rect x="80" y="34" width="50" height="28" rx="2" fill="#F5F6F8" stroke="#E8622C" stroke-width="1.5"/><rect x="84.0" y="38.0" width="30.0" height="3.0" rx="1.5" fill="#1B1F24"/><rect x="84.0" y="46.0" width="40.0" height="12.0" rx="1.5" fill="#F3C9B4"/><rect x="138" y="34" width="50" height="28" rx="2" fill="#F5F6F8" stroke="#E8622C" stroke-width="1.5"/><rect x="142.0" y="38.0" width="30.0" height="3.0" rx="1.5" fill="#1B1F24"/><rect x="142.0" y="46.0" width="40.0" height="12.0" rx="1.5" fill="#F3C9B4"/><rect x="196" y="34" width="50" height="28" rx="2" fill="#FFFFFF" stroke="#D5D9DF" stroke-width="1"/><rect x="254" y="34" width="50" height="28" rx="2" fill="#FFFFFF" stroke="#D5D9DF" stroke-width="1"/><rect x="22" y="92" width="50" height="28" rx="2" fill="#FFFFFF" stroke="#D5D9DF" stroke-width="1"/><rect x="80" y="92" width="50" height="28" rx="2" fill="#FFFFFF" stroke="#D5D9DF" stroke-width="1"/><rect x="138" y="92" width="50" height="28" rx="2" fill="#FFFFFF" stroke="#D5D9DF" stroke-width="1"/><rect x="196" y="92" width="50" height="28" rx="2" fill="#FFFFFF" stroke="#D5D9DF" stroke-width="1"/></svg><figcaption><b>รอบ 1 โครง + 3 หน้า</b><span>ปก หน้า 1 และหน้า 2 ตั้งค่ากลางให้ถูกก่อน</span></figcaption></figure><figure class="fig"><svg viewBox="0 0 320 180" role="img" aria-label="รอบ 2" xmlns="http://www.w3.org/2000/svg"><title>รอบ 2</title><rect x="0.5" y="0.5" width="319" height="179" rx="6" fill="#FFFFFF" stroke="#D5D9DF"/><rect x="22" y="34" width="50" height="28" rx="2" fill="#F5F6F8" stroke="#D5D9DF" stroke-width="1"/><rect x="26.0" y="38.0" width="30.0" height="3.0" rx="1.5" fill="#1B1F24"/><rect x="26.0" y="46.0" width="40.0" height="12.0" rx="1.5" fill="#C9CED6"/><rect x="80" y="34" width="50" height="28" rx="2" fill="#F5F6F8" stroke="#D5D9DF" stroke-width="1"/><rect x="84.0" y="38.0" width="30.0" height="3.0" rx="1.5" fill="#1B1F24"/><rect x="84.0" y="46.0" width="40.0" height="12.0" rx="1.5" fill="#C9CED6"/><rect x="138" y="34" width="50" height="28" rx="2" fill="#F5F6F8" stroke="#D5D9DF" stroke-width="1"/><rect x="142.0" y="38.0" width="30.0" height="3.0" rx="1.5" fill="#1B1F24"/><rect x="142.0" y="46.0" width="40.0" height="12.0" rx="1.5" fill="#C9CED6"/><rect x="196" y="34" width="50" height="28" rx="2" fill="#F5F6F8" stroke="#E8622C" stroke-width="1.5"/><rect x="200.0" y="38.0" width="30.0" height="3.0" rx="1.5" fill="#1B1F24"/><rect x="200.0" y="46.0" width="40.0" height="12.0" rx="1.5" fill="#F3C9B4"/><rect x="254" y="34" width="50" height="28" rx="2" fill="#F5F6F8" stroke="#E8622C" stroke-width="1.5"/><rect x="258.0" y="38.0" width="30.0" height="3.0" rx="1.5" fill="#1B1F24"/><rect x="258.0" y="46.0" width="40.0" height="12.0" rx="1.5" fill="#F3C9B4"/><rect x="22" y="92" width="50" height="28" rx="2" fill="#F5F6F8" stroke="#E8622C" stroke-width="1.5"/><rect x="26.0" y="96.0" width="30.0" height="3.0" rx="1.5" fill="#1B1F24"/><rect x="26.0" y="104.0" width="40.0" height="12.0" rx="1.5" fill="#F3C9B4"/><rect x="80" y="92" width="50" height="28" rx="2" fill="#F5F6F8" stroke="#E8622C" stroke-width="1.5"/><rect x="84.0" y="96.0" width="30.0" height="3.0" rx="1.5" fill="#1B1F24"/><rect x="84.0" y="104.0" width="40.0" height="12.0" rx="1.5" fill="#F3C9B4"/><rect x="138" y="92" width="50" height="28" rx="2" fill="#F5F6F8" stroke="#E8622C" stroke-width="1.5"/><rect x="142.0" y="96.0" width="30.0" height="3.0" rx="1.5" fill="#1B1F24"/><rect x="142.0" y="104.0" width="40.0" height="12.0" rx="1.5" fill="#F3C9B4"/><rect x="196" y="92" width="50" height="28" rx="2" fill="#F5F6F8" stroke="#E8622C" stroke-width="1.5"/><rect x="200.0" y="96.0" width="30.0" height="3.0" rx="1.5" fill="#1B1F24"/><rect x="200.0" y="104.0" width="40.0" height="12.0" rx="1.5" fill="#F3C9B4"/></svg><figcaption><b>รอบ 2 หน้าที่เหลือ</b><span>ใช้โครงเดิม ไม่สร้างใหม่ทั้งไฟล์</span></figcaption></figure><figure class="fig"><svg viewBox="0 0 320 180" role="img" aria-label="รอบ 3" xmlns="http://www.w3.org/2000/svg"><title>รอบ 3</title><rect x="0.5" y="0.5" width="319" height="179" rx="6" fill="#FFFFFF" stroke="#D5D9DF"/><rect x="22" y="34" width="50" height="28" rx="2" fill="#F5F6F8" stroke="#D5D9DF" stroke-width="1"/><rect x="26.0" y="38.0" width="30.0" height="3.0" rx="1.5" fill="#1B1F24"/><rect x="26.0" y="46.0" width="40.0" height="12.0" rx="1.5" fill="#C9CED6"/><rect x="80" y="34" width="50" height="28" rx="2" fill="#F5F6F8" stroke="#D5D9DF" stroke-width="1"/><rect x="84.0" y="38.0" width="30.0" height="3.0" rx="1.5" fill="#1B1F24"/><rect x="84.0" y="46.0" width="40.0" height="12.0" rx="1.5" fill="#C9CED6"/><rect x="138" y="34" width="50" height="28" rx="2" fill="#F5F6F8" stroke="#D5D9DF" stroke-width="1"/><rect x="142.0" y="38.0" width="30.0" height="3.0" rx="1.5" fill="#1B1F24"/><rect x="142.0" y="46.0" width="40.0" height="12.0" rx="1.5" fill="#C9CED6"/><rect x="196" y="34" width="50" height="28" rx="2" fill="#F5F6F8" stroke="#D5D9DF" stroke-width="1"/><rect x="200.0" y="38.0" width="30.0" height="3.0" rx="1.5" fill="#1B1F24"/><rect x="200.0" y="46.0" width="40.0" height="12.0" rx="1.5" fill="#C9CED6"/><rect x="254" y="34" width="50" height="28" rx="2" fill="#F5F6F8" stroke="#D5D9DF" stroke-width="1"/><rect x="258.0" y="38.0" width="30.0" height="3.0" rx="1.5" fill="#1B1F24"/><rect x="258.0" y="46.0" width="40.0" height="12.0" rx="1.5" fill="#C9CED6"/><rect x="22" y="92" width="50" height="28" rx="2" fill="#F5F6F8" stroke="#D5D9DF" stroke-width="1"/><rect x="26.0" y="96.0" width="30.0" height="3.0" rx="1.5" fill="#1B1F24"/><rect x="26.0" y="104.0" width="40.0" height="12.0" rx="1.5" fill="#C9CED6"/><rect x="80" y="92" width="50" height="28" rx="2" fill="#F5F6F8" stroke="#D5D9DF" stroke-width="1"/><rect x="84.0" y="96.0" width="30.0" height="3.0" rx="1.5" fill="#1B1F24"/><rect x="84.0" y="104.0" width="40.0" height="12.0" rx="1.5" fill="#C9CED6"/><rect x="138" y="92" width="50" height="28" rx="2" fill="#F5F6F8" stroke="#D5D9DF" stroke-width="1"/><rect x="142.0" y="96.0" width="30.0" height="3.0" rx="1.5" fill="#1B1F24"/><rect x="142.0" y="104.0" width="40.0" height="12.0" rx="1.5" fill="#C9CED6"/><rect x="196" y="92" width="50" height="28" rx="2" fill="#F5F6F8" stroke="#D5D9DF" stroke-width="1"/><rect x="200.0" y="96.0" width="30.0" height="3.0" rx="1.5" fill="#1B1F24"/><rect x="200.0" y="104.0" width="40.0" height="12.0" rx="1.5" fill="#C9CED6"/><circle cx="262" cy="106" r="22" fill="#1F9D6B"/><path d="M251 106 l8 8 l14 -16" stroke="#fff" stroke-width="4" fill="none"/></svg><figcaption><b>รอบ 3 ตรวจ</b><span>ตรวจกับ Checklist แล้วแก้ทีละจุด</span></figcaption></figure></div>
<!-- /fig -->

| รอบ | สั่งอะไร | ตรวจอะไรก่อนไปรอบถัดไป |
| --- | --- | --- |
| **1 โครง + 3 หน้า** | ไฟล์ทั้งโครง พร้อมปก หน้า 1 และหน้า 2 | สี ฟอนต์ ขอบ ตรงกับ Spec · ย่อขยายได้ · ปุ่มทำงาน |
| **2 หน้าที่เหลือ** | หน้า 3–8 ใช้ CSS เดิม | หัวสไลด์ไม่เกิน 2 บรรทัด · ตัวเลขตรงกับ Visual Plan |
| **3 ตรวจ** | ให้ Claude ตรวจกับ Checklist แล้วแก้เฉพาะจุด | ตรวจด้วยตาตัวเองซ้ำทุกข้อ |

ทำไมไม่สั่งรวดเดียว: ถ้ารอบแรกสีหรือขอบผิด แล้วเราสั่งทั้ง 8 หน้าไปแล้ว ต้องแก้ 8 จุด แต่ถ้าแก้ตั้งแต่ 3 หน้าแรก หน้าที่เหลือจะใช้ค่าที่ถูกตั้งแต่ต้น

---

### 💬 Prompt สำเร็จรูป

#### Template 1: รอบ 1 โครง + 3 หน้า

```prompt claude
ช่วยสร้าง presentation เป็นไฟล์ HTML ไฟล์เดียว ตามสเปกนี้

[วาง Design Spec]

[วาง Visual Plan ทั้งตาราง]

รอบนี้ทำแค่ปก หน้า 1 และหน้า 2 ก่อน

ข้อกำหนดของไฟล์:
1) ออกแบบบนเวที 1920×1080 px แล้วย่อขยายทั้งเวทีให้พอดีจอ จัดกลาง ช่องที่เหลือสีมืด
   ห้ามให้แต่ละชิ้นปรับขนาดเอง
2) หนึ่งหน้าคือหนึ่ง <section> ทุกหน้ามี คำถาม หัวสไลด์ เนื้อหา ที่มา เลขหน้า ตามตำแหน่งใน Spec
3) ปุ่ม: ลูกศรซ้ายขวา Space PageUp PageDown Home End เปลี่ยนหน้า · F เต็มจอ
   · #เลขหน้า ท้ายลิงก์เปิดหน้านั้น · ปัดจอบนมือถือ · สั่งพิมพ์ได้หน้าละแผ่น
4) สีและขนาดตัวอักษรเป็นตัวแปร CSS ใน :root ทั้งหมด
5) หัวสไลด์ภาษาไทย ตัดบรรทัดเองด้วย <br> ตามที่เขียนไว้ใน Visual Plan ห้ามปล่อยให้เบราว์เซอร์ตัด
6) กราฟเขียนด้วย SVG หรือ HTML ในไฟล์ ไม่ใช้ไลบรารีภายนอก
7) ใช้ตัวเลขจาก Visual Plan เท่านั้น ถ้าตัวเลขไม่พอสร้างกราฟ ให้ถามก่อน ห้ามสร้างตัวเลขเอง
ใส่คำอธิบายภาษาไทยสั้นๆ ในโค้ดแต่ละส่วน
```

#### Template 2: รอบ 2 หน้าที่เหลือ

```prompt claude
หน้า 1–2 ใช้ได้แล้ว ทำหน้า [3–8] ต่อในไฟล์เดิม
- ใช้ class และตัวแปร CSS ที่มีอยู่ ถ้าต้องเพิ่ม class ใหม่ ให้บอกว่าเพิ่มอะไร
- Layout และกราฟตาม Visual Plan
- อย่าแก้ส่วนที่ทำเสร็จแล้ว
ส่งไฟล์ทั้งไฟล์กลับมา
```

#### Template 3: รอบ 3 ตรวจกับ Checklist

```prompt claude
ช่วยตรวจไฟล์ deck นี้ทีละข้อ ตอบเป็นตาราง ข้อ / ผ่านหรือไม่ / หน้าที่มีปัญหา / วิธีแก้

1) ทุกชิ้นอยู่ในกรอบขอบ 120 / 96 px
2) หัวสไลด์ไม่เกิน 2 บรรทัด และไม่ตัดกลางคำ
3) ตัวเลขทุกตัวตรงกับ Visual Plan ที่แนบ [วาง Visual Plan]
4) ทุกหน้าที่มีตัวเลขมีบรรทัดที่มา
5) สีเน้นไม่เกิน 2 จุดต่อหน้า
6) ปุ่มเปลี่ยนหน้าทุกปุ่มทำงาน และเลขหน้าตรง
7) สั่งพิมพ์ได้หน้าละแผ่น ไม่มีปุ่มควบคุมติดไป
8) ไม่มีการโหลดไฟล์หรือ script จากภายนอก นอกจากฟอนต์

ยังไม่ต้องแก้ไฟล์ รอฉันเลือกข้อที่จะแก้ก่อน
```

---

### 💼 ทำไมเรื่องนี้สำคัญในงาน

deck ที่ส่งเป็นไฟล์ HTML เปิดได้ทั้งบนโน้ตบุ๊ก จอห้องประชุม และมือถือ โดยหน้าตาไม่เพี้ยน ผู้บริหารที่เปิดดูบนมือถือระหว่างเดินทางจะเห็นหน้าเดียวกับที่เราฉายในห้อง

อีกเรื่องคือความเร็วในการแก้ ก่อนประชุมมักมีคนขอเปลี่ยนตัวเลขหรือหัวสไลด์ ไฟล์ที่ใช้ตัวแปร CSS ชุดเดียวและโครงเดียวกันทุกหน้า แก้จุดเดียวแล้วทั้ง deck เปลี่ยนตาม

---

### 🛠️ Workshop 1 — เคส DRIVANA: "สร้าง deck งบการตลาด 3 หน้าแรก"

**ใช้:** Design Spec สัปดาห์ที่ 2 · Visual Plan สัปดาห์ที่ 3 · ไฟล์ตัวอย่าง `drivana-deck.html` ไว้เทียบตอนจบ

**ขั้นตอน:**

1.  **เตรียมของ** รวม Design Spec และ Visual Plan ของ DRIVANA ไว้ในไฟล์ข้อความไฟล์เดียว เติมหัวสไลด์ที่ตัดบรรทัดไว้แล้วด้วยเครื่องหมาย `/` เช่น `ขายได้ 2,320 คัน เพิ่ม 11.5% / และยอดที่เพิ่ม 240 คันมาจาก EV ทั้งหมด`
2.  **รอบ 1** ใช้ Template 1 ใน Claude
3.  **เปิดไฟล์** ที่ได้ในเบราว์เซอร์ บันทึกเป็นไฟล์ `.html` ก่อน แล้วดับเบิลคลิก
4.  **ตรวจรอบ 1** ด้วยตาตัวเอง 5 ข้อ: สีตรง Spec · ขอบตรง · ย่อขยายได้ · ปุ่มทำงาน · หัวสไลด์ 2 บรรทัด
5.  **แก้ทีละจุด** ถ้ามีข้อไม่ผ่าน บอก Claude ทีละเรื่องพร้อมหน้าที่ผิด
6.  **รอบ 2** ใช้ Template 2 ทำหน้า 3–4 (หน้า 5–8 ทำใน Workshop B)
7.  **เทียบกับไฟล์ตัวอย่าง** หน้าที่ทำได้ควรมีตำแหน่งและตัวเลขใกล้เคียงกัน หน้าตาไม่ต้องเหมือนทุกจุด

**เฉลย** (ลองทำเองให้เสร็จก่อนอ่าน)

ปัญหาที่เจอบ่อยในรอบ 1 และประโยคที่ใช้สั่งแก้

| ปัญหา | ประโยคสั่งแก้ที่ได้ผล |
| --- | --- |
| หัวสไลด์ตกเป็น 3 บรรทัด | "หน้า 2 หัวสไลด์ต้องตัดบรรทัดหลังคำว่า 11.5% เท่านั้น ใช้ `<br>` และห้ามให้เบราว์เซอร์ตัดเอง" |
| ทั้งหน้าย่อแต่ตัวอักษรไม่ย่อ | "ตัวอักษรใช้หน่วย px บนเวที 1920×1080 ห้ามใช้ vw หรือ rem ที่อิงหน้าจอ" |
| แท่ง EV ไม่ใช่สีเน้น | "หน้า 2 แท่ง EV เท่านั้นที่ใช้ `--accent` แท่งอื่นใช้ `--data`" |
| Claude เติมกราฟวงกลมให้หน้า 1 | "หน้า 1 เป็น Layout สิ่งที่ขอ มีแค่กล่อง 3 กล่อง ไม่มีกราฟ" |
| ที่มาหายไป | "ทุกหน้าที่มีตัวเลขต้องมีบรรทัดที่มาตาม Visual Plan มุมซ้ายล่าง 20 px" |

**สิ่งที่ควรสังเกต:**

- ประโยคสั่งแก้ที่ได้ผลจะบอก **หน้าไหน ชิ้นไหน ค่าที่ถูกคืออะไร** ถ้าสั่งแค่ "หัวสไลด์ยาวไป" Claude อาจไปลดขนาดตัวอักษร ซึ่งผิด Spec
- ไฟล์ตัวอย่างมีปก 1 หน้าก่อนหน้า 1 ปกไม่มีเลขหน้า และไม่นับเป็นหนึ่งใน 8 หน้า

---

### 🛠️ Workshop 2 — โจทย์ของคุณ: "deck ของคุณ 3 หน้าแรก"

**โจทย์:** สร้าง deck HTML จาก Design Spec และ Visual Plan ของคุณ ทำปก หน้า 1 และหน้า 2

**ขั้นตอน:**

1.  **ตรวจข้อมูลก่อนส่ง** ถ้า Visual Plan มีตัวเลขภายในบริษัท ให้เปลี่ยนเป็นตัวเลขสมมติก่อนส่งให้ Claude หรือใช้บัญชีที่บริษัทอนุญาตเท่านั้น
2.  **รอบ 1** ใช้ Template 1
3.  **ตรวจด้วยตา** 5 ข้อเดียวกับ Workshop 1
4.  **เปิดบน 3 จอ** โน้ตบุ๊ก มือถือแนวนอน และจอใหญ่ถ้ามี จดว่าจอไหนมีปัญหาอะไร
5.  **เก็บไฟล์** ไว้ใช้ต่อในสัปดาห์ที่ 5 ตั้งชื่อไฟล์ให้มีวันที่ เช่น `deck-งบการตลาด-v1-2026-01-15.html`

---

### ✅ Acceptance Criteria

| เกณฑ์ | ผ่าน ✅ | ไม่ผ่าน ❌ |
| --- | --- | --- |
| Quick Win | อธิบายได้ว่าทำไมทั้งหน้าย่อพร้อมกันดีกว่าให้แต่ละชิ้นปรับเอง | บอกแค่ว่า "ย่อขยายได้" |
| ไฟล์เดียว | ดับเบิลคลิกเปิดได้ ไม่มีไฟล์อื่นต้องแนบ | ต้องมีโฟลเดอร์รูปหรือไฟล์ CSS แยก |
| ย่อขยาย | ทั้งเวทีย่อขยาย ตัวอักษรไม่ตกบรรทัดใหม่เมื่อเปลี่ยนจอ | หัวสไลด์ตกบรรทัดต่างกันในแต่ละจอ |
| ตรงกับ Spec | สี ฟอนต์ ขอบ ตรงกับ Design Spec | Claude เลือกสีเอง |
| ตัวเลข | ตรงกับ Visual Plan ทุกตัว มีที่มาทุกหน้า | มีตัวเลขที่ไม่อยู่ใน Visual Plan |
| โจทย์ของคุณ | ปก หน้า 1–2 เปิดได้ 3 จอ และจดปัญหาของแต่ละจอ | เปิดดูจอเดียว |

---

### 🚨 Common Errors

| ปัญหาที่เจอบ่อย | สาเหตุ | วิธีแก้ทันที |
| --- | --- | --- |
| Claude ส่งโค้ดมาแค่บางส่วน | ไฟล์ยาว หรือสั่งแก้เฉพาะจุด | สั่ง "ส่งไฟล์ทั้งไฟล์กลับมา" หรือขอเป็นไฟล์แนบ |
| เปิดไฟล์แล้วเห็นแต่โค้ด | บันทึกเป็น `.txt` | บันทึกใหม่ให้นามสกุลเป็น `.html` |
| หน้าจอขาวทั้งหน้า | Script มีข้อผิดพลาด | กด F12 เปิด Console คัดลอกข้อความสีแดงส่งให้ Claude |
| กดลูกศรแล้วหน้าไม่เปลี่ยน | คลิกอยู่ในกล่องข้อความหรือ iframe | คลิกที่หน้า deck หนึ่งครั้ง แล้วกดใหม่ |
| ตัวอักษรไทยเพี้ยน สระลอย | ไม่ได้ใส่ `<meta charset="utf-8">` | สั่ง Claude เพิ่มบรรทัดนี้ใน `<head>` |
| พิมพ์ออกมาแล้วหน้าเดียว | ไม่มี CSS สำหรับพิมพ์ | สั่ง "ทำ @media print ให้พิมพ์หน้าละแผ่น แนวนอน" |

---

### 📖 Further Reading

- [MDN — CSS transform: scale()](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Values/transform-function/scale) — คำอธิบายคำสั่งย่อขยายที่ใช้กับเวที
- [Google Fonts — Sarabun](https://fonts.google.com/specimen/Sarabun) — ฟอนต์ไทยที่ใช้ในคอร์สนี้
