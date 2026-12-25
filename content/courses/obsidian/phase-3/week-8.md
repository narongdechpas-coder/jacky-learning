---
title: "ให้ Claude อ่านและแก้ Vault (สำรองไฟล์ก่อนเสมอ)"
hours: 3
---

## 📅 สัปดาห์ที่ 8 — ให้ Claude อ่านและแก้ Vault (สำรองไฟล์ก่อนเสมอ)

### ⏱️ เวลาโดยประมาณ

ศึกษา 1 ชม. + Workshop 2 ชม. = รวม 3 ชม.

---

### 🎯 สิ่งที่ทำได้เมื่อจบสัปดาห์นี้

- สำรอง Vault ทั้งก้อนเป็นไฟล์ zip และกู้โน้ตคืนได้ ก่อนให้ AI แตะไฟล์ครั้งแรก
- ส่งโน้ตให้ Claude อ่านได้ 2 ทาง: แนบไฟล์ในแชต หรือให้ Cowork ทำงานในโฟลเดอร์ Vault
- ตั้งกติกาให้ Claude เขียนได้เฉพาะไฟล์ใหม่ในโฟลเดอร์ `AI` โน้ตเดิมห้ามแตะ
- ได้สรุปประจำสัปดาห์ที่ Claude ร่างจาก Daily note โน้ตประชุม และทะเบียนโปรเจกต์ ทุกข้อมีลิงก์กลับไปโน้ตต้นทาง

---

### 😊 Jacky ขออธิบายเพิ่มเติมว่า

<figure class="scene-fig"><img src="/courses/obsidian/images/ob-w8.webp" alt="สำรองก่อน แล้วค่อยให้ AI เข้ามาทำงาน"><figcaption><b>สำรองก่อน แล้วค่อยให้ AI เข้ามาทำงาน</b><span>AI เขียนได้เฉพาะโต๊ะของตัวเอง</span></figcaption></figure>

7 สัปดาห์ที่ผ่านมาเราสะสมโน้ตที่มีโครงเดียวกัน มีลิงก์ และมี Properties ทุกอย่างเป็นไฟล์ข้อความธรรมดา AI จึงอ่านได้ทันทีโดยไม่ต้องแปลงอะไร บทนี้คือจุดที่ "สมองที่สองที่ AI อ่านได้" เริ่มทำงานจริง

ให้ AI เข้า Vault ก็เหมือนให้ผู้ช่วยคนใหม่เข้าห้องเก็บเอกสาร ก่อนส่งกุญแจ เราถ่ายสำเนาเอกสารทั้งห้องเก็บไว้ แล้วเตรียมลิ้นชักว่างให้หนึ่งลิ้นชัก ผู้ช่วยเปิดอ่านได้ทุกแฟ้ม แต่วางงานของตัวเองได้แค่ในลิ้นชักนั้น เราตรวจงานก่อน แล้วค่อยหยิบไปใช้

ใน Vault ของเรา สำเนาคือไฟล์ zip ลิ้นชักคือโฟลเดอร์ `AI` และข้อตกลงคือกติกาที่วางให้ Claude ทุกครั้ง งานแรกที่ให้ทำคือสรุปประจำสัปดาห์ เพราะใช้โน้ตที่เรามีอยู่แล้วทั้งหมด และตรวจได้ง่ายว่าถูกหรือผิด

---

### ⚡ Quick Win (ทดสอบก่อนเริ่ม 5 นาที)

1. เปิดโน้ตรายวันในโฟลเดอร์ `Daily` ที่มีลิงก์ไปโน้ตอื่นอย่างน้อย 1 ลิงก์ (เช่นวันที่มีประชุม)
2. สลับเป็น Source mode กด `Ctrl+A` แล้ว `Ctrl+C` (Mac: `Cmd`)
3. เปิด Claude วางโน้ตลงในช่องแชต แล้วพิมพ์ Prompt นี้ต่อท้าย

```prompt claude
สรุปโน้ตด้านบนเป็น 3 ข้อ ถ้าพูดถึงโน้ตอื่น ให้เขียนชื่อโน้ตเป็น [[ชื่อโน้ต]] โดยใช้เฉพาะชื่อที่มีอยู่ในโน้ตนี้
```

4. ก๊อปคำตอบของ Claude สร้างโน้ตใหม่ในโฟลเดอร์ `Inbox` ชื่อ `ทดลอง AI` แล้ววางลงไป
5. คลิกลิงก์ในโน้ตนั้น

→ ถ้าลิงก์ที่ Claude เขียนพาไปเปิดโน้ตเดิมใน Vault ได้จริง นับว่าผ่าน Quick Win แล้ว 🎉

---

### 📖 เนื้อหาหลัก: ให้ AI ทำงานใน Vault อย่างปลอดภัย

#### 1. สำรองก่อนทุกครั้ง: zip ทั้ง Vault

ก่อนให้ AI แตะไฟล์ครั้งแรก และทุกครั้งก่อนสั่งงานใหญ่ ให้สำรอง Vault ทั้งโฟลเดอร์เป็นไฟล์ zip (ไฟล์บีบอัดที่รวมทุกไฟล์ไว้ในไฟล์เดียว) ใช้เวลาไม่ถึงนาที

1. เปิดโฟลเดอร์ Documents ในเครื่อง (ที่สร้าง Vault ไว้ตั้งแต่บทที่ 1)
2. คลิกขวาที่โฟลเดอร์ `MyVault`
   - Windows: **Send to** → **Compressed (zipped) folder**
   - Mac: **Compress "MyVault"**
3. เปลี่ยนชื่อไฟล์ที่ได้ ใส่วันที่ต่อท้าย เช่น `MyVault-backup-2026-12-21.zip`

- **เก็บไฟล์ zip ไว้นอก MyVault** ถ้าเก็บไว้ข้างใน AI ที่ทำงานใน Vault จะมองเห็นและแตะไฟล์นั้นได้
- **สำรองครั้งเดียวไม่พอ** ทำใหม่ทุกครั้งก่อนสั่งงานใหญ่ ไฟล์เก่าลบทิ้งได้เมื่อมั่นใจว่างานล่าสุดถูกต้อง
- เรื่องเก็บสำรองไว้หลายที่ และการซิงก์ เรียนเต็มๆ ในบทที่ 11

#### 2. กู้โน้ตทีละไฟล์ด้วย File recovery

Obsidian มีตัวช่วยในตัวชื่อ **File recovery** คอยเก็บสำเนาโน้ตไว้เองเป็นระยะ เก็บย้อนหลัง **7 วัน** ถ้า AI แก้โน้ตผิดแค่อันสองอัน กู้จากตรงนี้เร็วที่สุด

1. เปิด **Settings** เลื่อนแถบซ้ายลงไปส่วน **Core plugins** แล้วเลือก **File recovery**
2. ที่ **Snapshots** กด **View**
3. พิมพ์ชื่อโน้ตที่จะกู้ เลือกจากรายการ แล้วกด `Enter`
4. เลือกเวลาของสำเนาที่ต้องการ เปิด **Show changes** ถ้าอยากดูว่าต่างจากตอนนี้ตรงไหน
5. กด **Restore** เพื่อกู้ทั้งโน้ต หรือ **Copy** เพื่อก๊อปบางส่วนไปวางเอง

