---
title: "จัดระเบียบโดยไม่ต้องจัดเยอะ: Folder, Tags, Properties, Search"
hours: 3
---

## 📅 สัปดาห์ที่ 3 — จัดระเบียบโดยไม่ต้องจัดเยอะ: Folder, Tags, Properties, Search

### ⏱️ เวลาโดยประมาณ

ศึกษา 1 ชม. + Workshop 2 ชม. = รวม 3 ชม.

---

### 🎯 สิ่งที่ทำได้เมื่อจบสัปดาห์นี้

- เลือกได้ว่าข้อมูลแต่ละอย่างควรเก็บเป็น Folder, Link, Property หรือ Tag
- วางโครงโฟลเดอร์ของ Vault ที่ใช้ได้ทั้งคอร์ส โดยสร้างเท่าที่จำเป็น
- ใส่ **Properties** ชุดแรกให้โน้ตคู่แข่ง แล้วค้นหาด้วย Properties ได้
- ใช้ Search หาโน้ตได้เร็วกว่าการเปิดไล่ทีละโฟลเดอร์

---

### 😊 Jacky ขออธิบายเพิ่มเติมว่า

<figure class="scene-fig"><img src="/courses/obsidian/images/ob-w3.webp" alt="จัดเข้าที่ แล้วติดป้ายให้ค้นเจอ"><figcaption><b>จัดเข้าที่ แล้วติดป้ายให้ค้นเจอ</b><span>โฟลเดอร์บอกว่าอยู่ไหน Properties บอกว่าเป็นอะไร</span></figcaption></figure>

คนที่เริ่มใช้ Obsidian มักเสียเวลาไปกับการจัดโฟลเดอร์ ตั้งโฟลเดอร์ย่อยลึกห้าชั้น คิดอยู่นานว่าโน้ตนี้ควรอยู่ตรงไหน พอผ่านไปสองเดือนก็เลิกจัด เพราะทุกโน้ตเกี่ยวกับหลายเรื่องพร้อมกัน

ทางที่ง่ายกว่าคือ **จัดน้อย ค้นเก่ง** โฟลเดอร์มีไว้แยกชนิดของโน้ตแบบหยาบๆ เท่านั้น ส่วนเรื่องที่เกี่ยวข้องกันใช้ลิงก์จากบทที่แล้ว ข้อมูลที่จะเอาไปกรองหรือทำตารางใส่เป็น Property และเวลาจะหาอะไรก็ใช้ Search

ลองนึกถึงห้องสมุด ชั้นหนังสือแบ่งแค่หมวดใหญ่ แต่บัตรรายการของหนังสือแต่ละเล่มบอกปี ผู้แต่ง และหัวเรื่องไว้ละเอียด คนหาหนังสือเจอเพราะบัตรรายการ ไม่ใช่เพราะชั้นวางแบ่งละเอียด Properties ก็คือบัตรรายการของโน้ตเรา

---

### ⚡ Quick Win (ทดสอบก่อนเริ่ม 5 นาที)

1. เปิดโน้ต `ดีลเลอร์ ข` จากบทที่ 2
2. คลิกบรรทัดแรกสุดของโน้ต (ก่อนบรรทัด `# ดีลเลอร์ ข`) แล้วกด `Ctrl+;` (Mac: `Cmd+;`) จะมีแถว Property ขึ้นมาด้านบน
3. ช่องชื่อพิมพ์ `threat` ช่องค่าพิมพ์ `สูง` แล้วกด Enter
4. กด `Ctrl+Shift+F` (Mac: `Cmd+Shift+F`) เปิด Search แล้วพิมพ์ `[threat:สูง]`

→ ถ้าผลการค้นหาเจอโน้ต `ดีลเลอร์ ข` นับว่าผ่าน Quick Win แล้ว 🎉

เราเพิ่งติดป้าย "ภัยคุกคามสูง" ให้คู่แข่งหนึ่งราย แล้วดึงออกมาได้ทันทีโดยไม่ต้องจำว่าเก็บไว้ไหน ถ้าทำแบบนี้ครบทุกราย คำถามอย่าง "คู่แข่งรายไหนน่ากลัวที่สุด" จะตอบได้ในไม่กี่วินาที

---

### 📖 เนื้อหาหลัก: เครื่องมือจัดระเบียบ 4 อย่าง

#### 1. เก็บข้อมูลไว้ที่ไหนดี

Obsidian มีเครื่องมือจัดระเบียบ 4 อย่าง แต่ละอย่างตอบคำถามคนละแบบ

