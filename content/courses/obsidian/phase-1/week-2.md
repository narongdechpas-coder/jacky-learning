---
title: "ลิงก์โน้ตเข้าหากัน: [[ลิงก์]] Backlinks และ Graph"
hours: 3
---

## 📅 สัปดาห์ที่ 2 — ลิงก์โน้ตเข้าหากัน: [[ลิงก์]] Backlinks และ Graph

### ⏱️ เวลาโดยประมาณ

ศึกษา 1 ชม. + Workshop 2 ชม. = รวม 3 ชม.

---

### 🎯 สิ่งที่ทำได้เมื่อจบสัปดาห์นี้

- ลิงก์โน้ตด้วย `[[ ]]` ได้ ทั้งไปโน้ตที่มีอยู่แล้ว และโน้ตที่ยังไม่ได้สร้าง
- ใช้ **Backlinks** ดูว่ามีโน้ตไหนพูดถึงเรื่องนี้บ้าง โดยไม่ต้องค้นหาเอง
- เปิด **Graph view** แล้วชี้ได้ว่าเรื่องไหนถูกพูดถึงมากที่สุด และโน้ตไหนยังลอยอยู่เดี่ยวๆ
- มีโน้ตเรื่องคู่แข่งสมมติ 10 อันที่ลิงก์กัน พร้อมข้อสังเกต 1 ข้อที่ได้จากลิงก์

---

### 😊 Jacky ขออธิบายเพิ่มเติมว่า

<figure class="scene-fig"><img src="/courses/obsidian/images/ob-w2.webp" alt="ลิงก์ทำให้โน้ตหากันเจอ"><figcaption><b>ลิงก์ทำให้โน้ตหากันเจอ</b><span>ดึงเส้นหนึ่ง เห็นเรื่องที่เกี่ยวข้องตามมาทั้งสาย</span></figcaption></figure>

ถ้าเก็บเอกสารแบบแฟ้มในตู้ เวลาจะหาอะไรต้องจำให้ได้ว่าเก็บไว้ลิ้นชักไหน เรื่องเดียวที่เกี่ยวกับหลายแฟ้มก็ต้องเลือกว่าจะเก็บที่ไหนสักที่ แล้วที่เหลือก็ลืมไป

ลิงก์ใน Obsidian ทำงานเหมือนแผนที่รถไฟฟ้า แต่ละสถานีบอกว่าต่อไปที่ไหนได้บ้าง เวลาจด เราแค่ใส่ `[[ ]]` รอบชื่อเรื่องที่พูดถึง เช่น ชื่อคู่แข่ง ชื่อแบรนด์ ชื่อโปรเจกต์ ไม่ต้องคิดว่าจะเก็บไว้แฟ้มไหน

ส่วนที่ทำให้ลิงก์มีค่าคือ **เขียนครั้งเดียว ได้สองทิศ** ถ้าโน้ตประชุมลิงก์ไปหา Brand B พอเปิดโน้ต Brand B ก็เห็นทันทีว่าโน้ตประชุมไหนเคยพูดถึงมัน สะสมไปสักเดือน โน้ตแต่ละอันจะกลายเป็นหน้ารวมข้อมูลของเรื่องนั้นโดยที่เราไม่ต้องรวมเอง

---

### ⚡ Quick Win (ทดสอบก่อนเริ่ม 5 นาที)

1. เปิดโน้ต `ประชุมทีม 2026-12-14` จากบทที่ 1
2. **เปลี่ยนแป้นพิมพ์เป็นภาษาอังกฤษก่อน** (ถ้าเป็นภาษาไทย ปุ่ม `[` จะพิมพ์ได้ตัว บ)
3. ใต้หัวข้อ `## ประเด็น` เพิ่มบรรทัดใหม่ พิมพ์ `- เทียบกับข้อมูลใน [[` แล้วพิมพ์ `DRI` จะมีรายการโน้ตขึ้นมา เลือก **DRIVANA** แล้วกด Enter
4. คลิกคำว่า DRIVANA ที่เป็นลิงก์ Obsidian จะเปิดโน้ต DRIVANA
5. ดู Sidebar ขวา คลิกแท็บ **Backlinks** (ไอคอนลูกศรชี้เข้า)

→ ถ้าในแท็บ Backlinks ของโน้ต DRIVANA เห็นชื่อ `ประชุมทีม 2026-12-14` นับว่าผ่าน Quick Win แล้ว 🎉

เราใส่ลิงก์ไว้ในโน้ตประชุมแค่ครั้งเดียว แต่โน้ต DRIVANA รู้เองว่าถูกพูดถึง นี่คือสิ่งที่จะใช้ตลอดคอร์ส

---

### 📖 เนื้อหาหลัก: ลิงก์ที่ทำให้โน้ตหากันเจอ

#### 1. ลิงก์ด้วย `[[ ]]`

**ลิงก์ภายใน (Internal link)** คือการชี้จากโน้ตหนึ่งไปอีกโน้ตหนึ่ง เขียนแบบนี้ `[[ชื่อโน้ต]]`