<!-- fig:w8-backup -->
<div class="fig-row fig-row--2"><figure class="fig"><svg viewBox="0 0 360 176" role="img" aria-label="ไฟล์สำรอง zip" xmlns="http://www.w3.org/2000/svg"><title>ไฟล์สำรอง zip</title><rect x="0.5" y="0.5" width="359.0" height="175.0" rx="8" fill="#FFFFFF" stroke="#D5D9DF" stroke-width="1"/><rect x="1.0" y="1.0" width="358.0" height="30.0" rx="8" fill="#F5F6F8"/><line x1="1.0" y1="31.0" x2="359.0" y2="31.0" stroke="#D5D9DF" stroke-width="1"/><circle cx="14" cy="16" r="4" fill="#E6E8EC"/><circle cx="26" cy="16" r="4" fill="#E6E8EC"/><circle cx="38" cy="16" r="4" fill="#E6E8EC"/><text x="56.0" y="20.0" font-size="12" fill="#5F6773" font-weight="400" text-anchor="start">Documents</text><path d="M18 48h4l1.5 1.5h5.5v7h-11z" fill="#5F6773"/><text x="38.0" y="56.0" font-size="12.5" fill="#5F6773" font-weight="400" text-anchor="start">MyVault</text><text x="344.0" y="56.0" font-size="11" fill="#A3AAB4" font-weight="400" text-anchor="end">AI ทำงานในนี้</text><rect x="8.0" y="68.0" width="344.0" height="22.0" rx="5" fill="#F1EBFF" stroke="#7C3AED" stroke-width="1.2"/><path d="M19 72h6l3 3v8h-9z" fill="none" stroke="#7C3AED" stroke-width="1.2"/><text x="38.0" y="83.0" font-size="12.5" fill="#1B1F24" font-weight="600" text-anchor="start">MyVault-backup-2026-12-21.zip</text><text x="344.0" y="83.0" font-size="11" fill="#7C3AED" font-weight="400" text-anchor="end">อยู่นอก Vault</text><path d="M18 102h4l1.5 1.5h5.5v7h-11z" fill="#A3AAB4"/><text x="38.0" y="110.0" font-size="12.5" fill="#A3AAB4" font-weight="400" text-anchor="start">งานอื่น</text><rect x="8.0" y="41.0" width="344.0" height="22.0" rx="5" fill="none" stroke="#C9CED6" stroke-width="1.2" stroke-dasharray="4 3"/></svg><figcaption><b>สำรองทั้ง Vault เป็นไฟล์ zip</b><span>ไฟล์ zip อยู่ข้างโฟลเดอร์ MyVault ไม่ได้อยู่ข้างใน AI จึงแตะไม่ถึง</span></figcaption></figure><figure class="fig"><svg viewBox="0 0 360 176" role="img" aria-label="File recovery" xmlns="http://www.w3.org/2000/svg"><title>File recovery</title><rect x="0.5" y="0.5" width="359.0" height="175.0" rx="8" fill="#FFFFFF" stroke="#D5D9DF" stroke-width="1"/><rect x="10.0" y="10.0" width="340.0" height="26.0" rx="6" fill="#FFFFFF" stroke="#D5D9DF" stroke-width="1"/><text x="20.0" y="27.0" font-size="12" fill="#5F6773" font-weight="400" text-anchor="start">งานสัปดาห์นี้</text><rect x="96.0" y="16.0" width="1.6" height="14" fill="#5F6773"/><line x1="1.0" y1="46.0" x2="359.0" y2="46.0" stroke="#E9ECF0" stroke-width="1"/><text x="16.0" y="70.0" font-size="11.5" fill="#A3AAB4" font-weight="400" text-anchor="start">2026-12-21 09:40</text><rect x="8.0" y="80.0" width="140.0" height="23.0" rx="5" fill="#F1EBFF" stroke="#7C3AED" stroke-width="1.4"/><text x="16.0" y="96.0" font-size="11.5" fill="#7C3AED" font-weight="600" text-anchor="start">2026-12-18 16:30</text><text x="16.0" y="122.0" font-size="11.5" fill="#A3AAB4" font-weight="400" text-anchor="start">2026-12-16 10:05</text><line x1="156.0" y1="46.0" x2="156.0" y2="136.0" stroke="#E9ECF0" stroke-width="1"/><text x="166.0" y="66.0" font-size="12" fill="#5F6773" font-weight="700" text-anchor="start">งานสัปดาห์นี้</text><rect x="166.0" y="78.0" width="150.0" height="6.0" rx="3" fill="#E9ECF0"/><rect x="166.0" y="91.0" width="120.0" height="6.0" rx="3" fill="#E9ECF0"/><rect x="166.0" y="104.0" width="160.0" height="6.0" rx="3" fill="#E9ECF0"/><rect x="166.0" y="117.0" width="96.0" height="6.0" rx="3" fill="#E9ECF0"/><line x1="1.0" y1="136.0" x2="359.0" y2="136.0" stroke="#E9ECF0" stroke-width="1"/><rect x="12.0" y="147.0" width="22.0" height="12.0" rx="6" fill="#FFFFFF" stroke="#C9CED6" stroke-width="1"/><circle cx="18" cy="153" r="4" fill="#C9CED6"/><text x="40.0" y="157.0" font-size="11" fill="#A3AAB4" font-weight="400" text-anchor="start">Show changes</text><rect x="192.0" y="143.0" width="66.0" height="22.0" rx="5" fill="#FFFFFF" stroke="#D5D9DF" stroke-width="1"/><text x="225.0" y="158.0" font-size="11.5" fill="#A3AAB4" font-weight="600" text-anchor="middle">Copy</text><rect x="266.0" y="143.0" width="82.0" height="22.0" rx="5" fill="#7C3AED"/><text x="307.0" y="158.0" font-size="11.5" fill="#FFFFFF" font-weight="700" text-anchor="middle">Restore</text></svg><figcaption><b>File recovery กู้โน้ตทีละไฟล์</b><span>พิมพ์ชื่อโน้ต เลือกเวลาของสำเนา แล้วกด Restore</span></figcaption></figure></div>
<!-- /fig -->

File recovery กู้ได้เฉพาะโน้ตและ Canvas สำเนาอยู่ในเครื่องนี้เครื่องเดียว และ Obsidian เองก็บอกว่าไม่ใช่ระบบสำรองเต็มรูปแบบ จึงต้องมีไฟล์ zip คู่กันเสมอ

| เกิดอะไรขึ้น | กู้ด้วย |
| --- | --- |
| โน้ตถูกแก้ผิด 1–2 อัน | File recovery |
| ไฟล์หายหลายอัน ถูกย้าย หรือโฟลเดอร์หาย | แตกไฟล์ zip แล้วก๊อปเฉพาะไฟล์ที่เสียกลับเข้า Vault |

#### 3. เลือกทางให้ Claude อ่านโน้ต

