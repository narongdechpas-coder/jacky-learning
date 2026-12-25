---
title: "โน้ตที่เป็นไฟล์ของเราเอง: ติดตั้ง สร้าง Vault เขียน Markdown"
hours: 3
---

## 📅 สัปดาห์ที่ 1 — โน้ตที่เป็นไฟล์ของเราเอง: ติดตั้ง สร้าง Vault เขียน Markdown

### ⏱️ เวลาโดยประมาณ

ศึกษา 1 ชม. + Workshop 2 ชม. = รวม 3 ชม.

---

### 🎯 สิ่งที่ทำได้เมื่อจบสัปดาห์นี้

- ติดตั้ง Obsidian และสร้าง Vault แรกของตัวเอง
- อธิบายได้ว่าโน้ตใน Obsidian เป็นไฟล์ในเครื่องเรา และทำไมเรื่องนี้ถึงสำคัญเมื่อจะให้ AI ช่วยงาน
- เขียนโน้ตด้วย Markdown ได้ ทั้งหัวข้อ รายการ เช็คลิสต์ ตัวหนา ไฮไลต์ และลิงก์เว็บ
- สร้างโน้ต 5 อันแรกที่ใช้ต่อได้ทั้งคอร์ส

---

### 😊 Jacky ขออธิบายเพิ่มเติมว่า

<figure class="scene-fig"><img src="/courses/obsidian/images/ob-w1.webp" alt="โน้ตทุกอย่างอยู่ในโฟลเดอร์ของเราเอง"><figcaption><b>โน้ตทุกอย่างอยู่ในโฟลเดอร์ของเราเอง</b><span>เป็นไฟล์ธรรมดา เปิดได้แม้วันที่เลิกใช้แอป</span></figcaption></figure>

แอปจดโน้ตหลายตัวเหมือนตู้ฝากของของร้าน เราเอาโน้ตไปฝากไว้ในระบบของเขา เปิดดูได้ตราบที่ยังใช้บริการ วันไหนอยากย้ายออก ต้องกดส่งออกแล้วหวังว่าจะได้ของครบ

**Obsidian** คิดกลับกัน โน้ตทุกหน้าเป็นไฟล์อยู่ในโฟลเดอร์บนเครื่องเรา ส่วน Obsidian เป็นแค่ตัวช่วยเปิดอ่าน เขียน ค้นหา และลิงก์โน้ตเข้าหากัน ถ้าวันหนึ่งเลิกใช้ Obsidian ไฟล์ก็ยังอยู่ที่เดิม เปิดด้วยโปรแกรมแก้ข้อความธรรมดาก็อ่านได้

ข้อดีนี้มีค่ามากขึ้นในยุค AI เพราะโน้ตเป็นไฟล์ในเครื่อง AI ที่เปิดโฟลเดอร์ได้อย่าง Claude จึงอ่านโน้ตทั้งหมดของเราแล้วช่วยสรุป ตอบคำถาม หรือเขียนต่อได้ตรงๆ เราจะเริ่มใช้แบบนั้นใน Phase 3 แต่ก่อนจะถึงตรงนั้น ต้องมีโน้ตดีๆ สะสมไว้ก่อน สัปดาห์นี้จึงเริ่มจากของพื้นฐานที่สุด คือ Vault แรกกับโน้ต 5 อันแรก

---

### ⚡ Quick Win (ทดสอบก่อนเริ่ม 5 นาที)

