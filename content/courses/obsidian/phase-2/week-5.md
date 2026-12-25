---
title: "Bases: ทำตารางจากโน้ต"
hours: 3
---

## 📅 สัปดาห์ที่ 5 — Bases: ทำตารางจากโน้ต

### ⏱️ เวลาโดยประมาณ

ศึกษา 1 ชม. + Workshop 2 ชม. = รวม 3 ชม.

---

### 🎯 สิ่งที่ทำได้เมื่อจบสัปดาห์นี้

- สร้าง **Base** ที่ดึงโน้ตตาม Property มาเป็นตาราง แก้ค่าในตารางแล้วโน้ตเปลี่ยนตาม
- กรอง เรียง และจัดกลุ่มโน้ตใน Base ได้เอง
- มีทะเบียนโปรเจกต์ 2 มุมมอง: ตารางเรียงตามวันครบกำหนด กับบอร์ดตามสถานะ

---

### 😊 Jacky ขออธิบายเพิ่มเติมว่า

<figure class="scene-fig"><img src="/courses/obsidian/images/ob-w5.webp" alt="โน้ตเรียงเป็นตารางเอง"><figcaption><b>โน้ตเรียงเป็นตารางเอง</b><span>แก้ที่โน้ต ตารางเปลี่ยนตาม ไม่ต้องอัปเดตสองที่</span></figcaption></figure>

นึกถึงตู้เอกสารที่แฟ้มทุกแฟ้มมีป้ายติดสันไว้ เช่น สถานะ ผู้รับผิดชอบ วันส่ง **Base** คือใบสรุปหน้าตู้ที่ลอกป้ายของทุกแฟ้มมาเรียงเป็นตารางให้เอง

ใบสรุปนี้ต่างจากตาราง Excel ตรงที่ไม่ต้องกรอกซ้ำ เปลี่ยนป้ายที่แฟ้มเมื่อไหร่ ตารางเปลี่ยนตามทันที และแก้ค่าในตาราง ป้ายที่แฟ้มก็เปลี่ยนด้วย เพราะข้อมูลมีที่เดียวคือในโน้ต

ป้ายที่ว่าก็คือ Properties ที่เราเริ่มใส่ตั้งแต่บทที่ 3 บทนี้คือตอนที่ Properties เริ่มคุ้มค่าเหนื่อย

---

### ⚡ Quick Win (ทดสอบก่อนเริ่ม 5 นาที)

ทำตารางคู่แข่งจากโน้ตที่มีอยู่แล้ว

1. คลิกขวาโฟลเดอร์ `Market` ใน Sidebar ซ้าย เลือก **New base** แล้วตั้งชื่อ `ตารางคู่แข่ง`
2. Base ใหม่จะแสดงทุกโน้ตใน Vault ให้กดเมนู **Filter** ด้านบน ในส่วน **All views** เพิ่มเงื่อนไข: Property `type` · เงื่อนไข **is** (เท่ากับ) · ค่า `คู่แข่ง`
3. กดเมนู **Properties** ติ๊ก `threat` ให้ขึ้นเป็นคอลัมน์

→ ถ้าเห็นตาราง 4 แถว (ดีลเลอร์ ก–ง) พร้อมคอลัมน์ threat นับว่าผ่าน Quick Win แล้ว 🎉

ถ้าไม่เห็น New base ให้เปิด **Bases** ที่ Settings → Core plugins ก่อน

---

### 📖 เนื้อหาหลัก: ตารางที่ไม่ต้องกรอกซ้ำ

#### 1. Base คือตารางที่ดึงข้อมูลจากโน้ต

