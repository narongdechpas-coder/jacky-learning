---
title: "เลือก Visual ให้ตรงกับสาร และใส่ที่มาทุกหน้า"
hours: 3
examples:
  - file: "drivana-chart-makeover.html"
    label: "กราฟก่อนและหลังปรับของ DRIVANA กดปุ่มสลับดูทีละขั้น"
---

## 📅 สัปดาห์ที่ 3 — เลือก Visual ให้ตรงกับสาร และใส่ที่มาทุกหน้า

### ⏱️ เวลาโดยประมาณ

ศึกษา 45 นาที + Workshop 1 (เคส DRIVANA) 1 ชม. 15 นาที + Workshop 2 (โจทย์ของคุณ) 1 ชม. = รวม 3 ชม.

---

### 🎯 สิ่งที่ทำได้เมื่อจบสัปดาห์นี้

- เลือก **ชนิดกราฟจากสิ่งที่หัวสไลด์พูด** ไม่ใช่จากหน้าตาของข้อมูล
- ปรับกราฟที่อ่านยากให้ **อ่านจบใน 5 วินาที** ด้วยขั้นตอนเดียวกันทุกครั้ง
- เขียน **บรรทัดที่มา** ทุกหน้าในรูปแบบเดียวกัน และแยกข้อมูลจริง ประมาณการ และข้อมูลสมมติให้ผู้ฟังเห็น
- ทำ **Visual Plan** ของทั้ง deck ที่พร้อมส่งให้ Claude สร้างเป็น HTML ในสัปดาห์ที่ 4

---

### 😊 Jacky ขออธิบายเพิ่มเติมว่า

เวลาได้ข้อมูลมา หลายคนเปิด Excel แล้วกดสร้างกราฟแบบที่โปรแกรมแนะนำ ได้กราฟวงกลมสีรุ้งพร้อม legend ด้านข้าง ข้อมูลถูกทุกตัว แต่ผู้บริหารต้องใช้เวลาหาเองว่าเราอยากให้ดูอะไร

ลำดับที่ถูกคือกลับกัน เริ่มจากหัวสไลด์ก่อน ถามว่าหัวสไลด์นี้พูดเรื่องอะไร เปลี่ยนแปลง สัดส่วน อันดับ หรือขั้นตอน แล้วค่อยเลือกกราฟที่โชว์เรื่องนั้นได้ชัดที่สุด จากนั้นใช้สีเน้นชี้ไปที่จุดที่หัวสไลด์พูดถึง

อีกเรื่องที่ทำให้ deck น่าเชื่อถือคือ **บรรทัดที่มา** ผู้บริหารที่เห็นตัวเลขแปลกตามักถามว่า "เลขนี้มาจากไหน" ถ้าคำตอบอยู่ที่มุมล่างของทุกหน้าแล้ว เราจะได้คุยเรื่องการตัดสินใจแทนการเถียงเรื่องตัวเลข

---

### ⚡ Quick Win (ทดสอบก่อนเริ่ม 5 นาที)

เปิดไฟล์ตัวอย่าง `drivana-chart-makeover.html` ด้านบน ดูหน้า "ก่อนปรับ" 5 วินาที แล้วปิดตา

```
ตอบ 2 ข้อ:
1) กราฟนี้อยากให้เราสรุปว่าอะไร
2) segment ไหนที่มีปัญหา
```

แล้วกดปุ่มไปจนถึง "หลังปรับ" ดู 5 วินาที แล้วตอบ 2 ข้อเดิมอีกครั้ง

→ ถ้ารอบแรกตอบไม่ได้หรือต้องเดา แต่รอบหลังตอบได้ทันทีว่า **"EV ใช้งบมากที่สุด แต่ได้กำไรต่องบน้อยที่สุด"** นับว่าผ่าน Quick Win แล้ว 🎉 ข้อมูลชุดเดียวกัน ต่างกันแค่ชนิดกราฟ การเรียง และสีเน้น

---

### 📖 เนื้อหาหลัก: เลือกกราฟจากหัวสไลด์

#### 1. หัวสไลด์พูดเรื่องอะไร ใช้ Visual แบบไหน

| หัวสไลด์พูดเรื่อง | ตัวอย่างหัวสไลด์ | Visual ที่เหมาะ | หลีกเลี่ยง |
| --- | --- | --- | --- |
| **เปลี่ยนแปลง** | ยอดที่เพิ่ม 240 คันมาจาก EV ทั้งหมด | แท่งบวกลบ หรือ Waterfall | กราฟเส้นที่มีแค่ 2 จุด |
| **แนวโน้ม** | ยอดจอง EV ลดลง 3 เดือนติด | กราฟเส้น | แท่งเรียงยาว 24 แท่ง |
| **สัดส่วน** | ลูกค้าครอบครัวทำกำไรเกือบครึ่ง | แท่งแนวนอนเรียงลำดับ หรือแท่งซ้อน 100% | กราฟวงกลมที่มีเกิน 3 ส่วน |
| **อันดับ / เทียบ** | EV ได้กำไรต่องบน้อยที่สุด | แท่งแนวนอนเรียงจากมากไปน้อย | เรียงตามตัวอักษร |
| **ช่องทางที่หลุด** | ลูกค้า EV หลุดมากที่สุดหลังทดลองขับ | Funnel หรือแท่งแสดงอัตราแปลงแต่ละขั้น | ตารางตัวเลขล้วน |
| **ความสัมพันธ์** | สาขาที่งบสูงไม่ได้ขายได้มากกว่า | Scatter | แท่งคู่ |
| **ตัวเลขเดียว** | กำไรขั้นต้นเพิ่ม 1.98 ล้าน | ตัวเลขใหญ่ + ตารางเล็ก | กราฟที่มีแท่งเดียว |
| **ขั้นตอน / เวลา** | เริ่มไตรมาส 1 แล้วทบทวนเดือนเมษายน | Timeline กล่องเรียงกัน | ข้อความเป็นย่อหน้า |