<!-- fig:w8-paths -->
<div class="fig-row fig-row--2"><figure class="fig"><svg viewBox="0 0 360 200" role="img" aria-label="ทาง A" xmlns="http://www.w3.org/2000/svg"><title>ทาง A</title><rect x="0.5" y="0.5" width="359.0" height="199.0" rx="8" fill="#FFFFFF" stroke="#D5D9DF" stroke-width="1"/><rect x="10.0" y="12.0" width="142.0" height="176.0" rx="10" fill="#F5F6F8" stroke="#D5D9DF" stroke-width="1"/><path d="M22 23h4l1.5 1.5h5.5v7h-11z" fill="#5F6773"/><text x="38.0" y="31.0" font-size="12.5" fill="#1B1F24" font-weight="700" text-anchor="start">MyVault</text><rect x="20.0" y="44.0" width="122.0" height="24.0" rx="6" fill="#FFFFFF" stroke="#D5D9DF" stroke-width="1"/><path d="M30 53h4l1.5 1.5h5.5v7h-11z" fill="#A3AAB4"/><text x="46.0" y="60.0" font-size="12" fill="#5F6773" font-weight="400" text-anchor="start">Daily</text><rect x="20.0" y="74.0" width="122.0" height="24.0" rx="6" fill="#FFFFFF" stroke="#D5D9DF" stroke-width="1"/><path d="M30 83h4l1.5 1.5h5.5v7h-11z" fill="#A3AAB4"/><text x="46.0" y="90.0" font-size="12" fill="#5F6773" font-weight="400" text-anchor="start">Meetings</text><rect x="20.0" y="104.0" width="122.0" height="24.0" rx="6" fill="#FFFFFF" stroke="#D5D9DF" stroke-width="1"/><path d="M30 113h4l1.5 1.5h5.5v7h-11z" fill="#A3AAB4"/><text x="46.0" y="120.0" font-size="12" fill="#5F6773" font-weight="400" text-anchor="start">Projects</text><line x1="20.0" y1="140.0" x2="142.0" y2="140.0" stroke="#D5D9DF" stroke-width="1" stroke-dasharray="3 3"/><rect x="20.0" y="150.0" width="122.0" height="26.0" rx="6" fill="#F1EBFF" stroke="#7C3AED" stroke-width="1.4"/><path d="M30 160h4l1.5 1.5h5.5v7h-11z" fill="#7C3AED"/><text x="46.0" y="168.0" font-size="12.5" fill="#7C3AED" font-weight="700" text-anchor="start">AI</text><rect x="252.0" y="66.0" width="98.0" height="64.0" rx="10" fill="#FFFFFF" stroke="#5F6773" stroke-width="1.3"/><text x="301.0" y="94.0" font-size="13.5" fill="#1B1F24" font-weight="700" text-anchor="middle">Claude</text><text x="301.0" y="113.0" font-size="11.5" fill="#A3AAB4" font-weight="400" text-anchor="middle">แชต</text><line x1="144.0" y1="86.0" x2="250.0" y2="86.0" stroke="#7C3AED" stroke-width="1.8"/><path d="M250.0 86.0L242.8 89.5L242.8 82.5z" fill="#7C3AED"/><rect x="159.0" y="76.0" width="76.0" height="20.0" rx="10" fill="#FFFFFF" stroke="#7C3AED" stroke-width="1.2"/><text x="197.0" y="90.0" font-size="11" fill="#7C3AED" font-weight="700" text-anchor="middle">เราแนบไฟล์</text><line x1="250.0" y1="118.0" x2="144.0" y2="160.0" stroke="#7C3AED" stroke-width="1.8"/><path d="M144.0 160.0L149.4 154.1L152.0 160.6z" fill="#7C3AED"/><rect x="162.2" y="129.0" width="69.6" height="20.0" rx="10" fill="#FFFFFF" stroke="#7C3AED" stroke-width="1.2"/><text x="197.0" y="143.0" font-size="11" fill="#7C3AED" font-weight="700" text-anchor="middle">เราวางเอง</text></svg><figcaption><b>ทาง A: แนบไฟล์ในแชต</b><span>Claude เห็นเฉพาะไฟล์ที่แนบ เราวางผลลงโฟลเดอร์ AI เอง</span></figcaption></figure><figure class="fig"><svg viewBox="0 0 360 200" role="img" aria-label="ทาง B" xmlns="http://www.w3.org/2000/svg"><title>ทาง B</title><rect x="0.5" y="0.5" width="359.0" height="199.0" rx="8" fill="#FFFFFF" stroke="#D5D9DF" stroke-width="1"/><rect x="10.0" y="12.0" width="142.0" height="176.0" rx="10" fill="#F5F6F8" stroke="#D5D9DF" stroke-width="1"/><path d="M22 23h4l1.5 1.5h5.5v7h-11z" fill="#5F6773"/><text x="38.0" y="31.0" font-size="12.5" fill="#1B1F24" font-weight="700" text-anchor="start">MyVault</text><rect x="20.0" y="44.0" width="122.0" height="24.0" rx="6" fill="#FFFFFF" stroke="#D5D9DF" stroke-width="1"/><path d="M30 53h4l1.5 1.5h5.5v7h-11z" fill="#A3AAB4"/><text x="46.0" y="60.0" font-size="12" fill="#5F6773" font-weight="400" text-anchor="start">Daily</text><rect x="20.0" y="74.0" width="122.0" height="24.0" rx="6" fill="#FFFFFF" stroke="#D5D9DF" stroke-width="1"/><path d="M30 83h4l1.5 1.5h5.5v7h-11z" fill="#A3AAB4"/><text x="46.0" y="90.0" font-size="12" fill="#5F6773" font-weight="400" text-anchor="start">Meetings</text><rect x="20.0" y="104.0" width="122.0" height="24.0" rx="6" fill="#FFFFFF" stroke="#D5D9DF" stroke-width="1"/><path d="M30 113h4l1.5 1.5h5.5v7h-11z" fill="#A3AAB4"/><text x="46.0" y="120.0" font-size="12" fill="#5F6773" font-weight="400" text-anchor="start">Projects</text><line x1="20.0" y1="140.0" x2="142.0" y2="140.0" stroke="#D5D9DF" stroke-width="1" stroke-dasharray="3 3"/><rect x="20.0" y="150.0" width="122.0" height="26.0" rx="6" fill="#F1EBFF" stroke="#7C3AED" stroke-width="1.4"/><path d="M30 160h4l1.5 1.5h5.5v7h-11z" fill="#7C3AED"/><text x="46.0" y="168.0" font-size="12.5" fill="#7C3AED" font-weight="700" text-anchor="start">AI</text><rect x="252.0" y="66.0" width="98.0" height="64.0" rx="10" fill="#FFFFFF" stroke="#5F6773" stroke-width="1.3"/><text x="301.0" y="94.0" font-size="13.5" fill="#1B1F24" font-weight="700" text-anchor="middle">Claude</text><text x="301.0" y="113.0" font-size="11.5" fill="#A3AAB4" font-weight="400" text-anchor="middle">Cowork</text><line x1="144.0" y1="56.0" x2="250.0" y2="86.0" stroke="#C9CED6" stroke-width="1.3"/><path d="M250.0 86.0L242.1 87.4L244.0 80.7z" fill="#C9CED6"/><line x1="144.0" y1="86.0" x2="250.0" y2="86.0" stroke="#C9CED6" stroke-width="1.3"/><path d="M250.0 86.0L242.8 89.5L242.8 82.5z" fill="#C9CED6"/><line x1="144.0" y1="116.0" x2="250.0" y2="86.0" stroke="#C9CED6" stroke-width="1.3"/><path d="M250.0 86.0L244.0 91.3L242.1 84.6z" fill="#C9CED6"/><rect x="176.0" y="52.0" width="40.0" height="20.0" rx="10" fill="#FFFFFF" stroke="#C9CED6" stroke-width="1.2"/><text x="196.0" y="66.0" font-size="11" fill="#A3AAB4" font-weight="700" text-anchor="middle">อ่าน</text><line x1="250.0" y1="118.0" x2="144.0" y2="160.0" stroke="#7C3AED" stroke-width="1.8"/><path d="M144.0 160.0L149.4 154.1L152.0 160.6z" fill="#7C3AED"/><rect x="149.4" y="129.0" width="95.2" height="20.0" rx="10" fill="#FFFFFF" stroke="#7C3AED" stroke-width="1.2"/><text x="197.0" y="143.0" font-size="11" fill="#7C3AED" font-weight="700" text-anchor="middle">เขียนไฟล์ใหม่</text></svg><figcaption><b>ทาง B: Cowork ในโฟลเดอร์ Vault</b><span>Claude อ่านได้ทุกโฟลเดอร์ แต่เขียนได้เฉพาะไฟล์ใหม่ใน AI</span></figcaption></figure></div>
<!-- /fig -->