<!-- fig:w5-base -->
<div class="fig-row fig-row--2"><figure class="fig"><svg viewBox="0 0 360 212" role="img" aria-label="แถว = โน้ต 1 อัน" xmlns="http://www.w3.org/2000/svg"><title>แถว = โน้ต 1 อัน</title><rect x="0.5" y="0.5" width="359.0" height="211.0" rx="8" fill="#FFFFFF" stroke="#D5D9DF" stroke-width="1"/><rect x="1.0" y="1.0" width="358.0" height="28.0" rx="8" fill="#F5F6F8"/><line x1="1.0" y1="29.0" x2="359.0" y2="29.0" stroke="#D5D9DF" stroke-width="1"/><rect x="10.0" y="6.0" width="118.0" height="18.0" rx="4" fill="#FFFFFF" stroke="#D5D9DF" stroke-width="1"/><text x="17.0" y="19.0" font-size="11" fill="#5F6773" font-weight="400" text-anchor="start">ทะเบียนโปรเจกต์.base</text><text x="12.0" y="52.0" font-size="12" fill="#1B1F24" font-weight="700" text-anchor="start">▦ ทั้งหมด ▾</text><text x="200.0" y="52.0" font-size="11" fill="#A3AAB4" font-weight="400" text-anchor="end">5 results</text><text x="234.0" y="52.0" font-size="11" fill="#5F6773" font-weight="600" text-anchor="end">Sort</text><text x="276.0" y="52.0" font-size="11" fill="#5F6773" font-weight="600" text-anchor="end">Filter</text><text x="348.0" y="52.0" font-size="11" fill="#5F6773" font-weight="600" text-anchor="end">Properties</text><rect x="1.0" y="62.0" width="358.0" height="22.0" rx="0" fill="#F5F6F8"/><line x1="1.0" y1="84.0" x2="359.0" y2="84.0" stroke="#D5D9DF" stroke-width="1"/><text x="10.0" y="77.0" font-size="11" fill="#5F6773" font-weight="700" text-anchor="start">file name</text><text x="132.0" y="77.0" font-size="11" fill="#5F6773" font-weight="700" text-anchor="start">status</text><text x="206.0" y="77.0" font-size="11" fill="#5F6773" font-weight="700" text-anchor="start">owner</text><text x="286.0" y="77.0" font-size="11" fill="#5F6773" font-weight="700" text-anchor="start">due</text><line x1="6.0" y1="108.0" x2="354.0" y2="108.0" stroke="#E9ECF0" stroke-width="1"/><text x="10.0" y="101.0" font-size="11.5" fill="#A3AAB4" font-weight="400" text-anchor="start">สำรวจราคาคู่แข่ง</text><text x="132.0" y="101.0" font-size="11.5" fill="#A3AAB4" font-weight="400" text-anchor="start">เสร็จ</text><text x="206.0" y="101.0" font-size="11.5" fill="#A3AAB4" font-weight="400" text-anchor="start">ฉัน</text><text x="286.0" y="101.0" font-size="11" fill="#A3AAB4" font-weight="400" text-anchor="start">2026-12-18</text><line x1="6.0" y1="132.0" x2="354.0" y2="132.0" stroke="#E9ECF0" stroke-width="1"/><text x="10.0" y="125.0" font-size="11.5" fill="#A3AAB4" font-weight="400" text-anchor="start">งบการตลาดปีหน้า</text><text x="132.0" y="125.0" font-size="11.5" fill="#A3AAB4" font-weight="400" text-anchor="start">รอตัดสินใจ</text><text x="206.0" y="125.0" font-size="11.5" fill="#A3AAB4" font-weight="400" text-anchor="start">ฉัน</text><text x="286.0" y="125.0" font-size="11" fill="#A3AAB4" font-weight="400" text-anchor="start">2026-12-30</text><line x1="6.0" y1="156.0" x2="354.0" y2="156.0" stroke="#E9ECF0" stroke-width="1"/><text x="10.0" y="149.0" font-size="11.5" fill="#A3AAB4" font-weight="400" text-anchor="start">เปิดตัว EV รุ่นใหม่</text><text x="132.0" y="149.0" font-size="11.5" fill="#A3AAB4" font-weight="400" text-anchor="start">กำลังทำ</text><text x="206.0" y="149.0" font-size="11.5" fill="#A3AAB4" font-weight="400" text-anchor="start">ฝ่ายการตลาด</text><text x="286.0" y="149.0" font-size="11" fill="#A3AAB4" font-weight="400" text-anchor="start">2027-01-15</text><rect x="5.0" y="158.0" width="350.0" height="21.0" rx="4" fill="#F1EBFF" stroke="#7C3AED" stroke-width="1.4"/><line x1="6.0" y1="180.0" x2="354.0" y2="180.0" stroke="#E9ECF0" stroke-width="1"/><text x="10.0" y="173.0" font-size="11.5" fill="#1B1F24" font-weight="600" text-anchor="start">ทดลองขับออนไลน์</text><text x="132.0" y="173.0" font-size="11.5" fill="#1B1F24" font-weight="400" text-anchor="start">กำลังทำ</text><text x="206.0" y="173.0" font-size="11.5" fill="#1B1F24" font-weight="400" text-anchor="start">ทีมดิจิทัล</text><text x="286.0" y="173.0" font-size="11" fill="#1B1F24" font-weight="400" text-anchor="start">2027-01-31</text><line x1="6.0" y1="204.0" x2="354.0" y2="204.0" stroke="#E9ECF0" stroke-width="1"/><text x="10.0" y="197.0" font-size="11.5" fill="#A3AAB4" font-weight="400" text-anchor="start">แพ็กเกจลูกค้าองค์กร</text><text x="132.0" y="197.0" font-size="11.5" fill="#A3AAB4" font-weight="400" text-anchor="start">ยังไม่เริ่ม</text><text x="206.0" y="197.0" font-size="11.5" fill="#A3AAB4" font-weight="400" text-anchor="start">ฝ่ายขาย</text><text x="286.0" y="197.0" font-size="11" fill="#A3AAB4" font-weight="400" text-anchor="start">2027-02-26</text></svg><figcaption><b>แถว = โน้ต 1 อัน</b><span>แถวนี้คือโน้ต ทดลองขับออนไลน์ ในโฟลเดอร์ Projects</span></figcaption></figure><figure class="fig"><svg viewBox="0 0 360 212" role="img" aria-label="คอลัมน์ = Property 1 ตัว" xmlns="http://www.w3.org/2000/svg"><title>คอลัมน์ = Property 1 ตัว</title><rect x="0.5" y="0.5" width="359.0" height="211.0" rx="8" fill="#FFFFFF" stroke="#D5D9DF" stroke-width="1"/><rect x="1.0" y="1.0" width="358.0" height="28.0" rx="8" fill="#F5F6F8"/><line x1="1.0" y1="29.0" x2="359.0" y2="29.0" stroke="#D5D9DF" stroke-width="1"/><rect x="10.0" y="6.0" width="118.0" height="18.0" rx="4" fill="#FFFFFF" stroke="#D5D9DF" stroke-width="1"/><text x="17.0" y="19.0" font-size="11" fill="#5F6773" font-weight="400" text-anchor="start">ทะเบียนโปรเจกต์.base</text><text x="12.0" y="52.0" font-size="12" fill="#1B1F24" font-weight="700" text-anchor="start">▦ ทั้งหมด ▾</text><text x="200.0" y="52.0" font-size="11" fill="#A3AAB4" font-weight="400" text-anchor="end">5 results</text><text x="234.0" y="52.0" font-size="11" fill="#5F6773" font-weight="600" text-anchor="end">Sort</text><text x="276.0" y="52.0" font-size="11" fill="#5F6773" font-weight="600" text-anchor="end">Filter</text><text x="348.0" y="52.0" font-size="11" fill="#5F6773" font-weight="600" text-anchor="end">Properties</text><rect x="1.0" y="62.0" width="358.0" height="22.0" rx="0" fill="#F5F6F8"/><line x1="1.0" y1="84.0" x2="359.0" y2="84.0" stroke="#D5D9DF" stroke-width="1"/><rect x="127.0" y="63.0" width="74.0" height="142.0" rx="4" fill="#F1EBFF" stroke="#7C3AED" stroke-width="1.4"/><text x="10.0" y="77.0" font-size="11" fill="#5F6773" font-weight="700" text-anchor="start">file name</text><text x="132.0" y="77.0" font-size="11" fill="#7C3AED" font-weight="700" text-anchor="start">status</text><text x="206.0" y="77.0" font-size="11" fill="#5F6773" font-weight="700" text-anchor="start">owner</text><text x="286.0" y="77.0" font-size="11" fill="#5F6773" font-weight="700" text-anchor="start">due</text><line x1="6.0" y1="108.0" x2="354.0" y2="108.0" stroke="#E9ECF0" stroke-width="1"/><text x="10.0" y="101.0" font-size="11.5" fill="#A3AAB4" font-weight="400" text-anchor="start">สำรวจราคาคู่แข่ง</text><text x="132.0" y="101.0" font-size="11.5" fill="#1B1F24" font-weight="400" text-anchor="start">เสร็จ</text><text x="206.0" y="101.0" font-size="11.5" fill="#A3AAB4" font-weight="400" text-anchor="start">ฉัน</text><text x="286.0" y="101.0" font-size="11" fill="#A3AAB4" font-weight="400" text-anchor="start">2026-12-18</text><line x1="6.0" y1="132.0" x2="354.0" y2="132.0" stroke="#E9ECF0" stroke-width="1"/><text x="10.0" y="125.0" font-size="11.5" fill="#A3AAB4" font-weight="400" text-anchor="start">งบการตลาดปีหน้า</text><text x="132.0" y="125.0" font-size="11.5" fill="#1B1F24" font-weight="400" text-anchor="start">รอตัดสินใจ</text><text x="206.0" y="125.0" font-size="11.5" fill="#A3AAB4" font-weight="400" text-anchor="start">ฉัน</text><text x="286.0" y="125.0" font-size="11" fill="#A3AAB4" font-weight="400" text-anchor="start">2026-12-30</text><line x1="6.0" y1="156.0" x2="354.0" y2="156.0" stroke="#E9ECF0" stroke-width="1"/><text x="10.0" y="149.0" font-size="11.5" fill="#A3AAB4" font-weight="400" text-anchor="start">เปิดตัว EV รุ่นใหม่</text><text x="132.0" y="149.0" font-size="11.5" fill="#1B1F24" font-weight="400" text-anchor="start">กำลังทำ</text><text x="206.0" y="149.0" font-size="11.5" fill="#A3AAB4" font-weight="400" text-anchor="start">ฝ่ายการตลาด</text><text x="286.0" y="149.0" font-size="11" fill="#A3AAB4" font-weight="400" text-anchor="start">2027-01-15</text><line x1="6.0" y1="180.0" x2="354.0" y2="180.0" stroke="#E9ECF0" stroke-width="1"/><text x="10.0" y="173.0" font-size="11.5" fill="#A3AAB4" font-weight="400" text-anchor="start">ทดลองขับออนไลน์</text><text x="132.0" y="173.0" font-size="11.5" fill="#1B1F24" font-weight="400" text-anchor="start">กำลังทำ</text><text x="206.0" y="173.0" font-size="11.5" fill="#A3AAB4" font-weight="400" text-anchor="start">ทีมดิจิทัล</text><text x="286.0" y="173.0" font-size="11" fill="#A3AAB4" font-weight="400" text-anchor="start">2027-01-31</text><line x1="6.0" y1="204.0" x2="354.0" y2="204.0" stroke="#E9ECF0" stroke-width="1"/><text x="10.0" y="197.0" font-size="11.5" fill="#A3AAB4" font-weight="400" text-anchor="start">แพ็กเกจลูกค้าองค์กร</text><text x="132.0" y="197.0" font-size="11.5" fill="#1B1F24" font-weight="400" text-anchor="start">ยังไม่เริ่ม</text><text x="206.0" y="197.0" font-size="11.5" fill="#A3AAB4" font-weight="400" text-anchor="start">ฝ่ายขาย</text><text x="286.0" y="197.0" font-size="11" fill="#A3AAB4" font-weight="400" text-anchor="start">2027-02-26</text></svg><figcaption><b>คอลัมน์ = Property 1 ตัว</b><span>คอลัมน์ status ดึงค่า status จากทุกโน้ตมาเรียงกัน</span></figcaption></figure></div>
<!-- /fig -->