<!-- fig:w3-visuals -->
<div class="fig-row fig-row--4"><figure class="fig"><svg viewBox="0 0 320 180" role="img" aria-label="change" xmlns="http://www.w3.org/2000/svg"><title>change</title><rect x="0.5" y="0.5" width="319" height="179" rx="6" fill="#FFFFFF" stroke="#D5D9DF"/><line x1="30" y1="100" x2="290" y2="100" stroke="#1B1F24" stroke-width="1.5"/><rect x="45.0" y="100.0" width="40.0" height="30.0" rx="1.5" fill="#C9CED6"/><rect x="107.0" y="80.0" width="40.0" height="20.0" rx="1.5" fill="#C9CED6"/><rect x="169.0" y="20.0" width="40.0" height="80.0" rx="1.5" fill="#E8622C"/><rect x="231.0" y="90.0" width="40.0" height="10.0" rx="1.5" fill="#C9CED6"/></svg><figcaption><b>เปลี่ยนแปลง</b><span>แท่งบวกลบ หรือ Waterfall</span></figcaption></figure><figure class="fig"><svg viewBox="0 0 320 180" role="img" aria-label="trend" xmlns="http://www.w3.org/2000/svg"><title>trend</title><rect x="0.5" y="0.5" width="319" height="179" rx="6" fill="#FFFFFF" stroke="#D5D9DF"/><polyline points="40,60 90,70 140,66 190,95 240,112 285,128" fill="none" stroke="#E8622C" stroke-width="3"/><line x1="30" y1="140" x2="290" y2="140" stroke="#D5D9DF"/></svg><figcaption><b>แนวโน้ม</b><span>กราฟเส้น</span></figcaption></figure><figure class="fig"><svg viewBox="0 0 320 180" role="img" aria-label="share" xmlns="http://www.w3.org/2000/svg"><title>share</title><rect x="0.5" y="0.5" width="319" height="179" rx="6" fill="#FFFFFF" stroke="#D5D9DF"/><rect x="60.0" y="30.0" width="215.6" height="18.0" rx="1.5" fill="#E8622C"/><rect x="20.0" y="36.0" width="30.0" height="6.0" rx="1.5" fill="#5F6773"/><rect x="60.0" y="60.0" width="136.4" height="18.0" rx="1.5" fill="#C9CED6"/><rect x="20.0" y="66.0" width="30.0" height="6.0" rx="1.5" fill="#5F6773"/><rect x="60.0" y="90.0" width="88.0" height="18.0" rx="1.5" fill="#C9CED6"/><rect x="20.0" y="96.0" width="30.0" height="6.0" rx="1.5" fill="#5F6773"/><rect x="60.0" y="120.0" width="66.0" height="18.0" rx="1.5" fill="#C9CED6"/><rect x="20.0" y="126.0" width="30.0" height="6.0" rx="1.5" fill="#5F6773"/></svg><figcaption><b>สัดส่วน</b><span>แท่งแนวนอนเรียงลำดับ</span></figcaption></figure><figure class="fig"><svg viewBox="0 0 320 180" role="img" aria-label="rank" xmlns="http://www.w3.org/2000/svg"><title>rank</title><rect x="0.5" y="0.5" width="319" height="179" rx="6" fill="#FFFFFF" stroke="#D5D9DF"/><rect x="60.0" y="30.0" width="209.0" height="18.0" rx="1.5" fill="#C9CED6"/><rect x="20.0" y="36.0" width="30.0" height="6.0" rx="1.5" fill="#5F6773"/><rect x="60.0" y="60.0" width="132.0" height="18.0" rx="1.5" fill="#C9CED6"/><rect x="20.0" y="66.0" width="30.0" height="6.0" rx="1.5" fill="#5F6773"/><rect x="60.0" y="90.0" width="59.4" height="18.0" rx="1.5" fill="#C9CED6"/><rect x="20.0" y="96.0" width="30.0" height="6.0" rx="1.5" fill="#5F6773"/><rect x="60.0" y="120.0" width="35.2" height="18.0" rx="1.5" fill="#E8622C"/><rect x="20.0" y="126.0" width="30.0" height="6.0" rx="1.5" fill="#5F6773"/></svg><figcaption><b>อันดับ / เทียบ</b><span>แท่งแนวนอน มากไปน้อย</span></figcaption></figure><figure class="fig"><svg viewBox="0 0 320 180" role="img" aria-label="funnel" xmlns="http://www.w3.org/2000/svg"><title>funnel</title><rect x="0.5" y="0.5" width="319" height="179" rx="6" fill="#FFFFFF" stroke="#D5D9DF"/><rect x="30.0" y="28.0" width="260.0" height="24.0" rx="1.5" fill="#C9CED6"/><rect x="108.0" y="62.0" width="104.0" height="24.0" rx="1.5" fill="#C9CED6"/><rect x="144.4" y="96.0" width="31.2" height="24.0" rx="1.5" fill="#E8622C"/><rect x="147.0" y="130.0" width="26.0" height="24.0" rx="1.5" fill="#C9CED6"/></svg><figcaption><b>ช่องทางที่หลุด</b><span>Funnel หรืออัตราแปลงแต่ละขั้น</span></figcaption></figure><figure class="fig"><svg viewBox="0 0 320 180" role="img" aria-label="scatter" xmlns="http://www.w3.org/2000/svg"><title>scatter</title><rect x="0.5" y="0.5" width="319" height="179" rx="6" fill="#FFFFFF" stroke="#D5D9DF"/><circle cx="97" cy="90" r="5" fill="#C9CED6"/><circle cx="129" cy="96" r="5" fill="#C9CED6"/><circle cx="190" cy="37" r="5" fill="#C9CED6"/><circle cx="43" cy="122" r="5" fill="#C9CED6"/><circle cx="102" cy="56" r="5" fill="#C9CED6"/><circle cx="279" cy="82" r="5" fill="#C9CED6"/><circle cx="241" cy="82" r="5" fill="#C9CED6"/><circle cx="193" cy="47" r="5" fill="#C9CED6"/><circle cx="192" cy="125" r="5" fill="#C9CED6"/><circle cx="166" cy="112" r="5" fill="#C9CED6"/><circle cx="201" cy="37" r="5" fill="#C9CED6"/><circle cx="222" cy="95" r="5" fill="#C9CED6"/><circle cx="112" cy="33" r="5" fill="#C9CED6"/><circle cx="248" cy="82" r="5" fill="#C9CED6"/><circle cx="213" cy="127" r="5" fill="#C9CED6"/><circle cx="211" cy="131" r="5" fill="#C9CED6"/><circle cx="135" cy="118" r="5" fill="#C9CED6"/><circle cx="147" cy="133" r="5" fill="#C9CED6"/><circle cx="251" cy="41" r="5" fill="#C9CED6"/><circle cx="73" cy="54" r="5" fill="#C9CED6"/><circle cx="272" cy="78" r="5" fill="#C9CED6"/><circle cx="190" cy="63" r="5" fill="#C9CED6"/><circle cx="250" cy="130" r="6" fill="#E8622C"/><line x1="30" y1="150" x2="290" y2="150" stroke="#D5D9DF"/><line x1="30" y1="20" x2="30" y2="150" stroke="#D5D9DF"/></svg><figcaption><b>ความสัมพันธ์</b><span>Scatter</span></figcaption></figure><figure class="fig"><svg viewBox="0 0 320 180" role="img" aria-label="number" xmlns="http://www.w3.org/2000/svg"><title>number</title><rect x="0.5" y="0.5" width="319" height="179" rx="6" fill="#FFFFFF" stroke="#D5D9DF"/><text x="160.0" y="108.0" font-size="64" fill="#E8622C" font-weight="700" text-anchor="middle">+1.98</text><rect x="100.0" y="124.0" width="120.0" height="6.0" rx="1.5" fill="#C9CED6"/></svg><figcaption><b>ตัวเลขเดียว</b><span>ตัวเลขใหญ่ + ตารางเล็ก</span></figcaption></figure><figure class="fig"><svg viewBox="0 0 320 180" role="img" aria-label="steps" xmlns="http://www.w3.org/2000/svg"><title>steps</title><rect x="0.5" y="0.5" width="319" height="179" rx="6" fill="#FFFFFF" stroke="#D5D9DF"/><rect x="20" y="60" width="62" height="60" rx="6" fill="#F5F6F8" stroke="#E8622C" stroke-width="2"/><rect x="28.0" y="72.0" width="30.0" height="5.0" rx="1.5" fill="#E8622C"/><rect x="28.0" y="86.0" width="44.0" height="6.0" rx="1.5" fill="#1B1F24"/><path d="M84 90 l6 0" stroke="#5F6773" stroke-width="2"/><rect x="92" y="60" width="62" height="60" rx="6" fill="#F5F6F8" stroke="#D5D9DF" stroke-width="1"/><rect x="100.0" y="72.0" width="30.0" height="5.0" rx="1.5" fill="#5F6773"/><rect x="100.0" y="86.0" width="44.0" height="6.0" rx="1.5" fill="#1B1F24"/><path d="M156 90 l6 0" stroke="#5F6773" stroke-width="2"/><rect x="164" y="60" width="62" height="60" rx="6" fill="#F5F6F8" stroke="#D5D9DF" stroke-width="1"/><rect x="172.0" y="72.0" width="30.0" height="5.0" rx="1.5" fill="#5F6773"/><rect x="172.0" y="86.0" width="44.0" height="6.0" rx="1.5" fill="#1B1F24"/><path d="M228 90 l6 0" stroke="#5F6773" stroke-width="2"/><rect x="236" y="60" width="62" height="60" rx="6" fill="#F5F6F8" stroke="#D5D9DF" stroke-width="1"/><rect x="244.0" y="72.0" width="30.0" height="5.0" rx="1.5" fill="#5F6773"/><rect x="244.0" y="86.0" width="44.0" height="6.0" rx="1.5" fill="#1B1F24"/></svg><figcaption><b>ขั้นตอน / เวลา</b><span>Timeline กล่องเรียงกัน</span></figcaption></figure></div>
<!-- /fig -->