<!-- fig:w3-where -->
<div class="fig-row fig-row--2"><figure class="fig"><svg viewBox="0 0 360 220" role="img" aria-label="เครื่องมือจัดระเบียบ" xmlns="http://www.w3.org/2000/svg"><title>เครื่องมือจัดระเบียบ</title><rect x="0.5" y="0.5" width="359.0" height="219.0" rx="8" fill="#FFFFFF" stroke="#D5D9DF" stroke-width="1"/><line x1="119.0" y1="1.0" x2="119.0" y2="219.0" stroke="#D5D9DF" stroke-width="1"/><path d="M11 18h4l1.5 1.5h5.5v7h-11z" fill="#A3AAB4"/><text x="27.0" y="26.0" font-size="12" fill="#A3AAB4" font-weight="400" text-anchor="start">Inbox</text><rect x="6.0" y="36.0" width="108.0" height="20.0" rx="4" fill="#F1EBFF" stroke="#7C3AED" stroke-width="1.4"/><path d="M11 42h4l1.5 1.5h5.5v7h-11z" fill="#7C3AED"/><text x="27.0" y="50.0" font-size="12" fill="#7C3AED" font-weight="700" text-anchor="start">Market</text><rect x="6.0" y="60.0" width="108.0" height="20.0" rx="4" fill="#E9ECF0"/><path d="M24 63h6l3 3v8h-9z" fill="none" stroke="#5F6773" stroke-width="1.2"/><text x="39.0" y="74.0" font-size="12" fill="#5F6773" font-weight="400" text-anchor="start">ดีลเลอร์ ข</text><path d="M24 87h6l3 3v8h-9z" fill="none" stroke="#A3AAB4" stroke-width="1.2"/><text x="39.0" y="98.0" font-size="12" fill="#A3AAB4" font-weight="400" text-anchor="start">Brand B</text><path d="M11 114h4l1.5 1.5h5.5v7h-11z" fill="#A3AAB4"/><text x="27.0" y="122.0" font-size="12" fill="#A3AAB4" font-weight="400" text-anchor="start">Meetings</text><text x="131.0" y="30.0" font-size="15" fill="#5F6773" font-weight="700" text-anchor="start">ดีลเลอร์ ข</text><text x="131.0" y="60.0" font-size="12" fill="#A3AAB4" font-weight="400" text-anchor="start">type</text><text x="193.0" y="60.0" font-size="12" fill="#A3AAB4" font-weight="400" text-anchor="start">คู่แข่ง</text><text x="131.0" y="81.0" font-size="12" fill="#A3AAB4" font-weight="400" text-anchor="start">threat</text><text x="193.0" y="81.0" font-size="12" fill="#A3AAB4" font-weight="400" text-anchor="start">สูง</text><line x1="131.0" y1="98.0" x2="348.0" y2="98.0" stroke="#E9ECF0" stroke-width="1"/><text x="131.0" y="122.0" font-size="13" fill="#A3AAB4" font-weight="700" text-anchor="start">ขายอะไร</text><circle cx="134" cy="143" r="2" fill="#A3AAB4"/><text x="142.0" y="147.0" font-size="12.5" fill="#A3AAB4" font-weight="600" text-anchor="start">Brand B</text><text x="131.0" y="176.0" font-size="13" fill="#A3AAB4" font-weight="700" text-anchor="start">ความเคลื่อนไหว</text><rect x="131.0" y="188.0" width="10.0" height="10.0" rx="2" fill="#FFFFFF" stroke="#A3AAB4" stroke-width="1"/><text x="146.0" y="198.0" font-size="12" fill="#A3AAB4" font-weight="400" text-anchor="start">เช็คโปรใหม่</text><rect x="223.0" y="185.0" width="72.0" height="19.0" rx="9" fill="#E9ECF0"/><text x="259.0" y="199.0" font-size="11.5" fill="#A3AAB4" font-weight="600" text-anchor="middle">#followup</text></svg><figcaption><b>Folder: เป็นโน้ตชนิดไหน</b><span>ดีลเลอร์ ข อยู่ในโฟลเดอร์ Market กับโน้ตตลาดอื่นๆ</span></figcaption></figure><figure class="fig"><svg viewBox="0 0 360 220" role="img" aria-label="เครื่องมือจัดระเบียบ" xmlns="http://www.w3.org/2000/svg"><title>เครื่องมือจัดระเบียบ</title><rect x="0.5" y="0.5" width="359.0" height="219.0" rx="8" fill="#FFFFFF" stroke="#D5D9DF" stroke-width="1"/><line x1="119.0" y1="1.0" x2="119.0" y2="219.0" stroke="#D5D9DF" stroke-width="1"/><path d="M11 18h4l1.5 1.5h5.5v7h-11z" fill="#A3AAB4"/><text x="27.0" y="26.0" font-size="12" fill="#A3AAB4" font-weight="400" text-anchor="start">Inbox</text><path d="M11 42h4l1.5 1.5h5.5v7h-11z" fill="#A3AAB4"/><text x="27.0" y="50.0" font-size="12" fill="#A3AAB4" font-weight="400" text-anchor="start">Market</text><rect x="6.0" y="60.0" width="108.0" height="20.0" rx="4" fill="#E9ECF0"/><path d="M24 63h6l3 3v8h-9z" fill="none" stroke="#5F6773" stroke-width="1.2"/><text x="39.0" y="74.0" font-size="12" fill="#5F6773" font-weight="400" text-anchor="start">ดีลเลอร์ ข</text><path d="M24 87h6l3 3v8h-9z" fill="none" stroke="#A3AAB4" stroke-width="1.2"/><text x="39.0" y="98.0" font-size="12" fill="#A3AAB4" font-weight="400" text-anchor="start">Brand B</text><path d="M11 114h4l1.5 1.5h5.5v7h-11z" fill="#A3AAB4"/><text x="27.0" y="122.0" font-size="12" fill="#A3AAB4" font-weight="400" text-anchor="start">Meetings</text><text x="131.0" y="30.0" font-size="15" fill="#5F6773" font-weight="700" text-anchor="start">ดีลเลอร์ ข</text><text x="131.0" y="60.0" font-size="12" fill="#A3AAB4" font-weight="400" text-anchor="start">type</text><text x="193.0" y="60.0" font-size="12" fill="#A3AAB4" font-weight="400" text-anchor="start">คู่แข่ง</text><text x="131.0" y="81.0" font-size="12" fill="#A3AAB4" font-weight="400" text-anchor="start">threat</text><text x="193.0" y="81.0" font-size="12" fill="#A3AAB4" font-weight="400" text-anchor="start">สูง</text><line x1="131.0" y1="98.0" x2="348.0" y2="98.0" stroke="#E9ECF0" stroke-width="1"/><text x="131.0" y="122.0" font-size="13" fill="#A3AAB4" font-weight="700" text-anchor="start">ขายอะไร</text><rect x="133.0" y="131.0" width="76.0" height="22.0" rx="5" fill="#F1EBFF" stroke="#7C3AED" stroke-width="1.4"/><circle cx="134" cy="143" r="2" fill="#A3AAB4"/><text x="142.0" y="147.0" font-size="12.5" fill="#7C3AED" font-weight="600" text-anchor="start">Brand B</text><text x="131.0" y="176.0" font-size="13" fill="#A3AAB4" font-weight="700" text-anchor="start">ความเคลื่อนไหว</text><rect x="131.0" y="188.0" width="10.0" height="10.0" rx="2" fill="#FFFFFF" stroke="#A3AAB4" stroke-width="1"/><text x="146.0" y="198.0" font-size="12" fill="#A3AAB4" font-weight="400" text-anchor="start">เช็คโปรใหม่</text><rect x="223.0" y="185.0" width="72.0" height="19.0" rx="9" fill="#E9ECF0"/><text x="259.0" y="199.0" font-size="11.5" fill="#A3AAB4" font-weight="600" text-anchor="middle">#followup</text></svg><figcaption><b>Link: เกี่ยวกับเรื่องไหน</b><span>ลิงก์ไปโน้ต Brand B ที่คู่แข่งรายนี้ขาย</span></figcaption></figure><figure class="fig"><svg viewBox="0 0 360 220" role="img" aria-label="เครื่องมือจัดระเบียบ" xmlns="http://www.w3.org/2000/svg"><title>เครื่องมือจัดระเบียบ</title><rect x="0.5" y="0.5" width="359.0" height="219.0" rx="8" fill="#FFFFFF" stroke="#D5D9DF" stroke-width="1"/><line x1="119.0" y1="1.0" x2="119.0" y2="219.0" stroke="#D5D9DF" stroke-width="1"/><path d="M11 18h4l1.5 1.5h5.5v7h-11z" fill="#A3AAB4"/><text x="27.0" y="26.0" font-size="12" fill="#A3AAB4" font-weight="400" text-anchor="start">Inbox</text><path d="M11 42h4l1.5 1.5h5.5v7h-11z" fill="#A3AAB4"/><text x="27.0" y="50.0" font-size="12" fill="#A3AAB4" font-weight="400" text-anchor="start">Market</text><rect x="6.0" y="60.0" width="108.0" height="20.0" rx="4" fill="#E9ECF0"/><path d="M24 63h6l3 3v8h-9z" fill="none" stroke="#5F6773" stroke-width="1.2"/><text x="39.0" y="74.0" font-size="12" fill="#5F6773" font-weight="400" text-anchor="start">ดีลเลอร์ ข</text><path d="M24 87h6l3 3v8h-9z" fill="none" stroke="#A3AAB4" stroke-width="1.2"/><text x="39.0" y="98.0" font-size="12" fill="#A3AAB4" font-weight="400" text-anchor="start">Brand B</text><path d="M11 114h4l1.5 1.5h5.5v7h-11z" fill="#A3AAB4"/><text x="27.0" y="122.0" font-size="12" fill="#A3AAB4" font-weight="400" text-anchor="start">Meetings</text><text x="131.0" y="30.0" font-size="15" fill="#5F6773" font-weight="700" text-anchor="start">ดีลเลอร์ ข</text><rect x="125.0" y="40.0" width="229.0" height="50.0" rx="5" fill="#F1EBFF" stroke="#7C3AED" stroke-width="1.4"/><text x="131.0" y="60.0" font-size="12" fill="#5F6773" font-weight="400" text-anchor="start">type</text><text x="193.0" y="60.0" font-size="12" fill="#7C3AED" font-weight="600" text-anchor="start">คู่แข่ง</text><text x="131.0" y="81.0" font-size="12" fill="#5F6773" font-weight="400" text-anchor="start">threat</text><text x="193.0" y="81.0" font-size="12" fill="#7C3AED" font-weight="600" text-anchor="start">สูง</text><line x1="131.0" y1="98.0" x2="348.0" y2="98.0" stroke="#E9ECF0" stroke-width="1"/><text x="131.0" y="122.0" font-size="13" fill="#A3AAB4" font-weight="700" text-anchor="start">ขายอะไร</text><circle cx="134" cy="143" r="2" fill="#A3AAB4"/><text x="142.0" y="147.0" font-size="12.5" fill="#A3AAB4" font-weight="600" text-anchor="start">Brand B</text><text x="131.0" y="176.0" font-size="13" fill="#A3AAB4" font-weight="700" text-anchor="start">ความเคลื่อนไหว</text><rect x="131.0" y="188.0" width="10.0" height="10.0" rx="2" fill="#FFFFFF" stroke="#A3AAB4" stroke-width="1"/><text x="146.0" y="198.0" font-size="12" fill="#A3AAB4" font-weight="400" text-anchor="start">เช็คโปรใหม่</text><rect x="223.0" y="185.0" width="72.0" height="19.0" rx="9" fill="#E9ECF0"/><text x="259.0" y="199.0" font-size="11.5" fill="#A3AAB4" font-weight="600" text-anchor="middle">#followup</text></svg><figcaption><b>Property: ค่าที่จะเอาไปกรอง</b><span>threat: สูง ใช้ค้นหาและทำตารางในบทที่ 5</span></figcaption></figure><figure class="fig"><svg viewBox="0 0 360 220" role="img" aria-label="เครื่องมือจัดระเบียบ" xmlns="http://www.w3.org/2000/svg"><title>เครื่องมือจัดระเบียบ</title><rect x="0.5" y="0.5" width="359.0" height="219.0" rx="8" fill="#FFFFFF" stroke="#D5D9DF" stroke-width="1"/><line x1="119.0" y1="1.0" x2="119.0" y2="219.0" stroke="#D5D9DF" stroke-width="1"/><path d="M11 18h4l1.5 1.5h5.5v7h-11z" fill="#A3AAB4"/><text x="27.0" y="26.0" font-size="12" fill="#A3AAB4" font-weight="400" text-anchor="start">Inbox</text><path d="M11 42h4l1.5 1.5h5.5v7h-11z" fill="#A3AAB4"/><text x="27.0" y="50.0" font-size="12" fill="#A3AAB4" font-weight="400" text-anchor="start">Market</text><rect x="6.0" y="60.0" width="108.0" height="20.0" rx="4" fill="#E9ECF0"/><path d="M24 63h6l3 3v8h-9z" fill="none" stroke="#5F6773" stroke-width="1.2"/><text x="39.0" y="74.0" font-size="12" fill="#5F6773" font-weight="400" text-anchor="start">ดีลเลอร์ ข</text><path d="M24 87h6l3 3v8h-9z" fill="none" stroke="#A3AAB4" stroke-width="1.2"/><text x="39.0" y="98.0" font-size="12" fill="#A3AAB4" font-weight="400" text-anchor="start">Brand B</text><path d="M11 114h4l1.5 1.5h5.5v7h-11z" fill="#A3AAB4"/><text x="27.0" y="122.0" font-size="12" fill="#A3AAB4" font-weight="400" text-anchor="start">Meetings</text><text x="131.0" y="30.0" font-size="15" fill="#5F6773" font-weight="700" text-anchor="start">ดีลเลอร์ ข</text><text x="131.0" y="60.0" font-size="12" fill="#A3AAB4" font-weight="400" text-anchor="start">type</text><text x="193.0" y="60.0" font-size="12" fill="#A3AAB4" font-weight="400" text-anchor="start">คู่แข่ง</text><text x="131.0" y="81.0" font-size="12" fill="#A3AAB4" font-weight="400" text-anchor="start">threat</text><text x="193.0" y="81.0" font-size="12" fill="#A3AAB4" font-weight="400" text-anchor="start">สูง</text><line x1="131.0" y1="98.0" x2="348.0" y2="98.0" stroke="#E9ECF0" stroke-width="1"/><text x="131.0" y="122.0" font-size="13" fill="#A3AAB4" font-weight="700" text-anchor="start">ขายอะไร</text><circle cx="134" cy="143" r="2" fill="#A3AAB4"/><text x="142.0" y="147.0" font-size="12.5" fill="#A3AAB4" font-weight="600" text-anchor="start">Brand B</text><text x="131.0" y="176.0" font-size="13" fill="#A3AAB4" font-weight="700" text-anchor="start">ความเคลื่อนไหว</text><rect x="131.0" y="188.0" width="10.0" height="10.0" rx="2" fill="#FFFFFF" stroke="#A3AAB4" stroke-width="1"/><text x="146.0" y="198.0" font-size="12" fill="#A3AAB4" font-weight="400" text-anchor="start">เช็คโปรใหม่</text><rect x="223.0" y="185.0" width="72.0" height="19.0" rx="9" fill="#F1EBFF" stroke="#7C3AED" stroke-width="1.4"/><text x="259.0" y="199.0" font-size="11.5" fill="#7C3AED" font-weight="600" text-anchor="middle">#followup</text></svg><figcaption><b>Tag: เรื่องที่ต้องตามต่อ</b><span>#followup ใส่ได้ทุกโน้ต คลิกแล้วเห็นทุกจุดที่ต้องตาม</span></figcaption></figure></div>
<!-- /fig -->