- **ข้อมูลอยู่ในโน้ตเหมือนเดิม** Base เก็บแค่วิธีแสดงผล เป็นไฟล์นามสกุล `.base` ลบ Base ทิ้ง โน้ตก็ไม่หาย
- **แก้ในตาราง = แก้ในโน้ต** คลิกช่องในตารางแล้วพิมพ์ค่าใหม่ได้เลย ถ้าแก้ผิด กด `Ctrl+Z` (Mac: `Cmd+Z`)
- **โน้ตไหนไม่มี Property นั้น** ช่องจะว่าง ไม่ใช่ Error

#### 2. สร้าง Base แล้วกรองให้เหลือเฉพาะที่ต้องการ

สร้างได้ 2 ทาง

- คลิกขวาโฟลเดอร์ เลือก **New base** (Base จะอยู่ในโฟลเดอร์นั้น)
- Command palette เลือก **Bases: Create new base** (Base จะอยู่ในโฟลเดอร์เดียวกับโน้ตที่เปิดอยู่)

Base ที่ยังไม่มี Filter จะแสดง **ทุกโน้ตใน Vault** จึงต้องใส่ Filter ก่อนเสมอ ในเมนู Filter มี 2 ส่วน

| ส่วน | ใช้กับ |
| --- | --- |
| **All views** | ทุก View ใน Base นี้ ใส่เงื่อนไขหลัก เช่น เอาเฉพาะโปรเจกต์ |
| **This view** | เฉพาะ View ที่เปิดอยู่ เช่น View นี้ดูเฉพาะงานของฉัน |

เงื่อนไขแต่ละข้อมี 3 ช่อง: **Property** (ดูจากอะไร) · **เงื่อนไข** (เท่ากับ มีคำว่า ว่าง ฯลฯ) · **ค่า** (เทียบกับอะไร)

<!-- fig:w5-menus -->
<div class="fig-row fig-row--2"><figure class="fig"><svg viewBox="0 0 360 212" role="img" aria-label="Filter" xmlns="http://www.w3.org/2000/svg"><title>Filter</title><rect x="0.5" y="0.5" width="359.0" height="211.0" rx="8" fill="#FFFFFF" stroke="#D5D9DF" stroke-width="1"/><rect x="1.0" y="1.0" width="358.0" height="28.0" rx="8" fill="#F5F6F8"/><line x1="1.0" y1="29.0" x2="359.0" y2="29.0" stroke="#D5D9DF" stroke-width="1"/><rect x="10.0" y="6.0" width="118.0" height="18.0" rx="4" fill="#FFFFFF" stroke="#D5D9DF" stroke-width="1"/><text x="17.0" y="19.0" font-size="11" fill="#5F6773" font-weight="400" text-anchor="start">ทะเบียนโปรเจกต์.base</text><text x="12.0" y="52.0" font-size="12" fill="#1B1F24" font-weight="700" text-anchor="start">▦ ทั้งหมด ▾</text><text x="200.0" y="52.0" font-size="11" fill="#A3AAB4" font-weight="400" text-anchor="end">5 results</text><text x="234.0" y="52.0" font-size="11" fill="#5F6773" font-weight="600" text-anchor="end">Sort</text><text x="276.0" y="52.0" font-size="11" fill="#5F6773" font-weight="600" text-anchor="end">Filter</text><text x="348.0" y="52.0" font-size="11" fill="#5F6773" font-weight="600" text-anchor="end">Properties</text><rect x="1.0" y="62.0" width="358.0" height="22.0" rx="0" fill="#F5F6F8"/><line x1="6.0" y1="108.0" x2="354.0" y2="108.0" stroke="#E9ECF0" stroke-width="1"/><rect x="10.0" y="92.0" width="90.0" height="8.0" rx="3" fill="#E9ECF0"/><rect x="132.0" y="92.0" width="46.0" height="8.0" rx="3" fill="#E9ECF0"/><line x1="6.0" y1="132.0" x2="354.0" y2="132.0" stroke="#E9ECF0" stroke-width="1"/><rect x="10.0" y="116.0" width="90.0" height="8.0" rx="3" fill="#E9ECF0"/><rect x="132.0" y="116.0" width="46.0" height="8.0" rx="3" fill="#E9ECF0"/><line x1="6.0" y1="156.0" x2="354.0" y2="156.0" stroke="#E9ECF0" stroke-width="1"/><rect x="10.0" y="140.0" width="90.0" height="8.0" rx="3" fill="#E9ECF0"/><rect x="132.0" y="140.0" width="46.0" height="8.0" rx="3" fill="#E9ECF0"/><line x1="6.0" y1="180.0" x2="354.0" y2="180.0" stroke="#E9ECF0" stroke-width="1"/><rect x="10.0" y="164.0" width="90.0" height="8.0" rx="3" fill="#E9ECF0"/><rect x="132.0" y="164.0" width="46.0" height="8.0" rx="3" fill="#E9ECF0"/><line x1="6.0" y1="204.0" x2="354.0" y2="204.0" stroke="#E9ECF0" stroke-width="1"/><rect x="10.0" y="188.0" width="90.0" height="8.0" rx="3" fill="#E9ECF0"/><rect x="132.0" y="188.0" width="46.0" height="8.0" rx="3" fill="#E9ECF0"/><rect x="28.0" y="58.0" width="316.0" height="128.0" rx="8" fill="#FFFFFF" stroke="#D5D9DF" stroke-width="1"/><rect x="28" y="58" width="316" height="128" rx="8" fill="none" stroke="#1B1F24" stroke-opacity=".08" stroke-width="4"/><text x="40.0" y="80.0" font-size="11.5" fill="#1B1F24" font-weight="700" text-anchor="start">All views</text><rect x="34.0" y="88.0" width="304.0" height="34.0" rx="6" fill="#F1EBFF" stroke="#7C3AED" stroke-width="1.4"/><rect x="40.0" y="93.0" width="70.0" height="24.0" rx="5" fill="#FFFFFF" stroke="#7C3AED" stroke-width="1.3"/><text x="48.0" y="109.0" font-size="12" fill="#7C3AED" font-weight="600" text-anchor="start">type</text><rect x="116.0" y="93.0" width="50.0" height="24.0" rx="5" fill="#FFFFFF" stroke="#7C3AED" stroke-width="1.3"/><text x="124.0" y="109.0" font-size="12" fill="#7C3AED" font-weight="600" text-anchor="start">is</text><rect x="172.0" y="93.0" width="92.0" height="24.0" rx="5" fill="#FFFFFF" stroke="#7C3AED" stroke-width="1.3"/><text x="180.0" y="109.0" font-size="12" fill="#7C3AED" font-weight="600" text-anchor="start">โปรเจกต์</text><text x="40.0" y="146.0" font-size="11.5" fill="#5F6773" font-weight="700" text-anchor="start">This view</text><rect x="40.0" y="154.0" width="292.0" height="22.0" rx="5" fill="#FFFFFF" stroke="#D5D9DF" stroke-width="1" stroke-dasharray="3 3"/><text x="50.0" y="169.0" font-size="12" fill="#A3AAB4" font-weight="700" text-anchor="start">+</text></svg><figcaption><b>Filter: เลือกเฉพาะโน้ตที่ต้องการ</b><span>เงื่อนไขใน All views ใช้กับทุก View: type is โปรเจกต์</span></figcaption></figure><figure class="fig"><svg viewBox="0 0 360 212" role="img" aria-label="Sort" xmlns="http://www.w3.org/2000/svg"><title>Sort</title><rect x="0.5" y="0.5" width="359.0" height="211.0" rx="8" fill="#FFFFFF" stroke="#D5D9DF" stroke-width="1"/><rect x="1.0" y="1.0" width="358.0" height="28.0" rx="8" fill="#F5F6F8"/><line x1="1.0" y1="29.0" x2="359.0" y2="29.0" stroke="#D5D9DF" stroke-width="1"/><rect x="10.0" y="6.0" width="118.0" height="18.0" rx="4" fill="#FFFFFF" stroke="#D5D9DF" stroke-width="1"/><text x="17.0" y="19.0" font-size="11" fill="#5F6773" font-weight="400" text-anchor="start">ทะเบียนโปรเจกต์.base</text><text x="12.0" y="52.0" font-size="12" fill="#1B1F24" font-weight="700" text-anchor="start">▦ ทั้งหมด ▾</text><text x="200.0" y="52.0" font-size="11" fill="#A3AAB4" font-weight="400" text-anchor="end">5 results</text><text x="234.0" y="52.0" font-size="11" fill="#5F6773" font-weight="600" text-anchor="end">Sort</text><text x="276.0" y="52.0" font-size="11" fill="#5F6773" font-weight="600" text-anchor="end">Filter</text><text x="348.0" y="52.0" font-size="11" fill="#5F6773" font-weight="600" text-anchor="end">Properties</text><rect x="1.0" y="62.0" width="358.0" height="22.0" rx="0" fill="#F5F6F8"/><line x1="6.0" y1="108.0" x2="354.0" y2="108.0" stroke="#E9ECF0" stroke-width="1"/><rect x="10.0" y="92.0" width="90.0" height="8.0" rx="3" fill="#E9ECF0"/><rect x="132.0" y="92.0" width="46.0" height="8.0" rx="3" fill="#E9ECF0"/><line x1="6.0" y1="132.0" x2="354.0" y2="132.0" stroke="#E9ECF0" stroke-width="1"/><rect x="10.0" y="116.0" width="90.0" height="8.0" rx="3" fill="#E9ECF0"/><rect x="132.0" y="116.0" width="46.0" height="8.0" rx="3" fill="#E9ECF0"/><line x1="6.0" y1="156.0" x2="354.0" y2="156.0" stroke="#E9ECF0" stroke-width="1"/><rect x="10.0" y="140.0" width="90.0" height="8.0" rx="3" fill="#E9ECF0"/><rect x="132.0" y="140.0" width="46.0" height="8.0" rx="3" fill="#E9ECF0"/><line x1="6.0" y1="180.0" x2="354.0" y2="180.0" stroke="#E9ECF0" stroke-width="1"/><rect x="10.0" y="164.0" width="90.0" height="8.0" rx="3" fill="#E9ECF0"/><rect x="132.0" y="164.0" width="46.0" height="8.0" rx="3" fill="#E9ECF0"/><line x1="6.0" y1="204.0" x2="354.0" y2="204.0" stroke="#E9ECF0" stroke-width="1"/><rect x="10.0" y="188.0" width="90.0" height="8.0" rx="3" fill="#E9ECF0"/><rect x="132.0" y="188.0" width="46.0" height="8.0" rx="3" fill="#E9ECF0"/><rect x="120.0" y="58.0" width="228.0" height="96.0" rx="8" fill="#FFFFFF" stroke="#D5D9DF" stroke-width="1"/><rect x="120" y="58" width="228" height="96" rx="8" fill="none" stroke="#1B1F24" stroke-opacity=".08" stroke-width="4"/><text x="132.0" y="80.0" font-size="11.5" fill="#1B1F24" font-weight="700" text-anchor="start">Sort</text><rect x="126.0" y="88.0" width="216.0" height="34.0" rx="6" fill="#F1EBFF" stroke="#7C3AED" stroke-width="1.4"/><rect x="132.0" y="93.0" width="64.0" height="24.0" rx="5" fill="#FFFFFF" stroke="#7C3AED" stroke-width="1.3"/><text x="140.0" y="109.0" font-size="12" fill="#7C3AED" font-weight="600" text-anchor="start">due</text><rect x="202.0" y="93.0" width="128.0" height="24.0" rx="5" fill="#FFFFFF" stroke="#7C3AED" stroke-width="1.3"/><text x="210.0" y="109.0" font-size="12" fill="#7C3AED" font-weight="600" text-anchor="start">Old to new</text><text x="132.0" y="142.0" font-size="11.5" fill="#5F6773" font-weight="600" text-anchor="start">+ Add sort</text></svg><figcaption><b>Sort: เรียงลำดับ</b><span>เรียงตาม due จากเก่าไปใหม่ งานที่ใกล้ครบกำหนดขึ้นก่อน</span></figcaption></figure></div>
<!-- /fig -->