| | ทาง A: แนบไฟล์ในแชต | ทาง B: Cowork ในโฟลเดอร์ Vault |
| --- | --- | --- |
| ใช้ได้กับ | ทุกแพ็กเกจ รวมแพ็กเกจฟรี | แพ็กเกจที่เสียเงิน และแอป Claude Desktop บน Windows หรือ Mac |
| Claude อ่านได้ | เฉพาะไฟล์ที่เราแนบหรือวาง | ทุกโน้ตใน Vault |
| ใครเขียนไฟล์ลง Vault | เรา ก๊อปคำตอบไปวางเอง | Claude เขียนไฟล์ใหม่ให้เอง |
| ความเสี่ยงต่อโน้ตเดิม | ไม่มี | มี ถ้าไม่สำรองและไม่ตั้งกติกา |
| เหมาะกับ | งานที่ใช้โน้ตไม่กี่อัน | งานที่ต้องอ่านโน้ตเยอะ หรือทำซ้ำทุกสัปดาห์ |

**ข้อแนะนำ:** ถ้ามีแพ็กเกจที่เสียเงิน ใช้ทาง B ในเวิร์กช็อป เพราะบทที่ 9–12 ใช้ทางนี้เป็นหลัก ถ้าใช้แพ็กเกจฟรี ทาง A ได้ผลเหมือนกัน แค่ต้องแนบไฟล์เอง

ทาง B ทำงานแบบนี้

- **Cowork** คือโหมดที่ให้ Claude ลงมือทำงานหลายขั้นเอง เช่น เปิดไฟล์ อ่าน แล้วเขียนไฟล์ใหม่ (คอร์ส AI Agent สอนละเอียด)
- Claude เข้าถึงไฟล์ในเครื่องได้เฉพาะโฟลเดอร์ที่เราเลือกให้ และต้องเปิดแอป Claude Desktop ค้างไว้ระหว่างทำงาน
- ไฟล์ที่ Claude เขียนลง Vault จะโผล่ใน Obsidian ทันที เพราะ Obsidian อัปเดตตามไฟล์ในโฟลเดอร์ให้เอง

> ⚠️ **ทั้งสองทาง เนื้อหาโน้ตที่ Claude อ่านจะถูกส่งไปประมวลผลที่เซิร์ฟเวอร์ของ Anthropic** ทาง B ก็เช่นกัน แม้ไฟล์จะอยู่ในเครื่องเรา Vault ในคอร์สนี้ใช้ข้อมูลสมมติจึงใช้ได้เลย ส่วนโน้ตงานจริงที่เป็นข้อมูลลับ ให้ทำตามบทที่ 11 ก่อน

#### 4. โฟลเดอร์ AI และกติกา

สร้างโฟลเดอร์ `AI` ไว้ชั้นบนสุดของ Vault ทุกอย่างที่ Claude เขียนต้องลงที่นี่ก่อน เราตรวจแล้วค่อยย้ายหรือก๊อปไปใช้

กติกาหลักมี 4 ข้อ (ข้อความเต็มอยู่ใน Template 1)

- **อ่านได้ทุกโน้ต** แต่เขียนได้เฉพาะไฟล์ใหม่ในโฟลเดอร์ `AI`
- **ห้ามแก้ ย้าย เปลี่ยนชื่อ หรือลบไฟล์อื่น** ถ้าเห็นว่าควรแก้ ให้เขียนเป็นข้อเสนอในไฟล์ใหม่
- **ลิงก์ใช้ `[[ชื่อโน้ต]]`** สะกดตรงกับชื่อไฟล์ทุกตัวอักษร
- **ทุกข้อเท็จจริงมีลิงก์ที่มา** ถ้าโน้ตไม่มีข้อมูล ให้เขียนว่า "ไม่พบในโน้ต" ห้ามเดา

เก็บกติกาเป็นโน้ตชื่อ `กติกา AI` ในโฟลเดอร์ `AI` แล้วก๊อปไปวางเป็นข้อความแรกทุกครั้งที่เริ่มงานใหม่ Cowork มีที่ใส่ข้อความกำกับประจำโฟลเดอร์ชื่อ **Folder instructions** ใช้แทนการวางทุกครั้งได้ แต่ Claude แก้ข้อความนี้เองได้ระหว่างทำงาน จึงควรเปิดดูเป็นระยะ

#### 5. งานแรก: สรุปประจำสัปดาห์

สรุปประจำสัปดาห์ (Weekly review) ดึงข้อมูลจากโน้ตที่เราจดอยู่แล้ว นี่คือเหตุผลที่บทที่ 4–5 ให้ทุกโน้ตใช้แม่แบบเดียวกัน Claude รู้ทันทีว่าต้องหาอะไรตรงไหน

สรุปมี 5 หัวข้อ: งานที่เสร็จ · สิ่งที่ตัดสินใจ · โปรเจกต์ที่ต้องจับตา · งานค้างสัปดาห์หน้า · ไม่พบในโน้ต