| ถ้าอยากรู้ว่า... | ใช้ | ตัวอย่าง |
| --- | --- | --- |
| โน้ตนี้เป็น **ชนิด** อะไร | **Folder** | Meetings, Market |
| โน้ตนี้ **เกี่ยวกับ** เรื่องไหน | **Link** | `[[Brand B]]` `[[ดีลเลอร์ ข]]` |
| ค่าที่จะเอาไป **กรองหรือทำตาราง** | **Property** | threat: สูง · updated: 2026-12-14 |
| เรื่องที่ต้อง **ตามต่อ** กระจายอยู่หลายโน้ต | **Tag** | `#followup` |

กติกาสั้นๆ คือ **ข้อมูลหนึ่งอย่างใช้เครื่องมือเดียว** ถ้าแบรนด์ที่คู่แข่งขายเป็นลิงก์อยู่แล้ว ก็ไม่ต้องทำแท็ก #BrandB ซ้ำ

#### 2. Folder: แยกตามชนิด สร้างเมื่อจำเป็น

โครงด้านล่างคือ Vault ทั้งคอร์ส **สัปดาห์นี้สร้างแค่ 3 โฟลเดอร์แรก** ที่เหลือสร้างตอนถึงบทนั้น

<!-- fig:w3-folders -->
<div class="fig-row fig-row--1"><figure class="fig"><svg viewBox="0 0 360 232" role="img" aria-label="โครงโฟลเดอร์" xmlns="http://www.w3.org/2000/svg"><title>โครงโฟลเดอร์</title><rect x="0.5" y="0.5" width="359.0" height="231.0" rx="8" fill="#FFFFFF" stroke="#D5D9DF" stroke-width="1"/><rect x="1.0" y="1.0" width="358.0" height="30.0" rx="8" fill="#F5F6F8"/><line x1="1.0" y1="31.0" x2="359.0" y2="31.0" stroke="#D5D9DF" stroke-width="1"/><circle cx="14" cy="16" r="4" fill="#E6E8EC"/><circle cx="26" cy="16" r="4" fill="#E6E8EC"/><circle cx="38" cy="16" r="4" fill="#E6E8EC"/><text x="56.0" y="20.0" font-size="12" fill="#5F6773" font-weight="400" text-anchor="start">MyVault</text><rect x="8.0" y="41.0" width="344.0" height="22.0" rx="5" fill="#F1EBFF" stroke="#7C3AED" stroke-width="1.2"/><path d="M18 48h4l1.5 1.5h5.5v7h-11z" fill="#7C3AED"/><text x="38.0" y="56.0" font-size="12.5" fill="#1B1F24" font-weight="600" text-anchor="start">Inbox</text><text x="344.0" y="56.0" font-size="11" fill="#7C3AED" font-weight="400" text-anchor="end">สร้างบทนี้</text><rect x="8.0" y="68.0" width="344.0" height="22.0" rx="5" fill="#F1EBFF" stroke="#7C3AED" stroke-width="1.2"/><path d="M18 75h4l1.5 1.5h5.5v7h-11z" fill="#7C3AED"/><text x="38.0" y="83.0" font-size="12.5" fill="#1B1F24" font-weight="600" text-anchor="start">Meetings</text><text x="344.0" y="83.0" font-size="11" fill="#7C3AED" font-weight="400" text-anchor="end">สร้างบทนี้</text><rect x="8.0" y="95.0" width="344.0" height="22.0" rx="5" fill="#F1EBFF" stroke="#7C3AED" stroke-width="1.2"/><path d="M18 102h4l1.5 1.5h5.5v7h-11z" fill="#7C3AED"/><text x="38.0" y="110.0" font-size="12.5" fill="#1B1F24" font-weight="600" text-anchor="start">Market</text><text x="344.0" y="110.0" font-size="11" fill="#7C3AED" font-weight="400" text-anchor="end">สร้างบทนี้</text><path d="M18 129h4l1.5 1.5h5.5v7h-11z" fill="#A3AAB4"/><text x="38.0" y="137.0" font-size="12.5" fill="#A3AAB4" font-weight="400" text-anchor="start">Daily · Templates</text><text x="344.0" y="137.0" font-size="11" fill="#A3AAB4" font-weight="400" text-anchor="end">บทที่ 4</text><path d="M18 156h4l1.5 1.5h5.5v7h-11z" fill="#A3AAB4"/><text x="38.0" y="164.0" font-size="12.5" fill="#A3AAB4" font-weight="400" text-anchor="start">Projects</text><text x="344.0" y="164.0" font-size="11" fill="#A3AAB4" font-weight="400" text-anchor="end">บทที่ 5</text><path d="M18 183h4l1.5 1.5h5.5v7h-11z" fill="#A3AAB4"/><text x="38.0" y="191.0" font-size="12.5" fill="#A3AAB4" font-weight="400" text-anchor="start">Clippings</text><text x="344.0" y="191.0" font-size="11" fill="#A3AAB4" font-weight="400" text-anchor="end">บทที่ 7</text><path d="M19 207h6l3 3v8h-9z" fill="none" stroke="#5F6773" stroke-width="1.2"/><text x="38.0" y="218.0" font-size="12.5" fill="#5F6773" font-weight="400" text-anchor="start">งานสัปดาห์นี้.md</text><text x="344.0" y="218.0" font-size="11" fill="#A3AAB4" font-weight="400" text-anchor="end">วางชั้นนอกได้</text></svg><figcaption><b>โครงโฟลเดอร์ทั้งคอร์ส</b><span>สีม่วงคือ 3 โฟลเดอร์ที่สร้างสัปดาห์นี้ สีเทาสร้างตอนถึงบทนั้น</span></figcaption></figure></div>
<!-- /fig -->