#### 3. ปุ่มบนแถบเครื่องมือของ Base

| ปุ่ม | ใช้ทำอะไร |
| --- | --- |
| **Properties** | เลือก Property ที่จะขึ้นเป็นคอลัมน์ |
| **Sort** | เรียงตาม Property เช่น `due` จากเก่าไปใหม่ (เรียงหลายชั้นได้) |
| **Group** | แบ่งกลุ่มตาม Property เช่น `status` (View ละ 1 Property) |
| **Filter** | กรองโน้ต (หัวข้อ 2) |
| **New** | สร้างโน้ตใหม่จากใน Base |
| ตัวเลขจำนวนแถว (Results) | จำกัดจำนวนแถว · **Copy to clipboard** ก๊อปตารางไปวางใน Excel หรือ AI · **Export CSV** |

#### 4. View: ข้อมูลชุดเดียว หลายมุมมอง

Base หนึ่งอันมีได้หลาย **View** (มุมมอง) แต่ละ View ตั้ง Filter, Sort, Group และหน้าตาได้เอง เพิ่ม View โดยคลิกชื่อ View มุมซ้ายบน แล้วเลือก **Add view**

| หน้าตา (Layout) | เหมาะกับ |
| --- | --- |
| **Table** | ตารางแถว-คอลัมน์ ดูหลาย Property พร้อมกัน |
| **Cards** | การ์ดเรียงเป็นตาราง เหมาะกับโน้ตที่มีรูปปก |
| **List** | รายการสั้นๆ แบบมีจุดนำหน้า |
| **Kanban** | บอร์ดแบ่งคอลัมน์ตาม Property เช่น สถานะ (ต้องใช้ Obsidian 1.14 ขึ้นไป) |