> 💡 ถ้าเลือกไม่ได้ว่าหน้านี้ควรใช้กราฟอะไร มักแปลว่าหัวสไลด์ยังไม่ชัด ให้กลับไปแก้หัวสไลด์ก่อน

#### 2. ปรับกราฟ 6 ขั้น

ใช้ขั้นตอนเดียวกันกับกราฟทุกตัว ไฟล์ตัวอย่างทำให้ดูทีละขั้น

| ขั้น | ทำอะไร | ทำไม |
| --- | --- | --- |
| 1. เปลี่ยนชนิด | เลือกตามตารางข้อ 1 | ให้รูปทรงกราฟตรงกับเรื่องที่พูด |
| 2. เรียงลำดับ | เรียงจากมากไปน้อย หรือตามลำดับที่ใช้ทั้ง deck | ตาไม่ต้องกวาดหา |
| 3. ตัดสิ่งที่ไม่ช่วย | เส้น Grid เงา 3D กรอบ ทศนิยมเกินจำเป็น | ให้เหลือแต่ข้อมูล |
| 4. ใส่ป้ายที่ตัวข้อมูล | เขียนชื่อและตัวเลขติดแท่ง แทน legend | ไม่ต้องจับคู่สีกับ legend |
| 5. ใช้สีเน้น | สีเน้นเฉพาะแท่งที่หัวสไลด์พูดถึง ที่เหลือสีเทา | ชี้ให้ดูจุดเดียว |
| 6. เขียนหัวและที่มา | หัวสไลด์คือข้อสรุป บรรทัดล่างคือที่มา | ผู้ฟังรู้ว่าต้องสรุปอะไร และเชื่อได้แค่ไหน |