- **`Inbox`** โน้ตใหม่ที่ยังไม่รู้จะเก็บไหน
- **`Meetings`** โน้ตประชุม
- **`Market`** คู่แข่ง แบรนด์ และกลุ่มลูกค้า

วิธีใช้โฟลเดอร์

- **สร้างโฟลเดอร์** กดไอคอน **New folder** ด้านบนรายการไฟล์ใน Sidebar ซ้าย แล้วพิมพ์ชื่อ
- **ลากโน้ตไปวางในโฟลเดอร์** ได้เลย ลิงก์ไม่พัง เพราะย้ายใน Obsidian
- **ให้โน้ตใหม่ไปลง Inbox เอง** ตั้งที่ Settings → **Files and links** → **Default location for new notes** เลือก In the folder specified below แล้วเลือก `Inbox` สัปดาห์ละครั้งค่อยย้ายโน้ตใน Inbox ไปโฟลเดอร์ที่ถูก
- โน้ตที่เปิดทุกวัน เช่น `งานสัปดาห์นี้` วางไว้ชั้นนอกสุดได้ ไม่ต้องอยู่ในโฟลเดอร์ไหน

#### 3. Properties: บัตรรายการของโน้ต

**Properties** คือข้อมูลสั้นๆ ที่ติดไว้ด้านบนสุดของโน้ต แต่ละแถวมีชื่อกับค่า เช่น `threat: สูง` ในไฟล์จริงเก็บเป็นข้อความระหว่างเส้น `---` สองเส้น ทั้งคนและ AI อ่านออก