<!-- fig:w5-views -->
<div class="fig-row fig-row--2"><figure class="fig"><svg viewBox="0 0 360 212" role="img" aria-label="View ตาราง" xmlns="http://www.w3.org/2000/svg"><title>View ตาราง</title><rect x="0.5" y="0.5" width="359.0" height="211.0" rx="8" fill="#FFFFFF" stroke="#D5D9DF" stroke-width="1"/><rect x="1.0" y="1.0" width="358.0" height="28.0" rx="8" fill="#F5F6F8"/><line x1="1.0" y1="29.0" x2="359.0" y2="29.0" stroke="#D5D9DF" stroke-width="1"/><rect x="10.0" y="6.0" width="118.0" height="18.0" rx="4" fill="#FFFFFF" stroke="#D5D9DF" stroke-width="1"/><text x="17.0" y="19.0" font-size="11" fill="#5F6773" font-weight="400" text-anchor="start">ทะเบียนโปรเจกต์.base</text><rect x="6.0" y="36.0" width="78.5" height="22.0" rx="5" fill="#F1EBFF" stroke="#7C3AED" stroke-width="1.4"/><text x="12.0" y="52.0" font-size="12" fill="#7C3AED" font-weight="700" text-anchor="start">▦ ทั้งหมด ▾</text><text x="200.0" y="52.0" font-size="11" fill="#A3AAB4" font-weight="400" text-anchor="end">5 results</text><text x="234.0" y="52.0" font-size="11" fill="#5F6773" font-weight="600" text-anchor="end">Sort</text><text x="276.0" y="52.0" font-size="11" fill="#5F6773" font-weight="600" text-anchor="end">Filter</text><text x="348.0" y="52.0" font-size="11" fill="#5F6773" font-weight="600" text-anchor="end">Properties</text><rect x="1.0" y="62.0" width="358.0" height="22.0" rx="0" fill="#F5F6F8"/><line x1="1.0" y1="84.0" x2="359.0" y2="84.0" stroke="#D5D9DF" stroke-width="1"/><text x="10.0" y="77.0" font-size="11" fill="#5F6773" font-weight="700" text-anchor="start">file name</text><text x="132.0" y="77.0" font-size="11" fill="#5F6773" font-weight="700" text-anchor="start">status</text><text x="206.0" y="77.0" font-size="11" fill="#5F6773" font-weight="700" text-anchor="start">owner</text><text x="286.0" y="77.0" font-size="11" fill="#5F6773" font-weight="700" text-anchor="start">due ↑</text><line x1="6.0" y1="108.0" x2="354.0" y2="108.0" stroke="#E9ECF0" stroke-width="1"/><text x="10.0" y="101.0" font-size="11.5" fill="#1B1F24" font-weight="600" text-anchor="start">สำรวจราคาคู่แข่ง</text><text x="132.0" y="101.0" font-size="11.5" fill="#5F6773" font-weight="400" text-anchor="start">เสร็จ</text><text x="206.0" y="101.0" font-size="11.5" fill="#5F6773" font-weight="400" text-anchor="start">ฉัน</text><text x="286.0" y="101.0" font-size="11" fill="#5F6773" font-weight="400" text-anchor="start">2026-12-18</text><line x1="6.0" y1="132.0" x2="354.0" y2="132.0" stroke="#E9ECF0" stroke-width="1"/><text x="10.0" y="125.0" font-size="11.5" fill="#1B1F24" font-weight="600" text-anchor="start">งบการตลาดปีหน้า</text><text x="132.0" y="125.0" font-size="11.5" fill="#5F6773" font-weight="400" text-anchor="start">รอตัดสินใจ</text><text x="206.0" y="125.0" font-size="11.5" fill="#5F6773" font-weight="400" text-anchor="start">ฉัน</text><text x="286.0" y="125.0" font-size="11" fill="#5F6773" font-weight="400" text-anchor="start">2026-12-30</text><line x1="6.0" y1="156.0" x2="354.0" y2="156.0" stroke="#E9ECF0" stroke-width="1"/><text x="10.0" y="149.0" font-size="11.5" fill="#1B1F24" font-weight="600" text-anchor="start">เปิดตัว EV รุ่นใหม่</text><text x="132.0" y="149.0" font-size="11.5" fill="#5F6773" font-weight="400" text-anchor="start">กำลังทำ</text><text x="206.0" y="149.0" font-size="11.5" fill="#5F6773" font-weight="400" text-anchor="start">ฝ่ายการตลาด</text><text x="286.0" y="149.0" font-size="11" fill="#5F6773" font-weight="400" text-anchor="start">2027-01-15</text><line x1="6.0" y1="180.0" x2="354.0" y2="180.0" stroke="#E9ECF0" stroke-width="1"/><text x="10.0" y="173.0" font-size="11.5" fill="#1B1F24" font-weight="600" text-anchor="start">ทดลองขับออนไลน์</text><text x="132.0" y="173.0" font-size="11.5" fill="#5F6773" font-weight="400" text-anchor="start">กำลังทำ</text><text x="206.0" y="173.0" font-size="11.5" fill="#5F6773" font-weight="400" text-anchor="start">ทีมดิจิทัล</text><text x="286.0" y="173.0" font-size="11" fill="#5F6773" font-weight="400" text-anchor="start">2027-01-31</text><line x1="6.0" y1="204.0" x2="354.0" y2="204.0" stroke="#E9ECF0" stroke-width="1"/><text x="10.0" y="197.0" font-size="11.5" fill="#1B1F24" font-weight="600" text-anchor="start">แพ็กเกจลูกค้าองค์กร</text><text x="132.0" y="197.0" font-size="11.5" fill="#5F6773" font-weight="400" text-anchor="start">ยังไม่เริ่ม</text><text x="206.0" y="197.0" font-size="11.5" fill="#5F6773" font-weight="400" text-anchor="start">ฝ่ายขาย</text><text x="286.0" y="197.0" font-size="11" fill="#5F6773" font-weight="400" text-anchor="start">2027-02-26</text></svg><figcaption><b>View ทั้งหมด (Table)</b><span>ดูทุก Property พร้อมกัน เรียงตาม due</span></figcaption></figure><figure class="fig"><svg viewBox="0 0 360 212" role="img" aria-label="View บอร์ด" xmlns="http://www.w3.org/2000/svg"><title>View บอร์ด</title><rect x="0.5" y="0.5" width="359.0" height="211.0" rx="8" fill="#FFFFFF" stroke="#D5D9DF" stroke-width="1"/><rect x="1.0" y="1.0" width="358.0" height="28.0" rx="8" fill="#F5F6F8"/><line x1="1.0" y1="29.0" x2="359.0" y2="29.0" stroke="#D5D9DF" stroke-width="1"/><rect x="10.0" y="6.0" width="118.0" height="18.0" rx="4" fill="#FFFFFF" stroke="#D5D9DF" stroke-width="1"/><text x="17.0" y="19.0" font-size="11" fill="#5F6773" font-weight="400" text-anchor="start">ทะเบียนโปรเจกต์.base</text><rect x="6.0" y="36.0" width="101.0" height="22.0" rx="5" fill="#F1EBFF" stroke="#7C3AED" stroke-width="1.4"/><text x="12.0" y="52.0" font-size="12" fill="#7C3AED" font-weight="700" text-anchor="start">▥ บอร์ดสถานะ ▾</text><text x="200.0" y="52.0" font-size="11" fill="#A3AAB4" font-weight="400" text-anchor="end">5 results</text><text x="234.0" y="52.0" font-size="11" fill="#5F6773" font-weight="600" text-anchor="end">Sort</text><text x="276.0" y="52.0" font-size="11" fill="#5F6773" font-weight="600" text-anchor="end">Filter</text><text x="348.0" y="52.0" font-size="11" fill="#5F6773" font-weight="600" text-anchor="end">Properties</text><rect x="6.0" y="64.0" width="84.0" height="140.0" rx="6" fill="#F5F6F8"/><text x="14.0" y="81.0" font-size="11.5" fill="#5F6773" font-weight="700" text-anchor="start">ยังไม่เริ่ม</text><rect x="9.0" y="90.0" width="78.0" height="38.0" rx="5" fill="#FFFFFF" stroke="#D5D9DF" stroke-width="1"/><text x="16.0" y="106.0" font-size="11" fill="#1B1F24" font-weight="600" text-anchor="start">แพ็กเกจลูกค้า</text><text x="16.0" y="121.0" font-size="11" fill="#1B1F24" font-weight="600" text-anchor="start">องค์กร</text><text x="14.0" y="196.0" font-size="11" fill="#A3AAB4" font-weight="600" text-anchor="start">+ New</text><rect x="94.0" y="64.0" width="84.0" height="140.0" rx="6" fill="#F5F6F8"/><text x="102.0" y="81.0" font-size="11.5" fill="#5F6773" font-weight="700" text-anchor="start">กำลังทำ</text><rect x="97.0" y="90.0" width="78.0" height="38.0" rx="5" fill="#FFFFFF" stroke="#D5D9DF" stroke-width="1"/><text x="104.0" y="106.0" font-size="11" fill="#1B1F24" font-weight="600" text-anchor="start">เปิดตัว EV</text><text x="104.0" y="121.0" font-size="11" fill="#1B1F24" font-weight="600" text-anchor="start">รุ่นใหม่</text><rect x="97.0" y="134.0" width="78.0" height="38.0" rx="5" fill="#FFFFFF" stroke="#D5D9DF" stroke-width="1"/><text x="104.0" y="150.0" font-size="11" fill="#1B1F24" font-weight="600" text-anchor="start">ทดลองขับ</text><text x="104.0" y="165.0" font-size="11" fill="#1B1F24" font-weight="600" text-anchor="start">ออนไลน์</text><text x="102.0" y="196.0" font-size="11" fill="#A3AAB4" font-weight="600" text-anchor="start">+ New</text><rect x="182.0" y="64.0" width="84.0" height="140.0" rx="6" fill="#F5F6F8"/><text x="190.0" y="81.0" font-size="11.5" fill="#5F6773" font-weight="700" text-anchor="start">รอตัดสินใจ</text><rect x="185.0" y="90.0" width="78.0" height="38.0" rx="5" fill="#FFFFFF" stroke="#D5D9DF" stroke-width="1"/><text x="192.0" y="106.0" font-size="11" fill="#1B1F24" font-weight="600" text-anchor="start">งบการตลาด</text><text x="192.0" y="121.0" font-size="11" fill="#1B1F24" font-weight="600" text-anchor="start">ปีหน้า</text><text x="190.0" y="196.0" font-size="11" fill="#A3AAB4" font-weight="600" text-anchor="start">+ New</text><rect x="270.0" y="64.0" width="84.0" height="140.0" rx="6" fill="#F5F6F8"/><text x="278.0" y="81.0" font-size="11.5" fill="#5F6773" font-weight="700" text-anchor="start">เสร็จ</text><rect x="273.0" y="90.0" width="78.0" height="38.0" rx="5" fill="#FFFFFF" stroke="#D5D9DF" stroke-width="1"/><text x="280.0" y="106.0" font-size="11" fill="#1B1F24" font-weight="600" text-anchor="start">สำรวจราคา</text><text x="280.0" y="121.0" font-size="11" fill="#1B1F24" font-weight="600" text-anchor="start">คู่แข่ง</text><text x="278.0" y="196.0" font-size="11" fill="#A3AAB4" font-weight="600" text-anchor="start">+ New</text></svg><figcaption><b>View บอร์ดสถานะ (Kanban)</b><span>โน้ตชุดเดียวกัน แบ่งคอลัมน์ตาม status</span></figcaption></figure></div>
<!-- /fig -->