<!-- fig:w3-makeover -->
<div class="fig-row fig-row--3"><figure class="fig"><svg viewBox="0 0 320 180" role="img" aria-label="ก่อนปรับ" xmlns="http://www.w3.org/2000/svg"><title>ก่อนปรับ</title><rect x="0.5" y="0.5" width="319" height="179" rx="6" fill="#FFFFFF" stroke="#D5D9DF"/><path d="M90 92 L90.0 32.0 A60 60 0 0 1 147.1 110.5Z" fill="#4C78A8" stroke="#fff"/><path d="M90 92 L147.1 110.5 A60 60 0 0 1 90.0 152.0Z" fill="#F58518" stroke="#fff"/><path d="M90 92 L90.0 152.0 A60 60 0 0 1 54.7 43.5Z" fill="#54A24B" stroke="#fff"/><path d="M90 92 L54.7 43.5 A60 60 0 0 1 90.0 32.0Z" fill="#B279A2" stroke="#fff"/><rect x="180.0" y="50.0" width="10.0" height="10.0" rx="1.5" fill="#4C78A8"/><rect x="196.0" y="52.0" width="70.0" height="6.0" rx="1.5" fill="#C9CED6"/><rect x="180.0" y="72.0" width="10.0" height="10.0" rx="1.5" fill="#F58518"/><rect x="196.0" y="74.0" width="70.0" height="6.0" rx="1.5" fill="#C9CED6"/><rect x="180.0" y="94.0" width="10.0" height="10.0" rx="1.5" fill="#54A24B"/><rect x="196.0" y="96.0" width="70.0" height="6.0" rx="1.5" fill="#C9CED6"/><rect x="180.0" y="116.0" width="10.0" height="10.0" rx="1.5" fill="#B279A2"/><rect x="196.0" y="118.0" width="70.0" height="6.0" rx="1.5" fill="#C9CED6"/></svg><figcaption><b>ก่อนปรับ</b><span>วงกลมสีรุ้ง + legend</span></figcaption></figure><figure class="fig"><svg viewBox="0 0 320 180" role="img" aria-label="ขั้น 1" xmlns="http://www.w3.org/2000/svg"><title>ขั้น 1</title><rect x="0.5" y="0.5" width="319" height="179" rx="6" fill="#FFFFFF" stroke="#D5D9DF"/><line x1="80" y1="24" x2="80" y2="150" stroke="#E4E7EC"/><line x1="110" y1="24" x2="110" y2="150" stroke="#E4E7EC"/><line x1="140" y1="24" x2="140" y2="150" stroke="#E4E7EC"/><line x1="170" y1="24" x2="170" y2="150" stroke="#E4E7EC"/><line x1="200" y1="24" x2="200" y2="150" stroke="#E4E7EC"/><line x1="230" y1="24" x2="230" y2="150" stroke="#E4E7EC"/><line x1="260" y1="24" x2="260" y2="150" stroke="#E4E7EC"/><line x1="290" y1="24" x2="290" y2="150" stroke="#E4E7EC"/><rect x="80.0" y="30.0" width="44.2" height="22.0" rx="1.5" fill="#4C78A8"/><text x="74.0" y="45.0" font-size="14" fill="#1B1F24" font-weight="400" text-anchor="end">รถคันแรก</text><rect x="80.0" y="60.0" width="165.1" height="22.0" rx="1.5" fill="#F58518"/><text x="74.0" y="75.0" font-size="14" fill="#1B1F24" font-weight="400" text-anchor="end">ครอบครัว</text><rect x="80.0" y="90.0" width="26.0" height="22.0" rx="1.5" fill="#54A24B"/><text x="74.0" y="105.0" font-size="14" fill="#1B1F24" font-weight="400" text-anchor="end">EV</text><rect x="80.0" y="120.0" width="104.0" height="22.0" rx="1.5" fill="#B279A2"/><text x="74.0" y="135.0" font-size="14" fill="#1B1F24" font-weight="400" text-anchor="end">องค์กร</text></svg><figcaption><b>ขั้น 1 เปลี่ยนชนิด</b><span>แท่งแนวนอน</span></figcaption></figure><figure class="fig"><svg viewBox="0 0 320 180" role="img" aria-label="ขั้น 2" xmlns="http://www.w3.org/2000/svg"><title>ขั้น 2</title><rect x="0.5" y="0.5" width="319" height="179" rx="6" fill="#FFFFFF" stroke="#D5D9DF"/><line x1="80" y1="24" x2="80" y2="150" stroke="#E4E7EC"/><line x1="110" y1="24" x2="110" y2="150" stroke="#E4E7EC"/><line x1="140" y1="24" x2="140" y2="150" stroke="#E4E7EC"/><line x1="170" y1="24" x2="170" y2="150" stroke="#E4E7EC"/><line x1="200" y1="24" x2="200" y2="150" stroke="#E4E7EC"/><line x1="230" y1="24" x2="230" y2="150" stroke="#E4E7EC"/><line x1="260" y1="24" x2="260" y2="150" stroke="#E4E7EC"/><line x1="290" y1="24" x2="290" y2="150" stroke="#E4E7EC"/><rect x="80.0" y="30.0" width="165.1" height="22.0" rx="1.5" fill="#F58518"/><text x="74.0" y="45.0" font-size="14" fill="#1B1F24" font-weight="400" text-anchor="end">ครอบครัว</text><rect x="80.0" y="60.0" width="104.0" height="22.0" rx="1.5" fill="#B279A2"/><text x="74.0" y="75.0" font-size="14" fill="#1B1F24" font-weight="400" text-anchor="end">องค์กร</text><rect x="80.0" y="90.0" width="44.2" height="22.0" rx="1.5" fill="#4C78A8"/><text x="74.0" y="105.0" font-size="14" fill="#1B1F24" font-weight="400" text-anchor="end">รถคันแรก</text><rect x="80.0" y="120.0" width="26.0" height="22.0" rx="1.5" fill="#54A24B"/><text x="74.0" y="135.0" font-size="14" fill="#1B1F24" font-weight="400" text-anchor="end">EV</text></svg><figcaption><b>ขั้น 2 เรียงลำดับ</b><span>มากไปน้อย</span></figcaption></figure><figure class="fig"><svg viewBox="0 0 320 180" role="img" aria-label="ขั้น 3" xmlns="http://www.w3.org/2000/svg"><title>ขั้น 3</title><rect x="0.5" y="0.5" width="319" height="179" rx="6" fill="#FFFFFF" stroke="#D5D9DF"/><rect x="80.0" y="30.0" width="165.1" height="22.0" rx="1.5" fill="#F58518"/><text x="74.0" y="45.0" font-size="14" fill="#1B1F24" font-weight="400" text-anchor="end">ครอบครัว</text><rect x="80.0" y="60.0" width="104.0" height="22.0" rx="1.5" fill="#B279A2"/><text x="74.0" y="75.0" font-size="14" fill="#1B1F24" font-weight="400" text-anchor="end">องค์กร</text><rect x="80.0" y="90.0" width="44.2" height="22.0" rx="1.5" fill="#4C78A8"/><text x="74.0" y="105.0" font-size="14" fill="#1B1F24" font-weight="400" text-anchor="end">รถคันแรก</text><rect x="80.0" y="120.0" width="26.0" height="22.0" rx="1.5" fill="#54A24B"/><text x="74.0" y="135.0" font-size="14" fill="#1B1F24" font-weight="400" text-anchor="end">EV</text></svg><figcaption><b>ขั้น 3 ตัดสิ่งที่ไม่ช่วย</b><span>ไม่มีเส้น Grid</span></figcaption></figure><figure class="fig"><svg viewBox="0 0 320 180" role="img" aria-label="ขั้น 4" xmlns="http://www.w3.org/2000/svg"><title>ขั้น 4</title><rect x="0.5" y="0.5" width="319" height="179" rx="6" fill="#FFFFFF" stroke="#D5D9DF"/><rect x="80.0" y="30.0" width="165.1" height="22.0" rx="1.5" fill="#F58518"/><text x="74.0" y="45.0" font-size="14" fill="#1B1F24" font-weight="400" text-anchor="end">ครอบครัว</text><text x="249.1" y="45.0" font-size="14" fill="#1B1F24" font-weight="700" text-anchor="start">12.7 เท่า</text><rect x="80.0" y="60.0" width="104.0" height="22.0" rx="1.5" fill="#B279A2"/><text x="74.0" y="75.0" font-size="14" fill="#1B1F24" font-weight="400" text-anchor="end">องค์กร</text><text x="188.0" y="75.0" font-size="14" fill="#1B1F24" font-weight="700" text-anchor="start">8.0 เท่า</text><rect x="80.0" y="90.0" width="44.2" height="22.0" rx="1.5" fill="#4C78A8"/><text x="74.0" y="105.0" font-size="14" fill="#1B1F24" font-weight="400" text-anchor="end">รถคันแรก</text><text x="128.2" y="105.0" font-size="14" fill="#1B1F24" font-weight="700" text-anchor="start">3.4 เท่า</text><rect x="80.0" y="120.0" width="26.0" height="22.0" rx="1.5" fill="#54A24B"/><text x="74.0" y="135.0" font-size="14" fill="#1B1F24" font-weight="400" text-anchor="end">EV</text><text x="110.0" y="135.0" font-size="14" fill="#1B1F24" font-weight="700" text-anchor="start">2.0 เท่า</text></svg><figcaption><b>ขั้น 4 ป้ายที่ตัวข้อมูล</b><span>ไม่ต้องมี legend</span></figcaption></figure><figure class="fig"><svg viewBox="0 0 320 180" role="img" aria-label="ขั้น 6" xmlns="http://www.w3.org/2000/svg"><title>ขั้น 6</title><rect x="0.5" y="0.5" width="319" height="179" rx="6" fill="#FFFFFF" stroke="#D5D9DF"/><rect x="80.0" y="30.0" width="165.1" height="22.0" rx="1.5" fill="#C9CED6"/><text x="74.0" y="45.0" font-size="14" fill="#1B1F24" font-weight="400" text-anchor="end">ครอบครัว</text><text x="249.1" y="45.0" font-size="14" fill="#1B1F24" font-weight="700" text-anchor="start">12.7 เท่า</text><rect x="80.0" y="60.0" width="104.0" height="22.0" rx="1.5" fill="#C9CED6"/><text x="74.0" y="75.0" font-size="14" fill="#1B1F24" font-weight="400" text-anchor="end">องค์กร</text><text x="188.0" y="75.0" font-size="14" fill="#1B1F24" font-weight="700" text-anchor="start">8.0 เท่า</text><rect x="80.0" y="90.0" width="44.2" height="22.0" rx="1.5" fill="#C9CED6"/><text x="74.0" y="105.0" font-size="14" fill="#1B1F24" font-weight="400" text-anchor="end">รถคันแรก</text><text x="128.2" y="105.0" font-size="14" fill="#1B1F24" font-weight="700" text-anchor="start">3.4 เท่า</text><rect x="80.0" y="120.0" width="26.0" height="22.0" rx="1.5" fill="#E8622C"/><text x="74.0" y="135.0" font-size="14" fill="#E8622C" font-weight="400" text-anchor="end">EV</text><text x="110.0" y="135.0" font-size="14" fill="#E8622C" font-weight="700" text-anchor="start">2.0 เท่า</text><text x="20.0" y="168.0" font-size="11" fill="#5F6773" font-weight="400" text-anchor="start">ที่มา: ระบบขาย ปี 2025 (ข้อมูลสมมติ)</text></svg><figcaption><b>ขั้น 5–6 สีเน้น + ที่มา</b><span>เน้น EV แท่งเดียว</span></figcaption></figure></div>
<!-- /fig -->