<!-- fig:w2-link -->
<div class="fig-row fig-row--2"><figure class="fig"><svg viewBox="0 0 360 176" role="img" aria-label="พิมพ์ [[ แล้วเลือกโน้ต" xmlns="http://www.w3.org/2000/svg"><title>พิมพ์ [[ แล้วเลือกโน้ต</title><rect x="0.5" y="0.5" width="359.0" height="175.0" rx="8" fill="#FFFFFF" stroke="#D5D9DF" stroke-width="1"/><rect x="1.0" y="1.0" width="358.0" height="28.0" rx="8" fill="#F5F6F8"/><line x1="1.0" y1="29.0" x2="359.0" y2="29.0" stroke="#D5D9DF" stroke-width="1"/><rect x="10.0" y="6.0" width="92.0" height="18.0" rx="4" fill="#FFFFFF" stroke="#D5D9DF" stroke-width="1"/><text x="17.0" y="19.0" font-size="11" fill="#5F6773" font-weight="400" text-anchor="start">ดีลเลอร์ ง</text><path d="M332 21l1-4 8-8 3 3-8 8z" fill="none" stroke="#C9CED6" stroke-width="1.5"/><text x="16.0" y="58.0" font-size="12.5" text-anchor="start"><tspan fill="#1B1F24" font-weight="400">- ขายรถ </tspan><tspan fill="#1B1F24" font-weight="400" font-family="ui-monospace, SFMono-Regular, Menlo, Consolas, monospace">[[Brand</tspan></text><rect x="126.0" y="46.0" width="1.6" height="15" fill="#7C3AED"/><rect x="60.0" y="68.0" width="200.0" height="92.0" rx="6" fill="#FFFFFF" stroke="#7C3AED" stroke-width="1.5"/><path d="M72 79h6l3 3v8h-9z" fill="none" stroke="#5F6773" stroke-width="1.2"/><text x="90.0" y="90.0" font-size="12.5" fill="#1B1F24" font-weight="400" text-anchor="start">Brand A</text><rect x="64.0" y="101.0" width="192.0" height="22.0" rx="4" fill="#F1EBFF"/><path d="M72 105h6l3 3v8h-9z" fill="none" stroke="#7C3AED" stroke-width="1.2"/><text x="90.0" y="116.0" font-size="12.5" fill="#1B1F24" font-weight="600" text-anchor="start">Brand B</text><path d="M72 131h6l3 3v8h-9z" fill="none" stroke="#5F6773" stroke-width="1.2"/><text x="90.0" y="142.0" font-size="12.5" fill="#1B1F24" font-weight="400" text-anchor="start">Brand C</text><text x="256.0" y="116.0" font-size="11" fill="#7C3AED" font-weight="600" text-anchor="end">Enter</text></svg><figcaption><b>พิมพ์ [[ แล้วเลือกจากรายการ</b><span>พิมพ์ชื่อบางส่วน รายการโน้ตที่ตรงกันจะขึ้นมา กด Enter เพื่อใส่ลิงก์</span></figcaption></figure><figure class="fig"><svg viewBox="0 0 360 166" role="img" aria-label="ลิงก์ที่ยังไม่มีโน้ต" xmlns="http://www.w3.org/2000/svg"><title>ลิงก์ที่ยังไม่มีโน้ต</title><rect x="0.5" y="0.5" width="359.0" height="165.0" rx="8" fill="#FFFFFF" stroke="#D5D9DF" stroke-width="1"/><rect x="1.0" y="1.0" width="358.0" height="28.0" rx="8" fill="#F5F6F8"/><line x1="1.0" y1="29.0" x2="359.0" y2="29.0" stroke="#D5D9DF" stroke-width="1"/><rect x="10.0" y="6.0" width="92.0" height="18.0" rx="4" fill="#FFFFFF" stroke="#D5D9DF" stroke-width="1"/><text x="17.0" y="19.0" font-size="11" fill="#5F6773" font-weight="400" text-anchor="start">ดีลเลอร์ ค</text><path d="M332 21l1-4 8-8 3 3-8 8z" fill="none" stroke="#C9CED6" stroke-width="1.5"/><text x="16.0" y="60.0" font-size="14" fill="#1B1F24" font-weight="700" text-anchor="start">ขายอะไร</text><circle cx="19" cy="80" r="2" fill="#1B1F24"/><text x="27.0" y="84.0" font-size="12.5" fill="#5F6773" font-weight="600" text-anchor="start">Brand B</text><line x1="27.0" y1="87.0" x2="79.0" y2="87.0" stroke="#C9CED6" stroke-width="1"/><text x="16.0" y="114.0" font-size="14" fill="#1B1F24" font-weight="700" text-anchor="start">ลูกค้าที่เน้น</text><rect x="10.0" y="122.0" width="210.0" height="24.0" rx="5" fill="#F1EBFF" stroke="#7C3AED" stroke-width="1.2"/><circle cx="19" cy="134" r="2" fill="#1B1F24"/><text x="27" y="138" font-size="12.5" fill="#7C3AED" font-weight="600" opacity=".55">องค์กรและ SME</text><text x="232.0" y="138.0" font-size="11.5" fill="#7C3AED" font-weight="600" text-anchor="start">← ยังไม่มีโน้ต</text></svg><figcaption><b>ลิงก์ไปโน้ตที่ยังไม่มี</b><span>แสดงเป็นสีจาง คลิกแล้ว Obsidian สร้างโน้ตชื่อนั้นให้ทันที</span></figcaption></figure></div>
<!-- /fig -->

วิธีสร้างลิงก์มี 2 แบบ

1. **พิมพ์ `[[`** แล้วพิมพ์ชื่อโน้ตบางส่วน เลือกจากรายการที่ขึ้นมา แล้วกด Enter
2. **ลากเลือกคำที่มีอยู่แล้ว** แล้วพิมพ์ `[[` Obsidian จะครอบคำนั้นเป็นลิงก์ให้

ลิงก์ไปโน้ตที่ **ยังไม่มี** ก็ได้ ลิงก์จะเป็นสีจาง คลิกเมื่อไหร่ Obsidian สร้างโน้ตใหม่ชื่อนั้นให้ทันที เวลาจดประชุมจึงลิงก์ไปก่อนได้เลย แล้วค่อยกลับมาเติมเนื้อหาทีหลัง

#### 2. เปลี่ยนชื่อได้ ลิงก์ไม่พัง

- **เปลี่ยนชื่อโน้ตใน Obsidian** (กด `F2` หรือคลิกชื่อด้านบนโน้ต) แล้วลิงก์ทุกจุดที่ชี้มาหาโน้ตนี้จะเปลี่ยนตามให้เอง
- **อย่าเปลี่ยนชื่อไฟล์จาก File Explorer หรือ Finder** เพราะ Obsidian จะไม่รู้ว่านี่คือการเปลี่ยนชื่อ ลิงก์เดิมจะชี้ไปโน้ตที่ไม่มีอยู่แล้ว
- **อยากให้ลิงก์แสดงคำอื่น** ใช้ `|` เช่น `[[ย้ายมาใช้ EV|EV]]` ลิงก์ไปโน้ต ย้ายมาใช้ EV แต่ในประโยคแสดงคำว่า EV
- **ลิงก์ไปหัวข้อในโน้ต** ใช้ `#` เช่น `[[DRIVANA#ลูกค้า]]` คลิกแล้วกระโดดไปที่หัวข้อนั้นเลย

#### 3. Backlinks: ใครพูดถึงโน้ตนี้บ้าง

**Backlink** คือลิงก์จากโน้ตอื่นที่ชี้มาหาโน้ตที่เปิดอยู่ ดูได้ที่แท็บ **Backlinks** ใน Sidebar ขวา แบ่งเป็น 2 ส่วน

<!-- fig:w2-backlinks -->
<div class="fig-row fig-row--2"><figure class="fig"><svg viewBox="0 0 360 220" role="img" aria-label="Backlinks" xmlns="http://www.w3.org/2000/svg"><title>Backlinks</title><rect x="0.5" y="0.5" width="359.0" height="219.0" rx="8" fill="#FFFFFF" stroke="#D5D9DF" stroke-width="1"/><path d="M9 12h6l3 3v8h-9z" fill="none" stroke="#A3AAB4" stroke-width="1.2"/><text x="23.0" y="22.0" font-size="11.5" fill="#A3AAB4" font-weight="400" text-anchor="start">Brand A</text><rect x="4.0" y="29.0" width="96.0" height="17.0" rx="3" fill="#E9ECF0"/><path d="M9 31h6l3 3v8h-9z" fill="none" stroke="#A3AAB4" stroke-width="1.2"/><text x="23.0" y="41.0" font-size="11.5" fill="#A3AAB4" font-weight="400" text-anchor="start">Brand B</text><path d="M9 50h6l3 3v8h-9z" fill="none" stroke="#A3AAB4" stroke-width="1.2"/><text x="23.0" y="60.0" font-size="11.5" fill="#A3AAB4" font-weight="400" text-anchor="start">Brand C</text><path d="M9 69h6l3 3v8h-9z" fill="none" stroke="#A3AAB4" stroke-width="1.2"/><text x="23.0" y="79.0" font-size="11.5" fill="#A3AAB4" font-weight="400" text-anchor="start">DRIVANA</text><path d="M9 88h6l3 3v8h-9z" fill="none" stroke="#A3AAB4" stroke-width="1.2"/><text x="23.0" y="98.0" font-size="11.5" fill="#A3AAB4" font-weight="400" text-anchor="start">ดีลเลอร์ ข</text><path d="M9 107h6l3 3v8h-9z" fill="none" stroke="#A3AAB4" stroke-width="1.2"/><text x="23.0" y="117.0" font-size="11.5" fill="#A3AAB4" font-weight="400" text-anchor="start">ไอเดีย</text><line x1="6.0" y1="196.0" x2="98.0" y2="196.0" stroke="#E9ECF0" stroke-width="1"/><text x="10.0" y="211.0" font-size="11.5" fill="#A3AAB4" font-weight="600" text-anchor="start">▾ MyVault</text><line x1="104.0" y1="1.0" x2="104.0" y2="219.0" stroke="#D5D9DF" stroke-width="1"/><rect x="112.0" y="6.0" width="60.4" height="18.0" rx="4" fill="#F5F6F8" stroke="#D5D9DF" stroke-width="1"/><text x="118.0" y="19.0" font-size="11" fill="#A3AAB4" font-weight="400" text-anchor="start">Brand B</text><line x1="104.0" y1="198.0" x2="359.0" y2="198.0" stroke="#E9ECF0" stroke-width="1"/><rect x="105.0" y="30.0" width="134.0" height="167.0" rx="0" fill="#FFFFFF"/><text x="116.0" y="50.0" font-size="15" fill="#A3AAB4" font-weight="700" text-anchor="start">Brand B</text><text x="116.0" y="74.0" font-size="12" fill="#A3AAB4" font-weight="400" text-anchor="start">EV ผู้ผลิตใหม่</text><text x="116.0" y="94.0" font-size="12" fill="#A3AAB4" font-weight="400" text-anchor="start">รุ่นใหม่ออกทุกปี</text><rect x="241.0" y="1.0" width="118.0" height="197.0" rx="0" fill="#FFFFFF"/><line x1="240.0" y1="1.0" x2="240.0" y2="219.0" stroke="#D5D9DF" stroke-width="1"/><text x="250.0" y="22.0" font-size="12" fill="#1B1F24" font-weight="700" text-anchor="start">Backlinks</text><rect x="244.0" y="29.0" width="112.0" height="78.0" rx="5" fill="#F1EBFF" stroke="#7C3AED" stroke-width="1.5"/><text x="250.0" y="44.0" font-size="11" fill="#5F6773" font-weight="600" text-anchor="start">▾ Linked mentions</text><text x="260.0" y="63.0" font-size="11.5" fill="#7C3AED" font-weight="600" text-anchor="start">DRIVANA</text><text x="260.0" y="81.0" font-size="11.5" fill="#7C3AED" font-weight="600" text-anchor="start">ดีลเลอร์ ข</text><text x="260.0" y="99.0" font-size="11.5" fill="#7C3AED" font-weight="600" text-anchor="start">ดีลเลอร์ ง</text><text x="250.0" y="129.0" font-size="11" fill="#A3AAB4" font-weight="600" text-anchor="start">▾ Unlinked mentions</text><text x="260.0" y="148.0" font-size="11.5" fill="#A3AAB4" font-weight="400" text-anchor="start">ไอเดีย</text></svg><figcaption><b>Linked mentions</b><span>โน้ตที่ลิงก์มาหา Brand B แล้ว คลิกชื่อเพื่อเปิดโน้ตนั้น</span></figcaption></figure><figure class="fig"><svg viewBox="0 0 360 220" role="img" aria-label="Backlinks" xmlns="http://www.w3.org/2000/svg"><title>Backlinks</title><rect x="0.5" y="0.5" width="359.0" height="219.0" rx="8" fill="#FFFFFF" stroke="#D5D9DF" stroke-width="1"/><path d="M9 12h6l3 3v8h-9z" fill="none" stroke="#A3AAB4" stroke-width="1.2"/><text x="23.0" y="22.0" font-size="11.5" fill="#A3AAB4" font-weight="400" text-anchor="start">Brand A</text><rect x="4.0" y="29.0" width="96.0" height="17.0" rx="3" fill="#E9ECF0"/><path d="M9 31h6l3 3v8h-9z" fill="none" stroke="#A3AAB4" stroke-width="1.2"/><text x="23.0" y="41.0" font-size="11.5" fill="#A3AAB4" font-weight="400" text-anchor="start">Brand B</text><path d="M9 50h6l3 3v8h-9z" fill="none" stroke="#A3AAB4" stroke-width="1.2"/><text x="23.0" y="60.0" font-size="11.5" fill="#A3AAB4" font-weight="400" text-anchor="start">Brand C</text><path d="M9 69h6l3 3v8h-9z" fill="none" stroke="#A3AAB4" stroke-width="1.2"/><text x="23.0" y="79.0" font-size="11.5" fill="#A3AAB4" font-weight="400" text-anchor="start">DRIVANA</text><path d="M9 88h6l3 3v8h-9z" fill="none" stroke="#A3AAB4" stroke-width="1.2"/><text x="23.0" y="98.0" font-size="11.5" fill="#A3AAB4" font-weight="400" text-anchor="start">ดีลเลอร์ ข</text><path d="M9 107h6l3 3v8h-9z" fill="none" stroke="#A3AAB4" stroke-width="1.2"/><text x="23.0" y="117.0" font-size="11.5" fill="#A3AAB4" font-weight="400" text-anchor="start">ไอเดีย</text><line x1="6.0" y1="196.0" x2="98.0" y2="196.0" stroke="#E9ECF0" stroke-width="1"/><text x="10.0" y="211.0" font-size="11.5" fill="#A3AAB4" font-weight="600" text-anchor="start">▾ MyVault</text><line x1="104.0" y1="1.0" x2="104.0" y2="219.0" stroke="#D5D9DF" stroke-width="1"/><rect x="112.0" y="6.0" width="60.4" height="18.0" rx="4" fill="#F5F6F8" stroke="#D5D9DF" stroke-width="1"/><text x="118.0" y="19.0" font-size="11" fill="#A3AAB4" font-weight="400" text-anchor="start">Brand B</text><line x1="104.0" y1="198.0" x2="359.0" y2="198.0" stroke="#E9ECF0" stroke-width="1"/><rect x="105.0" y="30.0" width="134.0" height="167.0" rx="0" fill="#FFFFFF"/><text x="116.0" y="50.0" font-size="15" fill="#A3AAB4" font-weight="700" text-anchor="start">Brand B</text><text x="116.0" y="74.0" font-size="12" fill="#A3AAB4" font-weight="400" text-anchor="start">EV ผู้ผลิตใหม่</text><text x="116.0" y="94.0" font-size="12" fill="#A3AAB4" font-weight="400" text-anchor="start">รุ่นใหม่ออกทุกปี</text><rect x="241.0" y="1.0" width="118.0" height="197.0" rx="0" fill="#FFFFFF"/><line x1="240.0" y1="1.0" x2="240.0" y2="219.0" stroke="#D5D9DF" stroke-width="1"/><text x="250.0" y="22.0" font-size="12" fill="#1B1F24" font-weight="700" text-anchor="start">Backlinks</text><text x="250.0" y="44.0" font-size="11" fill="#A3AAB4" font-weight="600" text-anchor="start">▾ Linked mentions</text><text x="260.0" y="63.0" font-size="11.5" fill="#A3AAB4" font-weight="400" text-anchor="start">DRIVANA</text><text x="260.0" y="81.0" font-size="11.5" fill="#A3AAB4" font-weight="400" text-anchor="start">ดีลเลอร์ ข</text><text x="260.0" y="99.0" font-size="11.5" fill="#A3AAB4" font-weight="400" text-anchor="start">ดีลเลอร์ ง</text><rect x="244.0" y="114.0" width="112.0" height="42.0" rx="5" fill="#F1EBFF" stroke="#7C3AED" stroke-width="1.5"/><text x="250.0" y="129.0" font-size="11" fill="#5F6773" font-weight="600" text-anchor="start">▾ Unlinked mentions</text><text x="260.0" y="148.0" font-size="11.5" fill="#7C3AED" font-weight="600" text-anchor="start">ไอเดีย</text><rect x="318.0" y="136.0" width="32.0" height="16.0" rx="4" fill="#FFFFFF" stroke="#7C3AED" stroke-width="1"/><text x="334.0" y="148.0" font-size="10.5" fill="#7C3AED" font-weight="700" text-anchor="middle">Link</text></svg><figcaption><b>Unlinked mentions</b><span>โน้ตที่พิมพ์คำว่า Brand B แต่ยังไม่ลิงก์ กด Link เพื่อเปลี่ยนเป็นลิงก์</span></figcaption></figure></div>
<!-- /fig -->

- **Linked mentions** โน้ตที่ใส่ลิงก์มาหาโน้ตนี้แล้ว เห็นประโยคที่พูดถึงด้วย ไม่ต้องเปิดทีละโน้ต
- **Unlinked mentions** โน้ตที่พิมพ์ชื่อโน้ตนี้ไว้แต่ยังไม่ได้ใส่ลิงก์ กดปุ่ม **Link** ข้างบรรทัดนั้นเพื่อเปลี่ยนเป็นลิงก์ได้ทันที

ถ้าไม่เห็นแท็บ Backlinks ให้เปิด Command palette (`Ctrl+P` / Mac: `Cmd+P`) แล้วเลือกคำสั่ง **Backlinks: Show backlinks**

> 💡 **รู้หรือไม่:** แท็บข้างๆ คือ **Outgoing links** ทำกลับกัน คือแสดงลิงก์ที่โน้ตนี้ชี้ออกไป และเสนอคำในโน้ตที่ตรงกับชื่อโน้ตอื่นแต่ยังไม่ได้ลิงก์

#### 4. Graph view: เห็นทั้ง Vault ในภาพเดียว

**Graph view** วาดโน้ตทุกอันเป็นวงกลม และวาดลิงก์เป็นเส้น เปิดด้วยคำสั่ง **Graph view: Open graph view** ใน Command palette (หรือไอคอน Graph ที่ Ribbon ถ้าเปิด Ribbon ไว้)

<!-- fig:w2-graph -->
<div class="fig-row fig-row--2"><figure class="fig"><svg viewBox="0 0 360 220" role="img" aria-label="Graph view" xmlns="http://www.w3.org/2000/svg"><title>Graph view</title><rect x="0.5" y="0.5" width="359.0" height="219.0" rx="8" fill="#FFFFFF" stroke="#D5D9DF" stroke-width="1"/><line x1="182.0" y1="106.0" x2="66.0" y2="148.0" stroke="#E9ECF0" stroke-width="1"/><line x1="182.0" y1="106.0" x2="298.0" y2="148.0" stroke="#E9ECF0" stroke-width="1"/><line x1="182.0" y1="106.0" x2="182.0" y2="172.0" stroke="#E9ECF0" stroke-width="1"/><line x1="182.0" y1="106.0" x2="262.0" y2="84.0" stroke="#7C3AED" stroke-width="1.6"/><line x1="182.0" y1="106.0" x2="104.0" y2="84.0" stroke="#E9ECF0" stroke-width="1"/><line x1="182.0" y1="106.0" x2="112.0" y2="30.0" stroke="#E9ECF0" stroke-width="1"/><line x1="182.0" y1="106.0" x2="42.0" y2="192.0" stroke="#E9ECF0" stroke-width="1"/><line x1="176.0" y1="40.0" x2="182.0" y2="106.0" stroke="#E9ECF0" stroke-width="1"/><line x1="176.0" y1="40.0" x2="262.0" y2="84.0" stroke="#7C3AED" stroke-width="1.6"/><line x1="34.0" y1="100.0" x2="66.0" y2="148.0" stroke="#E9ECF0" stroke-width="1"/><line x1="34.0" y1="100.0" x2="104.0" y2="84.0" stroke="#E9ECF0" stroke-width="1"/><line x1="322.0" y1="46.0" x2="298.0" y2="148.0" stroke="#E9ECF0" stroke-width="1"/><line x1="322.0" y1="46.0" x2="262.0" y2="84.0" stroke="#7C3AED" stroke-width="1.6"/><line x1="322.0" y1="46.0" x2="182.0" y2="106.0" stroke="#E9ECF0" stroke-width="1"/><line x1="114.0" y1="196.0" x2="66.0" y2="148.0" stroke="#E9ECF0" stroke-width="1"/><line x1="114.0" y1="196.0" x2="182.0" y2="172.0" stroke="#E9ECF0" stroke-width="1"/><line x1="114.0" y1="196.0" x2="104.0" y2="84.0" stroke="#E9ECF0" stroke-width="1"/><line x1="114.0" y1="196.0" x2="42.0" y2="192.0" stroke="#E9ECF0" stroke-width="1"/><line x1="252.0" y1="196.0" x2="298.0" y2="148.0" stroke="#E9ECF0" stroke-width="1"/><line x1="252.0" y1="196.0" x2="182.0" y2="172.0" stroke="#E9ECF0" stroke-width="1"/><line x1="252.0" y1="196.0" x2="262.0" y2="84.0" stroke="#7C3AED" stroke-width="1.6"/><circle cx="182" cy="106" r="7.2" fill="#C9CED6" stroke="#C9CED6" stroke-width="0"/><circle cx="176" cy="40" r="4.0" fill="#C9CED6" stroke="#C9CED6" stroke-width="0"/><circle cx="262" cy="84" r="10.4" fill="#7C3AED" stroke="#7C3AED" stroke-width="0"/><text x="262.0" y="68.6" font-size="11.5" fill="#7C3AED" font-weight="600" text-anchor="middle">ย้ายมาใช้ EV</text><circle cx="104" cy="84" r="8.8" fill="#C9CED6" stroke="#C9CED6" stroke-width="0"/><circle cx="66" cy="148" r="8.8" fill="#C9CED6" stroke="#C9CED6" stroke-width="0"/><circle cx="298" cy="148" r="8.8" fill="#C9CED6" stroke="#C9CED6" stroke-width="0"/><circle cx="182" cy="172" r="8.8" fill="#C9CED6" stroke="#C9CED6" stroke-width="0"/><circle cx="34" cy="100" r="4.0" fill="#C9CED6" stroke="#C9CED6" stroke-width="0"/><circle cx="322" cy="46" r="4.0" fill="#C9CED6" stroke="#C9CED6" stroke-width="0"/><circle cx="114" cy="196" r="4.0" fill="#C9CED6" stroke="#C9CED6" stroke-width="0"/><circle cx="252" cy="196" r="4.0" fill="#C9CED6" stroke="#C9CED6" stroke-width="0"/><circle cx="112" cy="30" r="5.6" fill="#FFFFFF" stroke="#C9CED6" stroke-width="1.5"/><circle cx="42" cy="192" r="7.2" fill="#FFFFFF" stroke="#C9CED6" stroke-width="1.5"/><circle cx="330" cy="102" r="4.0" fill="#C9CED6" stroke="#C9CED6" stroke-width="0"/><circle cx="28" cy="30" r="4.0" fill="#C9CED6" stroke="#C9CED6" stroke-width="0"/><circle cx="250" cy="22" r="4.0" fill="#C9CED6" stroke="#C9CED6" stroke-width="0"/></svg><figcaption><b>Graph view: วงใหญ่ = ถูกลิงก์ถึงเยอะ</b><span>ในเคสนี้คือโน้ต ย้ายมาใช้ EV มีโน้ตลิงก์มา 4 อัน วงกลมกลวงคือลิงก์ที่ยังไม่มีโน้ต</span></figcaption></figure><figure class="fig"><svg viewBox="0 0 360 220" role="img" aria-label="Local graph" xmlns="http://www.w3.org/2000/svg"><title>Local graph</title><rect x="0.5" y="0.5" width="359.0" height="219.0" rx="8" fill="#FFFFFF" stroke="#D5D9DF" stroke-width="1"/><line x1="180.0" y1="112.0" x2="78.0" y2="70.0" stroke="#C4B0F7" stroke-width="1.6"/><line x1="180.0" y1="112.0" x2="286.0" y2="66.0" stroke="#C4B0F7" stroke-width="1.6"/><line x1="180.0" y1="112.0" x2="92.0" y2="172.0" stroke="#C4B0F7" stroke-width="1.6"/><line x1="180.0" y1="112.0" x2="276.0" y2="170.0" stroke="#C4B0F7" stroke-width="1.6"/><circle cx="78" cy="70" r="7.0" fill="#5F6773" stroke="#5F6773" stroke-width="0"/><text x="78.0" y="90.0" font-size="11.5" fill="#5F6773" font-weight="600" text-anchor="middle">DRIVANA</text><circle cx="286" cy="66" r="7.0" fill="#5F6773" stroke="#5F6773" stroke-width="0"/><text x="286.0" y="86.0" font-size="11.5" fill="#5F6773" font-weight="600" text-anchor="middle">ประชุมทีม</text><circle cx="92" cy="172" r="7.0" fill="#5F6773" stroke="#5F6773" stroke-width="0"/><text x="92.0" y="192.0" font-size="11.5" fill="#5F6773" font-weight="600" text-anchor="middle">ดีลเลอร์ ข</text><circle cx="276" cy="170" r="7.0" fill="#5F6773" stroke="#5F6773" stroke-width="0"/><text x="276.0" y="190.0" font-size="11.5" fill="#5F6773" font-weight="600" text-anchor="middle">ดีลเลอร์ ง</text><circle cx="180" cy="112" r="11.0" fill="#7C3AED" stroke="#7C3AED" stroke-width="0"/><text x="180.0" y="136.0" font-size="11.5" fill="#7C3AED" font-weight="600" text-anchor="middle">ย้ายมาใช้ EV</text></svg><figcaption><b>Local graph</b><span>เฉพาะโน้ตที่ต่อกับโน้ตที่เปิดอยู่ อ่านง่ายกว่าดูทั้ง Vault</span></figcaption></figure><figure class="fig"><svg viewBox="0 0 360 220" role="img" aria-label="Orphan" xmlns="http://www.w3.org/2000/svg"><title>Orphan</title><rect x="0.5" y="0.5" width="359.0" height="219.0" rx="8" fill="#FFFFFF" stroke="#D5D9DF" stroke-width="1"/><line x1="182.0" y1="106.0" x2="66.0" y2="148.0" stroke="#E9ECF0" stroke-width="1"/><line x1="182.0" y1="106.0" x2="298.0" y2="148.0" stroke="#E9ECF0" stroke-width="1"/><line x1="182.0" y1="106.0" x2="182.0" y2="172.0" stroke="#E9ECF0" stroke-width="1"/><line x1="182.0" y1="106.0" x2="262.0" y2="84.0" stroke="#E9ECF0" stroke-width="1"/><line x1="182.0" y1="106.0" x2="104.0" y2="84.0" stroke="#E9ECF0" stroke-width="1"/><line x1="182.0" y1="106.0" x2="112.0" y2="30.0" stroke="#E9ECF0" stroke-width="1"/><line x1="182.0" y1="106.0" x2="42.0" y2="192.0" stroke="#E9ECF0" stroke-width="1"/><line x1="176.0" y1="40.0" x2="182.0" y2="106.0" stroke="#E9ECF0" stroke-width="1"/><line x1="176.0" y1="40.0" x2="262.0" y2="84.0" stroke="#E9ECF0" stroke-width="1"/><line x1="34.0" y1="100.0" x2="66.0" y2="148.0" stroke="#E9ECF0" stroke-width="1"/><line x1="34.0" y1="100.0" x2="104.0" y2="84.0" stroke="#E9ECF0" stroke-width="1"/><line x1="322.0" y1="46.0" x2="298.0" y2="148.0" stroke="#E9ECF0" stroke-width="1"/><line x1="322.0" y1="46.0" x2="262.0" y2="84.0" stroke="#E9ECF0" stroke-width="1"/><line x1="322.0" y1="46.0" x2="182.0" y2="106.0" stroke="#E9ECF0" stroke-width="1"/><line x1="114.0" y1="196.0" x2="66.0" y2="148.0" stroke="#E9ECF0" stroke-width="1"/><line x1="114.0" y1="196.0" x2="182.0" y2="172.0" stroke="#E9ECF0" stroke-width="1"/><line x1="114.0" y1="196.0" x2="104.0" y2="84.0" stroke="#E9ECF0" stroke-width="1"/><line x1="114.0" y1="196.0" x2="42.0" y2="192.0" stroke="#E9ECF0" stroke-width="1"/><line x1="252.0" y1="196.0" x2="298.0" y2="148.0" stroke="#E9ECF0" stroke-width="1"/><line x1="252.0" y1="196.0" x2="182.0" y2="172.0" stroke="#E9ECF0" stroke-width="1"/><line x1="252.0" y1="196.0" x2="262.0" y2="84.0" stroke="#E9ECF0" stroke-width="1"/><circle cx="182" cy="106" r="7.2" fill="#C9CED6" stroke="#C9CED6" stroke-width="0"/><circle cx="176" cy="40" r="4.0" fill="#C9CED6" stroke="#C9CED6" stroke-width="0"/><circle cx="262" cy="84" r="10.4" fill="#C9CED6" stroke="#C9CED6" stroke-width="0"/><circle cx="104" cy="84" r="8.8" fill="#C9CED6" stroke="#C9CED6" stroke-width="0"/><circle cx="66" cy="148" r="8.8" fill="#C9CED6" stroke="#C9CED6" stroke-width="0"/><circle cx="298" cy="148" r="8.8" fill="#C9CED6" stroke="#C9CED6" stroke-width="0"/><circle cx="182" cy="172" r="8.8" fill="#C9CED6" stroke="#C9CED6" stroke-width="0"/><circle cx="34" cy="100" r="4.0" fill="#C9CED6" stroke="#C9CED6" stroke-width="0"/><circle cx="322" cy="46" r="4.0" fill="#C9CED6" stroke="#C9CED6" stroke-width="0"/><circle cx="114" cy="196" r="4.0" fill="#C9CED6" stroke="#C9CED6" stroke-width="0"/><circle cx="252" cy="196" r="4.0" fill="#C9CED6" stroke="#C9CED6" stroke-width="0"/><circle cx="112" cy="30" r="5.6" fill="#FFFFFF" stroke="#C9CED6" stroke-width="1.5"/><circle cx="42" cy="192" r="7.2" fill="#FFFFFF" stroke="#C9CED6" stroke-width="1.5"/><circle cx="330" cy="102" r="4.0" fill="#7C3AED" stroke="#7C3AED" stroke-width="0"/><text x="336.0" y="119.0" font-size="11.5" fill="#7C3AED" font-weight="600" text-anchor="end">งานสัปดาห์นี้</text><circle cx="28" cy="30" r="4.0" fill="#7C3AED" stroke="#7C3AED" stroke-width="0"/><text x="22.0" y="47.0" font-size="11.5" fill="#7C3AED" font-weight="600" text-anchor="start">ไอเดีย</text><circle cx="250" cy="22" r="4.0" fill="#7C3AED" stroke="#7C3AED" stroke-width="0"/><text x="250.0" y="39.0" font-size="11.5" fill="#7C3AED" font-weight="600" text-anchor="middle">แหล่งข้อมูล</text></svg><figcaption><b>Orphan: โน้ตที่ลอยเดี่ยว</b><span>ไม่มีลิงก์เข้าหรือออก โน้ตจากบทที่ 1 ที่ยังไม่ได้ลิงก์จะเป็นแบบนี้</span></figcaption></figure></div>
<!-- /fig -->

- **วงกลมยิ่งใหญ่ ยิ่งมีโน้ตลิงก์มาหาเยอะ** มักเป็นเรื่องที่ทีมพูดถึงบ่อย
- **ชี้เมาส์ค้างที่วงกลม** จะเห็นเส้นที่ต่อกับโน้ตนั้น คลิกเพื่อเปิดโน้ต
- **Local graph** แสดงเฉพาะโน้ตที่ต่อกับโน้ตที่เปิดอยู่ ใช้คำสั่ง **Graph view: Open local graph** ภาพจะโล่งกว่ามากตอน Vault ใหญ่
- **วงกลมที่ลอยเดี่ยว** คือโน้ตที่ไม่มีลิงก์ (Orphan) ไม่ได้ผิดอะไร แต่เป็นสัญญาณว่าโน้ตนั้นจะถูกลืม

#### 5. ลิงก์อะไรดี ไม่ให้เยอะเกิน

| ลิงก์ ✅ | ไม่ต้องลิงก์ ❌ |
| --- | --- |
| ชื่อที่จะพูดถึงอีกหลายครั้ง: คู่แข่ง แบรนด์ กลุ่มลูกค้า โปรเจกต์ คน | คำทั่วไปอย่าง ยอดขาย ราคา ประชุม |
| เรื่องที่อยากเห็นว่าเคยถูกพูดถึงที่ไหนบ้าง | คำที่ใช้ครั้งเดียวแล้วจบ |
| ลิงก์ตอนเขียน ครั้งแรกที่ชื่อนั้นโผล่ในโน้ต | ลิงก์ทุกครั้งที่ชื่อซ้ำในโน้ตเดียวกัน |

**ตั้งชื่อโน้ตให้เป็นชื่อเรียกจริง สั้น และไม่ซ้ำ** เช่น `Brand B` ไม่ใช่ `ข้อมูล Brand B ฉบับล่าสุด` ชื่อสั้นพิมพ์ลิงก์ง่าย และอ่านในประโยคได้ลื่น

---

### 💬 Prompt สำเร็จรูป

#### Template 1: ร่างโน้ตคู่แข่งสมมติ (ยังไม่ใส่ลิงก์)

```prompt claude
ช่วยร่างโน้ตคู่แข่งสมมติสำหรับฝึกใช้ Obsidian
บริษัทเราคือ DRIVANA (บริษัทสมมติ) ดีลเลอร์รถ ขาย Brand A (รถญี่ปุ่นยอดนิยม) · Brand B (EV ผู้ผลิตใหม่) · Brand C (รถยุโรปพรีเมียม)
ลูกค้ามี 4 กลุ่ม: ซื้อรถคันแรก · ครอบครัวเปลี่ยนรถ · ย้ายมาใช้ EV · องค์กรและ SME

ร่างโน้ต 3 อัน ชื่อ ดีลเลอร์ ก, ดีลเลอร์ ค, ดีลเลอร์ ง
- ดีลเลอร์ ก: ขาย Brand A เน้นลูกค้าครอบครัวเปลี่ยนรถ
- ดีลเลอร์ ค: ขาย Brand A และ Brand C เน้นลูกค้าองค์กรและ SME กับครอบครัวเปลี่ยนรถ
- ดีลเลอร์ ง: ขาย Brand B และ Brand C ขายออนไลน์เป็นหลัก เน้นลูกค้าย้ายมาใช้ EV

แต่ละโน้ตมีหัวข้อ ## ขายอะไร · ## ลูกค้าที่เน้น · ## จุดแข็ง · ## จุดอ่อน · ## ความเคลื่อนไหวล่าสุด
ข้อละ 1–3 บรรทัด ห้ามใช้ชื่อบริษัทหรือแบรนด์ที่มีอยู่จริง ห้ามใส่ตัวเลขยอดขายหรือส่วนแบ่งตลาด
ห้ามใส่ [[ ]] เพราะฉันจะใส่ลิงก์เอง
ตอบเป็นกล่องโค้ด Markdown แยกกล่องละ 1 โน้ต
```

---

### 💼 ทำไมเรื่องนี้สำคัญในงาน

งานวางแผนและงานวิเคราะห์ส่วนใหญ่คือการต่อจุด ข้อมูลคู่แข่งจากประชุมเดือนก่อน ข่าวที่อ่านเมื่อวาน และตัวเลขจากฝ่ายขาย ถ้าเก็บแยกกันคนละที่ เราต้องต่อจุดในหัวทุกครั้ง

พอใส่ลิงก์ไว้ตั้งแต่ตอนจด โน้ตจะต่อจุดให้เอง เปิดโน้ตคู่แข่งรายหนึ่งก็เห็นทุกครั้งที่เคยพูดถึง เปิด Graph ก็เห็นว่าเรื่องไหนถูกพูดถึงมากผิดปกติ และในบทที่ 9 Claude จะใช้ลิงก์ชุดนี้ตอบคำถามพร้อมชี้กลับไปที่โน้ตต้นทางได้

---

### 🛠️ Workshop — "แผนที่คู่แข่ง DRIVANA 10 โน้ต"

**โจทย์:** สร้างโน้ตเรื่องคู่แข่งสมมติ 10 อันที่ลิงก์กัน แล้วหาข้อสังเกตจาก Backlinks และ Graph 1 ข้อ ข้อมูลทั้งหมดเป็นข้อมูลสมมติ

| กลุ่มโน้ต | ชื่อโน้ต | จำนวน |
| --- | --- | --- |
| บริษัทเรา | DRIVANA (มีแล้วจากบทที่ 1) | 1 |
| คู่แข่ง | ดีลเลอร์ ก · ดีลเลอร์ ข · ดีลเลอร์ ค · ดีลเลอร์ ง | 4 |
| แบรนด์ | Brand A · Brand B · Brand C | 3 |
| กลุ่มลูกค้าที่แข่งกันหนัก | ย้ายมาใช้ EV · ครอบครัวเปลี่ยนรถ | 2 |

**ขั้นตอน:**

1. **ใส่ลิงก์ในโน้ต DRIVANA** ครอบชื่อแบรนด์ทั้ง 3 และชื่อลูกค้าทั้ง 4 กลุ่มด้วย `[[ ]]` จะได้หน้าตาแบบนี้

```
- ขายรถ 3 แบรนด์: [[Brand A]] (รถญี่ปุ่นยอดนิยม) · [[Brand B]] (EV ผู้ผลิตใหม่) · [[Brand C]] (รถยุโรปพรีเมียม)
- [[ซื้อรถคันแรก]]
- [[ครอบครัวเปลี่ยนรถ]]
- [[ย้ายมาใช้ EV]]
- [[องค์กรและ SME]]
```

2. **สร้างโน้ต `ดีลเลอร์ ข`** วางข้อความนี้ (ตัวอย่างโน้ตคู่แข่งที่ลิงก์ครบแล้ว)

```obsidian ดีลเลอร์ ข.md
# ดีลเลอร์ ข

**คู่แข่งสมมติ** ข้อมูลไม่ใช่ของจริง

## ขายอะไร
- [[Brand B]] อย่างเดียว

## ลูกค้าที่เน้น
- [[ย้ายมาใช้ EV]] โดยเฉพาะคนที่เพิ่งซื้อรถคันที่สอง

## จุดแข็ง
- พนักงานขายรู้เรื่อง EV ลึก ทดลองขับได้นานกว่าที่อื่น

## จุดอ่อน
- ไม่มีรถน้ำมันให้ลูกค้าที่ยังไม่แน่ใจเรื่อง EV

## ความเคลื่อนไหวล่าสุด
- เปิดโชว์รูมใหม่ใกล้โชว์รูมของ [[DRIVANA]]
```

3. **ร่างอีก 3 ดีลเลอร์ด้วย Claude** ใช้ Template 1 แล้ววางแต่ละกล่องเป็นโน้ตใหม่ ชื่อ `ดีลเลอร์ ก` `ดีลเลอร์ ค` `ดีลเลอร์ ง`
4. **ใส่ลิงก์เอง** ในแต่ละโน้ตคู่แข่ง ลิงก์ชื่อแบรนด์ที่ขาย และกลุ่มลูกค้าที่เน้น อย่างน้อยโน้ตละ 2 ลิงก์ ฝึกพิมพ์ `[[` แล้วเลือกจากรายการ อย่าพิมพ์ชื่อเองทั้งหมด จะได้ไม่สะกดผิด
5. **สร้างโน้ตแบรนด์และกลุ่มลูกค้า** คลิกลิงก์สีจาง `Brand A` `Brand B` `Brand C` `ย้ายมาใช้ EV` `ครอบครัวเปลี่ยนรถ` ทีละอัน Obsidian จะสร้างโน้ตให้ เขียนลักษณะสั้นๆ อันละ 2–3 บรรทัด ส่วน `ซื้อรถคันแรก` กับ `องค์กรและ SME` ปล่อยเป็นลิงก์สีจางไว้ก่อน
6. **เพิ่มลิงก์ในโน้ตประชุม** เปิด `ประชุมทีม 2026-12-14` เปลี่ยนคำว่า EV ในประโยค "ยอดขาย EV โตเร็ว" เป็น `[[ย้ายมาใช้ EV|EV]]`
7. **อ่าน Backlinks** เปิดโน้ต `ย้ายมาใช้ EV` และ `ครอบครัวเปลี่ยนรถ` ดูว่าแต่ละอันมีโน้ตไหนลิงก์มาบ้าง
8. **เปิด Graph view** หาวงกลมที่ใหญ่ที่สุด แล้วเปิด Local graph ของโน้ตนั้น สังเกตวงกลมที่ลอยเดี่ยว (น่าจะเป็นโน้ตจากบทที่ 1 ที่ยังไม่มีลิงก์)
9. **เขียนข้อสังเกต** เพิ่มหัวข้อนี้ท้ายโน้ต DRIVANA แล้วเขียน 1 ข้อ ต้องมีลิงก์ไปโน้ตที่เป็นที่มาอย่างน้อย 2 ลิงก์ ถ้าอยากให้ Claude ช่วยสรุป ใช้ Template 3

```obsidian DRIVANA.md
## สิ่งที่เห็นจากลิงก์
- [ข้อสังเกต เช่น กลุ่ม [[ย้ายมาใช้ EV]] มีคู่แข่งเน้นถึง 2 ราย คือ [[ดีลเลอร์ ข]] และ [[ดีลเลอร์ ง]] ...]
```

---

### ✅ Acceptance Criteria

| เกณฑ์ | ผ่าน ✅ | ไม่ผ่าน ❌ |
| --- | --- | --- |
| โน้ตครบ 10 อัน | มีครบตามตาราง และเห็นใน Graph | ขาดบางอัน หรือมีชื่อซ้ำสะกดต่างกัน เช่น Brand B กับ BrandB |
| ลิงก์ในโน้ตคู่แข่ง | โน้ตคู่แข่งทุกอันมีลิงก์อย่างน้อย 2 ลิงก์ | มีโน้ตคู่แข่งที่ไม่มีลิงก์เลย |
| อ่าน Backlinks | บอกได้ว่าโน้ต ย้ายมาใช้ EV มีโน้ตไหนลิงก์มาบ้าง โดยไม่ต้องค้นหา | ต้องเปิดไล่ทีละโน้ต |
| อ่าน Graph | ชี้ได้ว่าวงไหนใหญ่สุด และโน้ตไหนเป็น Orphan | เปิด Graph แล้วไม่รู้จะดูอะไร |
| ข้อสังเกต | มี 1 ข้อในโน้ต DRIVANA และมีลิงก์ไปโน้ตที่มา 2 ลิงก์ขึ้นไป | ไม่มีข้อสังเกต หรือมีแต่ไม่มีลิงก์ที่มา |

---

### 🚨 Common Errors

| ปัญหาที่เจอบ่อย | สาเหตุ | วิธีแก้ทันที |
| --- | --- | --- |
| พิมพ์ `[[` แล้วได้ตัว บบ | แป้นพิมพ์เป็นภาษาไทย | สลับเป็นภาษาอังกฤษก่อนพิมพ์ `[[` พอรายการขึ้นแล้วค่อยสลับกลับไปพิมพ์ชื่อไทย |
| พิมพ์ `[[` แล้วรายการไม่ขึ้น | อยู่ใน Reading view | กด `Ctrl+E` (Mac: `Cmd+E`) กลับไปโหมดเขียน |
| มีโน้ตชื่อคล้ายกัน 2 อัน | พิมพ์ชื่อเองแทนการเลือกจากรายการ | เปิดโน้ตที่ผิด ก๊อปเนื้อหาไปรวมกับโน้ตที่ถูก แล้วลบโน้ตที่ผิด แก้ลิงก์ที่ชี้ผิดให้ชี้โน้ตที่ถูก |
| ลิงก์พังหลังเปลี่ยนชื่อไฟล์ | เปลี่ยนชื่อจาก File Explorer หรือ Finder | เปลี่ยนชื่อใน Obsidian เท่านั้น ถ้าพังแล้วให้เปลี่ยนชื่อกลับ |
| Unlinked mentions ไม่เจอชื่อที่พิมพ์ไว้ | ชื่อโน้ตเขียนติดกับคำไทยคำอื่น ระบบอาจแยกคำไม่ออก | เว้นวรรคหน้าและหลังชื่อเฉพาะ หรือใส่ `[[ ]]` ตั้งแต่ตอนเขียน |
| ตั้งชื่อโน้ตที่มี `/` แล้วได้โฟลเดอร์แทน | Obsidian ใช้ `/` แบ่งโฟลเดอร์ และชื่อไฟล์ห้ามมีบางตัว เช่น `:` และ `?` | ใช้คำแทนเครื่องหมาย เช่น `องค์กรและ SME` แทน `องค์กร / SME` |
| Graph รกจนมองไม่ออก | เปิดดูทั้ง Vault | ใช้ Local graph หรือเปิดตัวกรองซ่อน Orphans |

---

### 📖 Further Reading

- [Internal links](https://help.obsidian.md/links) — ลิงก์ทุกรูปแบบ รวมถึงลิงก์ไปหัวข้อและเปลี่ยนคำที่แสดง
- [Backlinks](https://help.obsidian.md/plugins/backlinks) — Linked mentions และ Unlinked mentions
- [Outgoing links](https://help.obsidian.md/plugins/outgoing-links) — ลิงก์ที่โน้ตชี้ออกไป และลิงก์ที่ควรใส่
- [Graph view](https://help.obsidian.md/plugins/graph) — ตัวกรอง สีกลุ่ม และ Local graph
- [Aliases](https://help.obsidian.md/aliases) — ตั้งชื่อเล่นให้โน้ต ใช้กับชื่อย่อหรือชื่อภาษาอังกฤษ

---

### 🔎 อยากรู้เพิ่ม (ข้ามได้)

- **ชื่อเล่นของโน้ต (Aliases)** ถ้าเรียกเรื่องเดียวกันหลายชื่อ เช่น `ย้ายมาใช้ EV` กับ `ลูกค้า EV` ใส่ชื่อเล่นใน Properties ได้ (เรียนเรื่อง Properties บทที่ 3) พิมพ์ `[[ลูกค้า EV` ก็เจอโน้ตเดิม
- **ฝังเนื้อหาโน้ตอื่น** ใส่ `!` หน้าลิงก์ เช่น `![[ดีลเลอร์ ข]]` เนื้อหาโน้ตนั้นจะโผล่ในโน้ตนี้ ใช้ตอนเขียนงานยาวในบทที่ 10
- **ดูเนื้อหาโดยไม่ต้องเปิดโน้ต** ชี้เมาส์ที่ลิงก์ค้างไว้ (โหมดเขียนต้องกด `Ctrl` / Mac: `Cmd` ค้างด้วย) จะเห็นตัวอย่างเนื้อหา
- **ลิงก์ไปย่อหน้าเดียว** พิมพ์ `[[ชื่อโน้ต#^` จะมีรายการย่อหน้าให้เลือก ใช้ได้เฉพาะใน Obsidian

**ตัวกรองและสีใน Graph view**

ไอคอนเฟืองมุมขวาบนของ Graph มีตัวกรอง เช่น ซ่อนโน้ตที่ไม่มีลิงก์ (**Orphans**) หรือซ่อนลิงก์ที่ยังไม่มีโน้ต (**Existing files only**) และระบายสีโน้ตเป็นกลุ่มได้ที่ **Groups**

**Prompt เสริม: หาคำที่ควรลิงก์ในโน้ต**

```prompt claude
นี่คือรายชื่อโน้ตใน Vault ของฉัน:
[วางรายชื่อโน้ต เช่น DRIVANA, Brand A, Brand B, Brand C, ดีลเลอร์ ก, ...]

และนี่คือโน้ตที่เพิ่งเขียน:
[วางเนื้อหาโน้ต]

ช่วยชี้ว่าคำไหนในโน้ตควรเป็นลิงก์ไปหาโน้ตในรายชื่อ
ตอบเป็นตาราง: คำในโน้ต | ลิงก์ไปโน้ต | เหตุผลสั้นๆ
ห้ามเสนอโน้ตที่ไม่อยู่ในรายชื่อ ถ้าคิดว่าควรมีโน้ตใหม่ ให้แยกไว้อีกหัวข้อหนึ่ง
```

**Prompt เสริม: สรุปข้อสังเกตจาก Backlinks**

```prompt claude
นี่คือรายการ Backlinks ของโน้ต [ชื่อโน้ต] ที่ก๊อปมาจาก Obsidian
(แต่ละบรรทัดคือ ชื่อโน้ตที่ลิงก์มา + ประโยคที่พูดถึง)

[วางรายการ]

ช่วยสรุปข้อสังเกต 3 ข้อ ว่าโน้ตเหล่านี้บอกอะไรเกี่ยวกับ [ชื่อโน้ต]
ทุกข้อต้องระบุชื่อโน้ตที่เป็นที่มาในรูป [[ชื่อโน้ต]]
ห้ามเดาข้อมูลที่ไม่มีในรายการ
```