ตั้งค่า View (ชื่อ, หน้าตา) ได้โดยคลิกขวาที่ชื่อ View แล้วเข้า **View settings**

#### 5. Kanban: ลากการ์ดเพื่อเปลี่ยนสถานะ

Kanban ต้องเลือก **Group by** ก่อน เช่น `status` แต่ละค่าของ status จะกลายเป็นคอลัมน์

<!-- fig:w5-drag -->
<div class="fig-row fig-row--2"><figure class="fig"><svg viewBox="0 0 360 212" role="img" aria-label="ลากการ์ด" xmlns="http://www.w3.org/2000/svg"><title>ลากการ์ด</title><rect x="0.5" y="0.5" width="359.0" height="211.0" rx="8" fill="#FFFFFF" stroke="#D5D9DF" stroke-width="1"/><rect x="1.0" y="1.0" width="358.0" height="28.0" rx="8" fill="#F5F6F8"/><line x1="1.0" y1="29.0" x2="359.0" y2="29.0" stroke="#D5D9DF" stroke-width="1"/><rect x="10.0" y="6.0" width="118.0" height="18.0" rx="4" fill="#FFFFFF" stroke="#D5D9DF" stroke-width="1"/><text x="17.0" y="19.0" font-size="11" fill="#5F6773" font-weight="400" text-anchor="start">ทะเบียนโปรเจกต์.base</text><text x="12.0" y="52.0" font-size="12" fill="#1B1F24" font-weight="700" text-anchor="start">▥ บอร์ดสถานะ ▾</text><text x="200.0" y="52.0" font-size="11" fill="#A3AAB4" font-weight="400" text-anchor="end">5 results</text><text x="234.0" y="52.0" font-size="11" fill="#5F6773" font-weight="600" text-anchor="end">Sort</text><text x="276.0" y="52.0" font-size="11" fill="#5F6773" font-weight="600" text-anchor="end">Filter</text><text x="348.0" y="52.0" font-size="11" fill="#5F6773" font-weight="600" text-anchor="end">Properties</text><rect x="6.0" y="64.0" width="84.0" height="140.0" rx="6" fill="#F5F6F8"/><text x="14.0" y="81.0" font-size="11.5" fill="#5F6773" font-weight="700" text-anchor="start">ยังไม่เริ่ม</text><rect x="9.0" y="90.0" width="78.0" height="38.0" rx="5" fill="#FFFFFF" stroke="#D5D9DF" stroke-width="1"/><text x="16.0" y="106.0" font-size="11" fill="#1B1F24" font-weight="600" text-anchor="start">แพ็กเกจลูกค้า</text><text x="16.0" y="121.0" font-size="11" fill="#1B1F24" font-weight="600" text-anchor="start">องค์กร</text><text x="14.0" y="196.0" font-size="11" fill="#A3AAB4" font-weight="600" text-anchor="start">+ New</text><rect x="94.0" y="64.0" width="84.0" height="140.0" rx="6" fill="#F5F6F8"/><text x="102.0" y="81.0" font-size="11.5" fill="#5F6773" font-weight="700" text-anchor="start">กำลังทำ</text><rect x="97.0" y="90.0" width="78.0" height="38.0" rx="5" fill="#FFFFFF" stroke="#D5D9DF" stroke-width="1"/><text x="104.0" y="106.0" font-size="11" fill="#1B1F24" font-weight="600" text-anchor="start">เปิดตัว EV</text><text x="104.0" y="121.0" font-size="11" fill="#1B1F24" font-weight="600" text-anchor="start">รุ่นใหม่</text><rect x="97.0" y="134.0" width="78.0" height="38.0" rx="5" fill="#FFFFFF" stroke="#C4B0F7" stroke-width="1.2" stroke-dasharray="4 3"/><text x="102.0" y="196.0" font-size="11" fill="#A3AAB4" font-weight="600" text-anchor="start">+ New</text><rect x="182.0" y="64.0" width="84.0" height="140.0" rx="6" fill="#F5F6F8"/><text x="190.0" y="81.0" font-size="11.5" fill="#5F6773" font-weight="700" text-anchor="start">รอตัดสินใจ</text><rect x="185.0" y="90.0" width="78.0" height="38.0" rx="5" fill="#FFFFFF" stroke="#D5D9DF" stroke-width="1"/><text x="192.0" y="106.0" font-size="11" fill="#1B1F24" font-weight="600" text-anchor="start">งบการตลาด</text><text x="192.0" y="121.0" font-size="11" fill="#1B1F24" font-weight="600" text-anchor="start">ปีหน้า</text><rect x="185.0" y="134.0" width="78.0" height="38.0" rx="5" fill="#F1EBFF" stroke="#7C3AED" stroke-width="1.5"/><text x="192.0" y="150.0" font-size="11" fill="#7C3AED" font-weight="600" text-anchor="start">ทดลองขับ</text><text x="192.0" y="165.0" font-size="11" fill="#7C3AED" font-weight="600" text-anchor="start">ออนไลน์</text><text x="190.0" y="196.0" font-size="11" fill="#A3AAB4" font-weight="600" text-anchor="start">+ New</text><rect x="270.0" y="64.0" width="84.0" height="140.0" rx="6" fill="#F5F6F8"/><text x="278.0" y="81.0" font-size="11.5" fill="#5F6773" font-weight="700" text-anchor="start">เสร็จ</text><rect x="273.0" y="90.0" width="78.0" height="38.0" rx="5" fill="#FFFFFF" stroke="#D5D9DF" stroke-width="1"/><text x="280.0" y="106.0" font-size="11" fill="#1B1F24" font-weight="600" text-anchor="start">สำรวจราคา</text><text x="280.0" y="121.0" font-size="11" fill="#1B1F24" font-weight="600" text-anchor="start">คู่แข่ง</text><text x="278.0" y="196.0" font-size="11" fill="#A3AAB4" font-weight="600" text-anchor="start">+ New</text><path d="M175 153 C186 164 183 164 185 155" fill="none" stroke="#7C3AED" stroke-width="1.6"/><path d="M185 155l-6 -1 3 5z" fill="#7C3AED"/></svg><figcaption><b>ลากการ์ดไปคอลัมน์อื่น</b><span>ลาก ทดลองขับออนไลน์ จากกำลังทำไปรอตัดสินใจ</span></figcaption></figure><figure class="fig"><svg viewBox="0 0 360 212" role="img" aria-label="status ในโน้ตเปลี่ยนตาม" xmlns="http://www.w3.org/2000/svg"><title>status ในโน้ตเปลี่ยนตาม</title><rect x="0.5" y="0.5" width="359.0" height="211.0" rx="8" fill="#FFFFFF" stroke="#D5D9DF" stroke-width="1"/><rect x="1.0" y="1.0" width="358.0" height="28.0" rx="8" fill="#F5F6F8"/><line x1="1.0" y1="29.0" x2="359.0" y2="29.0" stroke="#D5D9DF" stroke-width="1"/><rect x="10.0" y="6.0" width="132.0" height="18.0" rx="4" fill="#FFFFFF" stroke="#D5D9DF" stroke-width="1"/><text x="17.0" y="19.0" font-size="11" fill="#5F6773" font-weight="400" text-anchor="start">ทดลองขับออนไลน์</text><path d="M332 21l1-4 8-8 3 3-8 8z" fill="none" stroke="#C9CED6" stroke-width="1.5"/><text x="16.0" y="56.0" font-size="15" fill="#1B1F24" font-weight="700" text-anchor="start">ทดลองขับออนไลน์</text><text x="16.0" y="82.0" font-size="11" fill="#5F6773" font-weight="700" text-anchor="start">Properties</text><text x="18.0" y="104.0" font-size="10.5" fill="#A3AAB4" font-weight="700" text-anchor="start">Aa</text><text x="40.0" y="104.0" font-size="12" fill="#A3AAB4" font-weight="400" text-anchor="start">type</text><text x="120.0" y="104.0" font-size="12" fill="#A3AAB4" font-weight="400" text-anchor="start">โปรเจกต์</text><rect x="8.0" y="111.0" width="344.0" height="23.0" rx="5" fill="#F1EBFF" stroke="#7C3AED" stroke-width="1.4"/><text x="18.0" y="127.0" font-size="10.5" fill="#A3AAB4" font-weight="700" text-anchor="start">Aa</text><text x="40.0" y="127.0" font-size="12" fill="#5F6773" font-weight="400" text-anchor="start">status</text><text x="120.0" y="127.0" font-size="12" fill="#7C3AED" font-weight="700" text-anchor="start">รอตัดสินใจ</text><text x="18.0" y="150.0" font-size="10.5" fill="#A3AAB4" font-weight="700" text-anchor="start">Aa</text><text x="40.0" y="150.0" font-size="12" fill="#A3AAB4" font-weight="400" text-anchor="start">owner</text><text x="120.0" y="150.0" font-size="12" fill="#A3AAB4" font-weight="400" text-anchor="start">ทีมดิจิทัล</text><text x="18.0" y="173.0" font-size="10.5" fill="#A3AAB4" font-weight="700" text-anchor="start">▦</text><text x="40.0" y="173.0" font-size="12" fill="#A3AAB4" font-weight="400" text-anchor="start">due</text><text x="120.0" y="173.0" font-size="12" fill="#A3AAB4" font-weight="400" text-anchor="start">2027-01-31</text><text x="16.0" y="196.0" font-size="13" fill="#A3AAB4" font-weight="700" text-anchor="start">เป้าหมาย</text></svg><figcaption><b>status ในโน้ตเปลี่ยนตาม</b><span>เปิดโน้ตดู ค่า status กลายเป็น รอตัดสินใจ แล้ว</span></figcaption></figure></div>
<!-- /fig -->