**กติกาเพิ่มเติม**

| เรื่อง | กติกา |
| --- | --- |
| แกนของกราฟแท่ง | เริ่มที่ 0 เสมอ ไม่อย่างนั้นความต่างจะดูใหญ่เกินจริง |
| หน่วย | ใส่หน่วยในชื่อกราฟหรือป้าย เช่น "คัน" "ล้านบาท" "เท่า" |
| ทศนิยม | ใช้เท่าที่ต้องตัดสินใจ ส่วนใหญ่ 0–1 ตำแหน่ง |
| ลำดับ segment | ถ้าหลายหน้าแสดง segment เดียวกัน ใช้ลำดับเดียวกัน หรือเรียงตามค่าทุกหน้า เลือกอย่างใดอย่างหนึ่งแล้วใช้ทั้ง deck |
| สีของ segment | segment เดียวกันห้ามเปลี่ยนสีไปมาระหว่างหน้า |

#### 3. บรรทัดที่มา

ทุกหน้าที่มีตัวเลขต้องมีบรรทัดที่มา ใช้รูปแบบเดียวกันทั้ง deck

<!-- fig:w3-source -->
<div class="fig-row fig-row--1"><figure class="fig"><svg viewBox="0 0 640 120" role="img" aria-label="ส่วนประกอบบรรทัดที่มา" xmlns="http://www.w3.org/2000/svg"><title>ส่วนประกอบบรรทัดที่มา</title><rect x="0.5" y="0.5" width="639" height="119" rx="6" fill="#FFFFFF" stroke="#D5D9DF"/><rect x="24" y="30" width="44" height="32" rx="4" fill="#F5F6F8" stroke="#5F6773"/><text x="46.0" y="51.0" font-size="11" fill="#1B1F24" font-weight="600" text-anchor="middle">ที่มา:</text><path d="M46.0 64 v10" stroke="#5F6773"/><text x="46.0" y="90.0" font-size="10" fill="#5F6773" font-weight="400" text-anchor="middle">คำนำ</text><rect x="74" y="30" width="134" height="32" rx="4" fill="#F5F6F8" stroke="#E8622C"/><text x="141.0" y="51.0" font-size="11" fill="#E8622C" font-weight="600" text-anchor="middle">ระบบขาย DRIVANA</text><path d="M141.0 64 v10" stroke="#E8622C"/><text x="141.0" y="90.0" font-size="10" fill="#5F6773" font-weight="400" text-anchor="middle">ระบบ/หน่วยงาน</text><rect x="214" y="30" width="164" height="32" rx="4" fill="#F5F6F8" stroke="#1B1F24"/><text x="296.0" y="51.0" font-size="11" fill="#1B1F24" font-weight="600" text-anchor="middle">กำไรขั้นต้นต่อ segment</text><path d="M296.0 64 v10" stroke="#1B1F24"/><text x="296.0" y="90.0" font-size="10" fill="#5F6773" font-weight="400" text-anchor="middle">ชื่อข้อมูล</text><rect x="384" y="30" width="54" height="32" rx="4" fill="#F5F6F8" stroke="#E8622C"/><text x="411.0" y="51.0" font-size="11" fill="#E8622C" font-weight="600" text-anchor="middle">ปี 2025</text><path d="M411.0 64 v10" stroke="#E8622C"/><text x="411.0" y="90.0" font-size="10" fill="#5F6773" font-weight="400" text-anchor="middle">ปีของข้อมูล</text><rect x="444" y="30" width="124" height="32" rx="4" fill="#F5F6F8" stroke="#5F6773"/><text x="506.0" y="51.0" font-size="11" fill="#1B1F24" font-weight="600" text-anchor="middle">· (ข้อมูลสมมติ)</text><path d="M506.0 64 v10" stroke="#5F6773"/><text x="506.0" y="90.0" font-size="10" fill="#5F6773" font-weight="400" text-anchor="middle">หมายเหตุ</text></svg><figcaption><b>บรรทัดที่มา 5 ส่วน</b><span>ส่วนที่ลืมบ่อยที่สุดคือปีของข้อมูล</span></figcaption></figure></div>
<!-- /fig -->


```
ที่มา: [หน่วยงาน หรือระบบ] [ชื่อข้อมูล] ปี [ปีของข้อมูล] · [หมายเหตุถ้ามี]
```