<!-- fig:w8-review -->
<div class="fig-row fig-row--2"><figure class="fig"><svg viewBox="0 0 360 232" role="img" aria-label="โฟลเดอร์ AI" xmlns="http://www.w3.org/2000/svg"><title>โฟลเดอร์ AI</title><rect x="0.5" y="0.5" width="359.0" height="231.0" rx="8" fill="#FFFFFF" stroke="#D5D9DF" stroke-width="1"/><rect x="2.0" y="2.0" width="100.0" height="228.0" rx="6" fill="#F1EBFF" stroke="#7C3AED" stroke-width="1.5"/><path d="M8 15h4l1.5 1.5h5.5v7h-11z" fill="#1B1F24"/><text x="23.0" y="22.0" font-size="11.5" fill="#1B1F24" font-weight="600" text-anchor="start">AI</text><path d="M19 31h6l3 3v8h-9z" fill="none" stroke="#1B1F24" stroke-width="1.2"/><text x="33.0" y="41.0" font-size="11.5" fill="#1B1F24" font-weight="400" text-anchor="start">กติกา AI</text><rect x="4.0" y="48.0" width="96.0" height="17.0" rx="3" fill="#C4B0F7"/><path d="M19 50h6l3 3v8h-9z" fill="none" stroke="#1B1F24" stroke-width="1.2"/><text x="33.0" y="60.0" font-size="11.5" fill="#1B1F24" font-weight="400" text-anchor="start">สรุปสัปดาห์…</text><path d="M8 72h4l1.5 1.5h5.5v7h-11z" fill="#1B1F24"/><text x="23.0" y="79.0" font-size="11.5" fill="#1B1F24" font-weight="600" text-anchor="start">Clippings</text><path d="M8 91h4l1.5 1.5h5.5v7h-11z" fill="#1B1F24"/><text x="23.0" y="98.0" font-size="11.5" fill="#1B1F24" font-weight="600" text-anchor="start">Daily</text><path d="M8 110h4l1.5 1.5h5.5v7h-11z" fill="#1B1F24"/><text x="23.0" y="117.0" font-size="11.5" fill="#1B1F24" font-weight="600" text-anchor="start">Market</text><path d="M8 129h4l1.5 1.5h5.5v7h-11z" fill="#1B1F24"/><text x="23.0" y="136.0" font-size="11.5" fill="#1B1F24" font-weight="600" text-anchor="start">Meetings</text><path d="M8 148h4l1.5 1.5h5.5v7h-11z" fill="#1B1F24"/><text x="23.0" y="155.0" font-size="11.5" fill="#1B1F24" font-weight="600" text-anchor="start">Projects</text><line x1="6.0" y1="208.0" x2="98.0" y2="208.0" stroke="#E9ECF0" stroke-width="1"/><text x="10.0" y="223.0" font-size="11.5" fill="#1B1F24" font-weight="600" text-anchor="start">▾ MyVault</text><line x1="104.0" y1="1.0" x2="104.0" y2="231.0" stroke="#D5D9DF" stroke-width="1"/><rect x="112.0" y="6.0" width="168.4" height="18.0" rx="4" fill="#F5F6F8" stroke="#D5D9DF" stroke-width="1"/><text x="118.0" y="19.0" font-size="11" fill="#A3AAB4" font-weight="400" text-anchor="start">สรุปสัปดาห์ 2026-12-18</text><text x="116.0" y="46.0" font-size="15" fill="#A3AAB4" font-weight="700" text-anchor="start">สรุปสัปดาห์ 2026-12-18</text><text x="116.0" y="70.0" font-size="12" text-anchor="start"><tspan fill="#A3AAB4" font-weight="400">type</tspan><tspan fill="#A3AAB4" font-weight="400">  ร่างจาก AI</tspan></text><text x="116.0" y="88.0" font-size="12" text-anchor="start"><tspan fill="#A3AAB4" font-weight="400">checked</tspan><tspan fill="#A3AAB4" font-weight="400">  ☐</tspan></text><text x="116.0" y="114.0" font-size="13" fill="#A3AAB4" font-weight="700" text-anchor="start">งานที่เสร็จ</text><circle cx="119" cy="128" r="2" fill="#A3AAB4"/><text x="126.0" y="132.0" font-size="12" fill="#A3AAB4" font-weight="400" text-anchor="start">สำรวจราคาคู่แข่ง</text><text x="116.0" y="152.0" font-size="13" fill="#A3AAB4" font-weight="700" text-anchor="start">สิ่งที่ตัดสินใจ</text><circle cx="119" cy="166" r="2" fill="#A3AAB4"/><text x="126.0" y="170.0" font-size="12" fill="#A3AAB4" font-weight="400" text-anchor="start">ยังไม่ตัดสินงบ…</text><line x1="104.0" y1="210.0" x2="359.0" y2="210.0" stroke="#E9ECF0" stroke-width="1"/></svg><figcaption><b>ไฟล์ที่ Claude เขียนอยู่ในโฟลเดอร์ AI</b><span>โน้ตในโฟลเดอร์อื่นไม่ถูกแตะ ชื่อยาวจะถูกย่อด้วย … ใน Sidebar</span></figcaption></figure><figure class="fig"><svg viewBox="0 0 360 232" role="img" aria-label="ทุกข้อมีลิงก์ที่มา" xmlns="http://www.w3.org/2000/svg"><title>ทุกข้อมีลิงก์ที่มา</title><rect x="0.5" y="0.5" width="359.0" height="231.0" rx="8" fill="#FFFFFF" stroke="#D5D9DF" stroke-width="1"/><rect x="1.0" y="1.0" width="358.0" height="28.0" rx="8" fill="#F5F6F8"/><line x1="1.0" y1="29.0" x2="359.0" y2="29.0" stroke="#D5D9DF" stroke-width="1"/><rect x="10.0" y="6.0" width="188.0" height="18.0" rx="4" fill="#FFFFFF" stroke="#D5D9DF" stroke-width="1"/><text x="17.0" y="19.0" font-size="11" fill="#5F6773" font-weight="400" text-anchor="start">สรุปสัปดาห์ 2026-12-18</text><path d="M332 21l1-4 8-8 3 3-8 8z" fill="none" stroke="#C9CED6" stroke-width="1.5"/><text x="16.0" y="54.0" font-size="15" fill="#5F6773" font-weight="700" text-anchor="start">สรุปสัปดาห์ 2026-12-18</text><text x="16.0" y="74.0" font-size="11" fill="#A3AAB4" font-weight="400" text-anchor="start">type  ร่างจาก AI</text><text x="150.0" y="74.0" font-size="11" fill="#A3AAB4" font-weight="400" text-anchor="start">checked  ☐</text><rect x="8.0" y="86.0" width="344.0" height="132.0" rx="6" fill="#F1EBFF" stroke="#7C3AED" stroke-width="1.4"/><text x="16.0" y="106.0" font-size="13" fill="#1B1F24" font-weight="700" text-anchor="start">สิ่งที่ตัดสินใจ</text><circle cx="19" cy="122" r="2" fill="#1B1F24"/><text x="27.0" y="126.0" font-size="12" fill="#1B1F24" font-weight="400" text-anchor="start">ยังไม่ตัดสินงบการตลาด ขอดูกำไรต่อคันก่อน</text><text x="27.0" y="144.0" font-size="12" fill="#7C3AED" font-weight="600" text-anchor="start">(ประชุมงบการตลาด 2026-12-16)</text><text x="16.0" y="170.0" font-size="13" fill="#1B1F24" font-weight="700" text-anchor="start">โปรเจกต์ที่ต้องจับตา</text><circle cx="19" cy="186" r="2" fill="#1B1F24"/><text x="27.0" y="190.0" font-size="12" fill="#1B1F24" font-weight="400" text-anchor="start">งบการตลาดปีหน้า รอตัดสินใจ ครบ 30 ธ.ค.</text><text x="27.0" y="208.0" font-size="12" fill="#7C3AED" font-weight="600" text-anchor="start">(งบการตลาดปีหน้า)</text></svg><figcaption><b>ทุกข้อมีลิงก์กลับไปโน้ตต้นทาง</b><span>ข้อแรกมาจากโน้ตประชุม ข้อสองมาจากโน้ตโปรเจกต์</span></figcaption></figure></div>
<!-- /fig -->

#### 6. ตรวจงานของ Claude ก่อนใช้

1. **ลิงก์ทุกอันต้องเป็นสีเข้ม** ลิงก์สีจางคือชื่อที่ไม่มีโน้ตอยู่จริง (บทที่ 2) แปลว่า Claude สะกดผิดหรือแต่งชื่อขึ้นเอง
2. **ทุกข้อต้องหาเจอในโน้ตต้นทาง** กด `Ctrl` (Mac: `Cmd`) ค้างไว้แล้วชี้เมาส์ที่ลิงก์ จะเห็นโน้ตต้นทางโดยไม่ต้องเปิด
3. **ไฟล์นอกโฟลเดอร์ AI ต้องไม่ถูกแก้** (เฉพาะทาง B) ใช้ Base ตรวจไฟล์ที่ถูกแก้ใน 1 วันที่ผ่านมา ตารางต้องว่าง หรือมีเฉพาะโน้ตที่เราแก้เอง (วิธีทำอยู่ในเวิร์กช็อปข้อ 7–8)