- **ลากการ์ดไปคอลัมน์อื่น** ค่า status ในโน้ตนั้นจะเปลี่ยนตามให้เอง
- **ลากหัวคอลัมน์** เพื่อเรียงคอลัมน์ใหม่ เช่น ยังไม่เริ่ม → กำลังทำ → รอตัดสินใจ → เสร็จ
- **โน้ตที่ยังไม่มี status** จะไปอยู่คอลัมน์ **None**
- **ปุ่ม + ที่หัวคอลัมน์** สร้างโน้ตใหม่ที่มีค่า status ตามคอลัมน์นั้น

---

### 💬 Prompt สำเร็จรูป

#### Template 1: สรุปสถานะโปรเจกต์จากตาราง

```prompt claude
นี่คือตารางโปรเจกต์ที่ก๊อปมาจาก Obsidian (Copy to clipboard)
ช่วยเขียนสรุปสถานะให้หัวหน้า ไม่เกิน 6 บรรทัด

- บรรทัดแรก: ภาพรวมจำนวนโปรเจกต์แต่ละสถานะ
- ต่อด้วยงานที่ "รอตัดสินใจ" ว่าต้องให้ใครตัดสินเรื่องอะไร
- งานที่เลยวันครบกำหนดแล้วแต่ยังไม่เสร็จ (วันนี้คือ [วันที่])
ใช้เฉพาะข้อมูลในตาราง ห้ามเติมเหตุผลหรือตัวเลขที่ไม่มี

[วางตาราง]
```

---

### 💼 ทำไมเรื่องนี้สำคัญในงาน

ทะเบียนโปรเจกต์ใน Excel มักล้าสมัยภายในไม่กี่สัปดาห์ เพราะความคืบหน้าจริงถูกจดไว้ที่อื่น ในอีเมลบ้าง ในโน้ตประชุมบ้าง คนที่ดูแลไฟล์ต้องคอยไล่ลอกมากรอกซ้ำ

Base แก้ตรงนี้ เพราะตารางสร้างจากโน้ตที่เราจดความคืบหน้าอยู่แล้ว ข้อมูลมีที่เดียว พอหัวหน้าถามว่า "ตอนนี้มีอะไรรอตัดสินใจบ้าง" เปิดบอร์ดก็ตอบได้ทันที และในบทที่ 8 Claude จะอ่าน Properties ชุดเดียวกันนี้ไปเขียนรายงานประจำสัปดาห์ได้แม่นขึ้น

---

### 🛠️ Workshop — "ทะเบียนโปรเจกต์ 2 มุมมอง"

**โจทย์:** สร้างทะเบียนโปรเจกต์ของ DRIVANA (ข้อมูลสมมติ) ที่มี View ตารางเรียงตามวันครบกำหนด และ View บอร์ดตามสถานะ

**ขั้นตอน:**

1. **สร้างโฟลเดอร์ `Projects`**
2. **สร้างแม่แบบ `โปรเจกต์`** ในโฟลเดอร์ Templates (แก้ใน Source mode)

```obsidian Templates/โปรเจกต์.md
---
type: โปรเจกต์
status: ยังไม่เริ่ม
owner: 
due: 
---
# {{title}}

## เป้าหมาย
- 

## ความคืบหน้า
- {{date}}: 

## เกี่ยวข้อง
- 
```

3. **สร้างโน้ตโปรเจกต์ 5 อัน** ในโฟลเดอร์ Projects ใช้แม่แบบ `โปรเจกต์` แล้วกรอก Properties ตามตาราง (ข้อมูลสมมติ)

| ชื่อโน้ต | status | owner | due |
| --- | --- | --- | --- |
| สำรวจราคาคู่แข่ง | เสร็จ | ฉัน | 2026-12-18 |
| งบการตลาดปีหน้า | รอตัดสินใจ | ฉัน | 2026-12-30 |
| เปิดตัว EV รุ่นใหม่ | กำลังทำ | ฝ่ายการตลาด | 2027-01-15 |
| ทดลองขับออนไลน์ | กำลังทำ | ทีมดิจิทัล | 2027-01-31 |
| แพ็กเกจลูกค้าองค์กร | ยังไม่เริ่ม | ฝ่ายขาย | 2027-02-26 |

4. **ตั้งชนิดของ `due` เป็น Date** ในโน้ตแรก คลิกไอคอนหน้าชื่อ `due` แล้วเลือก **Date** ทำครั้งเดียวพอ โน้ตอื่นที่มี `due` จะเป็น Date ตาม
5. **ใส่ลิงก์ในหัวข้อเกี่ยวข้อง** อย่างน้อย 2 โน้ต เช่น `สำรวจราคาคู่แข่ง` ลิงก์ไป `[[ดีลเลอร์ ข]]` และ `[[ดีลเลอร์ ง]]` ส่วน `งบการตลาดปีหน้า` ลิงก์ไป `[[ประชุมงบการตลาด 2026-12-16]]`
6. **สร้าง Base** คลิกขวาโฟลเดอร์ Projects เลือก **New base** ตั้งชื่อ `ทะเบียนโปรเจกต์`
7. **ใส่ Filter ส่วน All views** `type` · **is** · `โปรเจกต์` ต้องเหลือ 5 แถว
8. **View แรก: ตาราง** ตั้งชื่อ View ว่า `ทั้งหมด` กด Properties ติ๊ก `status` `owner` `due` แล้วกด Sort เลือก `due` เรียงจากเก่าไปใหม่
9. **View ที่สอง: บอร์ด** กด Add view ตั้งชื่อ `บอร์ดสถานะ` เลือกหน้าตา **Kanban** แล้วกด Group เลือก `status`
10. **เรียงคอลัมน์** ลากหัวคอลัมน์ให้เป็น ยังไม่เริ่ม → กำลังทำ → รอตัดสินใจ → เสร็จ
11. **ทดลองลากการ์ด** ลาก `ทดลองขับออนไลน์` จากกำลังทำไปรอตัดสินใจ แล้วเปิดโน้ตนั้น ดูว่า status เปลี่ยนแล้ว
12. **ส่งรายงานให้หัวหน้า** กลับไป View `ทั้งหมด` กดตัวเลขจำนวนแถว เลือก **Copy to clipboard** แล้ววางใน Claude พร้อม Template 1