| ชนิดตัวเลข | เขียนยังไง | ตัวอย่าง |
| --- | --- | --- |
| ข้อมูลจริงภายใน | ระบบหรือฝ่ายที่ให้ข้อมูล และปี | ที่มา: ระบบขาย ปี 2025 |
| ข้อมูลภายนอก | ชื่อหน่วยงาน ชื่อรายงาน และปีที่เผยแพร่ | ที่มา: [หน่วยงาน] [ชื่อรายงาน] (เผยแพร่ปี [ปี]) |
| ประมาณการ | เขียนคำว่า "ประมาณการ" และสมมติฐานหลัก | ประมาณการ: สมมติยอด EV เพิ่ม 20% หลังปรับโชว์รูม |
| คำนวณเอง | บอกว่าคำนวณจากอะไร | คำนวณจากกำไรขั้นต้นต่อคันและยอดคันปี 2025 |
| ข้อมูลสมมติ | ใส่ "(ข้อมูลสมมติ)" ทุกหน้า | ที่มา: ระบบขาย DRIVANA ปี 2025 (ข้อมูลสมมติ) |

> ⚠️ **อย่าให้ Claude เติมที่มาให้เอง** Claude อาจแต่งชื่อรายงานหรือหน่วยงานที่ดูน่าเชื่อถือขึ้นมาได้ ที่มาต้องมาจากเรา ถ้าไม่รู้ว่าตัวเลขมาจากไหน ให้ถามเจ้าของข้อมูล หรือเอาตัวเลขนั้นออก

#### 4. Visual Plan

รวมผลของสัปดาห์ 1–3 เป็นตารางเดียว ใช้ส่งให้ Claude พร้อม Design Spec ในสัปดาห์ที่ 4

```
VISUAL PLAN — [ชื่อ deck]
หน้า | คำถาม | หัวสไลด์ | Layout | Visual | สีเน้นที่ | ที่มา
```

---

### 💬 Prompt สำเร็จรูป

#### Template 1: เลือก Visual ให้ทุกหน้า

```prompt claude
นี่คือ Ghost Deck และ Layout ที่เลือกไว้
[วางตาราง หน้า / คำถาม / หัวสไลด์ / Layout]

ข้อมูลที่มี:
[วางตารางข้อมูล หรือแนบไฟล์ CSV]

ช่วยเลือก Visual ให้แต่ละหน้า โดยดูจากสิ่งที่หัวสไลด์พูด (เปลี่ยนแปลง แนวโน้ม สัดส่วน อันดับ
ช่องทางที่หลุด ความสัมพันธ์ ตัวเลขเดียว ขั้นตอน)
ทำตาราง: หน้า / หัวสไลด์พูดเรื่อง / Visual / ใช้ข้อมูลคอลัมน์ไหน / สีเน้นที่ (ไม่เกิน 2 จุด)
ถ้าหัวสไลด์หน้าไหนไม่มีข้อมูลในไฟล์รองรับ ให้บอกตรงๆ ห้ามสร้างตัวเลขเพิ่ม
```

#### Template 2: ปรับกราฟ 6 ขั้น

```prompt claude
กราฟปัจจุบันของหน้า [เลข]: [อธิบายกราฟ หรือแนบรูป]
หัวสไลด์ของหน้านี้: [หัวสไลด์]

ช่วยปรับตาม 6 ขั้น: เปลี่ยนชนิด · เรียงลำดับ · ตัดสิ่งที่ไม่ช่วย · ใส่ป้ายที่ตัวข้อมูล · ใช้สีเน้น · หัวและที่มา
บอกสิ่งที่เปลี่ยนในแต่ละขั้นเป็นข้อสั้นๆ แล้วสรุปเป็นสเปกกราฟใหม่:
ชนิด / แกน / ลำดับ / ป้าย / สีของแต่ละแท่ง (ใช้สีจาก Design Spec นี้: [วางสี])
ห้ามเปลี่ยนตัวเลข
```

#### Template 3: ตรวจที่มาทั้ง deck

```prompt claude
นี่คือ Visual Plan ของ deck ฉัน
[วาง Visual Plan]

ตรวจทุกหน้า:
1) หน้าที่มีตัวเลขแต่ไม่มีที่มา
2) ที่มาที่ไม่มีปีของข้อมูล
3) ตัวเลขที่เป็นประมาณการหรือคำนวณเอง แต่เขียนเหมือนข้อมูลจริง
4) ที่มาที่เขียนไม่เป็นรูปแบบเดียวกัน
ห้ามเติมชื่อแหล่งข้อมูลให้เอง ถ้าไม่รู้ให้เขียนว่า [ต้องถามเจ้าของข้อมูล]
```

---

### 💼 ทำไมเรื่องนี้สำคัญในงาน

ผู้บริหารมีเวลาดูแต่ละหน้าไม่กี่วินาทีก่อนเราพูดจบ กราฟที่เลือกถูกและเน้นถูกจุดทำให้เขาเห็นข้อสรุปเดียวกับเราก่อนที่เราจะอธิบาย ส่วนบรรทัดที่มาทำให้ deck ส่งต่อได้ เวลามีคนเปิดอ่านทีหลังโดยไม่มีเรายืนอธิบาย เขาก็ยังรู้ว่าตัวเลขแต่ละตัวมาจากไหน และตัวไหนเป็นแค่ประมาณการ

---

### 🛠️ Workshop 1 — เคส DRIVANA: "Visual Plan ของ deck งบการตลาด"

**ใช้:** Ghost Deck และ Layout จากสัปดาห์ที่ 1–2 · ไฟล์ `drivana-segments-2025.csv` จากสัปดาห์ที่ 1 · ไฟล์ตัวอย่าง `drivana-chart-makeover.html`

**โจทย์เพิ่ม:** ระหว่างเตรียม deck ผู้จัดการฝ่ายขายถามมาว่า "ลูกค้า EV เข้ามาเยอะ ทำไมยอดจองถึงน้อย" คุณตัดสินใจเพิ่มหน้า Appendix หนึ่งหน้าเพื่อตอบคำถามนี้ ข้อมูลอยู่ในคอลัมน์ leads, test_drives, bookings และ deliveries ของไฟล์ CSV

**ขั้นตอน:**

1.  **เลือก Visual** ให้ 8 หน้าหลัก ใช้ Template 1
2.  **ปรับกราฟหน้า 4** เริ่มจากกราฟ "ก่อนปรับ" ในไฟล์ตัวอย่าง ใช้ Template 2 เขียนสเปกเองก่อน แล้วเทียบกับ "หลังปรับ" ในไฟล์
3.  **คำนวณอัตราแปลง** ของแต่ละ segment จาก CSV แล้วเลือก Visual ของหน้า Appendix
4.  **เขียนบรรทัดที่มา** ทุกหน้า ใช้ Template 3 ตรวจ
5.  **รวมเป็น Visual Plan** 9 หน้า (8 หน้าหลัก + Appendix)