<!-- fig:w3-props -->
<div class="fig-row fig-row--2"><figure class="fig"><svg viewBox="0 0 360 196" role="img" aria-label="Properties ในโหมดเขียน" xmlns="http://www.w3.org/2000/svg"><title>Properties ในโหมดเขียน</title><rect x="0.5" y="0.5" width="359.0" height="195.0" rx="8" fill="#FFFFFF" stroke="#D5D9DF" stroke-width="1"/><rect x="1.0" y="1.0" width="358.0" height="28.0" rx="8" fill="#F5F6F8"/><line x1="1.0" y1="29.0" x2="359.0" y2="29.0" stroke="#D5D9DF" stroke-width="1"/><rect x="10.0" y="6.0" width="92.0" height="18.0" rx="4" fill="#FFFFFF" stroke="#D5D9DF" stroke-width="1"/><text x="17.0" y="19.0" font-size="11" fill="#5F6773" font-weight="400" text-anchor="start">ดีลเลอร์ ข</text><path d="M332 21l1-4 8-8 3 3-8 8z" fill="none" stroke="#C9CED6" stroke-width="1.5"/><text x="16.0" y="54.0" font-size="15" fill="#1B1F24" font-weight="700" text-anchor="start">ดีลเลอร์ ข</text><rect x="8.0" y="64.0" width="344.0" height="92.0" rx="6" fill="#F1EBFF" stroke="#7C3AED" stroke-width="1.4"/><text x="18.0" y="82.0" font-size="11" fill="#5F6773" font-weight="700" text-anchor="start">Properties</text><text x="18.0" y="104.0" font-size="10.5" fill="#A3AAB4" font-weight="700" text-anchor="start">Aa</text><text x="40.0" y="104.0" font-size="12" fill="#5F6773" font-weight="400" text-anchor="start">type</text><text x="120.0" y="104.0" font-size="12" fill="#1B1F24" font-weight="600" text-anchor="start">คู่แข่ง</text><text x="18.0" y="125.0" font-size="10.5" fill="#A3AAB4" font-weight="700" text-anchor="start">Aa</text><text x="40.0" y="125.0" font-size="12" fill="#5F6773" font-weight="400" text-anchor="start">threat</text><text x="120.0" y="125.0" font-size="12" fill="#1B1F24" font-weight="600" text-anchor="start">สูง</text><text x="18.0" y="146.0" font-size="10.5" fill="#A3AAB4" font-weight="700" text-anchor="start">▦</text><text x="40.0" y="146.0" font-size="12" fill="#5F6773" font-weight="400" text-anchor="start">updated</text><text x="120.0" y="146.0" font-size="12" fill="#1B1F24" font-weight="600" text-anchor="start">2026-12-14</text><text x="16.0" y="182.0" font-size="13" fill="#A3AAB4" font-weight="700" text-anchor="start">ขายอะไร</text></svg><figcaption><b>ที่เห็นใน Obsidian</b><span>แถว Properties ด้านบนโน้ต แต่ละแถวมีไอคอนชนิด ชื่อ และค่า</span></figcaption></figure><figure class="fig"><svg viewBox="0 0 360 196" role="img" aria-label="Properties ใน Source mode" xmlns="http://www.w3.org/2000/svg"><title>Properties ใน Source mode</title><rect x="0.5" y="0.5" width="359.0" height="195.0" rx="8" fill="#FFFFFF" stroke="#D5D9DF" stroke-width="1"/><rect x="1.0" y="1.0" width="358.0" height="28.0" rx="8" fill="#F5F6F8"/><line x1="1.0" y1="29.0" x2="359.0" y2="29.0" stroke="#D5D9DF" stroke-width="1"/><rect x="10.0" y="6.0" width="92.0" height="18.0" rx="4" fill="#FFFFFF" stroke="#D5D9DF" stroke-width="1"/><text x="17.0" y="19.0" font-size="11" fill="#5F6773" font-weight="400" text-anchor="start">ดีลเลอร์ ข</text><path d="M332 21l1-4 8-8 3 3-8 8z" fill="none" stroke="#C9CED6" stroke-width="1.5"/><text x="16.0" y="56.0" font-size="12.5" text-anchor="start"><tspan fill="#7C3AED" font-weight="700" font-family="ui-monospace, SFMono-Regular, Menlo, Consolas, monospace">---</tspan></text><text x="16.0" y="79.0" font-size="12.5" text-anchor="start"><tspan fill="#5F6773" font-weight="400" font-family="ui-monospace, SFMono-Regular, Menlo, Consolas, monospace">type: </tspan><tspan fill="#1B1F24" font-weight="400" font-family="ui-monospace, SFMono-Regular, Menlo, Consolas, monospace">คู่แข่ง</tspan></text><text x="16.0" y="102.0" font-size="12.5" text-anchor="start"><tspan fill="#5F6773" font-weight="400" font-family="ui-monospace, SFMono-Regular, Menlo, Consolas, monospace">threat: </tspan><tspan fill="#1B1F24" font-weight="400" font-family="ui-monospace, SFMono-Regular, Menlo, Consolas, monospace">สูง</tspan></text><text x="16.0" y="125.0" font-size="12.5" text-anchor="start"><tspan fill="#5F6773" font-weight="400" font-family="ui-monospace, SFMono-Regular, Menlo, Consolas, monospace">updated: </tspan><tspan fill="#1B1F24" font-weight="400" font-family="ui-monospace, SFMono-Regular, Menlo, Consolas, monospace">2026-12-14</tspan></text><text x="16.0" y="148.0" font-size="12.5" text-anchor="start"><tspan fill="#7C3AED" font-weight="700" font-family="ui-monospace, SFMono-Regular, Menlo, Consolas, monospace">---</tspan></text><text x="16.0" y="171.0" font-size="12.5" text-anchor="start"><tspan fill="#A3AAB4" font-weight="400" font-family="ui-monospace, SFMono-Regular, Menlo, Consolas, monospace"># ดีลเลอร์ ข</tspan></text></svg><figcaption><b>ที่อยู่ในไฟล์จริง</b><span>ข้อความระหว่างเส้น --- สองเส้น (ดูได้ใน Source mode)</span></figcaption></figure></div>
<!-- /fig -->

วิธีเพิ่ม Property มี 3 ทาง