1. เปิด [obsidian.md/download](https://obsidian.md/download) เลือกเครื่องของเรา (Windows หรือ macOS กด **Universal**) แล้วติดตั้งเหมือนโปรแกรมทั่วไป
2. เปิด Obsidian ตรง **Create new vault** กด **Create**
3. ช่อง **Vault name** พิมพ์ `MyVault` กด **Browse** เลือกโฟลเดอร์ Documents แล้วกด **Create**
4. กด `Ctrl+N` (Mac: `Cmd+N`) พิมพ์ชื่อโน้ตว่า `ทดลอง` แล้วกด Enter
5. วางข้อความนี้ลงในโน้ต

```obsidian ทดลอง.md
# วันแรกกับ Obsidian

- [ ] ติดตั้งแล้ว
- [ ] สร้าง Vault แล้ว

**โน้ตนี้เป็นไฟล์ในเครื่องของฉันเอง**
```

6. เปิดโฟลเดอร์ Documents → MyVault ด้วย File Explorer (Mac: Finder)

→ ถ้าในโน้ตเห็นหัวข้อตัวใหญ่กับกล่องเช็คลิสต์ และในโฟลเดอร์มีไฟล์ `ทดลอง.md` นับว่าผ่าน Quick Win แล้ว 🎉

ลองติ๊กกล่องเช็คลิสต์ทั้งสองข้อ แล้วเปิดไฟล์นั้นด้วย Notepad (Mac: คลิกขวา → Open With → TextEdit) จะเห็นว่า `[ ]` กลายเป็น `[x]` ทุกอย่างที่ทำใน Obsidian บันทึกลงไฟล์ข้อความธรรมดาทันที

---

### 📖 เนื้อหาหลัก: Vault ไฟล์ และ Markdown

#### 1. Obsidian ต่างจากแอปโน้ตหลายตัวตรงไหน

- **โน้ตเป็นไฟล์ในเครื่องเรา** นามสกุล `.md` เปิดด้วยโปรแกรมไหนก็ได้ ไม่มีเน็ตก็ใช้ได้
- **AI อ่านได้เลย** ถ้า AI ตัวนั้นเปิดโฟลเดอร์ในเครื่องได้
- **ใช้ฟรี** รวมถึงใช้ในงานบริษัท

#### 2. Vault คือโฟลเดอร์ โน้ตคือไฟล์

**Vault** คือโฟลเดอร์ที่ Obsidian ใช้เก็บโน้ต โน้ตแต่ละอันคือไฟล์นามสกุล `.md` หนึ่งไฟล์ ชื่อโน้ตก็คือชื่อไฟล์ ถ้าสร้างโฟลเดอร์ย่อยใน Obsidian ก็คือโฟลเดอร์ย่อยจริงในเครื่อง

<!-- fig:w1-vault -->
<div class="fig-row fig-row--2"><figure class="fig"><svg viewBox="0 0 360 220" role="img" aria-label="Vault คือโฟลเดอร์" xmlns="http://www.w3.org/2000/svg"><title>Vault คือโฟลเดอร์</title><rect x="0.5" y="0.5" width="359.0" height="219.0" rx="8" fill="#FFFFFF" stroke="#D5D9DF" stroke-width="1"/><rect x="1.0" y="1.0" width="358.0" height="30.0" rx="8" fill="#F5F6F8"/><line x1="1.0" y1="31.0" x2="359.0" y2="31.0" stroke="#D5D9DF" stroke-width="1"/><circle cx="14" cy="16" r="4" fill="#E6E8EC"/><circle cx="26" cy="16" r="4" fill="#E6E8EC"/><circle cx="38" cy="16" r="4" fill="#E6E8EC"/><text x="56.0" y="20.0" font-size="12" fill="#5F6773" font-weight="400" text-anchor="start">Documents › MyVault</text><path d="M18 48h4l1.5 1.5h5.5v7h-11z" fill="#A3AAB4"/><text x="38.0" y="56.0" font-size="12.5" fill="#A3AAB4" font-weight="400" text-anchor="start">.obsidian</text><text x="344.0" y="56.0" font-size="11" fill="#A3AAB4" font-weight="400" text-anchor="end">การตั้งค่า (ซ่อนอยู่)</text><rect x="8.0" y="68.0" width="344.0" height="22.0" rx="5" fill="#F1EBFF" stroke="#7C3AED" stroke-width="1.2"/><path d="M19 72h6l3 3v8h-9z" fill="none" stroke="#7C3AED" stroke-width="1.2"/><text x="38.0" y="83.0" font-size="12.5" fill="#1B1F24" font-weight="600" text-anchor="start">DRIVANA.md</text><rect x="8.0" y="95.0" width="344.0" height="22.0" rx="5" fill="#F1EBFF" stroke="#7C3AED" stroke-width="1.2"/><path d="M19 99h6l3 3v8h-9z" fill="none" stroke="#7C3AED" stroke-width="1.2"/><text x="38.0" y="110.0" font-size="12.5" fill="#1B1F24" font-weight="600" text-anchor="start">ประชุมทีม.md</text><rect x="8.0" y="122.0" width="344.0" height="22.0" rx="5" fill="#F1EBFF" stroke="#7C3AED" stroke-width="1.2"/><path d="M19 126h6l3 3v8h-9z" fill="none" stroke="#7C3AED" stroke-width="1.2"/><text x="38.0" y="137.0" font-size="12.5" fill="#1B1F24" font-weight="600" text-anchor="start">ไอเดีย.md</text><rect x="8.0" y="149.0" width="344.0" height="22.0" rx="5" fill="#F1EBFF" stroke="#7C3AED" stroke-width="1.2"/><path d="M19 153h6l3 3v8h-9z" fill="none" stroke="#7C3AED" stroke-width="1.2"/><text x="38.0" y="164.0" font-size="12.5" fill="#1B1F24" font-weight="600" text-anchor="start">แหล่งข้อมูล.md</text></svg><figcaption><b>Vault คือโฟลเดอร์ธรรมดาในเครื่อง</b><span>โน้ต 1 อัน = ไฟล์ .md 1 ไฟล์ ส่วน .obsidian เก็บการตั้งค่า ห้ามลบ</span></figcaption></figure><figure class="fig"><svg viewBox="0 0 360 220" role="img" aria-label="Obsidian เปิดโฟลเดอร์" xmlns="http://www.w3.org/2000/svg"><title>Obsidian เปิดโฟลเดอร์</title><rect x="0.5" y="0.5" width="359.0" height="219.0" rx="8" fill="#FFFFFF" stroke="#D5D9DF" stroke-width="1"/><rect x="2.0" y="2.0" width="100.0" height="216.0" rx="6" fill="#F1EBFF" stroke="#7C3AED" stroke-width="1.5"/><path d="M9 12h6l3 3v8h-9z" fill="none" stroke="#1B1F24" stroke-width="1.2"/><text x="23.0" y="22.0" font-size="11.5" fill="#1B1F24" font-weight="400" text-anchor="start">DRIVANA</text><rect x="4.0" y="29.0" width="96.0" height="17.0" rx="3" fill="#C4B0F7"/><path d="M9 31h6l3 3v8h-9z" fill="none" stroke="#1B1F24" stroke-width="1.2"/><text x="23.0" y="41.0" font-size="11.5" fill="#1B1F24" font-weight="400" text-anchor="start">ประชุมทีม</text><path d="M9 50h6l3 3v8h-9z" fill="none" stroke="#1B1F24" stroke-width="1.2"/><text x="23.0" y="60.0" font-size="11.5" fill="#1B1F24" font-weight="400" text-anchor="start">ไอเดีย</text><path d="M9 69h6l3 3v8h-9z" fill="none" stroke="#1B1F24" stroke-width="1.2"/><text x="23.0" y="79.0" font-size="11.5" fill="#1B1F24" font-weight="400" text-anchor="start">แหล่งข้อมูล</text><line x1="6.0" y1="196.0" x2="98.0" y2="196.0" stroke="#E9ECF0" stroke-width="1"/><text x="10.0" y="211.0" font-size="11.5" fill="#1B1F24" font-weight="600" text-anchor="start">▾ MyVault</text><line x1="104.0" y1="1.0" x2="104.0" y2="219.0" stroke="#D5D9DF" stroke-width="1"/><rect x="112.0" y="6.0" width="74.8" height="18.0" rx="4" fill="#F5F6F8" stroke="#D5D9DF" stroke-width="1"/><text x="118.0" y="19.0" font-size="11" fill="#A3AAB4" font-weight="400" text-anchor="start">ประชุมทีม</text><text x="116.0" y="46.0" font-size="15" fill="#A3AAB4" font-weight="700" text-anchor="start">ประชุมทีม</text><text x="116.0" y="72.0" font-size="13" fill="#A3AAB4" font-weight="700" text-anchor="start">ตัดสินใจ</text><circle cx="119" cy="86" r="2" fill="#A3AAB4"/><text x="126.0" y="90.0" font-size="12" fill="#A3AAB4" font-weight="400" text-anchor="start">เพิ่มงบ EV ปีหน้า</text><text x="116.0" y="110.0" font-size="13" fill="#A3AAB4" font-weight="700" text-anchor="start">งานต่อ</text><rect x="116.0" y="118.0" width="10.0" height="10.0" rx="2" fill="#FFFFFF" stroke="#A3AAB4" stroke-width="1"/><text x="131.0" y="128.0" font-size="12" fill="#A3AAB4" font-weight="400" text-anchor="start">ส่งตัวเลขให้ฝ่ายขาย</text><line x1="104.0" y1="198.0" x2="359.0" y2="198.0" stroke="#E9ECF0" stroke-width="1"/></svg><figcaption><b>Obsidian เปิดโฟลเดอร์นั้นมาแสดง</b><span>ไฟล์ชุดเดียวกัน แสดงเป็นรายการโน้ตใน Sidebar ซ้าย</span></figcaption></figure><figure class="fig"><svg viewBox="0 0 360 150" role="img" aria-label="เปิดด้วยโปรแกรมอื่น" xmlns="http://www.w3.org/2000/svg"><title>เปิดด้วยโปรแกรมอื่น</title><rect x="0.5" y="0.5" width="359.0" height="149.0" rx="8" fill="#FFFFFF" stroke="#D5D9DF" stroke-width="1"/><rect x="1.0" y="1.0" width="358.0" height="30.0" rx="8" fill="#F5F6F8"/><line x1="1.0" y1="31.0" x2="359.0" y2="31.0" stroke="#D5D9DF" stroke-width="1"/><text x="14.0" y="20.0" font-size="12" fill="#5F6773" font-weight="400" text-anchor="start">ประชุมทีม.md — โปรแกรมแก้ข้อความ</text><rect x="8.0" y="40.0" width="344.0" height="98.0" rx="5" fill="#F1EBFF" stroke="#7C3AED" stroke-width="1.2"/><text x="16.0" y="58.0" font-size="12" fill="#1B1F24" font-weight="400" text-anchor="start" font-family="ui-monospace, SFMono-Regular, Menlo, Consolas, monospace">## ตัดสินใจ</text><text x="16.0" y="80.0" font-size="12" fill="#1B1F24" font-weight="400" text-anchor="start" font-family="ui-monospace, SFMono-Regular, Menlo, Consolas, monospace">- เพิ่มงบ EV ปีหน้า</text><text x="16.0" y="102.0" font-size="12" fill="#1B1F24" font-weight="400" text-anchor="start" font-family="ui-monospace, SFMono-Regular, Menlo, Consolas, monospace">## งานต่อ</text><text x="16.0" y="124.0" font-size="12" fill="#1B1F24" font-weight="400" text-anchor="start" font-family="ui-monospace, SFMono-Regular, Menlo, Consolas, monospace">- [ ] ส่งตัวเลขให้ฝ่ายขาย</text></svg><figcaption><b>เปิดด้วยโปรแกรมอื่นก็อ่านได้</b><span>เป็นข้อความธรรมดา วันหนึ่งเลิกใช้ Obsidian โน้ตก็ยังอยู่ครบ</span></figcaption></figure></div>
<!-- /fig -->

กติกาที่ควรรู้ตั้งแต่วันแรก

- **ใช้ Vault เดียวสำหรับงานก่อน** โน้ตที่อยู่ Vault เดียวกันถึงจะลิงก์หากันได้ (เรียนบทที่ 2)
- **อย่าสร้าง Vault ซ้อนใน Vault** ลิงก์ระหว่างโน้ตจะเพี้ยน
- **อย่าลบโฟลเดอร์ `.obsidian`** ข้างในคือการตั้งค่าของ Vault นี้ ปกติระบบซ่อนไว้ ถ้ามองไม่เห็นถือว่าปกติ
- **แก้ไฟล์จากโปรแกรมอื่นได้** Obsidian จะอัปเดตตามให้เอง

> ⚠️ ถ้าโฟลเดอร์ Documents ของเครื่องซิงก์ขึ้น OneDrive หรือ iCloud อยู่แล้ว ไฟล์ใน Vault ก็จะขึ้นไปด้วย ใช้ได้ปกติ แต่ให้รู้ไว้ว่าโน้ตไปอยู่ที่ไหนบ้าง เรื่องซิงก์และสำรองไฟล์เรียนเต็มๆ ในบทที่ 11

#### 3. หน้าจอ Obsidian มี 4 ส่วนหลัก

<!-- fig:w1-areas -->
<div class="fig-row fig-row--2"><figure class="fig"><svg viewBox="0 0 360 220" role="img" aria-label="ส่วนที่ 1" xmlns="http://www.w3.org/2000/svg"><title>ส่วนที่ 1</title><rect x="0.5" y="0.5" width="359.0" height="219.0" rx="8" fill="#FFFFFF" stroke="#D5D9DF" stroke-width="1"/><rect x="2.0" y="2.0" width="100.0" height="216.0" rx="6" fill="#F1EBFF" stroke="#7C3AED" stroke-width="1.5"/><path d="M8 15h4l1.5 1.5h5.5v7h-11z" fill="#1B1F24"/><text x="23.0" y="22.0" font-size="11.5" fill="#1B1F24" font-weight="600" text-anchor="start">Daily</text><path d="M9 31h6l3 3v8h-9z" fill="none" stroke="#1B1F24" stroke-width="1.2"/><text x="23.0" y="41.0" font-size="11.5" fill="#1B1F24" font-weight="400" text-anchor="start">DRIVANA</text><rect x="4.0" y="48.0" width="96.0" height="17.0" rx="3" fill="#C4B0F7"/><path d="M9 50h6l3 3v8h-9z" fill="none" stroke="#1B1F24" stroke-width="1.2"/><text x="23.0" y="60.0" font-size="11.5" fill="#1B1F24" font-weight="400" text-anchor="start">ประชุมทีม</text><path d="M9 69h6l3 3v8h-9z" fill="none" stroke="#1B1F24" stroke-width="1.2"/><text x="23.0" y="79.0" font-size="11.5" fill="#1B1F24" font-weight="400" text-anchor="start">ไอเดีย</text><path d="M9 88h6l3 3v8h-9z" fill="none" stroke="#1B1F24" stroke-width="1.2"/><text x="23.0" y="98.0" font-size="11.5" fill="#1B1F24" font-weight="400" text-anchor="start">แหล่งข้อมูล</text><line x1="6.0" y1="196.0" x2="98.0" y2="196.0" stroke="#E9ECF0" stroke-width="1"/><text x="10.0" y="211.0" font-size="11.5" fill="#1B1F24" font-weight="600" text-anchor="start">▾ MyVault</text><line x1="104.0" y1="1.0" x2="104.0" y2="219.0" stroke="#D5D9DF" stroke-width="1"/><rect x="112.0" y="6.0" width="74.8" height="18.0" rx="4" fill="#F5F6F8" stroke="#D5D9DF" stroke-width="1"/><text x="118.0" y="19.0" font-size="11" fill="#A3AAB4" font-weight="400" text-anchor="start">ประชุมทีม</text><text x="116.0" y="46.0" font-size="15" fill="#A3AAB4" font-weight="700" text-anchor="start">ประชุมทีม</text><text x="116.0" y="72.0" font-size="13" fill="#A3AAB4" font-weight="700" text-anchor="start">ตัดสินใจ</text><circle cx="119" cy="86" r="2" fill="#A3AAB4"/><text x="126.0" y="90.0" font-size="12" fill="#A3AAB4" font-weight="400" text-anchor="start">เพิ่มงบ EV ปีหน้า</text><text x="116.0" y="110.0" font-size="13" fill="#A3AAB4" font-weight="700" text-anchor="start">งานต่อ</text><rect x="116.0" y="118.0" width="10.0" height="10.0" rx="2" fill="#FFFFFF" stroke="#A3AAB4" stroke-width="1"/><text x="131.0" y="128.0" font-size="12" fill="#A3AAB4" font-weight="400" text-anchor="start">ส่งตัวเลขให้ฝ่ายขาย</text><line x1="270.0" y1="1.0" x2="270.0" y2="219.0" stroke="#D5D9DF" stroke-width="1"/><text x="278.0" y="22.0" font-size="11" fill="#A3AAB4" font-weight="700" text-anchor="start">Outline</text><text x="278.0" y="42.0" font-size="11" fill="#A3AAB4" font-weight="400" text-anchor="start">ตัดสินใจ</text><text x="278.0" y="59.0" font-size="11" fill="#A3AAB4" font-weight="400" text-anchor="start">งานต่อ</text><line x1="104.0" y1="198.0" x2="359.0" y2="198.0" stroke="#E9ECF0" stroke-width="1"/><text x="350.0" y="212.0" font-size="11" fill="#A3AAB4" font-weight="400" text-anchor="end">12 words</text><circle cx="90" cy="16" r="9" fill="#7C3AED"/><text x="90.0" y="20.0" font-size="11" fill="#FFFFFF" font-weight="700" text-anchor="middle">1</text></svg><figcaption><b>1 Sidebar ซ้าย</b><span>รายการโน้ตและโฟลเดอร์ทั้งหมดใน Vault คลิกเพื่อเปิด</span></figcaption></figure><figure class="fig"><svg viewBox="0 0 360 220" role="img" aria-label="ส่วนที่ 2" xmlns="http://www.w3.org/2000/svg"><title>ส่วนที่ 2</title><rect x="0.5" y="0.5" width="359.0" height="219.0" rx="8" fill="#FFFFFF" stroke="#D5D9DF" stroke-width="1"/><path d="M8 15h4l1.5 1.5h5.5v7h-11z" fill="#A3AAB4"/><text x="23.0" y="22.0" font-size="11.5" fill="#A3AAB4" font-weight="600" text-anchor="start">Daily</text><path d="M9 31h6l3 3v8h-9z" fill="none" stroke="#A3AAB4" stroke-width="1.2"/><text x="23.0" y="41.0" font-size="11.5" fill="#A3AAB4" font-weight="400" text-anchor="start">DRIVANA</text><rect x="4.0" y="48.0" width="96.0" height="17.0" rx="3" fill="#E9ECF0"/><path d="M9 50h6l3 3v8h-9z" fill="none" stroke="#A3AAB4" stroke-width="1.2"/><text x="23.0" y="60.0" font-size="11.5" fill="#A3AAB4" font-weight="400" text-anchor="start">ประชุมทีม</text><path d="M9 69h6l3 3v8h-9z" fill="none" stroke="#A3AAB4" stroke-width="1.2"/><text x="23.0" y="79.0" font-size="11.5" fill="#A3AAB4" font-weight="400" text-anchor="start">ไอเดีย</text><path d="M9 88h6l3 3v8h-9z" fill="none" stroke="#A3AAB4" stroke-width="1.2"/><text x="23.0" y="98.0" font-size="11.5" fill="#A3AAB4" font-weight="400" text-anchor="start">แหล่งข้อมูล</text><line x1="6.0" y1="196.0" x2="98.0" y2="196.0" stroke="#E9ECF0" stroke-width="1"/><text x="10.0" y="211.0" font-size="11.5" fill="#A3AAB4" font-weight="600" text-anchor="start">▾ MyVault</text><line x1="104.0" y1="1.0" x2="104.0" y2="219.0" stroke="#D5D9DF" stroke-width="1"/><rect x="106.0" y="2.0" width="162.0" height="194.0" rx="6" fill="#F1EBFF" stroke="#7C3AED" stroke-width="1.5"/><rect x="112.0" y="6.0" width="74.8" height="18.0" rx="4" fill="#FFFFFF" stroke="#D5D9DF" stroke-width="1"/><text x="118.0" y="19.0" font-size="11" fill="#5F6773" font-weight="400" text-anchor="start">ประชุมทีม</text><text x="116.0" y="46.0" font-size="15" fill="#1B1F24" font-weight="700" text-anchor="start">ประชุมทีม</text><text x="116.0" y="72.0" font-size="13" fill="#1B1F24" font-weight="700" text-anchor="start">ตัดสินใจ</text><circle cx="119" cy="86" r="2" fill="#1B1F24"/><text x="126.0" y="90.0" font-size="12" fill="#1B1F24" font-weight="400" text-anchor="start">เพิ่มงบ EV ปีหน้า</text><text x="116.0" y="110.0" font-size="13" fill="#1B1F24" font-weight="700" text-anchor="start">งานต่อ</text><rect x="116.0" y="118.0" width="10.0" height="10.0" rx="2" fill="#FFFFFF" stroke="#1B1F24" stroke-width="1"/><text x="131.0" y="128.0" font-size="12" fill="#1B1F24" font-weight="400" text-anchor="start">ส่งตัวเลขให้ฝ่ายขาย</text><line x1="270.0" y1="1.0" x2="270.0" y2="219.0" stroke="#D5D9DF" stroke-width="1"/><text x="278.0" y="22.0" font-size="11" fill="#A3AAB4" font-weight="700" text-anchor="start">Outline</text><text x="278.0" y="42.0" font-size="11" fill="#A3AAB4" font-weight="400" text-anchor="start">ตัดสินใจ</text><text x="278.0" y="59.0" font-size="11" fill="#A3AAB4" font-weight="400" text-anchor="start">งานต่อ</text><line x1="104.0" y1="198.0" x2="359.0" y2="198.0" stroke="#E9ECF0" stroke-width="1"/><text x="350.0" y="212.0" font-size="11" fill="#A3AAB4" font-weight="400" text-anchor="end">12 words</text><circle cx="256" cy="16" r="9" fill="#7C3AED"/><text x="256.0" y="20.0" font-size="11" fill="#FFFFFF" font-weight="700" text-anchor="middle">2</text></svg><figcaption><b>2 พื้นที่เขียน</b><span>โน้ตที่เปิดอยู่ เปิดหลายโน้ตพร้อมกันเป็นแท็บได้</span></figcaption></figure><figure class="fig"><svg viewBox="0 0 360 220" role="img" aria-label="ส่วนที่ 3" xmlns="http://www.w3.org/2000/svg"><title>ส่วนที่ 3</title><rect x="0.5" y="0.5" width="359.0" height="219.0" rx="8" fill="#FFFFFF" stroke="#D5D9DF" stroke-width="1"/><path d="M8 15h4l1.5 1.5h5.5v7h-11z" fill="#A3AAB4"/><text x="23.0" y="22.0" font-size="11.5" fill="#A3AAB4" font-weight="600" text-anchor="start">Daily</text><path d="M9 31h6l3 3v8h-9z" fill="none" stroke="#A3AAB4" stroke-width="1.2"/><text x="23.0" y="41.0" font-size="11.5" fill="#A3AAB4" font-weight="400" text-anchor="start">DRIVANA</text><rect x="4.0" y="48.0" width="96.0" height="17.0" rx="3" fill="#E9ECF0"/><path d="M9 50h6l3 3v8h-9z" fill="none" stroke="#A3AAB4" stroke-width="1.2"/><text x="23.0" y="60.0" font-size="11.5" fill="#A3AAB4" font-weight="400" text-anchor="start">ประชุมทีม</text><path d="M9 69h6l3 3v8h-9z" fill="none" stroke="#A3AAB4" stroke-width="1.2"/><text x="23.0" y="79.0" font-size="11.5" fill="#A3AAB4" font-weight="400" text-anchor="start">ไอเดีย</text><path d="M9 88h6l3 3v8h-9z" fill="none" stroke="#A3AAB4" stroke-width="1.2"/><text x="23.0" y="98.0" font-size="11.5" fill="#A3AAB4" font-weight="400" text-anchor="start">แหล่งข้อมูล</text><line x1="6.0" y1="196.0" x2="98.0" y2="196.0" stroke="#E9ECF0" stroke-width="1"/><text x="10.0" y="211.0" font-size="11.5" fill="#A3AAB4" font-weight="600" text-anchor="start">▾ MyVault</text><line x1="104.0" y1="1.0" x2="104.0" y2="219.0" stroke="#D5D9DF" stroke-width="1"/><rect x="112.0" y="6.0" width="74.8" height="18.0" rx="4" fill="#F5F6F8" stroke="#D5D9DF" stroke-width="1"/><text x="118.0" y="19.0" font-size="11" fill="#A3AAB4" font-weight="400" text-anchor="start">ประชุมทีม</text><text x="116.0" y="46.0" font-size="15" fill="#A3AAB4" font-weight="700" text-anchor="start">ประชุมทีม</text><text x="116.0" y="72.0" font-size="13" fill="#A3AAB4" font-weight="700" text-anchor="start">ตัดสินใจ</text><circle cx="119" cy="86" r="2" fill="#A3AAB4"/><text x="126.0" y="90.0" font-size="12" fill="#A3AAB4" font-weight="400" text-anchor="start">เพิ่มงบ EV ปีหน้า</text><text x="116.0" y="110.0" font-size="13" fill="#A3AAB4" font-weight="700" text-anchor="start">งานต่อ</text><rect x="116.0" y="118.0" width="10.0" height="10.0" rx="2" fill="#FFFFFF" stroke="#A3AAB4" stroke-width="1"/><text x="131.0" y="128.0" font-size="12" fill="#A3AAB4" font-weight="400" text-anchor="start">ส่งตัวเลขให้ฝ่ายขาย</text><line x1="270.0" y1="1.0" x2="270.0" y2="219.0" stroke="#D5D9DF" stroke-width="1"/><rect x="272.0" y="2.0" width="86.0" height="194.0" rx="6" fill="#F1EBFF" stroke="#7C3AED" stroke-width="1.5"/><text x="278.0" y="22.0" font-size="11" fill="#1B1F24" font-weight="700" text-anchor="start">Outline</text><text x="278.0" y="42.0" font-size="11" fill="#5F6773" font-weight="400" text-anchor="start">ตัดสินใจ</text><text x="278.0" y="59.0" font-size="11" fill="#5F6773" font-weight="400" text-anchor="start">งานต่อ</text><line x1="104.0" y1="198.0" x2="359.0" y2="198.0" stroke="#E9ECF0" stroke-width="1"/><text x="350.0" y="212.0" font-size="11" fill="#A3AAB4" font-weight="400" text-anchor="end">12 words</text><circle cx="325" cy="180" r="9" fill="#7C3AED"/><text x="325.0" y="184.0" font-size="11" fill="#FFFFFF" font-weight="700" text-anchor="middle">3</text></svg><figcaption><b>3 Sidebar ขวา</b><span>ข้อมูลของโน้ตที่เปิด เช่น หัวข้อในโน้ต (Outline) และลิงก์</span></figcaption></figure><figure class="fig"><svg viewBox="0 0 360 220" role="img" aria-label="ส่วนที่ 4" xmlns="http://www.w3.org/2000/svg"><title>ส่วนที่ 4</title><rect x="0.5" y="0.5" width="359.0" height="219.0" rx="8" fill="#FFFFFF" stroke="#D5D9DF" stroke-width="1"/><path d="M8 15h4l1.5 1.5h5.5v7h-11z" fill="#A3AAB4"/><text x="23.0" y="22.0" font-size="11.5" fill="#A3AAB4" font-weight="600" text-anchor="start">Daily</text><path d="M9 31h6l3 3v8h-9z" fill="none" stroke="#A3AAB4" stroke-width="1.2"/><text x="23.0" y="41.0" font-size="11.5" fill="#A3AAB4" font-weight="400" text-anchor="start">DRIVANA</text><rect x="4.0" y="48.0" width="96.0" height="17.0" rx="3" fill="#E9ECF0"/><path d="M9 50h6l3 3v8h-9z" fill="none" stroke="#A3AAB4" stroke-width="1.2"/><text x="23.0" y="60.0" font-size="11.5" fill="#A3AAB4" font-weight="400" text-anchor="start">ประชุมทีม</text><path d="M9 69h6l3 3v8h-9z" fill="none" stroke="#A3AAB4" stroke-width="1.2"/><text x="23.0" y="79.0" font-size="11.5" fill="#A3AAB4" font-weight="400" text-anchor="start">ไอเดีย</text><path d="M9 88h6l3 3v8h-9z" fill="none" stroke="#A3AAB4" stroke-width="1.2"/><text x="23.0" y="98.0" font-size="11.5" fill="#A3AAB4" font-weight="400" text-anchor="start">แหล่งข้อมูล</text><line x1="6.0" y1="196.0" x2="98.0" y2="196.0" stroke="#E9ECF0" stroke-width="1"/><text x="10.0" y="211.0" font-size="11.5" fill="#A3AAB4" font-weight="600" text-anchor="start">▾ MyVault</text><line x1="104.0" y1="1.0" x2="104.0" y2="219.0" stroke="#D5D9DF" stroke-width="1"/><rect x="112.0" y="6.0" width="74.8" height="18.0" rx="4" fill="#F5F6F8" stroke="#D5D9DF" stroke-width="1"/><text x="118.0" y="19.0" font-size="11" fill="#A3AAB4" font-weight="400" text-anchor="start">ประชุมทีม</text><text x="116.0" y="46.0" font-size="15" fill="#A3AAB4" font-weight="700" text-anchor="start">ประชุมทีม</text><text x="116.0" y="72.0" font-size="13" fill="#A3AAB4" font-weight="700" text-anchor="start">ตัดสินใจ</text><circle cx="119" cy="86" r="2" fill="#A3AAB4"/><text x="126.0" y="90.0" font-size="12" fill="#A3AAB4" font-weight="400" text-anchor="start">เพิ่มงบ EV ปีหน้า</text><text x="116.0" y="110.0" font-size="13" fill="#A3AAB4" font-weight="700" text-anchor="start">งานต่อ</text><rect x="116.0" y="118.0" width="10.0" height="10.0" rx="2" fill="#FFFFFF" stroke="#A3AAB4" stroke-width="1"/><text x="131.0" y="128.0" font-size="12" fill="#A3AAB4" font-weight="400" text-anchor="start">ส่งตัวเลขให้ฝ่ายขาย</text><line x1="270.0" y1="1.0" x2="270.0" y2="219.0" stroke="#D5D9DF" stroke-width="1"/><text x="278.0" y="22.0" font-size="11" fill="#A3AAB4" font-weight="700" text-anchor="start">Outline</text><text x="278.0" y="42.0" font-size="11" fill="#A3AAB4" font-weight="400" text-anchor="start">ตัดสินใจ</text><text x="278.0" y="59.0" font-size="11" fill="#A3AAB4" font-weight="400" text-anchor="start">งานต่อ</text><line x1="104.0" y1="198.0" x2="359.0" y2="198.0" stroke="#E9ECF0" stroke-width="1"/><rect x="106.0" y="199.0" width="252.0" height="19.0" rx="5" fill="#F1EBFF" stroke="#7C3AED" stroke-width="1.5"/><text x="350.0" y="212.0" font-size="11" fill="#1B1F24" font-weight="400" text-anchor="end">12 words</text><circle cx="120" cy="209" r="9" fill="#7C3AED"/><text x="120.0" y="213.0" font-size="11" fill="#FFFFFF" font-weight="700" text-anchor="middle">4</text></svg><figcaption><b>4 Status bar</b><span>แถบล่างขวา บอกจำนวนคำ และมีปุ่มสลับโหมดเขียน (หัวข้อ 5)</span></figcaption></figure></div>
<!-- /fig -->

- **Command palette** กด `Ctrl+P` (Mac: `Cmd+P`) แล้วพิมพ์ชื่อคำสั่ง เช่น `graph` คำสั่งทุกอย่างของ Obsidian เรียกจากตรงนี้ได้ คอร์สนี้ใช้บ่อยมาก
- **ซ่อนหรือเปิด Sidebar** ใช้ปุ่มที่มุมบนซ้ายและมุมบนขวาของหน้าต่าง
- **ไอคอนเฟืองที่มุมซ้ายล่าง** คือ Settings (การตั้งค่า)
- **Ribbon** คือแถบไอคอนปุ่มลัดซ้ายสุด Vault ใหม่จะซ่อนไว้ ไม่ต้องเปิดก็เรียนคอร์สนี้ได้ เพราะทุกปุ่มใน Ribbon สั่งผ่าน Command palette ได้ ถ้าอยากใช้ เปิดที่ Settings → **Interface** → **Show ribbon**

#### 4. Markdown: พิมพ์เครื่องหมายนิดเดียว ได้โน้ตที่อ่านง่าย

**Markdown** คือวิธีจัดรูปแบบข้อความด้วยเครื่องหมายธรรมดาบนคีย์บอร์ด เช่น พิมพ์ `#` หน้าบรรทัดก็ได้หัวข้อ ไฟล์จึงยังเป็นข้อความล้วนที่ทั้งคนและ AI อ่านออก

| พิมพ์แบบนี้ | ได้แบบนี้ | ใช้ตอน |
| --- | --- | --- |
| `# ข้อความ` | หัวข้อใหญ่ | ชื่อเรื่องของโน้ต |
| `## ข้อความ` | หัวข้อย่อย | แบ่งส่วนในโน้ต |
| `**ข้อความ**` | **ตัวหนา** (หรือกด `Ctrl+B`) | คำที่ต้องเห็นก่อน |
| `- ข้อความ` | รายการ | ประเด็นทีละข้อ |
| `- [ ] ข้อความ` | เช็คลิสต์ | งานที่ต้องทำ |
| `==ข้อความ==` | ไฮไลต์ | จุดที่ต้องกลับมาดู |
| `[ข้อความ](https://...)` | ลิงก์เว็บ | อ้างแหล่งข้อมูล |

<!-- fig:w1-md -->
<div class="fig-row fig-row--2"><figure class="fig"><svg viewBox="0 0 360 192" role="img" aria-label="สิ่งที่พิมพ์" xmlns="http://www.w3.org/2000/svg"><title>สิ่งที่พิมพ์</title><rect x="0.5" y="0.5" width="359.0" height="191.0" rx="8" fill="#FFFFFF" stroke="#D5D9DF" stroke-width="1"/><rect x="1.0" y="1.0" width="358.0" height="28.0" rx="8" fill="#F5F6F8"/><line x1="1.0" y1="29.0" x2="359.0" y2="29.0" stroke="#D5D9DF" stroke-width="1"/><rect x="10.0" y="6.0" width="116.0" height="18.0" rx="4" fill="#FFFFFF" stroke="#D5D9DF" stroke-width="1"/><text x="17.0" y="19.0" font-size="11" fill="#5F6773" font-weight="400" text-anchor="start">งานสัปดาห์นี้</text><path d="M332 21l1-4 8-8 3 3-8 8z" fill="none" stroke="#C9CED6" stroke-width="1.5"/><text x="16.0" y="60.0" font-size="12.5" text-anchor="start"><tspan fill="#7C3AED" font-weight="700" font-family="ui-monospace, SFMono-Regular, Menlo, Consolas, monospace">## </tspan><tspan fill="#1B1F24" font-weight="400" font-family="ui-monospace, SFMono-Regular, Menlo, Consolas, monospace">งานสัปดาห์นี้</tspan></text><text x="16.0" y="86.0" font-size="12.5" text-anchor="start"><tspan fill="#7C3AED" font-weight="700" font-family="ui-monospace, SFMono-Regular, Menlo, Consolas, monospace">- [ ] </tspan><tspan fill="#1B1F24" font-weight="400" font-family="ui-monospace, SFMono-Regular, Menlo, Consolas, monospace">ส่งสรุปยอดขาย</tspan></text><text x="16.0" y="112.0" font-size="12.5" text-anchor="start"><tspan fill="#7C3AED" font-weight="700" font-family="ui-monospace, SFMono-Regular, Menlo, Consolas, monospace">- </tspan><tspan fill="#1B1F24" font-weight="400" font-family="ui-monospace, SFMono-Regular, Menlo, Consolas, monospace">ประชุมงบ</tspan><tspan fill="#7C3AED" font-weight="700" font-family="ui-monospace, SFMono-Regular, Menlo, Consolas, monospace">**</tspan><tspan fill="#1B1F24" font-weight="400" font-family="ui-monospace, SFMono-Regular, Menlo, Consolas, monospace">วันศุกร์</tspan><tspan fill="#7C3AED" font-weight="700" font-family="ui-monospace, SFMono-Regular, Menlo, Consolas, monospace">**</tspan></text><text x="16.0" y="138.0" font-size="12.5" text-anchor="start"><tspan fill="#7C3AED" font-weight="700" font-family="ui-monospace, SFMono-Regular, Menlo, Consolas, monospace">==</tspan><tspan fill="#1B1F24" font-weight="400" font-family="ui-monospace, SFMono-Regular, Menlo, Consolas, monospace">ยังขาดข้อมูลคู่แข่ง</tspan><tspan fill="#7C3AED" font-weight="700" font-family="ui-monospace, SFMono-Regular, Menlo, Consolas, monospace">==</tspan></text><text x="16.0" y="164.0" font-size="12.5" text-anchor="start"><tspan fill="#7C3AED" font-weight="700" font-family="ui-monospace, SFMono-Regular, Menlo, Consolas, monospace">[</tspan><tspan fill="#1B1F24" font-weight="400" font-family="ui-monospace, SFMono-Regular, Menlo, Consolas, monospace">ข่าวรถยนต์</tspan><tspan fill="#7C3AED" font-weight="700" font-family="ui-monospace, SFMono-Regular, Menlo, Consolas, monospace">](https://...)</tspan></text></svg><figcaption><b>พิมพ์แบบนี้</b><span>เครื่องหมายสีม่วงคือ Markdown ที่พิมพ์เอง</span></figcaption></figure><figure class="fig"><svg viewBox="0 0 360 192" role="img" aria-label="สิ่งที่ได้" xmlns="http://www.w3.org/2000/svg"><title>สิ่งที่ได้</title><rect x="0.5" y="0.5" width="359.0" height="191.0" rx="8" fill="#FFFFFF" stroke="#D5D9DF" stroke-width="1"/><rect x="1.0" y="1.0" width="358.0" height="28.0" rx="8" fill="#F5F6F8"/><line x1="1.0" y1="29.0" x2="359.0" y2="29.0" stroke="#D5D9DF" stroke-width="1"/><rect x="10.0" y="6.0" width="116.0" height="18.0" rx="4" fill="#FFFFFF" stroke="#D5D9DF" stroke-width="1"/><text x="17.0" y="19.0" font-size="11" fill="#5F6773" font-weight="400" text-anchor="start">งานสัปดาห์นี้</text><path d="M332 21l1-4 8-8 3 3-8 8z" fill="none" stroke="#C9CED6" stroke-width="1.5"/><text x="16.0" y="62.0" font-size="15" fill="#1B1F24" font-weight="700" text-anchor="start">งานสัปดาห์นี้</text><rect x="16.0" y="76.0" width="11.0" height="11.0" rx="2" fill="#FFFFFF" stroke="#1B1F24" stroke-width="1"/><text x="33.0" y="86.0" font-size="12.5" fill="#1B1F24" font-weight="400" text-anchor="start">ส่งสรุปยอดขาย</text><circle cx="19" cy="108" r="2" fill="#1B1F24"/><text x="27.0" y="112.0" font-size="12.5" text-anchor="start"><tspan fill="#1B1F24" font-weight="400">ประชุมงบ</tspan><tspan fill="#1B1F24" font-weight="700">วันศุกร์</tspan></text><rect x="14.0" y="125.0" width="128.0" height="19.0" rx="3" fill="#FFE9A8"/><text x="17.0" y="139.0" font-size="12.5" fill="#1B1F24" font-weight="400" text-anchor="start">ยังขาดข้อมูลคู่แข่ง</text><text x="16.0" y="164.0" font-size="12.5" fill="#7C3AED" font-weight="600" text-anchor="start">ข่าวรถยนต์</text><line x1="16.0" y1="167.0" x2="78.0" y2="167.0" stroke="#7C3AED" stroke-width="1"/></svg><figcaption><b>ได้แบบนี้</b><span>Obsidian จัดรูปให้ทันที: หัวข้อ เช็คลิสต์ ตัวหนา ไฮไลต์ ลิงก์เว็บ</span></figcaption></figure></div>
<!-- /fig -->

ไม่ต้องจำทั้งตาราง ใช้จริงสัก 2–3 วันก็คล่องมือ จุดเดียวที่ต้องระวังคือ **ต้องเว้นวรรคหลังเครื่องหมาย** `#` `-` และ `- [ ]` ถ้าพิมพ์ติดกัน Obsidian จะไม่จัดรูปให้

#### 5. โหมดการแสดงผล 3 แบบ

Obsidian แสดงโน้ตได้ 3 แบบ ส่วนใหญ่ใช้แค่แบบแรก

<!-- fig:w1-modes -->
<div class="fig-row fig-row--2"><figure class="fig"><svg viewBox="0 0 360 136" role="img" aria-label="Live Preview" xmlns="http://www.w3.org/2000/svg"><title>Live Preview</title><rect x="0.5" y="0.5" width="359.0" height="135.0" rx="8" fill="#FFFFFF" stroke="#D5D9DF" stroke-width="1"/><rect x="1.0" y="1.0" width="358.0" height="28.0" rx="8" fill="#F5F6F8"/><line x1="1.0" y1="29.0" x2="359.0" y2="29.0" stroke="#D5D9DF" stroke-width="1"/><rect x="10.0" y="6.0" width="84.0" height="18.0" rx="4" fill="#FFFFFF" stroke="#D5D9DF" stroke-width="1"/><text x="17.0" y="19.0" font-size="11" fill="#5F6773" font-weight="400" text-anchor="start">ประชุมทีม</text><path d="M332 21l1-4 8-8 3 3-8 8z" fill="none" stroke="#C9CED6" stroke-width="1.5"/><text x="16.0" y="60.0" font-size="15" fill="#1B1F24" font-weight="700" text-anchor="start">ตัดสินใจ</text><rect x="8.0" y="70.0" width="344.0" height="22.0" rx="4" fill="#F1EBFF"/><text x="16.0" y="86.0" font-size="12.5" text-anchor="start"><tspan fill="#7C3AED" font-weight="700" font-family="ui-monospace, SFMono-Regular, Menlo, Consolas, monospace">**</tspan><tspan fill="#1B1F24" font-weight="700">เพิ่มงบ EV</tspan><tspan fill="#7C3AED" font-weight="700" font-family="ui-monospace, SFMono-Regular, Menlo, Consolas, monospace">**</tspan><tspan fill="#1B1F24" font-weight="400"> ปีหน้า</tspan></text><rect x="150.0" y="74.0" width="1.6" height="15" fill="#7C3AED"/><rect x="16.0" y="102.0" width="11.0" height="11.0" rx="2" fill="#FFFFFF" stroke="#1B1F24" stroke-width="1"/><text x="33.0" y="112.0" font-size="12.5" fill="#1B1F24" font-weight="400" text-anchor="start">ส่งตัวเลขให้ฝ่ายขาย</text></svg><figcaption><b>Live Preview (ค่าเริ่มต้น)</b><span>จัดรูปให้ทันที เครื่องหมายโผล่เฉพาะบรรทัดที่เคอร์เซอร์อยู่ (แถบม่วง)</span></figcaption></figure><figure class="fig"><svg viewBox="0 0 360 136" role="img" aria-label="Source mode" xmlns="http://www.w3.org/2000/svg"><title>Source mode</title><rect x="0.5" y="0.5" width="359.0" height="135.0" rx="8" fill="#FFFFFF" stroke="#D5D9DF" stroke-width="1"/><rect x="1.0" y="1.0" width="358.0" height="28.0" rx="8" fill="#F5F6F8"/><line x1="1.0" y1="29.0" x2="359.0" y2="29.0" stroke="#D5D9DF" stroke-width="1"/><rect x="10.0" y="6.0" width="84.0" height="18.0" rx="4" fill="#FFFFFF" stroke="#D5D9DF" stroke-width="1"/><text x="17.0" y="19.0" font-size="11" fill="#5F6773" font-weight="400" text-anchor="start">ประชุมทีม</text><path d="M332 9v12h6c1 0 2 .6 2 1.5V10.5C340 9.6 339 9 338 9zM344 9v12h-6" fill="none" stroke="#C9CED6" stroke-width="1.5"/><text x="16.0" y="58.0" font-size="12.5" text-anchor="start"><tspan fill="#7C3AED" font-weight="700" font-family="ui-monospace, SFMono-Regular, Menlo, Consolas, monospace">## </tspan><tspan fill="#1B1F24" font-weight="400" font-family="ui-monospace, SFMono-Regular, Menlo, Consolas, monospace">ตัดสินใจ</tspan></text><text x="16.0" y="84.0" font-size="12.5" text-anchor="start"><tspan fill="#7C3AED" font-weight="700" font-family="ui-monospace, SFMono-Regular, Menlo, Consolas, monospace">**</tspan><tspan fill="#1B1F24" font-weight="400" font-family="ui-monospace, SFMono-Regular, Menlo, Consolas, monospace">เพิ่มงบ EV</tspan><tspan fill="#7C3AED" font-weight="700" font-family="ui-monospace, SFMono-Regular, Menlo, Consolas, monospace">**</tspan><tspan fill="#1B1F24" font-weight="400" font-family="ui-monospace, SFMono-Regular, Menlo, Consolas, monospace"> ปีหน้า</tspan></text><text x="16.0" y="110.0" font-size="12.5" text-anchor="start"><tspan fill="#7C3AED" font-weight="700" font-family="ui-monospace, SFMono-Regular, Menlo, Consolas, monospace">- [ ] </tspan><tspan fill="#1B1F24" font-weight="400" font-family="ui-monospace, SFMono-Regular, Menlo, Consolas, monospace">ส่งตัวเลขให้ฝ่ายขาย</tspan></text></svg><figcaption><b>Source mode</b><span>เห็นเครื่องหมาย Markdown ทุกตัว (สีม่วง) เหมือนเปิดด้วยโปรแกรมแก้ข้อความ</span></figcaption></figure><figure class="fig"><svg viewBox="0 0 360 136" role="img" aria-label="Reading view" xmlns="http://www.w3.org/2000/svg"><title>Reading view</title><rect x="0.5" y="0.5" width="359.0" height="135.0" rx="8" fill="#FFFFFF" stroke="#D5D9DF" stroke-width="1"/><rect x="1.0" y="1.0" width="358.0" height="28.0" rx="8" fill="#F5F6F8"/><line x1="1.0" y1="29.0" x2="359.0" y2="29.0" stroke="#D5D9DF" stroke-width="1"/><rect x="10.0" y="6.0" width="84.0" height="18.0" rx="4" fill="#FFFFFF" stroke="#D5D9DF" stroke-width="1"/><text x="17.0" y="19.0" font-size="11" fill="#5F6773" font-weight="400" text-anchor="start">ประชุมทีม</text><rect x="326.0" y="4.0" width="24.0" height="22.0" rx="5" fill="#F1EBFF" stroke="#7C3AED" stroke-width="1.5"/><path d="M332 9v12h6c1 0 2 .6 2 1.5V10.5C340 9.6 339 9 338 9zM344 9v12h-6" fill="none" stroke="#7C3AED" stroke-width="1.5"/><text x="16.0" y="60.0" font-size="15" fill="#1B1F24" font-weight="700" text-anchor="start">ตัดสินใจ</text><text x="16.0" y="86.0" font-size="12.5" text-anchor="start"><tspan fill="#1B1F24" font-weight="700">เพิ่มงบ EV</tspan><tspan fill="#1B1F24" font-weight="400"> ปีหน้า</tspan></text><rect x="16.0" y="102.0" width="11.0" height="11.0" rx="2" fill="#FFFFFF" stroke="#1B1F24" stroke-width="1"/><text x="33.0" y="112.0" font-size="12.5" fill="#1B1F24" font-weight="400" text-anchor="start">ส่งตัวเลขให้ฝ่ายขาย</text></svg><figcaption><b>Reading view</b><span>โหมดอ่านอย่างเดียว ปุ่มมุมขวาบน (หรือ Ctrl+E) สลับกลับไปเขียน</span></figcaption></figure></div>
<!-- /fig -->

- **Live Preview** เป็นค่าเริ่มต้น พิมพ์แล้วจัดรูปให้ทันที ใช้แบบนี้เกือบตลอด
- **Source mode** เห็นเครื่องหมายทุกตัว ใช้ตอนจัดรูปแล้วไม่ได้อย่างที่คิด จะได้เห็นว่าพิมพ์อะไรผิด สลับได้จากไอคอนโหมดในแถบล่างขวา (ถ้าไม่เห็นไอคอน เปิดที่ Settings → **Editor** → **Show editing mode in status bar**)
- **Reading view** ไว้อ่านอย่างเดียว กด `Ctrl+E` (Mac: `Cmd+E`) สลับไปมากับโหมดเขียน

#### 6. ตั้งค่า 2 อย่างก่อนเริ่มใช้จริง

1. **ภาษาเมนู** ไปที่ Settings → **General** → **Language** เลือกภาษาที่ถนัด คอร์สนี้เรียกชื่อเมนูเป็นภาษาอังกฤษตามหน้าจอที่ตั้งเป็น English ถ้าเลือกภาษาอื่น ชื่อเมนูจะไม่ตรงกับในบทเรียน
2. **ไฟล์ที่ลบไปไหน** ไปที่ Settings → **Files and links** แล้วดูหัวข้อที่ไปของไฟล์ที่ลบ ค่าเริ่มต้นคือ **System trash** (ถังขยะของเครื่อง) ใช้ได้ หรือเลือก **Obsidian trash** ให้ไฟล์ไปอยู่ในโฟลเดอร์ `.trash` ของ Vault ก็ได้ **อย่าเลือก Permanently delete** เพราะลบแล้วกู้ไม่ได้

> ⚠️ ชื่อเมนูในบทนี้ตรวจจาก Obsidian Help เมื่อธันวาคม 2026 (Obsidian 1.15) เวอร์ชันใหม่อาจย้ายตำแหน่งเล็กน้อย ถ้าหาไม่เจอให้ดูลิงก์ใน Further Reading

---

### 💬 Prompt สำเร็จรูป

#### Template 1: แปลงโน้ตที่จดไว้ให้เป็น Markdown

```prompt claude
ช่วยจัดข้อความด้านล่างให้เป็นโน้ต Markdown สำหรับ Obsidian
- บรรทัดแรกเป็นหัวข้อ # ตามด้วยชื่อโน้ต
- แบ่งส่วนด้วยหัวข้อ ##
- งานที่ต้องทำ ให้เป็นเช็คลิสต์ - [ ]
- ห้ามเติมข้อมูลที่ไม่มีในข้อความเดิม ถ้าไม่ชัดให้ใส่ [ต้องถามเพิ่ม]
- ตอบเป็นกล่องโค้ด Markdown กล่องเดียว ไม่ต้องอธิบาย

ข้อความ:
[วางโน้ตที่จดไว้ เช่น จากกระดาษ แชต หรืออีเมล]
```

---

### 💼 ทำไมเรื่องนี้สำคัญในงาน

ของมีค่าที่สุดที่คนทำงานสะสมไว้ไม่ใช่ไฟล์ Presentation แต่เป็นเรื่องเล็กๆ ที่จดไว้ระหว่างทาง เช่น ทำไมที่ประชุมถึงเลือกทางนี้ ตัวเลขนี้มาจากไหน คู่แข่งรายนี้เคยทำอะไร พอเรื่องเหล่านี้กระจายอยู่ในแชต อีเมล และสมุดคนละเล่ม ถึงเวลาต้องใช้ก็หาไม่เจอ

Obsidian แก้ตรงนี้ด้วยการเก็บทุกอย่างเป็นไฟล์ข้อความที่เป็นของเราเอง อยู่ได้นานกว่าแอปไหนๆ และเมื่อถึง Phase 3 ไฟล์ชุดเดียวกันนี้จะกลายเป็นข้อมูลที่ AI อ่านแล้วช่วยงานเราต่อได้

---

### 🛠️ Workshop — "Vault แรก + โน้ต 5 อัน"

**โจทย์:** สมมติว่าคุณเป็นพนักงานฝ่ายวางแผนของ **DRIVANA** บริษัทสมมติจากคอร์ส Interactive Presentation (ดีลเลอร์รถหลายยี่ห้อ) สร้างโน้ต 5 อันที่จะใช้ต่อทั้งคอร์ส

**ขั้นตอน:**

1. **เปิด Vault `MyVault`** ที่สร้างไว้ตอน Quick Win โน้ต `ทดลอง` จะเก็บไว้หรือลบก็ได้
2. **สร้างโน้ต `DRIVANA`** กด `Ctrl+N` ตั้งชื่อ แล้ววางข้อความนี้ (โน้ตนี้ใช้ต่อในบทที่ 2)

```obsidian DRIVANA.md
# DRIVANA

**บริษัทสมมติ** ใช้ฝึกในคอร์สนี้ ข้อมูลทั้งหมดไม่ใช่ข้อมูลจริง

## ธุรกิจ
- ดีลเลอร์รถหลายยี่ห้อ มี 4 โชว์รูม
- ขายรถ 3 แบรนด์: Brand A (รถญี่ปุ่นยอดนิยม) · Brand B (EV ผู้ผลิตใหม่) · Brand C (รถยุโรปพรีเมียม)

## ลูกค้า
- ซื้อรถคันแรก
- ครอบครัวเปลี่ยนรถ
- ย้ายมาใช้ EV
- องค์กรและ SME

## เรื่องที่ทีมวางแผนกำลังดู
- [ ] งบการตลาดปีหน้าควรใส่ที่ลูกค้ากลุ่มไหน
- [ ] คู่แข่งรายใหม่ที่เปิดโชว์รูม EV ใกล้เรา
```

3. **สร้างโน้ต `ประชุมทีม 2026-12-14`** วางข้อความนี้ ชื่อโน้ตที่ขึ้นต้นหรือลงท้ายด้วยวันที่แบบ ปี-เดือน-วัน จะเรียงตามเวลาให้เองในรายการไฟล์

```obsidian ประชุมทีม 2026-12-14.md
# ประชุมทีมวางแผน 14 ธ.ค. 2026

## ผู้เข้าประชุม
- หัวหน้าทีม · ฉัน · ฝ่ายขาย (ข้อมูลสมมติ)

## ประเด็น
- ยอดขาย EV โตเร็ว แต่กำไรต่อคันต่ำ
- ==ยังไม่มีข้อมูลคู่แข่งฝั่ง EV==

## ตัดสินใจ
- **ทำข้อมูลคู่แข่งให้ครบก่อนประชุมงบ**

## งานต่อ
- [ ] รวบรวมข้อมูลคู่แข่ง 4 ราย
- [ ] ขอยอดขายรายโชว์รูมจากฝ่ายขาย
```

4. **เขียนอีก 3 โน้ตเอง** ใช้งานจริงของคุณได้ ขอแค่ไม่ใช่ข้อมูลลับของบริษัทหรือข้อมูลลูกค้า

| ชื่อโน้ต | ใส่อะไร | Markdown ที่ต้องมี |
| --- | --- | --- |
| `งานสัปดาห์นี้` | งานที่ต้องทำ 3–5 ข้อ | `##` และ `- [ ]` |
| `ไอเดีย` | ความคิดที่ยังไม่ได้ลงมือทำ | `-` และ `==ไฮไลต์==` อย่างน้อย 1 จุด |
| `แหล่งข้อมูล` | เว็บที่เปิดใช้บ่อยในงาน | `[ชื่อเว็บ](ลิงก์)` อย่างน้อย 3 ลิงก์ |

5. **ลองครบ 3 โหมด** เปิดโน้ต `ประชุมทีม 2026-12-14` สลับเป็น Source mode ดูเครื่องหมาย แล้วกด `Ctrl+E` ดู Reading view จากนั้นกลับมา Live Preview
6. **เช็คว่าไฟล์เป็นของเรา** เปิดโฟลเดอร์ MyVault ด้วย File Explorer หรือ Finder ต้องเห็นไฟล์ `.md` อย่างน้อย 5 ไฟล์ เปิดสัก 1 ไฟล์ด้วย Notepad หรือ TextEdit
7. **ถ้ามีเวลาเหลือ** เปิด Sandbox vault (ไอคอนเครื่องหมายคำถามข้างชื่อ Vault มุมซ้ายล่าง) ดูตัวอย่างโน้ตที่ Obsidian เตรียมไว้

ถ้าเคยจดโน้ตไว้ในกระดาษหรือแชต ลองใช้ Template 1 ให้ Claude จัดเป็น Markdown แล้ววางเป็นโน้ตเพิ่มได้

---

### ✅ Acceptance Criteria

| เกณฑ์ | ผ่าน ✅ | ไม่ผ่าน ❌ |
| --- | --- | --- |
| ติดตั้งและสร้าง Vault | เปิด Obsidian แล้วเห็น Vault ชื่อ MyVault | ยังติดตั้งไม่เสร็จ หรือยังไม่ได้สร้าง Vault |
| โน้ต 5 อัน | มีครบทั้ง 5 อัน และเห็นเป็นไฟล์ `.md` ในโฟลเดอร์ | มีไม่ครบ หรือหาไฟล์ในโฟลเดอร์ไม่เจอ |
| เขียน Markdown | มีหัวข้อ รายการ เช็คลิสต์ ตัวหนา ไฮไลต์ และลิงก์เว็บ อย่างละ 1 จุดขึ้นไป | ขาดบางแบบ หรือพิมพ์แล้วไม่จัดรูป |
| 3 โหมด | บอกได้ว่าโหมดไหนเห็นเครื่องหมาย และโหมดไหนไว้อ่านอย่างเดียว | ยังแยกไม่ออก |
| ไฟล์เป็นของเรา | เปิดโน้ต 1 อันด้วยโปรแกรมแก้ข้อความได้ และเห็นข้อความเดียวกัน | ยังไม่ได้ลองเปิดนอก Obsidian |

---

### 🚨 Common Errors

| ปัญหาที่เจอบ่อย | สาเหตุ | วิธีแก้ทันที |
| --- | --- | --- |
| พิมพ์ `#` แล้วไม่เป็นหัวข้อ | ไม่ได้เว้นวรรคหลัง `#` | พิมพ์ `# ` (มีเว้นวรรค) แล้วตามด้วยข้อความ |
| เช็คลิสต์ไม่ขึ้นเป็นกล่อง | พิมพ์ `[]` ติดกัน หรือไม่มี `-` นำหน้า | พิมพ์ให้ครบ `- [ ] ` มีเว้นวรรคในวงเล็บและหลังวงเล็บ |
| บรรทัดที่เคอร์เซอร์อยู่โผล่เครื่องหมาย | เป็นปกติของ Live Preview | เลื่อนเคอร์เซอร์ออกไปบรรทัดอื่น เครื่องหมายจะหายเอง |
| หาโฟลเดอร์ `.obsidian` ไม่เจอ | ระบบซ่อนโฟลเดอร์ที่ขึ้นต้นด้วยจุด | ไม่ต้องหา ปล่อยไว้แบบนั้น ห้ามลบ |
| เปิด Obsidian แล้วเจอ Vault อื่น | เคยเปิด Vault ตัวอย่างหรือ Vault อื่นไว้ | คลิกชื่อ Vault มุมซ้ายล่าง → Manage vaults → เลือก MyVault |
| เปิดไฟล์ `.md` แล้วเครื่องถามว่าจะใช้โปรแกรมอะไร | เครื่องยังไม่รู้จักนามสกุล `.md` | เลือก Notepad (Mac: TextEdit) หรือเลือก Obsidian เป็นโปรแกรมเปิดไฟล์ `.md` |

---

### 📖 Further Reading

- [Download and install Obsidian](https://help.obsidian.md/install) — วิธีติดตั้งทุกระบบ รวมถึงมือถือ
- [Create a vault](https://help.obsidian.md/vault) — สร้าง Vault ใหม่ หรือเปิดโฟลเดอร์ที่มีอยู่แล้วเป็น Vault
- [How Obsidian stores data](https://help.obsidian.md/data-storage) — Obsidian เก็บไฟล์และการตั้งค่าไว้ที่ไหน
- [Basic formatting syntax](https://help.obsidian.md/syntax) — Markdown ทั้งหมดที่ Obsidian รองรับ
- [Views and editing mode](https://help.obsidian.md/edit-and-read) — Live Preview, Source mode และ Reading view
- [Pricing](https://obsidian.md/pricing) — ราคาและบริการเสริมของ Obsidian

---

### 🔎 อยากรู้เพิ่ม (ข้ามได้)

- **ทำตารางใน Markdown** พิมพ์ `| หัวคอลัมน์ | หัวคอลัมน์ |` บรรทัดถัดไป `| --- | --- |` แล้วตามด้วยแถวข้อมูล หรือใช้คำสั่ง **Insert Table** จาก Command palette (`Ctrl+P` / Mac: `Cmd+P`) ก็ได้
- **ในโฟลเดอร์ `.obsidian` มีอะไร** การตั้งค่าเฉพาะของ Vault นี้ เช่น ปุ่มลัด ธีม และ Plugin ที่เปิดไว้ ถ้าก๊อปโฟลเดอร์ Vault ไปเครื่องอื่น การตั้งค่าก็ติดไปด้วย
- **เปิดไฟล์ `.md` ที่อยู่นอก Vault** Obsidian บนคอมพิวเตอร์เปิดได้ด้วยคำสั่ง **Open file from outside the vault** ใน Command palette ไฟล์อยู่ที่เดิม ไม่ถูกย้ายเข้า Vault

**Obsidian เทียบกับแอปโน้ตออนไลน์**

| เรื่อง | แอปโน้ตแบบออนไลน์หลายตัว | Obsidian |
| --- | --- | --- |
| โน้ตเก็บที่ไหน | เซิร์ฟเวอร์ของผู้ให้บริการ | โฟลเดอร์ในเครื่องเรา |
| รูปแบบไฟล์ | รูปแบบเฉพาะของแอป ย้ายออกต้องกดส่งออก | ไฟล์ข้อความ `.md` เปิดด้วยโปรแกรมไหนก็ได้ |
| ไม่มีเน็ต | บางแอปเปิดไม่ได้ | ใช้ได้ปกติ |
| ให้ AI อ่าน | ต้องรอแอปเปิดช่องทางเชื่อม | AI ที่เปิดโฟลเดอร์ได้ อ่านได้เลย |
| ค่าใช้จ่าย | แล้วแต่แอป | ฟรี ใช้ในงานบริษัทก็ฟรี |

> 💡 **รู้หรือไม่:** Obsidian ใช้ฟรีโดยไม่ต้องสมัครสมาชิก ใช้ในงานบริษัทก็ไม่บังคับซื้อ License ส่วนบริการเสริมที่เสียเงินคือ **Sync** (ซิงก์โน้ตข้ามเครื่อง) และ **Publish** (ทำเว็บจากโน้ต) ซึ่งคอร์สนี้ไม่ต้องใช้ (ข้อมูลจากหน้า Pricing ของ obsidian.md ตรวจเมื่อธันวาคม 2026)

**ปุ่มอื่นที่มุมซ้ายล่างของหน้าจอ**

- **ชื่อ Vault ที่มุมซ้ายล่าง** คลิกเพื่อสลับ Vault หรือเลือก **Manage vaults** เพื่อเปิด Vault อื่น
- **ไอคอนเครื่องหมายคำถามข้างชื่อ Vault** มี **Sandbox vault** เป็น Vault ตัวอย่างของ Obsidian ลองกดเล่นได้โดยไม่กระทบโน้ตของเรา

**Prompt เสริม: ให้ช่วยคิดว่าโน้ต 5 อันแรกควรมีอะไร**

```prompt claude
ฉันเพิ่งเริ่มใช้ Obsidian งานของฉันคือ [ตำแหน่งและหน้าที่ เช่น ฝ่ายวางแผน บริษัทขายรถ]
ช่วยเสนอโน้ต 5 อันแรกที่ฉันจะเปิดใช้ซ้ำทุกสัปดาห์
แต่ละอันบอก: ชื่อโน้ต · ใช้ทำอะไร · หัวข้อ ## ที่ควรมี 3–4 หัวข้อ
ห้ามเสนอโน้ตที่ต้องใส่ข้อมูลลับของบริษัทหรือข้อมูลลูกค้า
```

**Prompt เสริม: อธิบายเครื่องหมายที่ไม่เข้าใจ**

```prompt claude
ฉันเห็นเครื่องหมายเหล่านี้ในโน้ต Markdown แต่ไม่รู้ว่าทำอะไร
ช่วยอธิบายทีละตัวเป็นภาษาง่ายๆ พร้อมตัวอย่างสั้นๆ ตัวละ 1 บรรทัด

[วางบรรทัดที่สงสัย]
```