**เฉลย** (ลองทำเองให้เสร็จก่อนอ่าน)

| หน้า | หัวสไลด์พูดเรื่อง | Visual | สีเน้นที่ | ที่มา |
| --- | --- | --- | --- | --- |
| 1 | สิ่งที่ขอ | กล่องสิ่งที่ขอ 3 กล่อง | "2.4 ล้าน" | ระบบขายและงบการตลาด DRIVANA ปี 2025 (ข้อมูลสมมติ) |
| 2 | เปลี่ยนแปลง | แท่งบวกลบ 4 segment (คัน) | แท่ง EV +240 | ระบบขาย DRIVANA ปี 2024–2025 (ข้อมูลสมมติ) |
| 3 | สัดส่วน | แท่งแนวนอนสองฝั่ง ยอดคันกับกำไรขั้นต้น | ลูกค้าครอบครัวทั้งสองฝั่ง | ระบบขาย DRIVANA ปี 2025 (ข้อมูลสมมติ) |
| 4 | อันดับ | แท่งแนวนอน กำไรขั้นต้นต่องบ 1 บาท เรียงมากไปน้อย | แท่ง EV 2.0 เท่า | คำนวณจากระบบขายและงบการตลาด DRIVANA ปี 2025 (ข้อมูลสมมติ) |
| 5 | ตัวเลขเดียว | ตัวเลขใหญ่ + ตารางผลแยก segment | "+1.98 ล้าน" | ประมาณการจากผลทดลองโฆษณาไตรมาส 4 ปี 2025 (ข้อมูลสมมติ) |
| 6 | เทียบ | แท่งสองแท่ง กำไรขั้นต้นจากงบที่เพิ่ม 1 ล้าน | 0.75 เทียบ 2.28 ล้าน | ประมาณการจากผลทดลองโฆษณาไตรมาส 4 ปี 2025 (ข้อมูลสมมติ) |
| 7 | ขั้นตอน | กล่องเงื่อนไข ทำต่อ / กลับงบเดิม | เกณฑ์ทบทวน | แผนงานฝ่ายการตลาด DRIVANA (ข้อมูลสมมติ) |
| 8 | ขั้นตอน | Timeline 4 กล่อง | "ขอมติวันนี้" | แผนงานฝ่ายการตลาด DRIVANA (ข้อมูลสมมติ) |
| A1 | ช่องทางที่หลุด | แท่งอัตราแปลง 3 ขั้น แยก segment | EV ขั้นทดลองขับ → จอง 29% | ระบบ CRM DRIVANA ปี 2025 (ข้อมูลสมมติ) |

**สเปกกราฟหน้า 4 หลังปรับ:**

```
ชนิด: แท่งแนวนอน 4 แท่ง · แกนเริ่มที่ 0 · ไม่มีเส้น Grid
ลำดับ: ครอบครัว 12.7 · องค์กร 8.0 · รถคันแรก 3.4 · EV 2.0 (มากไปน้อย)
ป้าย: ชื่อ segment ซ้ายแท่ง · ตัวเลข "x.x เท่า" ปลายแท่ง · ใต้ชื่อเขียนสัดส่วนงบ เช่น "ใช้งบ 40%"
สี: EV สีเน้น #E8622C · ที่เหลือ #C9CED6
หัวสไลด์: EV ใช้งบ 40% แต่ทำกำไรขั้นต้นแค่ 15.5% ได้ 2 บาทต่องบ 1 บาท
ที่มา: คำนวณจากระบบขายและงบการตลาด DRIVANA ปี 2025 (ข้อมูลสมมติ)
```

**อัตราแปลงสำหรับหน้า Appendix** (คำนวณจาก CSV)

| Segment | Lead → ทดลองขับ | ทดลองขับ → จอง | จอง → ส่งมอบ |
| --- | --- | --- | --- |
| ซื้อรถคันแรก | 23.3% | 42.9% | 62.2% |
| ครอบครัวเปลี่ยนรถ | 45.0% | 53.3% | 83.3% |
| ย้ายมาใช้ EV | 40.0% | **29.2%** | 84.2% |
| องค์กร / SME | 60.0% | 85.7% | 88.9% |

<!-- fig:w3-funnel -->
<div class="fig-row fig-row--1"><figure class="fig"><svg viewBox="0 0 480 200" role="img" aria-label="อัตราแปลงแยก segment" xmlns="http://www.w3.org/2000/svg"><title>อัตราแปลงแยก segment</title><rect x="0.5" y="0.5" width="479" height="199" rx="6" fill="#FFFFFF" stroke="#D5D9DF"/><text x="130.0" y="24.0" font-size="10" fill="#5F6773" font-weight="600" text-anchor="start">Lead → ทดลองขับ</text><text x="245.0" y="24.0" font-size="10" fill="#5F6773" font-weight="600" text-anchor="start">ทดลองขับ → จอง</text><text x="360.0" y="24.0" font-size="10" fill="#5F6773" font-weight="600" text-anchor="start">จอง → ส่งมอบ</text><text x="120.0" y="54.0" font-size="11" fill="#1B1F24" font-weight="400" text-anchor="end">รถคันแรก</text><rect x="130.0" y="40.0" width="21.0" height="20.0" rx="1.5" fill="#C9CED6"/><text x="155.0" y="54.0" font-size="10" fill="#1B1F24" font-weight="400" text-anchor="start">23%</text><rect x="245.0" y="40.0" width="38.6" height="20.0" rx="1.5" fill="#C9CED6"/><text x="287.6" y="54.0" font-size="10" fill="#1B1F24" font-weight="400" text-anchor="start">43%</text><rect x="360.0" y="40.0" width="56.0" height="20.0" rx="1.5" fill="#C9CED6"/><text x="420.0" y="54.0" font-size="10" fill="#1B1F24" font-weight="400" text-anchor="start">62%</text><text x="120.0" y="92.0" font-size="11" fill="#1B1F24" font-weight="400" text-anchor="end">ครอบครัว</text><rect x="130.0" y="78.0" width="40.5" height="20.0" rx="1.5" fill="#C9CED6"/><text x="174.5" y="92.0" font-size="10" fill="#1B1F24" font-weight="400" text-anchor="start">45%</text><rect x="245.0" y="78.0" width="48.0" height="20.0" rx="1.5" fill="#C9CED6"/><text x="297.0" y="92.0" font-size="10" fill="#1B1F24" font-weight="400" text-anchor="start">53%</text><rect x="360.0" y="78.0" width="75.0" height="20.0" rx="1.5" fill="#C9CED6"/><text x="439.0" y="92.0" font-size="10" fill="#1B1F24" font-weight="400" text-anchor="start">83%</text><text x="120.0" y="130.0" font-size="11" fill="#E8622C" font-weight="700" text-anchor="end">EV</text><rect x="130.0" y="116.0" width="36.0" height="20.0" rx="1.5" fill="#C9CED6"/><text x="170.0" y="130.0" font-size="10" fill="#1B1F24" font-weight="400" text-anchor="start">40%</text><rect x="245.0" y="116.0" width="26.3" height="20.0" rx="1.5" fill="#E8622C"/><text x="275.3" y="130.0" font-size="10" fill="#E8622C" font-weight="700" text-anchor="start">29%</text><rect x="360.0" y="116.0" width="75.8" height="20.0" rx="1.5" fill="#C9CED6"/><text x="439.8" y="130.0" font-size="10" fill="#1B1F24" font-weight="400" text-anchor="start">84%</text><text x="120.0" y="168.0" font-size="11" fill="#1B1F24" font-weight="400" text-anchor="end">องค์กร</text><rect x="130.0" y="154.0" width="54.0" height="20.0" rx="1.5" fill="#C9CED6"/><text x="188.0" y="168.0" font-size="10" fill="#1B1F24" font-weight="400" text-anchor="start">60%</text><rect x="245.0" y="154.0" width="77.1" height="20.0" rx="1.5" fill="#C9CED6"/><text x="326.1" y="168.0" font-size="10" fill="#1B1F24" font-weight="400" text-anchor="start">86%</text><rect x="360.0" y="154.0" width="80.0" height="20.0" rx="1.5" fill="#C9CED6"/><text x="444.0" y="168.0" font-size="10" fill="#1B1F24" font-weight="400" text-anchor="start">89%</text></svg><figcaption><b>หน้า Appendix: อัตราแปลง 3 ขั้น</b><span>EV หลุดมากที่สุดหลังทดลองขับ (29%)</span></figcaption></figure></div>
<!-- /fig -->