1. กด `Ctrl+;` (Mac: `Cmd+;`) ในโน้ต
2. คลิกเมนู ⋯ มุมขวาบนของโน้ต → **Add file property**
3. พิมพ์ `---` ที่บรรทัดแรกสุดของโน้ต แล้วกด Enter

Property แต่ละชื่อมี **ชนิด** (Type) เช่น Text, List, Number, Checkbox, Date คลิกไอคอนหน้าชื่อเพื่อเปลี่ยนชนิดได้ ตั้งครั้งเดียว ใช้ชนิดเดียวกันทั้ง Vault

**Properties ชุดแรกของคอร์สนี้** (ชื่อเป็นภาษาอังกฤษ ค่าเป็นภาษาไทยได้)

| ชื่อ | ชนิด | ใส่ในโน้ต | ค่าที่ใช้ |
| --- | --- | --- | --- |
| `type` | Text | ทุกโน้ตใน Market และ Meetings | คู่แข่ง · แบรนด์ · กลุ่มลูกค้า · ประชุม |
| `threat` | Text | โน้ตคู่แข่ง | สูง · กลาง · ต่ำ |
| `updated` | Date | โน้ตคู่แข่ง | วันที่แก้ข้อมูลล่าสุด |

#### 4. Tags: ป้ายที่ใช้ข้ามโฟลเดอร์

**Tag** คือคำที่ขึ้นต้นด้วย `#` เช่น `#followup` พิมพ์ไว้ตรงไหนของโน้ตก็ได้ คลิกที่แท็กเพื่อดูทุกโน้ตที่มีแท็กเดียวกัน

- ใช้กับเรื่องที่ **กระจายอยู่หลายโน้ตและต้องกลับมาดู** เช่น `#followup` (ต้องตามต่อ) `#idea` (ไอเดียที่ยังไม่ได้ทำ)
- **ห้ามมีเว้นวรรค** ถ้าหลายคำให้ใช้ขีด เช่น `#price-war`
- คอร์สนี้ใช้แท็กภาษาอังกฤษสั้นๆ เพราะต้องสลับแป้นเป็นภาษาอังกฤษเพื่อพิมพ์ `#` อยู่แล้ว
- ดูแท็กทั้งหมดใน Vault ด้วยคำสั่ง **Tags: Show tags** ใน Command palette

#### 5. Search: หาให้เจอโดยไม่ต้องจำ

เปิด Search ด้วยไอคอนแว่นขยายใน Sidebar ซ้าย หรือ `Ctrl+Shift+F` (Mac: `Cmd+Shift+F`) ถ้ารู้ชื่อโน้ตอยู่แล้ว ใช้ **Quick switcher** `Ctrl+O` (Mac: `Cmd+O`) พิมพ์ชื่อบางส่วนแล้วกด Enter เร็วกว่า

<!-- fig:w3-search -->
<div class="fig-row fig-row--2"><figure class="fig"><svg viewBox="0 0 360 190" role="img" aria-label="Search" xmlns="http://www.w3.org/2000/svg"><title>Search</title><rect x="0.5" y="0.5" width="359.0" height="189.0" rx="8" fill="#FFFFFF" stroke="#D5D9DF" stroke-width="1"/><text x="14.0" y="24.0" font-size="12" fill="#1B1F24" font-weight="700" text-anchor="start">Search</text><rect x="10.0" y="34.0" width="340.0" height="28.0" rx="6" fill="#F1EBFF" stroke="#7C3AED" stroke-width="1.4"/><text x="20.0" y="53.0" font-size="13" fill="#5F6773" font-weight="400" text-anchor="start">⌕</text><text x="38.0" y="53.0" font-size="12.5" fill="#7C3AED" font-weight="600" text-anchor="start" font-family="ui-monospace, SFMono-Regular, Menlo, Consolas, monospace">[threat:สูง]</text><text x="14.0" y="84.0" font-size="11" fill="#A3AAB4" font-weight="400" text-anchor="start">2 results</text><text x="20.0" y="108.0" font-size="12" fill="#A3AAB4" font-weight="700" text-anchor="start">▾ ดีลเลอร์ ข</text><text x="34.0" y="123.0" font-size="11.5" fill="#A3AAB4" font-weight="600" text-anchor="start">threat: สูง</text><text x="20.0" y="148.0" font-size="12" fill="#A3AAB4" font-weight="700" text-anchor="start">▾ ดีลเลอร์ ง</text><text x="34.0" y="163.0" font-size="11.5" fill="#A3AAB4" font-weight="600" text-anchor="start">threat: สูง</text></svg><figcaption><b>ช่องค้นหา</b><span>พิมพ์คำหรือคำสั่งค้นหา เช่น [threat:สูง] หา Property ที่มีค่านี้</span></figcaption></figure><figure class="fig"><svg viewBox="0 0 360 190" role="img" aria-label="Search" xmlns="http://www.w3.org/2000/svg"><title>Search</title><rect x="0.5" y="0.5" width="359.0" height="189.0" rx="8" fill="#FFFFFF" stroke="#D5D9DF" stroke-width="1"/><text x="14.0" y="24.0" font-size="12" fill="#1B1F24" font-weight="700" text-anchor="start">Search</text><rect x="10.0" y="34.0" width="340.0" height="28.0" rx="6" fill="#FFFFFF" stroke="#D5D9DF" stroke-width="1"/><text x="20.0" y="53.0" font-size="13" fill="#5F6773" font-weight="400" text-anchor="start">⌕</text><text x="38.0" y="53.0" font-size="12.5" fill="#5F6773" font-weight="600" text-anchor="start" font-family="ui-monospace, SFMono-Regular, Menlo, Consolas, monospace">[threat:สูง]</text><text x="14.0" y="84.0" font-size="11" fill="#5F6773" font-weight="400" text-anchor="start">2 results</text><rect x="10.0" y="92.0" width="340.0" height="36.0" rx="5" fill="#F1EBFF" stroke="#7C3AED" stroke-width="1.2"/><text x="20.0" y="108.0" font-size="12" fill="#1B1F24" font-weight="700" text-anchor="start">▾ ดีลเลอร์ ข</text><text x="34.0" y="123.0" font-size="11.5" fill="#7C3AED" font-weight="600" text-anchor="start">threat: สูง</text><rect x="10.0" y="132.0" width="340.0" height="36.0" rx="5" fill="#F1EBFF" stroke="#7C3AED" stroke-width="1.2"/><text x="20.0" y="148.0" font-size="12" fill="#1B1F24" font-weight="700" text-anchor="start">▾ ดีลเลอร์ ง</text><text x="34.0" y="163.0" font-size="11.5" fill="#7C3AED" font-weight="600" text-anchor="start">threat: สูง</text></svg><figcaption><b>ผลการค้นหา</b><span>บอกจำนวนโน้ตที่เจอ และบรรทัดที่ตรง คลิกเพื่อเปิดโน้ต</span></figcaption></figure></div>
<!-- /fig -->