<!-- fig:w8-check -->
<div class="fig-row fig-row--2"><figure class="fig"><svg viewBox="0 0 360 176" role="img" aria-label="ลิงก์สีจาง" xmlns="http://www.w3.org/2000/svg"><title>ลิงก์สีจาง</title><rect x="0.5" y="0.5" width="359.0" height="175.0" rx="8" fill="#FFFFFF" stroke="#D5D9DF" stroke-width="1"/><rect x="1.0" y="1.0" width="358.0" height="28.0" rx="8" fill="#F5F6F8"/><line x1="1.0" y1="29.0" x2="359.0" y2="29.0" stroke="#D5D9DF" stroke-width="1"/><rect x="10.0" y="6.0" width="188.0" height="18.0" rx="4" fill="#FFFFFF" stroke="#D5D9DF" stroke-width="1"/><text x="17.0" y="19.0" font-size="11" fill="#5F6773" font-weight="400" text-anchor="start">สรุปสัปดาห์ 2026-12-18</text><path d="M332 21l1-4 8-8 3 3-8 8z" fill="none" stroke="#C9CED6" stroke-width="1.5"/><text x="16.0" y="58.0" font-size="13" fill="#1B1F24" font-weight="700" text-anchor="start">สิ่งที่ตัดสินใจ</text><circle cx="19" cy="76" r="2" fill="#5F6773"/><text x="27.0" y="80.0" font-size="12" fill="#5F6773" font-weight="400" text-anchor="start">ยังไม่ตัดสินงบการตลาด</text><text x="27.0" y="98.0" font-size="12" fill="#5F6773" font-weight="600" text-anchor="start">(ประชุมงบการตลาด 2026-12-16)</text><line x1="35.0" y1="101.0" x2="216.0" y2="101.0" stroke="#C9CED6" stroke-width="1"/><rect x="8.0" y="112.0" width="344.0" height="52.0" rx="6" fill="#F1EBFF" stroke="#7C3AED" stroke-width="1.4"/><circle cx="19" cy="128" r="2" fill="#1B1F24"/><text x="27.0" y="132.0" font-size="12" fill="#1B1F24" font-weight="400" text-anchor="start">ฝ่ายการตลาดอยากเพิ่มงบให้กลุ่ม EV</text><text x="27" y="152" font-size="12" fill="#7C3AED" font-weight="600" opacity=".55">(ประชุมงบการตลาด)</text><text x="342.0" y="152.0" font-size="11.5" fill="#7C3AED" font-weight="600" text-anchor="end">← ไม่มีโน้ตชื่อนี้</text></svg><figcaption><b>ลิงก์สีจาง = ไม่มีโน้ตชื่อนี้</b><span>Claude ตัดวันที่ออกจากชื่อโน้ต ต้องแก้ให้ตรงชื่อไฟล์</span></figcaption></figure><figure class="fig"><svg viewBox="0 0 360 176" role="img" aria-label="Base ตรวจไฟล์" xmlns="http://www.w3.org/2000/svg"><title>Base ตรวจไฟล์</title><rect x="0.5" y="0.5" width="359.0" height="175.0" rx="8" fill="#FFFFFF" stroke="#D5D9DF" stroke-width="1"/><rect x="1.0" y="1.0" width="358.0" height="28.0" rx="8" fill="#F5F6F8"/><line x1="1.0" y1="29.0" x2="359.0" y2="29.0" stroke="#D5D9DF" stroke-width="1"/><rect x="10.0" y="6.0" width="92.0" height="18.0" rx="4" fill="#FFFFFF" stroke="#D5D9DF" stroke-width="1"/><text x="17.0" y="19.0" font-size="11" fill="#5F6773" font-weight="400" text-anchor="start">ตรวจไฟล์.base</text><text x="12.0" y="52.0" font-size="12" fill="#1B1F24" font-weight="700" text-anchor="start">▦ Table ▾</text><rect x="144.0" y="37.0" width="68.0" height="22.0" rx="5" fill="#F1EBFF" stroke="#7C3AED" stroke-width="1.4"/><text x="178.0" y="52.0" font-size="11" fill="#7C3AED" font-weight="700" text-anchor="middle">0 results</text><text x="248.0" y="52.0" font-size="11" fill="#A3AAB4" font-weight="600" text-anchor="end">Sort</text><text x="288.0" y="52.0" font-size="11" fill="#A3AAB4" font-weight="600" text-anchor="end">Filter</text><text x="348.0" y="52.0" font-size="11" fill="#A3AAB4" font-weight="600" text-anchor="end">Properties</text><rect x="1.0" y="64.0" width="358.0" height="22.0" rx="0" fill="#F5F6F8"/><line x1="1.0" y1="86.0" x2="359.0" y2="86.0" stroke="#D5D9DF" stroke-width="1"/><text x="10.0" y="79.0" font-size="11" fill="#A3AAB4" font-weight="700" text-anchor="start">file name</text><rect x="8.0" y="94.0" width="344.0" height="74.0" rx="6" fill="#F1EBFF" stroke="#7C3AED" stroke-width="1.4" stroke-dasharray="5 4"/><text x="180.0" y="135.0" font-size="12.5" fill="#7C3AED" font-weight="700" text-anchor="middle">ไม่มีไฟล์ = โน้ตเดิมไม่ถูกแตะ</text></svg><figcaption><b>Base ตรวจไฟล์ต้องว่าง</b><span>ไม่มีไฟล์นอกโฟลเดอร์ AI ที่ถูกแก้ใน 1 วันที่ผ่านมา</span></figcaption></figure></div>
<!-- /fig -->

ตรวจครบแล้วติ๊ก Property `checked` ในสรุป เราจะได้รู้ว่าไฟล์ไหนในโฟลเดอร์ AI ตรวจแล้ว ไฟล์ไหนยังเป็นร่าง

---

### 💬 Prompt สำเร็จรูป

#### Template 1: กติกาสำหรับ Claude ใน Vault

เก็บเป็นโน้ต `AI/กติกา AI` และวางเป็นข้อความแรกทุกครั้งที่เริ่มงานใหม่

```prompt claude
คุณกำลังทำงานกับ Vault ของ Obsidian ชื่อ MyVault โน้ตทุกอันเป็นไฟล์ Markdown
กติกา
1. อ่านได้ทุกโน้ต
2. สร้างไฟล์ใหม่ได้เฉพาะในโฟลเดอร์ AI เท่านั้น
3. ห้ามแก้ ย้าย เปลี่ยนชื่อ หรือลบไฟล์นอกโฟลเดอร์ AI ถ้าเห็นว่าควรแก้ ให้เขียนเป็นข้อเสนอในไฟล์ใหม่
4. ห้ามแตะโฟลเดอร์ .obsidian
5. ลิงก์ไปโน้ตอื่นเขียนเป็น [[ชื่อโน้ต]] สะกดตรงกับชื่อไฟล์ ไม่ต้องใส่ .md
6. ทุกไฟล์ที่สร้าง ขึ้นต้นด้วย Properties 2 ตัวนี้
---
type: ร่างจาก AI
checked: false
---
7. ทุกข้อเท็จจริงต้องมีลิงก์ไปโน้ตต้นทางในวงเล็บท้ายข้อ ถ้าโน้ตไม่มีข้อมูล ให้เขียนว่า "ไม่พบในโน้ต" ห้ามเดา
8. ก่อนลงมือ บอกแผนสั้นๆ ว่าจะอ่านโฟลเดอร์ไหน และจะสร้างไฟล์ชื่ออะไร แล้วรอฉันตอบตกลง
```

#### Template 2: สรุปประจำสัปดาห์ (ทาง B: Cowork)

ถ้าใช้ทาง A ข้ามอันนี้ Prompt ของทาง A อยู่ในอยากรู้เพิ่ม ท้ายบท

วางต่อจาก Template 1 ในงานเดียวกัน

```prompt claude
งานนี้: ร่างสรุปประจำสัปดาห์ [วันแรก] ถึง [วันสุดท้าย] เช่น 2026-12-14 ถึง 2026-12-18
อ่านโน้ตเหล่านี้
- โน้ตรายวันในโฟลเดอร์ Daily ที่ชื่อเป็นวันที่ในช่วงนี้
- โน้ตที่ Property type เป็น ประชุม และ date อยู่ในช่วงนี้
- โน้ตที่ Property type เป็น โปรเจกต์ อ่าน status, owner, due
- โน้ตที่มีแท็ก #followup

สร้างไฟล์ใหม่ AI/สรุปสัปดาห์ [วันสุดท้าย].md มีหัวข้อตามลำดับนี้
## งานที่เสร็จ
## สิ่งที่ตัดสินใจ
## โปรเจกต์ที่ต้องจับตา (status รอตัดสินใจ หรือ due ภายใน 14 วันหลังวันสุดท้าย)
## งานค้างสัปดาห์หน้า (ใคร ส่งเมื่อไหร่)
## ไม่พบในโน้ต
แต่ละข้อไม่เกิน 2 บรรทัด และมีลิงก์ที่มาท้ายข้อทุกข้อ
```