หัวสไลด์ที่เป็นไปได้: "ลูกค้า EV ทดลองขับแล้วจองแค่ 29% ต่ำที่สุดในทุก segment ปัญหาอยู่หลังทดลองขับ ไม่ใช่จำนวน lead"

**สิ่งที่ควรสังเกต:**
- หน้า Appendix ช่วยตอบฝ่ายขายด้วยข้อมูล และยังสนับสนุนข้อเสนอหลัก เพราะถ้าปัญหาอยู่หลังทดลองขับ การเพิ่มงบโฆษณาเพื่อหา lead EV เพิ่มก็ไม่ได้แก้ตรงจุด
- รถคันแรกมีอัตราจอง → ส่งมอบต่ำสุด (62.2%) ซึ่งอาจมาจากไฟแนนซ์ไม่ผ่าน แต่ไฟล์ไม่มีข้อมูลเหตุผล ถ้าจะพูดเรื่องนี้ต้องขอข้อมูลเพิ่ม ห้ามเดาใส่หัวสไลด์

---

### 🛠️ Workshop 2 — โจทย์ของคุณ: "Visual Plan ของ deck คุณ"

**โจทย์:** ทำ Visual Plan ทุกหน้าจาก Ghost Deck และ Design Spec ของคุณ

**ขั้นตอน:**

1.  **รวบรวมข้อมูล** ของทุกหน้าเป็นตารางหรือไฟล์ CSV ถ้ามีข้อมูลภายในบริษัท ให้ตัดหรือเปลี่ยนเป็นตัวเลขสมมติก่อนส่งให้ Claude ตามนโยบายบริษัทของคุณ
2.  **เลือก Visual** ใช้ Template 1
3.  **ปรับกราฟ** ที่มีอยู่แล้วอย่างน้อย 1 ตัว ใช้ Template 2
4.  **เขียนที่มาทุกหน้า** ใช้ Template 3 ตรวจ แยกข้อมูลจริง ประมาณการ และคำนวณเอง
5.  **รวมเป็น Visual Plan** แล้วเก็บไว้คู่กับ Design Spec สัปดาห์ที่ 4 จะส่งทั้งสองอย่างให้ Claude สร้าง deck

---

### ✅ Acceptance Criteria

| เกณฑ์ | ผ่าน ✅ | ไม่ผ่าน ❌ |
| --- | --- | --- |
| Quick Win | อธิบายได้ว่ากราฟหลังปรับอ่านง่ายขึ้นเพราะอะไร | บอกแค่ว่า "สวยกว่า" |
| Visual (DRIVANA) | ทุกหน้าเลือกจากสิ่งที่หัวสไลด์พูด มีหน้า Appendix ที่ใช้อัตราแปลง | ใช้กราฟวงกลมกับข้อมูลที่ไม่ใช่สัดส่วน |
| ปรับกราฟหน้า 4 | เรียงลำดับ ป้ายติดแท่ง สีเน้นแท่งเดียว แกนเริ่มที่ 0 | ยังมี legend หรือทุกแท่งคนละสี |
| ที่มา | ทุกหน้ามีที่มารูปแบบเดียวกัน แยกประมาณการชัด | ประมาณการเขียนเหมือนข้อมูลจริง |
| โจทย์ของคุณ | Visual Plan ครบทุกหน้า ไม่มีตัวเลขที่หาที่มาไม่ได้ | มีหน้าที่ใส่ [ต้องถาม] ค้างไว้โดยไม่มีแผนหาข้อมูล |

---

### 🚨 Common Errors

| ปัญหาที่เจอบ่อย | สาเหตุ | วิธีแก้ทันที |
| --- | --- | --- |
| ใช้กราฟตามที่ Excel แนะนำ | เลือกกราฟจากข้อมูล ไม่ใช่จากหัวสไลด์ | เริ่มจากตารางข้อ 1 ทุกครั้ง |
| กราฟแท่งแกนไม่เริ่มที่ 0 | โปรแกรมตั้งให้อัตโนมัติ | ตั้งแกนเองให้เริ่มที่ 0 |
| segment เดียวกันคนละสีในแต่ละหน้า | สร้างกราฟทีละหน้า | ใส่สีของแต่ละ segment ไว้ใน Design Spec |
| Claude เติมชื่อแหล่งข้อมูลที่ไม่มีจริง | ไม่ได้ห้ามไว้ใน prompt | ใส่ "ห้ามเติมชื่อแหล่งข้อมูลเอง" และตรวจด้วยตาตัวเอง |
| หัวสไลด์พูดเรื่องหนึ่ง กราฟเน้นอีกเรื่อง | สีเน้นอยู่ผิดแท่ง | อ่านหัวสไลด์ แล้วถามว่าสีเน้นชี้ไปที่คำไหนในหัว |

---

### 📖 Further Reading

- [Financial Times Visual Vocabulary](https://github.com/Financial-Times/chart-doctor/tree/main/visual-vocabulary) — ตารางเลือกกราฟตามสิ่งที่อยากสื่อ ของทีมกราฟิก Financial Times