| พิมพ์ในช่อง Search | ได้อะไร |
| --- | --- |
| `กำไรต่อคัน` | โน้ตที่มีคำนี้ |
| `"ราคาเริ่มต้น"` | โน้ตที่มีวลีนี้ทั้งวลี |
| `EV -ประชุม` | มีคำว่า EV แต่ไม่มีคำว่า ประชุม |
| `path:Market` | เฉพาะโน้ตในโฟลเดอร์ Market |
| `tag:#followup` | โน้ตที่มีแท็ก followup |
| `[threat:สูง]` | โน้ตที่ Property threat เป็น สูง |
| `task-todo:ส่ง` | เช็คลิสต์ที่ยังไม่ติ๊ก และมีคำว่า ส่ง |

ผสมกันได้ เช่น `path:Market [threat:สูง]` หรือ `[type:คู่แข่ง] EV`

---

### 💬 Prompt สำเร็จรูป

#### Template 1: เสนอ Properties ให้โน้ตที่เขียนไว้แล้ว

```prompt claude
ฉันใช้ Obsidian และตั้ง Properties ไว้แบบนี้
- type: คู่แข่ง / แบรนด์ / กลุ่มลูกค้า / ประชุม
- threat: สูง / กลาง / ต่ำ (ใช้กับคู่แข่งเท่านั้น)
- updated: วันที่ รูปแบบ YYYY-MM-DD

อ่านโน้ตด้านล่าง แล้วเสนอค่า Properties ที่ควรใส่ พร้อมเหตุผลข้อละ 1 บรรทัด
ตอบเป็นกล่องโค้ดที่ขึ้นต้นและลงท้ายด้วย --- ให้ฉันวางบนสุดของโน้ตได้เลย
ถ้าข้อมูลในโน้ตไม่พอจะตัดสิน threat ให้ใส่ กลาง แล้วบอกว่าขาดข้อมูลอะไร

[วางเนื้อหาโน้ต]
```

---

### 💼 ทำไมเรื่องนี้สำคัญในงาน

หัวหน้าถามว่า "คู่แข่งรายไหนที่ต้องจับตาที่สุด ข้อมูลอัปเดตล่าสุดเมื่อไหร่" ถ้าโน้ตไม่มี Properties ต้องเปิดอ่านทีละโน้ตแล้วสรุปเอง ถ้ามี ค้นหาครั้งเดียวก็ได้คำตอบ

Properties ยังเป็นพื้นฐานของบทที่ 5 ที่เราจะทำตารางจากโน้ตด้วย Bases และของ Phase 3 ที่ AI จะอ่านค่าเหล่านี้ได้แม่นกว่าอ่านจากย่อหน้ายาวๆ ข้อมูลที่ติดป้ายไว้ชัด ทั้งคนและ AI ใช้ต่อได้ทันที

---

### 🛠️ Workshop — "จัด Vault ครั้งแรก + Properties ชุดแรก"

**โจทย์:** จัดโน้ตจากบทที่ 1–2 เข้าโครงโฟลเดอร์ ใส่ Properties ให้โน้ตใน Market แล้วตอบคำถามจากหัวหน้าด้วย Search

**ขั้นตอน:**

1. **สร้างโฟลเดอร์ 3 อัน** `Inbox` `Meetings` `Market`
2. **ย้ายโน้ต** ลากโน้ตประชุมไป `Meetings` ลาก DRIVANA ดีลเลอร์ทั้ง 4 แบรนด์ทั้ง 3 และกลุ่มลูกค้า 2 อันไป `Market` ส่วน `งานสัปดาห์นี้` `ไอเดีย` `แหล่งข้อมูล` วางไว้ชั้นนอก
3. **ตั้งให้โน้ตใหม่ลง Inbox** ตามหัวข้อ 2 ในเนื้อหาหลัก
4. **ใส่ Properties ให้คู่แข่งทั้ง 4 ราย** ใช้ค่าตามตารางด้านล่าง (ข้อมูลสมมติ) ตัวอย่างใน Source mode ของดีลเลอร์ ข

```obsidian ดีลเลอร์ ข.md
---
type: คู่แข่ง
threat: สูง
updated: 2026-12-14
---
```

| คู่แข่ง | threat | เหตุผลสมมติ |
| --- | --- | --- |
| ดีลเลอร์ ก | กลาง | ลูกค้าครอบครัวทับกับเรา แต่ไม่มี EV |
| ดีลเลอร์ ข | สูง | เปิดโชว์รูม EV ใหม่ใกล้เรา |
| ดีลเลอร์ ค | ต่ำ | เน้นลูกค้าองค์กร ทับกับเราน้อย |
| ดีลเลอร์ ง | สูง | ขาย EV ออนไลน์ ตัดราคาง่าย |

5. **ใส่ `type`** ให้โน้ตที่เหลือใน Market (แบรนด์ · กลุ่มลูกค้า) และโน้ตประชุม (ประชุม) ถ้าไม่แน่ใจให้ใช้ Template 1 ช่วยเสนอ
6. **ใส่แท็ก `#followup`** หลังงานที่ต้องตามในโน้ตประชุม เช่น `- [ ] ขอยอดขายรายโชว์รูมจากฝ่ายขาย #followup`
7. **ตอบคำถามจากหัวหน้าด้วย Search** จดคำค้นหาที่ใช้ไว้ในโน้ตใหม่ชื่อ `คำค้นหาที่ใช้บ่อย`

| คำถามจากหัวหน้า | คำค้นหาของคุณ |
| --- | --- |
| คู่แข่งรายไหน threat สูง | |
| เรื่องไหนที่เรายังค้างตามอยู่ | |
| โน้ตใน Market ไหนพูดถึง EV | |
| งานที่ยังไม่เสร็จที่ต้องส่งอะไรให้ใคร | |

---

### ✅ Acceptance Criteria

| เกณฑ์ | ผ่าน ✅ | ไม่ผ่าน ❌ |
| --- | --- | --- |
| โครงโฟลเดอร์ | มี Inbox, Meetings, Market และโน้ตอยู่ถูกที่ | สร้างโฟลเดอร์ย่อยลึกหลายชั้น หรือยังไม่ได้ย้าย |
| ลิงก์ยังใช้ได้ | หลังย้ายโน้ต คลิกลิงก์ในโน้ต DRIVANA แล้วยังเปิดได้ทุกอัน | มีลิงก์พัง (ย้ายไฟล์จากนอก Obsidian) |
| Properties | คู่แข่งทั้ง 4 รายมี type, threat, updated ครบ | ขาดบางราย หรือ updated ไม่ได้เป็นชนิด Date |
| แท็ก | มี `#followup` อย่างน้อย 2 จุด | ไม่มีแท็ก หรือแท็กมีเว้นวรรค |
| Search | ตอบคำถามจากหัวหน้าได้ครบ 4 ข้อ และจดคำค้นหาไว้ | ตอบได้ไม่ครบ หรือต้องเปิดไล่ทีละโน้ต |