---

### ✅ Acceptance Criteria

| เกณฑ์ | ผ่าน ✅ | ไม่ผ่าน ❌ |
| --- | --- | --- |
| Filter | Base แสดงโปรเจกต์ครบ 5 แถว ไม่มีโน้ตอื่นปน | เห็นโน้ตทั้ง Vault หรือโปรเจกต์หายไปบางอัน |
| View ตาราง | มีคอลัมน์ status owner due เรียงตาม due จากเก่าไปใหม่ | ไม่มีคอลัมน์ due หรือเรียงผิดลำดับ |
| View บอร์ด | Kanban แบ่ง 4 คอลัมน์ตาม status เรียงตามลำดับงาน | ไม่ได้ Group by status หรือคอลัมน์สลับที่ |
| แก้จากบอร์ด | ลากการ์ดแล้ว status ในโน้ตเปลี่ยนตาม | ค่าในโน้ตยังเป็นค่าเดิม |
| รายงาน | Claude สรุปได้จากตารางที่ก๊อปไป โดยไม่เติมข้อมูลเอง | วางตารางไม่ได้ หรือสรุปมีข้อมูลที่ไม่อยู่ในตาราง |

---

### 🚨 Common Errors

| ปัญหาที่เจอบ่อย | สาเหตุ | วิธีแก้ทันที |
| --- | --- | --- |
| Base แสดงทุกโน้ตใน Vault | ยังไม่ได้ใส่ Filter | ใส่ Filter ส่วน All views `type` is `โปรเจกต์` |
| โปรเจกต์บางอันไม่ขึ้นในตาราง | สะกดค่า type ไม่ตรง เช่น โปรเจ็กต์ กับ โปรเจกต์ | แก้ค่าในโน้ตนั้นให้ตรงกัน หรือใช้ Template 2 ช่วยตรวจ |
| เรียงตาม due แล้วลำดับแปลก | `due` ยังเป็นชนิด Text | คลิกไอคอนหน้า `due` เปลี่ยนเป็น Date |
| เมนู Layout ไม่มี Kanban | Obsidian รุ่นเก่ากว่า 1.14 | อัปเดต Obsidian ที่ Settings → General |
| Kanban ขึ้นคอลัมน์ None | มีโน้ตที่ไม่มีค่า status | ลากการ์ดจาก None ไปคอลัมน์ที่ถูก หรือกรอก status ในโน้ต |
| แก้ค่าในตารางไปโดยไม่ตั้งใจ | คลิกช่องแล้วพิมพ์ทับ | กด `Ctrl+Z` (Mac: `Cmd+Z`) ทันที |

---

### 📖 Further Reading

- [Introduction to Bases](https://help.obsidian.md/bases) — ภาพรวมของ Bases
- [Create a base](https://help.obsidian.md/bases/create-base) — วิธีสร้างและฝัง Base ในโน้ต
- [Views](https://help.obsidian.md/bases/views) — Filter, Sort, Group และการเพิ่ม View
- [Kanban view](https://help.obsidian.md/bases/views/kanban) — รายละเอียดของบอร์ด Kanban
- [Formulas](https://help.obsidian.md/formulas) — สร้างคอลัมน์คำนวณ

---

### 🔎 อยากรู้เพิ่ม (ข้ามได้)

- **คอลัมน์ "เลยกำหนด"** กด Properties → **Add formula** ตั้งชื่อ `เลยกำหนด` แล้วใส่สูตร `if(due < today() && status != "เสร็จ", "เลยกำหนด", "")` จะได้คอลัมน์ที่ขึ้นคำว่าเลยกำหนดเฉพาะงานที่เลยวันแล้วยังไม่เสร็จ
- **ฝัง Base ไว้ในโน้ต** พิมพ์ `![[ทะเบียนโปรเจกต์.base]]` ในโน้ตไหนก็ได้ เช่น DRIVANA เปิดโน้ตนั้นก็เห็นตารางทันที ถ้าอยากให้แสดง View บอร์ด ใช้ `![[ทะเบียนโปรเจกต์.base#บอร์ดสถานะ]]`
- **ผลรวมท้ายคอลัมน์** คลิกขวาหัวคอลัมน์ เลือก **Summarize…** เช่น นับช่องที่มีค่า (Filled) หรือรวมตัวเลข (Sum) ถ้าคอลัมน์เป็น Number
- **เขียน Filter แบบสูตร** ในเมนู Filter กดปุ่มรูปโค้ด จะเห็นเงื่อนไขเป็นข้อความ เช่น `type == "โปรเจกต์"` หรือกรองตามโฟลเดอร์ด้วย `file.inFolder("Projects")`
- **ไฟล์ `.base` คืออะไร** เป็นไฟล์ข้อความแบบ YAML เก็บ Filter และ View ทั้งหมด ไม่ได้เก็บข้อมูลโน้ต ส่งไฟล์นี้ให้คนอื่น เขาจะได้แค่วิธีแสดงผล ไม่ได้ข้อมูลของเรา

**Prompt เสริม: ออกแบบ Properties สำหรับทะเบียนงานของฉัน**

```prompt claude
ฉันจะใช้ Obsidian Bases ทำทะเบียน [เรื่อง เช่น สัญญากับคู่ค้า / ใบเสนอราคา / งานที่มอบหมายลูกทีม]
หนึ่งโน้ตคือหนึ่งรายการ

ช่วยเสนอ
1. Properties ไม่เกิน 5 ตัว ชื่อเป็นภาษาอังกฤษตัวเล็ก บอกชนิด (Text / Number / Date / Checkbox) และค่าที่อนุญาต ถ้าเป็นตัวเลือก
2. View 2 อันที่หัวหน้าจะเปิดดูบ่อยที่สุด บอกหน้าตา (Table / Kanban / Cards / List) และ Filter, Sort, Group ของแต่ละอัน
3. แม่แบบโน้ต 1 อัน ใส่ Properties เหล่านี้ไว้ระหว่าง --- สองเส้น
ห้ามเพิ่ม Property ที่ไม่ได้ใช้กรอง เรียง หรือจัดกลุ่ม
```

**Prompt เสริม: แปลงรายการงานเป็นโน้ตโปรเจกต์**

```prompt claude
นี่คือรายการงานที่ฉันจดไว้ (หรือก๊อปมาจาก Excel)
ช่วยแปลงเป็นโน้ต Obsidian รายการละ 1 โน้ต ตามแม่แบบนี้

---
type: โปรเจกต์
status: [ยังไม่เริ่ม / กำลังทำ / รอตัดสินใจ / เสร็จ]
owner: [ผู้รับผิดชอบ]
due: [YYYY-MM-DD]
---

กติกา
- แต่ละโน้ตอยู่ในกล่องโค้ดของตัวเอง บรรทัดแรกเหนือกล่องคือชื่อโน้ต ห้ามมีเครื่องหมาย / ในชื่อ
- ค่า status ต้องเป็นหนึ่งใน 4 ค่าข้างบนเท่านั้น
- ข้อมูลไหนไม่มีในรายการ ให้เว้นว่างไว้ ห้ามเดา

[วางรายการงาน]
```