---

### 💼 ทำไมเรื่องนี้สำคัญในงาน

สรุปประจำสัปดาห์เป็นงานที่ทุกคนรู้ว่าควรทำ แต่ไม่ค่อยมีใครทำได้สม่ำเสมอ เพราะต้องไล่เปิดโน้ตทีละอัน กว่าจะรวบรวมเสร็จก็หมดแรง

พอโน้ตมีโครงเดียวกันและ AI อ่านได้ งานรวบรวมเหลือไม่กี่นาที เวลาที่เหลือใช้กับส่วนที่ AI ทำแทนไม่ได้ คือตรวจว่าถูกไหม และคิดว่าสัปดาห์หน้าต้องตัดสินใจอะไร

ที่สำคัญคือทุกข้อในสรุปชี้กลับไปที่โน้ตต้นทางได้ หัวหน้าถามว่า "ข้อนี้มาจากไหน" เราคลิกลิงก์ให้ดูได้ทันที ไม่ต้องเชื่อ AI ลอยๆ

---

### 🛠️ Workshop — "สรุปประจำสัปดาห์ที่ Claude ร่าง"

**โจทย์:** ให้ Claude ร่างสรุปประจำสัปดาห์ 2026-12-14 ถึง 2026-12-18 จากโน้ตใน Vault (หรือสัปดาห์จริงของคุณ) ตรวจทุกข้อจนถูกต้อง โดยโน้ตเดิมไม่ถูกแก้แม้แต่อันเดียว

**ขั้นตอน:**

1. **สำรอง Vault** zip โฟลเดอร์ `MyVault` ตั้งชื่อ `MyVault-backup-[วันที่วันนี้].zip` เก็บไว้ใน Documents ข้างโฟลเดอร์ Vault
2. **เปิดดูไฟล์ zip** ดับเบิลคลิกไฟล์ zip แล้วตรวจว่ามีโฟลเดอร์ Daily, Market, Projects อยู่ข้างใน (ไฟล์สำรองที่ไม่เคยเปิดดู ยังเชื่อไม่ได้ว่าใช้ได้)
3. **สร้างโฟลเดอร์ `AI`** ที่ชั้นบนสุดของ Vault แล้วสร้างโน้ต `กติกา AI` ข้างใน วางข้อความจาก Template 1
4. **เลือกทาง**
   - ทาง B: เปิดแอป Claude Desktop เริ่มงานแบบ Cowork (ถ้าช่องข้อความมีตัวเลือก Chat กับ Cowork ให้เลือก **Cowork**) เลือกโฟลเดอร์ `MyVault` ในเครื่อง ตั้งโหมดที่ช่องข้อความเป็น **Manual** (Claude จะถามก่อนทำแต่ละขั้น เราอ่านแล้วเลือก Allow หรือ Deny เอง) แล้ววาง Template 1 ตามด้วย Template 2
   - ทาง A: เปิด Claude แนบโน้ต Daily 2026-12-14 ถึง 2026-12-16 และโน้ต `ประชุมงบการตลาด 2026-12-16` แล้ววาง Prompt สำหรับทาง A (อยู่ในอยากรู้เพิ่ม ท้ายบท) พร้อมตารางจาก Base `ทะเบียนโปรเจกต์`
5. **ตรวจแผนก่อนตอบตกลง** (ทาง B) แผนต้องสร้างไฟล์ในโฟลเดอร์ `AI` เท่านั้น ถ้าแผนมีการแก้ไฟล์อื่น ให้ตอบว่าไม่ตกลง และย้ำกติกาข้อ 3
6. **ได้ไฟล์ `AI/สรุปสัปดาห์ 2026-12-18`** ทาง B Claude สร้างให้ ทาง A สร้างโน้ตชื่อนี้เองแล้ววางคำตอบ
7. **ตรวจว่าไฟล์อื่นไม่ถูกแก้** (ทาง B) คลิกขวาโฟลเดอร์ `AI` เลือก **New base** ตั้งชื่อ `ตรวจไฟล์` ในเมนู Filter ส่วน All views กดปุ่มรูปโค้ด แล้ววาง

```obsidian Filter ของ Base
file.mtime > now() - "1 day" && !file.inFolder("AI")
```

8. **ดูผลในตาราง** ตารางต้องว่าง หรือมีเฉพาะโน้ตที่คุณแก้เองวันนี้ (เช่นโน้ตรายวัน) ถ้าเจอโน้ตที่คุณไม่ได้แตะ ให้กู้ด้วย File recovery
9. **ตรวจทุกข้อในสรุป** ลิงก์ต้องเป็นสีเข้มทุกอัน ทุกข้อต้องหาเจอในโน้ตต้นทาง ข้อไหนผิดให้แก้เอง หรือสั่ง Claude แก้เฉพาะไฟล์นี้
10. **ติ๊ก `checked`** เมื่อตรวจครบ ถ้า `checked` ยังไม่เป็นช่องติ๊ก ให้คลิกไอคอนหน้าชื่อ Property แล้วเลือก Checkbox (บทที่ 3)
11. **ซ้อมกู้โน้ต** เปิด File recovery ดูสำเนาของโน้ตที่คุณแก้บ่อยสัปดาห์นี้ (เช่นโน้ตรายวันล่าสุด) กด Show changes ดูความต่าง ยังไม่ต้องกด Restore

---

### ✅ Acceptance Criteria

| เกณฑ์ | ผ่าน ✅ | ไม่ผ่าน ❌ |
| --- | --- | --- |
| ไฟล์สำรอง | มีไฟล์ zip ใส่วันที่ อยู่นอก MyVault และเปิดดูข้างในแล้ว | ไม่มีไฟล์สำรอง หรือเก็บไว้ในโฟลเดอร์ Vault |
| โฟลเดอร์ AI | มีโฟลเดอร์ AI พร้อมโน้ต `กติกา AI` และไฟล์ที่ Claude ร่างอยู่ในนี้ทั้งหมด | ไฟล์ที่ AI เขียนกระจายอยู่หลายโฟลเดอร์ |
| สรุปประจำสัปดาห์ | มีครบ 5 หัวข้อ ทุกข้อมีลิงก์ที่มา และมีหัวข้อไม่พบในโน้ต | บางข้อไม่มีที่มา หรือมีเรื่องที่โน้ตไม่ได้พูดถึง |
| ลิงก์ | ลิงก์ทุกอันเป็นสีเข้ม คลิกแล้วเปิดโน้ตจริง | มีลิงก์สีจางเหลืออยู่ |
| โน้ตเดิมไม่ถูกแตะ | Base ตรวจไฟล์ว่าง (ทาง B) หรือไม่มีไฟล์ไหนถูกแก้นอกจากที่เราวางเอง (ทาง A) | มีโน้ตนอกโฟลเดอร์ AI ถูกแก้โดยไม่รู้ตัว |

---

### 🚨 Common Errors