---

### 🚨 Common Errors

| ปัญหาที่เจอบ่อย | สาเหตุ | วิธีแก้ทันที |
| --- | --- | --- |
| พิมพ์ `---` แล้วได้เส้นคั่นแทน Properties | ไม่ได้พิมพ์ที่บรรทัดแรกสุดของโน้ต | ลบเส้นนั้น แล้วไปพิมพ์ `---` ที่บรรทัดแรกสุด ก่อนหัวข้อ `#` |
| `[threat:สูง]` หาไม่เจอ | พิมพ์ชื่อ Property ไม่ตรง หรือมีเว้นวรรคเกินในค่า | เปิดโน้ตดูว่าชื่อสะกดตรงกันทุกตัว เช่น threat ไม่ใช่ Threat |
| วันที่ใน updated เรียงผิด หรือกรองตามวันไม่ได้ | ชนิดของ Property เป็น Text | คลิกไอคอนหน้าชื่อ updated แล้วเปลี่ยนเป็น Date |
| แท็กใช้ไม่ได้ ขึ้นเป็นตัวหนังสือธรรมดา | มีเว้นวรรคในแท็ก หรือเป็นตัวเลขล้วน | ใช้ขีดแทนเว้นวรรค เช่น `#price-war` และต้องมีตัวอักษรอย่างน้อย 1 ตัว |
| Property ชื่อเดียวกันแต่แสดงคนละแบบ | สร้างชื่อคล้ายกัน เช่น type กับ Type | เปิดแผง **All properties** (พิมพ์ all properties ใน Command palette) แล้วคลิกขวาที่ชื่อที่ผิด เลือกเปลี่ยนชื่อให้ตรงกัน ระบบจะแก้ให้ทุกโน้ต |
| โน้ตใหม่ไม่ไป Inbox | ยังไม่ได้ตั้ง Default location for new notes | ตั้งที่ Settings → Files and links |

---

### 📖 Further Reading

- [Properties](https://help.obsidian.md/properties) — ชนิดของ Property และวิธีเขียนในไฟล์
- [Tags](https://help.obsidian.md/tags) — รูปแบบแท็กที่ใช้ได้ และแท็กซ้อนชั้น
- [Search](https://help.obsidian.md/plugins/search) — คำสั่งค้นหาทั้งหมด รวมถึงการค้นจาก Properties
- [Quick switcher](https://help.obsidian.md/plugins/quick-switcher) — เปิดโน้ตจากชื่อด้วยคีย์บอร์ด
- [File explorer](https://help.obsidian.md/plugins/file-explorer) — สร้าง ย้าย และเปลี่ยนชื่อไฟล์และโฟลเดอร์

---

### 🔎 อยากรู้เพิ่ม (ข้ามได้)

- **แท็กซ้อนชั้น** ใช้ `/` เช่น `#followup/sales` และ `#followup/finance` ค้น `tag:#followup` จะเจอทั้งสองแบบ
- **ซ่อน Properties ในโน้ต** ตั้งที่ Settings → Editor → **Properties in document** เลือก Hidden แล้วไปดูที่ Sidebar ขวาแทน
- **เก็บคำค้นหาที่ใช้บ่อย** กดไอคอนสามจุดข้างจำนวนผลการค้นหา แล้วเลือก **Bookmark** หรือใช้วิธีจดไว้ในโน้ตแบบใน Workshop ก็พอ
- **ใส่ลิงก์ใน Property** ทำได้ แต่ต้องมีเครื่องหมายคำพูดครอบ เช่น `brand: "[[Brand B]]"` Obsidian จะใส่ให้เองถ้าพิมพ์ผ่านแถว Property

**โฟลเดอร์ทั้งคอร์ส เก็บอะไร สร้างตอนไหน**

| โฟลเดอร์ | เก็บอะไร | สร้างตอน |
| --- | --- | --- |
| `Inbox` | โน้ตใหม่ที่ยังไม่รู้จะเก็บไหน | บทนี้ |
| `Meetings` | โน้ตประชุม | บทนี้ |
| `Market` | คู่แข่ง แบรนด์ และกลุ่มลูกค้า | บทนี้ |
| `Daily` · `Templates` | บันทึกรายวัน และแม่แบบโน้ต | บทที่ 4 |
| `Projects` | โปรเจกต์ | บทที่ 5 |
| `Clippings` | ข่าวและบทความจากเว็บ | บทที่ 7 |

**ทำไมชื่อโฟลเดอร์เป็นภาษาอังกฤษ**

คอร์สนี้ตั้งชื่อโฟลเดอร์เป็นภาษาอังกฤษ เพราะบางชื่อตรงกับค่าเริ่มต้นของ Obsidian (เช่น `Clippings`) และพิมพ์ใน Prompt ให้ AI ในบทที่ 8 ได้ง่าย

> 💡 **รู้หรือไม่:** Obsidian มี Property ที่ใช้ได้ทันที 3 ชื่อ คือ `tags` (แท็ก), `aliases` (ชื่อเล่นของโน้ต) และ `cssclasses` (ปรับหน้าตาโน้ต) ส่วนชื่ออื่นตั้งเองได้หมด

**Prompt เสริม: ช่วยเขียนคำค้นหาใน Obsidian**

```prompt claude
ช่วยเขียนคำค้นหา (Search) ของ Obsidian ให้หน่อย
สิ่งที่อยากหา: [เช่น คู่แข่งในโฟลเดอร์ Market ที่ threat สูง และพูดถึง EV]
Properties ที่มี: type, threat, updated
แท็กที่ใช้: #followup #idea

ตอบเป็นคำค้นหา 1 บรรทัด แล้วอธิบายทีละส่วนว่าแต่ละส่วนกรองอะไร
ใช้เฉพาะรูปแบบที่ Search ของ Obsidian รองรับ เช่น path: tag: [property:value] และ "วลี"
```

**Prompt เสริม: ตรวจโครงโฟลเดอร์ว่าซับซ้อนเกินไหม**

```prompt claude
นี่คือโฟลเดอร์ใน Vault Obsidian ของฉัน และชนิดโน้ตที่อยู่ในแต่ละโฟลเดอร์
[วางรายชื่อโฟลเดอร์ เช่น Inbox, Meetings, Market, ...]

ช่วยตรวจว่าโครงนี้ซับซ้อนเกินไปไหม
หลักที่ฉันใช้: โฟลเดอร์แยกแค่ชนิดของโน้ต เรื่องที่เกี่ยวข้องใช้ลิงก์ ค่าที่จะกรองใช้ Property
ชี้โฟลเดอร์ที่ควรรวมหรือเปลี่ยนเป็น Property แทน ไม่เกิน 3 ข้อ พร้อมเหตุผล
```