| ปัญหาที่เจอบ่อย | สาเหตุ | วิธีแก้ทันที |
| --- | --- | --- |
| Claude บอกว่าเปิดไฟล์ในเครื่องไม่ได้ | ยังไม่ได้เลือกโฟลเดอร์ หรือปิดแอป Claude Desktop ไปแล้ว | เปิดแอปค้างไว้ แล้วเลือกโฟลเดอร์ MyVault ให้ Cowork ใหม่ |
| ไม่เห็นตัวเลือก Cowork | Cowork ใช้ได้เฉพาะแพ็กเกจที่เสียเงิน | ใช้ทาง A แนบไฟล์ในแชตแทน ได้สรุปแบบเดียวกัน |
| Claude แก้โน้ตนอกโฟลเดอร์ AI | ไม่ได้วางกติกา หรือกด Allow โดยไม่อ่านคำขอ | กู้โน้ตด้วย File recovery ถ้าเสียหลายไฟล์ใช้ไฟล์ zip แล้วกลับไปใช้โหมด Manual |
| ลิงก์ในสรุปเป็นสีจาง | Claude สะกดชื่อโน้ตผิด หรือตัดวันที่ออกจากชื่อ | แก้ชื่อในลิงก์ให้ตรงชื่อไฟล์ แล้วย้ำในกติกาว่าห้ามตั้งชื่อใหม่ |
| สรุปมีเรื่องที่ไม่มีในโน้ต | Claude เติมจากความเข้าใจของตัวเอง | ลบข้อนั้นทิ้ง แล้วสั่งให้ย้ายเรื่องที่ไม่มีที่มาไปไว้ใต้หัวข้อ ไม่พบในโน้ต |
| แนบไฟล์ .md ไม่ได้ หรือแนบได้ไม่ครบ | ไฟล์เยอะเกิน หรือแอปไม่รับไฟล์ชนิดนี้ | เปิดโน้ตใน Source mode ก๊อปวางทีละโน้ต แล้วพิมพ์ชื่อโน้ตกำกับไว้บรรทัดแรกของแต่ละอัน |

---

### 📖 Further Reading

- [Back up your Obsidian files](https://help.obsidian.md/backup) — วิธีสำรองแบบต่างๆ และเหตุผลที่การซิงก์ไม่ใช่การสำรอง
- [File recovery](https://help.obsidian.md/plugins/file-recovery) — การกู้สำเนาโน้ตและข้อจำกัด
- [Get started with Claude Cowork](https://support.claude.com/en/articles/13345190-get-started-with-claude-cowork) — Help Center ของ Anthropic อธิบายการใช้ไฟล์ในเครื่อง โหมดการขออนุญาต และ Folder instructions
- [Use Claude Cowork safely](https://support.claude.com/en/articles/13364135-use-claude-cowork-safely) — ข้อแนะนำเรื่องโฟลเดอร์ทำงานเฉพาะ การสำรองไฟล์ และข้อมูลที่ไม่ควรให้เข้าถึง
- [Connectors](https://help.obsidian.md/connectors) — ปลั๊กอิน Obsidian สำหรับ Claude และ AI อื่นๆ

---

### 🔎 อยากรู้เพิ่ม (ข้ามได้)

- **ปลั๊กอิน Obsidian สำหรับ Claude** Obsidian ทำชุดคู่มือให้ AI เรียกว่า Connectors เพิ่มได้จากรายการปลั๊กอินของ Claude ช่วยให้ Claude เขียนลิงก์ Properties Base และ Canvas ได้ถูกรูปแบบมากขึ้น ปลั๊กอินนี้ไม่ได้ส่งข้อมูลไปไหนเอง แต่โน้ตที่ Claude อ่านจะกลายเป็นส่วนหนึ่งของบทสนทนาเหมือนเดิม
- **ให้ Claude สร้าง Canvas** ไฟล์ `.canvas` เป็นข้อความรูปแบบ JSON Canvas (บทที่ 6) ใน Cowork สั่งได้แบบนี้

```prompt claude
สร้างไฟล์ใหม่ AI/แผนผังโปรเจกต์.canvas จากโน้ตในโฟลเดอร์ Projects
- การ์ดโน้ต 1 ใบต่อโปรเจกต์ จัดเป็นกลุ่มตาม status
- ใช้รูปแบบ JSON Canvas ที่ Obsidian เปิดได้
- ห้ามแก้ไฟล์อื่น
```

- **ไฟล์ที่ Claude เขียนขึ้นทันที** Obsidian คอยดูไฟล์ในโฟลเดอร์ Vault ตลอด ไฟล์ที่โปรแกรมอื่นสร้างหรือแก้จะอัปเดตให้เอง ไม่ต้องปิดเปิดแอป
- **ตัวกันลบของ Cowork** โดยค่าเริ่มต้น Claude จะถามก่อนลบไฟล์ถาวรในโฟลเดอร์ที่เลือก แต่การแก้เนื้อหาในไฟล์ไม่ใช่การลบ ไฟล์ zip และกติกาจึงยังจำเป็น
- **File recovery เก็บสำเนาห่างกันอย่างน้อย 5 นาที** ปรับช่วงเวลาและจำนวนวันที่เก็บได้ในหน้าตั้งค่าเดียวกัน
- **Obsidian CLI** สั่ง Obsidian ผ่าน Terminal ได้ เช่น ค้นโน้ต เปิดที่ Settings → General → Command line interface ต้องเปิดแอป Obsidian ไว้ และใช้กับ AI ที่รันคำสั่งในเครื่องได้ เช่น Claude Code

**Prompt สำหรับทาง A: สรุปประจำสัปดาห์ (แนบไฟล์)**

แนบโน้ต Daily และโน้ตประชุมของสัปดาห์นั้น แล้ววางตารางโปรเจกต์ต่อท้าย Prompt (เปิด Base `ทะเบียนโปรเจกต์` กดตัวเลขจำนวนแถว เลือก **Copy to clipboard** เหมือนบทที่ 5)

```prompt claude
ไฟล์ที่แนบเป็นโน้ตจาก Obsidian ชื่อไฟล์คือชื่อโน้ต ส่วนตารางด้านล่างคือโปรเจกต์ทั้งหมด (ชื่อโน้ต status owner due)
ช่วยร่างสรุปประจำสัปดาห์ [วันแรก] ถึง [วันสุดท้าย] เป็น Markdown ที่วางใน Obsidian ได้ทันที
- ขึ้นต้นด้วย Properties: type: ร่างจาก AI และ checked: false
- หัวข้อ: งานที่เสร็จ / สิ่งที่ตัดสินใจ / โปรเจกต์ที่ต้องจับตา / งานค้างสัปดาห์หน้า / ไม่พบในโน้ต
- ทุกข้อมีลิงก์ที่มาเป็น [[ชื่อโน้ต]] ใช้เฉพาะชื่อไฟล์ที่แนบมาหรือชื่อในตาราง ห้ามตั้งชื่อใหม่
- ถ้าไม่มีข้อมูล ให้เขียนว่า "ไม่พบในโน้ต" ห้ามเดา

[วางตารางโปรเจกต์]
```

**หัวข้อในสรุปมาจากโน้ตไหน**

| หัวข้อในสรุป | Claude เอามาจาก |
| --- | --- |
| งานที่เสร็จ | เรื่องที่ติ๊กแล้วใน Daily note และโปรเจกต์ที่ `status` เป็น เสร็จ |
| สิ่งที่ตัดสินใจ | หัวข้อ ตัดสินใจ ในโน้ตประชุม และใน Daily note |
| โปรเจกต์ที่ต้องจับตา | `status` และ `due` ของโน้ตใน Projects |
| งานค้างสัปดาห์หน้า | หัวข้อ งานต่อ ที่ยังไม่ติ๊ก และโน้ตที่มีแท็ก `#followup` |
| ไม่พบในโน้ต | เรื่องที่ควรมีในสรุป แต่โน้ตไม่มีข้อมูล |

**ให้ Claude เข้าถึงโฟลเดอร์ไหนดี**

Anthropic แนะนำให้สร้างโฟลเดอร์ทำงานเฉพาะสำหรับ Claude แทนการให้เข้าถึงกว้างๆ และให้สำรองไฟล์สำคัญไว้เสมอ Vault ในคอร์สนี้มีแต่ข้อมูลสมมติ จึงเลือกทั้ง Vault ได้ ส่วน Vault งานจริงให้แยกข้อมูลลับออกตามบทที่ 11
