---
title: "เก็บข้อมูลจากเว็บด้วย Web Clipper แล้วให้ AI สรุป"
hours: 3
---

## 📅 สัปดาห์ที่ 7 — เก็บข้อมูลจากเว็บด้วย Web Clipper แล้วให้ AI สรุป

### ⏱️ เวลาโดยประมาณ

ศึกษา 1 ชม. + Workshop 2 ชม. = รวม 3 ชม.

---

### 🎯 สิ่งที่ทำได้เมื่อจบสัปดาห์นี้

- ติดตั้ง **Web Clipper** แล้วเก็บบทความจากเว็บเข้า Vault พร้อมลิงก์ต้นทาง
- ใช้ **Highlighter** เก็บเฉพาะท่อนที่สำคัญ ไม่ต้องเก็บทั้งหน้า
- ให้ Claude สรุปบทความในรูปแบบเดิมทุกครั้ง แล้วลิงก์เข้ากับโน้ตตลาดใน Vault
- มีคลังบทความ 5 ชิ้นที่เปิดดูเป็นตารางได้

---

### 😊 Jacky ขออธิบายเพิ่มเติมว่า

<figure class="scene-fig"><img src="/courses/obsidian/images/ob-w7.webp" alt="เก็บบทความเข้า Vault ในคลิกเดียว"><figcaption><b>เก็บบทความเข้า Vault ในคลิกเดียว</b><span>ที่มาและวันที่ติดมากับโน้ตเสมอ</span></figcaption></figure>

เวลาเจอบทความดีๆ หลายคนกดบุ๊กมาร์กไว้แล้วไม่เคยกลับไปอ่าน หรือแคปหน้าจอเก็บไว้ ซึ่งค้นหาข้อความในภาพไม่ได้ พอวันที่ต้องใช้จริงก็หาไม่เจอ หรือหน้าเว็บนั้นหายไปแล้ว

**Web Clipper** คือส่วนเสริมของเบราว์เซอร์ที่ตัดเนื้อหาหน้าเว็บมาเป็นโน้ต Markdown ใน Vault ให้ในคลิกเดียว พร้อมลิงก์ต้นทางและวันที่เผยแพร่ เนื้อหาอยู่ในเครื่องเรา ค้นได้ ลิงก์ได้ และเว็บต้นทางหายไปข้อความก็ยังอยู่

แต่เก็บอย่างเดียวยังไม่พอ บทความยาวๆ 5 ชิ้นไม่มีใครอ่านซ้ำ บทนี้จึงให้ Claude ช่วยสรุปเป็นรูปแบบเดียวกันทุกชิ้น แล้วเราลิงก์สรุปนั้นเข้ากับโน้ตตลาดที่มีอยู่ บทความจะกลายเป็นหลักฐานที่หยิบมาใช้ได้ทันที

---

### ⚡ Quick Win (ทดสอบก่อนเริ่ม 5 นาที)

1. เปิด Obsidian และ Vault `MyVault` ค้างไว้
2. ติดตั้ง **Obsidian Web Clipper** จากร้านส่วนเสริมของเบราว์เซอร์ที่ใช้ (ลิงก์อยู่ใน Further Reading)
3. เปิดบทความข่าวที่สนใจ 1 หน้า แล้วกดไอคอน Obsidian ที่แถบเครื่องมือของเบราว์เซอร์ (หรือ `Ctrl+Shift+O` / Mac: `Cmd+Shift+O`)
4. กด **Add to Obsidian** ถ้าเบราว์เซอร์ถามว่าจะเปิด Obsidian ไหม ให้กดอนุญาต

→ ถ้าเห็นโน้ตใหม่ชื่อเดียวกับบทความในโฟลเดอร์ `Clippings` นับว่าผ่าน Quick Win แล้ว 🎉

---

### 📖 เนื้อหาหลัก: จากหน้าเว็บสู่หลักฐานใน Vault

#### 1. หน้าต่าง Web Clipper มีอะไรบ้าง

กดไอคอน Obsidian ในเบราว์เซอร์ จะเห็นหน้าต่างเล็กๆ 4 ส่วน: ส่วนหัว (เลือก Template, ปุ่ม Highlighter) · **Properties** · เนื้อหาที่จะบันทึก · ส่วนท้าย (Vault, โฟลเดอร์, ปุ่มบันทึก)

<!-- fig:w7-clip -->
<div class="fig-row fig-row--2"><figure class="fig"><svg viewBox="0 0 360 236" role="img" aria-label="Web Clipper props" xmlns="http://www.w3.org/2000/svg"><title>Web Clipper props</title><rect x="0.5" y="0.5" width="359.0" height="235.0" rx="8" fill="#FFFFFF" stroke="#D5D9DF" stroke-width="1"/><rect x="1.0" y="1.0" width="358.0" height="30.0" rx="8" fill="#F5F6F8"/><line x1="1.0" y1="31.0" x2="359.0" y2="31.0" stroke="#D5D9DF" stroke-width="1"/><circle cx="14" cy="16" r="4" fill="#E6E8EC"/><circle cx="26" cy="16" r="4" fill="#E6E8EC"/><circle cx="38" cy="16" r="4" fill="#E6E8EC"/><rect x="54.0" y="8.0" width="196.0" height="16.0" rx="8" fill="#FFFFFF" stroke="#D5D9DF" stroke-width="1"/><text x="64.0" y="20.0" font-size="10.5" fill="#5F6773" font-weight="400" text-anchor="start">news.example.com/ev-2027</text><rect x="334.0" y="8.0" width="16.0" height="16.0" rx="4" fill="#7C3AED"/><text x="342.0" y="20.0" font-size="10" fill="#FFFFFF" font-weight="700" text-anchor="middle">O</text><text x="12.0" y="56.0" font-size="13.5" fill="#5F6773" font-weight="700" text-anchor="start">ตลาด EV 2027</text><text x="12.0" y="72.0" font-size="11" fill="#A3AAB4" font-weight="400" text-anchor="start">5 เรื่องที่ดีลเลอร์ต้องรู้</text><rect x="12.0" y="86.0" width="150.0" height="6.0" rx="3" fill="#E9ECF0"/><rect x="12.0" y="100.0" width="138.0" height="6.0" rx="3" fill="#E9ECF0"/><rect x="12.0" y="114.0" width="156.0" height="6.0" rx="3" fill="#E9ECF0"/><rect x="12.0" y="128.0" width="120.0" height="6.0" rx="3" fill="#E9ECF0"/><rect x="12.0" y="142.0" width="150.0" height="6.0" rx="3" fill="#E9ECF0"/><rect x="12.0" y="156.0" width="144.0" height="6.0" rx="3" fill="#E9ECF0"/><rect x="12.0" y="170.0" width="98.0" height="6.0" rx="3" fill="#E9ECF0"/><rect x="12.0" y="184.0" width="150.0" height="6.0" rx="3" fill="#E9ECF0"/><rect x="12.0" y="198.0" width="132.0" height="6.0" rx="3" fill="#E9ECF0"/><rect x="182.0" y="38.0" width="170.0" height="190.0" rx="8" fill="#FFFFFF" stroke="#D5D9DF" stroke-width="1"/><rect x="182" y="38" width="170" height="190" rx="8" fill="none" stroke="#1B1F24" stroke-opacity=".08" stroke-width="4"/><text x="192.0" y="57.0" font-size="11" fill="#5F6773" font-weight="600" text-anchor="start">Default ▾</text><path d="M292 57l6-8 3 2-6 8h-3z" fill="none" stroke="#A3AAB4" stroke-width="1.3"/><circle cx="316" cy="53" r="3.5" fill="none" stroke="#A3AAB4" stroke-width="1.3"/><circle cx="336" cy="53" r="3.5" fill="none" stroke="#A3AAB4" stroke-width="1.3"/><line x1="183.0" y1="66.0" x2="351.0" y2="66.0" stroke="#E9ECF0" stroke-width="1"/><rect x="186.0" y="70.0" width="162.0" height="72.0" rx="5" fill="#F1EBFF" stroke="#7C3AED" stroke-width="1.4"/><text x="192.0" y="86.0" font-size="10.5" fill="#5F6773" font-weight="700" text-anchor="start">Properties</text><text x="192.0" y="103.0" font-size="10.5" fill="#5F6773" font-weight="400" text-anchor="start">source</text><text x="254.0" y="103.0" font-size="10.5" fill="#1B1F24" font-weight="600" text-anchor="start">news.example…</text><text x="192.0" y="118.0" font-size="10.5" fill="#5F6773" font-weight="400" text-anchor="start">author</text><text x="254.0" y="118.0" font-size="10.5" fill="#1B1F24" font-weight="600" text-anchor="start">กองบรรณาธิการ</text><text x="192.0" y="133.0" font-size="10.5" fill="#5F6773" font-weight="400" text-anchor="start">published</text><text x="254.0" y="133.0" font-size="10.5" fill="#1B1F24" font-weight="600" text-anchor="start">2026-12-10</text><rect x="192.0" y="152.0" width="140.0" height="5.0" rx="3" fill="#E9ECF0"/><rect x="192.0" y="163.0" width="120.0" height="5.0" rx="3" fill="#E9ECF0"/><rect x="192.0" y="174.0" width="132.0" height="5.0" rx="3" fill="#E9ECF0"/><text x="192.0" y="189.0" font-size="10.5" fill="#A3AAB4" font-weight="600" text-anchor="start">MyVault ▾</text><rect x="258.0" y="179.0" width="84.0" height="15.0" rx="4" fill="#FFFFFF" stroke="#D5D9DF" stroke-width="1"/><text x="264.0" y="190.0" font-size="10.5" fill="#A3AAB4" font-weight="600" text-anchor="start">Clippings</text><rect x="192.0" y="200.0" width="150.0" height="18.0" rx="5" fill="#C9CED6"/><text x="267.0" y="213.0" font-size="11" fill="#FFFFFF" font-weight="700" text-anchor="middle">Add to Obsidian</text></svg><figcaption><b>Properties จากหน้าเว็บ</b><span>ลิงก์ต้นทาง ผู้เขียน วันเผยแพร่ ดึงมาให้เอง</span></figcaption></figure><figure class="fig"><svg viewBox="0 0 360 236" role="img" aria-label="Web Clipper highlight" xmlns="http://www.w3.org/2000/svg"><title>Web Clipper highlight</title><rect x="0.5" y="0.5" width="359.0" height="235.0" rx="8" fill="#FFFFFF" stroke="#D5D9DF" stroke-width="1"/><rect x="1.0" y="1.0" width="358.0" height="30.0" rx="8" fill="#F5F6F8"/><line x1="1.0" y1="31.0" x2="359.0" y2="31.0" stroke="#D5D9DF" stroke-width="1"/><circle cx="14" cy="16" r="4" fill="#E6E8EC"/><circle cx="26" cy="16" r="4" fill="#E6E8EC"/><circle cx="38" cy="16" r="4" fill="#E6E8EC"/><rect x="54.0" y="8.0" width="196.0" height="16.0" rx="8" fill="#FFFFFF" stroke="#D5D9DF" stroke-width="1"/><text x="64.0" y="20.0" font-size="10.5" fill="#5F6773" font-weight="400" text-anchor="start">news.example.com/ev-2027</text><rect x="334.0" y="8.0" width="16.0" height="16.0" rx="4" fill="#C9CED6"/><text x="342.0" y="20.0" font-size="10" fill="#FFFFFF" font-weight="700" text-anchor="middle">O</text><text x="12.0" y="56.0" font-size="13.5" fill="#1B1F24" font-weight="700" text-anchor="start">ตลาด EV 2027</text><text x="12.0" y="72.0" font-size="11" fill="#A3AAB4" font-weight="400" text-anchor="start">5 เรื่องที่ดีลเลอร์ต้องรู้</text><rect x="12.0" y="86.0" width="150.0" height="6.0" rx="3" fill="#E9ECF0"/><rect x="12.0" y="100.0" width="138.0" height="6.0" rx="3" fill="#E9ECF0"/><rect x="10.0" y="111.0" width="160.0" height="12.0" rx="2" fill="#FFE9A8"/><rect x="12.0" y="114.0" width="156.0" height="6.0" rx="3" fill="#5F6773"/><rect x="10.0" y="125.0" width="124.0" height="12.0" rx="2" fill="#FFE9A8"/><rect x="12.0" y="128.0" width="120.0" height="6.0" rx="3" fill="#5F6773"/><rect x="12.0" y="142.0" width="150.0" height="6.0" rx="3" fill="#E9ECF0"/><rect x="12.0" y="156.0" width="144.0" height="6.0" rx="3" fill="#E9ECF0"/><rect x="10.0" y="167.0" width="102.0" height="12.0" rx="2" fill="#FFE9A8"/><rect x="12.0" y="170.0" width="98.0" height="6.0" rx="3" fill="#5F6773"/><rect x="12.0" y="184.0" width="150.0" height="6.0" rx="3" fill="#E9ECF0"/><rect x="12.0" y="198.0" width="132.0" height="6.0" rx="3" fill="#E9ECF0"/><rect x="6.0" y="112.0" width="166.0" height="30.0" rx="5" fill="none" stroke="#7C3AED" stroke-width="1.5"/><rect x="6.0" y="168.0" width="166.0" height="16.0" rx="5" fill="none" stroke="#7C3AED" stroke-width="1.5"/><rect x="182.0" y="38.0" width="170.0" height="190.0" rx="8" fill="#FFFFFF" stroke="#D5D9DF" stroke-width="1"/><rect x="182" y="38" width="170" height="190" rx="8" fill="none" stroke="#1B1F24" stroke-opacity=".08" stroke-width="4"/><text x="192.0" y="57.0" font-size="11" fill="#5F6773" font-weight="600" text-anchor="start">Default ▾</text><circle cx="296" cy="53" r="9" fill="#F1EBFF" stroke="#7C3AED" stroke-width="1.3"/><path d="M292 57l6-8 3 2-6 8h-3z" fill="none" stroke="#7C3AED" stroke-width="1.3"/><circle cx="316" cy="53" r="3.5" fill="none" stroke="#A3AAB4" stroke-width="1.3"/><circle cx="336" cy="53" r="3.5" fill="none" stroke="#A3AAB4" stroke-width="1.3"/><line x1="183.0" y1="66.0" x2="351.0" y2="66.0" stroke="#E9ECF0" stroke-width="1"/><text x="192.0" y="86.0" font-size="10.5" fill="#A3AAB4" font-weight="700" text-anchor="start">Properties</text><text x="192.0" y="103.0" font-size="10.5" fill="#A3AAB4" font-weight="400" text-anchor="start">source</text><text x="254.0" y="103.0" font-size="10.5" fill="#A3AAB4" font-weight="400" text-anchor="start">news.example…</text><text x="192.0" y="118.0" font-size="10.5" fill="#A3AAB4" font-weight="400" text-anchor="start">author</text><text x="254.0" y="118.0" font-size="10.5" fill="#A3AAB4" font-weight="400" text-anchor="start">กองบรรณาธิการ</text><text x="192.0" y="133.0" font-size="10.5" fill="#A3AAB4" font-weight="400" text-anchor="start">published</text><text x="254.0" y="133.0" font-size="10.5" fill="#A3AAB4" font-weight="400" text-anchor="start">2026-12-10</text><rect x="192.0" y="152.0" width="140.0" height="5.0" rx="3" fill="#E9ECF0"/><rect x="192.0" y="163.0" width="120.0" height="5.0" rx="3" fill="#E9ECF0"/><rect x="192.0" y="174.0" width="132.0" height="5.0" rx="3" fill="#E9ECF0"/><text x="192.0" y="189.0" font-size="10.5" fill="#A3AAB4" font-weight="600" text-anchor="start">MyVault ▾</text><rect x="258.0" y="179.0" width="84.0" height="15.0" rx="4" fill="#FFFFFF" stroke="#D5D9DF" stroke-width="1"/><text x="264.0" y="190.0" font-size="10.5" fill="#A3AAB4" font-weight="600" text-anchor="start">Clippings</text><rect x="192.0" y="200.0" width="150.0" height="18.0" rx="5" fill="#C9CED6"/><text x="267.0" y="213.0" font-size="11" fill="#FFFFFF" font-weight="700" text-anchor="middle">Add to Obsidian</text></svg><figcaption><b>Highlighter</b><span>กดปุ่มปากกา แล้วลากคลุมท่อนสำคัญ จะเก็บแค่ท่อนสีเหลือง</span></figcaption></figure><figure class="fig"><svg viewBox="0 0 360 236" role="img" aria-label="Web Clipper footer" xmlns="http://www.w3.org/2000/svg"><title>Web Clipper footer</title><rect x="0.5" y="0.5" width="359.0" height="235.0" rx="8" fill="#FFFFFF" stroke="#D5D9DF" stroke-width="1"/><rect x="1.0" y="1.0" width="358.0" height="30.0" rx="8" fill="#F5F6F8"/><line x1="1.0" y1="31.0" x2="359.0" y2="31.0" stroke="#D5D9DF" stroke-width="1"/><circle cx="14" cy="16" r="4" fill="#E6E8EC"/><circle cx="26" cy="16" r="4" fill="#E6E8EC"/><circle cx="38" cy="16" r="4" fill="#E6E8EC"/><rect x="54.0" y="8.0" width="196.0" height="16.0" rx="8" fill="#FFFFFF" stroke="#D5D9DF" stroke-width="1"/><text x="64.0" y="20.0" font-size="10.5" fill="#5F6773" font-weight="400" text-anchor="start">news.example.com/ev-2027</text><rect x="334.0" y="8.0" width="16.0" height="16.0" rx="4" fill="#7C3AED"/><text x="342.0" y="20.0" font-size="10" fill="#FFFFFF" font-weight="700" text-anchor="middle">O</text><text x="12.0" y="56.0" font-size="13.5" fill="#5F6773" font-weight="700" text-anchor="start">ตลาด EV 2027</text><text x="12.0" y="72.0" font-size="11" fill="#A3AAB4" font-weight="400" text-anchor="start">5 เรื่องที่ดีลเลอร์ต้องรู้</text><rect x="12.0" y="86.0" width="150.0" height="6.0" rx="3" fill="#E9ECF0"/><rect x="12.0" y="100.0" width="138.0" height="6.0" rx="3" fill="#E9ECF0"/><rect x="12.0" y="114.0" width="156.0" height="6.0" rx="3" fill="#E9ECF0"/><rect x="12.0" y="128.0" width="120.0" height="6.0" rx="3" fill="#E9ECF0"/><rect x="12.0" y="142.0" width="150.0" height="6.0" rx="3" fill="#E9ECF0"/><rect x="12.0" y="156.0" width="144.0" height="6.0" rx="3" fill="#E9ECF0"/><rect x="12.0" y="170.0" width="98.0" height="6.0" rx="3" fill="#E9ECF0"/><rect x="12.0" y="184.0" width="150.0" height="6.0" rx="3" fill="#E9ECF0"/><rect x="12.0" y="198.0" width="132.0" height="6.0" rx="3" fill="#E9ECF0"/><rect x="182.0" y="38.0" width="170.0" height="190.0" rx="8" fill="#FFFFFF" stroke="#D5D9DF" stroke-width="1"/><rect x="182" y="38" width="170" height="190" rx="8" fill="none" stroke="#1B1F24" stroke-opacity=".08" stroke-width="4"/><text x="192.0" y="57.0" font-size="11" fill="#5F6773" font-weight="600" text-anchor="start">Default ▾</text><path d="M292 57l6-8 3 2-6 8h-3z" fill="none" stroke="#A3AAB4" stroke-width="1.3"/><circle cx="316" cy="53" r="3.5" fill="none" stroke="#A3AAB4" stroke-width="1.3"/><circle cx="336" cy="53" r="3.5" fill="none" stroke="#A3AAB4" stroke-width="1.3"/><line x1="183.0" y1="66.0" x2="351.0" y2="66.0" stroke="#E9ECF0" stroke-width="1"/><text x="192.0" y="86.0" font-size="10.5" fill="#A3AAB4" font-weight="700" text-anchor="start">Properties</text><text x="192.0" y="103.0" font-size="10.5" fill="#A3AAB4" font-weight="400" text-anchor="start">source</text><text x="254.0" y="103.0" font-size="10.5" fill="#A3AAB4" font-weight="400" text-anchor="start">news.example…</text><text x="192.0" y="118.0" font-size="10.5" fill="#A3AAB4" font-weight="400" text-anchor="start">author</text><text x="254.0" y="118.0" font-size="10.5" fill="#A3AAB4" font-weight="400" text-anchor="start">กองบรรณาธิการ</text><text x="192.0" y="133.0" font-size="10.5" fill="#A3AAB4" font-weight="400" text-anchor="start">published</text><text x="254.0" y="133.0" font-size="10.5" fill="#A3AAB4" font-weight="400" text-anchor="start">2026-12-10</text><rect x="192.0" y="152.0" width="140.0" height="5.0" rx="3" fill="#E9ECF0"/><rect x="192.0" y="163.0" width="120.0" height="5.0" rx="3" fill="#E9ECF0"/><rect x="192.0" y="174.0" width="132.0" height="5.0" rx="3" fill="#E9ECF0"/><rect x="186.0" y="174.0" width="162.0" height="50.0" rx="5" fill="#F1EBFF" stroke="#7C3AED" stroke-width="1.4"/><text x="192.0" y="189.0" font-size="10.5" fill="#5F6773" font-weight="600" text-anchor="start">MyVault ▾</text><rect x="258.0" y="179.0" width="84.0" height="15.0" rx="4" fill="#FFFFFF" stroke="#7C3AED" stroke-width="1"/><text x="264.0" y="190.0" font-size="10.5" fill="#7C3AED" font-weight="600" text-anchor="start">Clippings</text><rect x="192.0" y="200.0" width="150.0" height="18.0" rx="5" fill="#7C3AED"/><text x="267.0" y="213.0" font-size="11" fill="#FFFFFF" font-weight="700" text-anchor="middle">Add to Obsidian</text></svg><figcaption><b>ส่วนท้าย: ที่เก็บและปุ่มบันทึก</b><span>เลือก Vault และโฟลเดอร์ แล้วกด Add to Obsidian</span></figcaption></figure></div>
<!-- /fig -->

- **ค่าเริ่มต้น** บันทึกลงโฟลเดอร์ `Clippings` ชื่อโน้ตตามชื่อบทความ
- **Properties** ที่ได้มาเอง เช่น `source` (ลิงก์หน้าเว็บ) `author` `published` (วันเผยแพร่) ช่วยให้ย้อนกลับไปตรวจต้นทางได้เสมอ
- **เก็บเฉพาะเนื้อหาหลัก** Web Clipper ตัดเมนู โฆษณา และส่วนท้ายเว็บออกให้เอง ถ้าตัดเกินไป ให้เลือกข้อความเอง (ลากคลุม หรือ `Ctrl+A`) ก่อนกดบันทึก
- **ภาพในบทความ** ยังเป็นลิงก์ไปเว็บต้นทาง ไม่ได้ดาวน์โหลดมา ถ้าอยากเก็บภาพไว้ในเครื่อง ใช้คำสั่ง **Download attachments for current file** ใน Obsidian

#### 2. Highlighter: เก็บเฉพาะท่อนที่สำคัญ

1. กดปุ่ม Highlighter ในหน้าต่าง Web Clipper หรือกด `Alt+Shift+H` (Mac: `Opt+Shift+H`)
2. ลากคลุมข้อความที่สำคัญบนหน้าเว็บ ทำได้หลายท่อน
3. กด **Add to Obsidian** เมื่อมีไฮไลต์ Web Clipper จะใช้ไฮไลต์เป็นเนื้อหา

ไฮไลต์ถูกจำไว้ กลับมาเปิดหน้าเดิมก็ยังเห็น เหมาะกับรายงานยาวที่ใช้จริงแค่ไม่กี่ย่อหน้า

#### 3. ทำให้บทความใช้งานได้: สรุป + ลิงก์

บทความที่เก็บมาจะมีประโยชน์เมื่อเพิ่ม 2 หัวข้อไว้ด้านบนเนื้อหา

<!-- fig:w7-note -->
<div class="fig-row fig-row--2"><figure class="fig"><svg viewBox="0 0 360 220" role="img" aria-label="บทความใน Clippings" xmlns="http://www.w3.org/2000/svg"><title>บทความใน Clippings</title><rect x="0.5" y="0.5" width="359.0" height="219.0" rx="8" fill="#FFFFFF" stroke="#D5D9DF" stroke-width="1"/><rect x="2.0" y="2.0" width="100.0" height="216.0" rx="6" fill="#F1EBFF" stroke="#7C3AED" stroke-width="1.5"/><path d="M8 15h4l1.5 1.5h5.5v7h-11z" fill="#1B1F24"/><text x="23.0" y="22.0" font-size="11.5" fill="#1B1F24" font-weight="600" text-anchor="start">Clippings</text><rect x="4.0" y="29.0" width="96.0" height="17.0" rx="3" fill="#C4B0F7"/><path d="M19 31h6l3 3v8h-9z" fill="none" stroke="#1B1F24" stroke-width="1.2"/><text x="33.0" y="41.0" font-size="11.5" fill="#1B1F24" font-weight="400" text-anchor="start">ตลาด EV 2027</text><path d="M19 50h6l3 3v8h-9z" fill="none" stroke="#1B1F24" stroke-width="1.2"/><text x="33.0" y="60.0" font-size="11.5" fill="#1B1F24" font-weight="400" text-anchor="start">EV มือสอง</text><path d="M19 69h6l3 3v8h-9z" fill="none" stroke="#1B1F24" stroke-width="1.2"/><text x="33.0" y="79.0" font-size="11.5" fill="#1B1F24" font-weight="400" text-anchor="start">สถานีชาร์จ</text><path d="M8 91h4l1.5 1.5h5.5v7h-11z" fill="#1B1F24"/><text x="23.0" y="98.0" font-size="11.5" fill="#1B1F24" font-weight="600" text-anchor="start">Daily</text><path d="M8 110h4l1.5 1.5h5.5v7h-11z" fill="#1B1F24"/><text x="23.0" y="117.0" font-size="11.5" fill="#1B1F24" font-weight="600" text-anchor="start">Market</text><path d="M8 129h4l1.5 1.5h5.5v7h-11z" fill="#1B1F24"/><text x="23.0" y="136.0" font-size="11.5" fill="#1B1F24" font-weight="600" text-anchor="start">Projects</text><line x1="6.0" y1="196.0" x2="98.0" y2="196.0" stroke="#E9ECF0" stroke-width="1"/><text x="10.0" y="211.0" font-size="11.5" fill="#1B1F24" font-weight="600" text-anchor="start">▾ MyVault</text><line x1="104.0" y1="1.0" x2="104.0" y2="219.0" stroke="#D5D9DF" stroke-width="1"/><rect x="112.0" y="6.0" width="96.4" height="18.0" rx="4" fill="#F5F6F8" stroke="#D5D9DF" stroke-width="1"/><text x="118.0" y="19.0" font-size="11" fill="#A3AAB4" font-weight="400" text-anchor="start">ตลาด EV 2027</text><text x="116.0" y="46.0" font-size="15" fill="#A3AAB4" font-weight="700" text-anchor="start">ตลาด EV 2027</text><text x="116.0" y="70.0" font-size="12" text-anchor="start"><tspan fill="#5F6773" font-weight="400">source</tspan><tspan fill="#5F6773" font-weight="400">  news.example…</tspan></text><text x="116.0" y="88.0" font-size="12" text-anchor="start"><tspan fill="#5F6773" font-weight="400">published</tspan><tspan fill="#5F6773" font-weight="400">  2026-12-10</tspan></text><text x="116.0" y="114.0" font-size="13" fill="#A3AAB4" font-weight="700" text-anchor="start">เนื้อหา</text><text x="116.0" y="132.0" font-size="12" fill="#A3AAB4" font-weight="400" text-anchor="start">ปีหน้าตลาด EV ...</text><line x1="104.0" y1="198.0" x2="359.0" y2="198.0" stroke="#E9ECF0" stroke-width="1"/></svg><figcaption><b>บทความอยู่ในโฟลเดอร์ Clippings</b><span>ชื่อโน้ตตามชื่อบทความ Properties บอกต้นทาง</span></figcaption></figure><figure class="fig"><svg viewBox="0 0 360 220" role="img" aria-label="สรุปและลิงก์" xmlns="http://www.w3.org/2000/svg"><title>สรุปและลิงก์</title><rect x="0.5" y="0.5" width="359.0" height="219.0" rx="8" fill="#FFFFFF" stroke="#D5D9DF" stroke-width="1"/><rect x="1.0" y="1.0" width="358.0" height="28.0" rx="8" fill="#F5F6F8"/><line x1="1.0" y1="29.0" x2="359.0" y2="29.0" stroke="#D5D9DF" stroke-width="1"/><rect x="10.0" y="6.0" width="108.0" height="18.0" rx="4" fill="#FFFFFF" stroke="#D5D9DF" stroke-width="1"/><text x="17.0" y="19.0" font-size="11" fill="#5F6773" font-weight="400" text-anchor="start">ตลาด EV 2027</text><path d="M332 21l1-4 8-8 3 3-8 8z" fill="none" stroke="#C9CED6" stroke-width="1.5"/><text x="16.0" y="54.0" font-size="15" fill="#5F6773" font-weight="700" text-anchor="start">ตลาด EV 2027</text><text x="16.0" y="74.0" font-size="11" fill="#A3AAB4" font-weight="400" text-anchor="start">source  news.example…</text><text x="190.0" y="74.0" font-size="11" fill="#A3AAB4" font-weight="400" text-anchor="start">published  2026-12-10</text><rect x="8.0" y="84.0" width="344.0" height="106.0" rx="6" fill="#F1EBFF" stroke="#7C3AED" stroke-width="1.4"/><text x="16.0" y="102.0" font-size="13" fill="#1B1F24" font-weight="700" text-anchor="start">สรุป</text><circle cx="19" cy="114" r="2" fill="#1B1F24"/><rect x="27.0" y="111.0" width="230.0" height="6.0" rx="3" fill="#5F6773"/><circle cx="19" cy="130" r="2" fill="#1B1F24"/><rect x="27.0" y="127.0" width="200.0" height="6.0" rx="3" fill="#5F6773"/><circle cx="19" cy="146" r="2" fill="#1B1F24"/><text x="27.0" y="150.0" font-size="11.5" text-anchor="start"><tspan fill="#1B1F24" font-weight="700">ผลต่อเรา: </tspan><tspan fill="#1B1F24" font-weight="400">ลูกค้า EV เปรียบเทียบราคามากขึ้น</tspan></text><text x="16.0" y="170.0" font-size="13" fill="#1B1F24" font-weight="700" text-anchor="start">เกี่ยวกับ</text><circle cx="19" cy="180" r="2" fill="#1B1F24"/><text x="27.0" y="184.0" font-size="11.5" text-anchor="start"><tspan fill="#7C3AED" font-weight="600">ย้ายมาใช้ EV</tspan><tspan fill="#A3AAB4" font-weight="400">  ·  </tspan><tspan fill="#7C3AED" font-weight="600">ดีลเลอร์ ง</tspan></text><text x="16.0" y="208.0" font-size="13" fill="#A3AAB4" font-weight="700" text-anchor="start">เนื้อหา</text></svg><figcaption><b>เพิ่มสรุปและลิงก์ไว้ด้านบน</b><span>สรุปที่ตรวจแล้ว + ลิงก์ไปโน้ตตลาด เนื้อหาเต็มอยู่ด้านล่าง</span></figcaption></figure></div>
<!-- /fig -->

| หัวข้อ | เขียนอะไร |
| --- | --- |
| `## สรุป` | 3 ข้อเท็จจริงจากบทความ และผลต่อธุรกิจเรา 1 ข้อ (ให้ Claude ร่าง แล้วเราตรวจ) |
| `## เกี่ยวกับ` | ลิงก์ไปโน้ตใน Vault เช่น `[[ย้ายมาใช้ EV]]` `[[ดีลเลอร์ ง]]` |

ลิงก์ในหัวข้อเกี่ยวกับทำให้บทความโผล่ใน Backlinks ของโน้ตตลาด เปิดโน้ต ย้ายมาใช้ EV เมื่อไหร่ ก็เห็นบทความทุกชิ้นที่พูดถึงเรื่องนี้

#### 4. ให้ Claude สรุปแบบที่ตรวจได้

1. เปิดโน้ตบทความ สลับเป็น Source mode กด `Ctrl+A` แล้ว `Ctrl+C` ก๊อปทั้งโน้ต (รวม Properties ที่มีลิงก์ต้นทาง)
2. วางใน Claude พร้อม Template 1 ด้านล่าง
3. **ตรวจทุกข้อกับบทความ** ตัวเลขและชื่อในสรุปต้องหาเจอในเนื้อหา ถ้าหาไม่เจอให้ลบทิ้ง
4. วางสรุปที่ตรวจแล้วใต้หัวข้อ `## สรุป`

> ⚠️ **ก่อนวางบทความลง AI** บทความสาธารณะใช้ได้ปกติ แต่ถ้าเป็นหน้าในระบบภายในบริษัท รายงานที่ซื้อมา หรือเอกสารที่มีข้อมูลลูกค้า ให้ถามนโยบายบริษัทก่อน เรื่องข้อมูลลับกับ AI เรียนเต็มๆ ในบทที่ 11

---

### 💬 Prompt สำเร็จรูป

#### Template 1: สรุปบทความที่ Clip มา

```prompt claude
นี่คือบทความที่ฉันเก็บไว้ใน Obsidian (มี Properties ด้านบนบอกลิงก์ต้นทางและวันเผยแพร่)
ฉันทำงาน [ตำแหน่ง] ที่ [ชนิดธุรกิจ]

ช่วยสรุปเป็น Markdown ตามรูปแบบนี้เท่านั้น
- ข้อเท็จจริง 3 ข้อ แต่ละข้อไม่เกิน 2 บรรทัด ถ้ามีตัวเลข ให้ใช้ตัวเลขตามบทความเป๊ะๆ
- ผลต่อธุรกิจเรา 1 ข้อ ขึ้นต้นด้วย "ผลต่อเรา:"
- ข้อควรระวัง 1 ข้อ เช่น ข้อมูลเก่า แหล่งข่าวมีส่วนได้เสีย หรือเป็นความเห็นไม่ใช่ข้อเท็จจริง
- เลือกโน้ตที่เกี่ยวข้องจากรายการนี้ไม่เกิน 3 อัน เขียนเป็น [[ชื่อโน้ต]]: [รายชื่อโน้ต เช่น ย้ายมาใช้ EV, ครอบครัวเปลี่ยนรถ, Brand A, Brand B, ดีลเลอร์ ข, ดีลเลอร์ ง]
ห้ามเติมข้อมูลที่ไม่มีในบทความ

[วางโน้ตบทความ]
```

#### Template 2: เทียบหลายบทความในเรื่องเดียวกัน

```prompt claude
นี่คือสรุปบทความ [จำนวน] ชิ้นเรื่อง [หัวข้อ] แต่ละชิ้นมีชื่อโน้ตกำกับ
ช่วยตอบ 3 ข้อ อ้างชื่อโน้ตเป็น [[ชื่อโน้ต]] ทุกครั้ง
1. เรื่องที่บทความส่วนใหญ่เห็นตรงกัน
2. เรื่องที่บทความขัดกัน หรือใช้ตัวเลขต่างกัน
3. ข้อสรุปไหนที่ยังต้องหาข้อมูลยืนยันก่อนเอาไปเสนอผู้บริหาร
ห้ามเติมข้อมูลที่ไม่มีในสรุป

[วางสรุปทั้งหมด]
```

#### Template 3: แปลและสรุปบทความภาษาอังกฤษ

```prompt claude
บทความนี้เป็นภาษาอังกฤษ ช่วยสรุปเป็นภาษาไทยตามรูปแบบใน Template 1
คงศัพท์เทคนิคและชื่อเฉพาะเป็นภาษาอังกฤษ ไม่ต้องแปล
ใต้สรุป ให้ยกประโยคต้นฉบับภาษาอังกฤษที่เป็นที่มาของข้อเท็จจริงแต่ละข้อมาด้วย ข้อละ 1 ประโยค เพื่อให้ฉันตรวจได้

[วางโน้ตบทความ]
```

---

### 💼 ทำไมเรื่องนี้สำคัญในงาน

งานวางแผนต้องอ้างข้อมูลภายนอกตลอด ทั้งข่าวคู่แข่ง รายงานอุตสาหกรรม นโยบายรัฐ ปัญหาคือตอนเขียนข้อเสนอจริง มักจำได้ว่า "เคยอ่านเจอ" แต่หาต้นทางไม่เจอ หรือจำตัวเลขคลาดเคลื่อน

คลังบทความที่มีลิงก์ต้นทาง วันเผยแพร่ และสรุปรูปแบบเดียวกัน แก้ปัญหานี้ได้ เพราะทุกข้อความในข้อเสนอชี้กลับไปที่ต้นทางได้ และในบทที่ 9 เราจะให้ Claude ตอบคำถามจากคลังนี้ โดยต้องบอกทุกครั้งว่าเอาข้อมูลมาจากโน้ตไหน

---

### 🛠️ Workshop — "คลังบทความ 5 ชิ้น"

**โจทย์:** เก็บบทความจริง 5 ชิ้นที่เกี่ยวกับงานของคุณ (หรือตลาดรถยนต์ไฟฟ้า ถ้าอยากใช้เคส DRIVANA) ให้ทุกชิ้นมีสรุปที่ตรวจแล้วและลิงก์เข้าโน้ตใน Vault แล้วรวมเป็นตาราง

**ขั้นตอน:**

1. **เพิ่มหัวข้อลงแม่แบบของ Web Clipper** (ทำครั้งเดียว) กดไอคอนเฟืองในหน้าต่าง Web Clipper เลือก Template ตัวแรกในรายการด้านซ้าย ในช่อง **Note content** เพิ่ม 3 บรรทัดนี้ไว้บนสุด เหนือ `{{content}}` ที่มีอยู่แล้ว ระบบบันทึกให้เอง

```code Web Clipper → Note content
## สรุป
- 

## เกี่ยวกับ
- 

## เนื้อหา
```

2. **เลือกบทความ 5 ชิ้น** จากเว็บที่เชื่อถือได้ ใหม่ไม่เกิน 1 ปี อย่างน้อย 1 ชิ้นเป็นภาษาอังกฤษ
3. **Clip 4 ชิ้นแบบทั้งบทความ** กดไอคอน Obsidian แล้ว **Add to Obsidian**
4. **Clip 1 ชิ้นด้วย Highlighter** เลือกบทความยาว ไฮไลต์ 2–3 ท่อนที่สำคัญ แล้วจึงกดบันทึก
5. **สรุปด้วย Claude** ใช้ Template 1 (ชิ้นภาษาอังกฤษใช้ Template 3) ตรวจทุกข้อกับบทความ แล้ววางใต้ `## สรุป`
6. **ลิงก์เข้า Vault** ใส่ลิงก์ในหัวข้อ `## เกี่ยวกับ` อย่างน้อยชิ้นละ 1 ลิงก์
7. **ทำตารางคลังบทความ** คลิกขวาโฟลเดอร์ Clippings เลือก New base ตั้งชื่อ `คลังบทความ` ในเมนู Filter ส่วน All views กดปุ่มรูปโค้ด แล้ววาง

```obsidian Filter ของ Base
file.inFolder("Clippings")
```

8. **เลือกคอลัมน์** กด Properties ติ๊ก `source` และ `published` แล้ว Sort ตาม `published` จากใหม่ไปเก่า
9. **ตรวจ Backlinks** เปิดโน้ต `ย้ายมาใช้ EV` (หรือโน้ตที่ลิงก์บ่อยที่สุด) ดูว่าบทความขึ้นใน Backlinks ครบ

---

### ✅ Acceptance Criteria

| เกณฑ์ | ผ่าน ✅ | ไม่ผ่าน ❌ |
| --- | --- | --- |
| คลังบทความ | มี 5 โน้ตใน Clippings ทุกโน้ตมี `source` ลิงก์กลับไปหน้าเว็บได้ | บางโน้ตไม่มีลิงก์ต้นทาง หรืออยู่ผิดโฟลเดอร์ |
| Highlighter | มีอย่างน้อย 1 โน้ตที่เนื้อหาเป็นเฉพาะท่อนที่ไฮไลต์ | ทุกโน้ตเป็นทั้งบทความ |
| สรุปที่ตรวจแล้ว | ทุกโน้ตมีหัวข้อสรุป ตัวเลขทุกตัวหาเจอในบทความ | สรุปมีตัวเลขหรือชื่อที่ไม่มีในบทความ |
| ลิงก์เข้า Vault | ทุกโน้ตมีลิงก์ในหัวข้อเกี่ยวกับ และขึ้นใน Backlinks ของโน้ตปลายทาง | ไม่มีลิงก์ หรือลิงก์ไปชื่อที่ไม่มีโน้ต |
| ตาราง | Base คลังบทความแสดง 5 แถว เรียงตามวันเผยแพร่ | เห็นโน้ตอื่นปน หรือไม่มีคอลัมน์ published |

---

### 🚨 Common Errors

| ปัญหาที่เจอบ่อย | สาเหตุ | วิธีแก้ทันที |
| --- | --- | --- |
| กด Add to Obsidian แล้วไม่มีโน้ตใหม่ | Obsidian ไม่ได้เปิดอยู่ หรือชื่อ Vault ในการตั้งค่า Web Clipper ไม่ตรง | เปิด Obsidian ก่อน แล้วตรวจชื่อ Vault ใน Web Clipper ให้ตรงกับชื่อ Vault (ไม่ใช่ที่อยู่โฟลเดอร์) |
| เนื้อหาบางส่วนหายไป | Web Clipper ตัดส่วนที่คิดว่าไม่ใช่เนื้อหาหลักออก | ลากคลุมข้อความที่ต้องการ หรือใช้ Highlighter แล้ว Clip ใหม่ |
| ภาพไม่ขึ้นตอนไม่มีเน็ต | ภาพยังเป็นลิงก์ไปเว็บต้นทาง | ใช้คำสั่ง **Download attachments for current file** |
| บทความไปอยู่ผิดโฟลเดอร์ | แก้ช่องโฟลเดอร์ในส่วนท้ายของหน้าต่าง Web Clipper | ย้ายโน้ตใน Obsidian แล้วตั้งช่องโฟลเดอร์เป็น `Clippings` |
| Clip เว็บที่ต้องล็อกอินได้แค่ย่อหน้าแรก | เนื้อหาเต็มถูกล็อกไว้ | Clip เฉพาะส่วนที่เข้าถึงได้จริง และไม่ส่งต่อเนื้อหาที่ซื้อมาให้คนอื่น |
| สรุปจาก AI มีตัวเลขที่ไม่มีในบทความ | AI เติมจากความรู้เดิม | ลบข้อนั้นทิ้ง และย้ำใน Prompt ว่าห้ามเติมข้อมูล ใช้ Template 3 ที่ให้ยกประโยคต้นฉบับมาด้วย |

---

### 📖 Further Reading

- [Obsidian Web Clipper](https://help.obsidian.md/web-clipper) — ลิงก์ติดตั้งสำหรับ Chrome, Edge, Firefox และ Safari
- [Clip web pages](https://help.obsidian.md/web-clipper/capture) — ส่วนต่างๆ ของหน้าต่าง และปุ่มลัด
- [Highlighter](https://help.obsidian.md/web-clipper/highlight) — การไฮไลต์และตัวเลือกการบันทึก
- [Web Clipper templates](https://help.obsidian.md/web-clipper/templates) — สร้างแม่แบบแยกตามเว็บไซต์
- [Troubleshoot Web Clipper](https://help.obsidian.md/web-clipper/troubleshoot) — แก้ปัญหาที่พบบ่อย

---

### 🔎 อยากรู้เพิ่ม (ข้ามได้)

- **Interpreter: ให้ AI สรุปตั้งแต่ตอน Clip** Web Clipper เรียกใช้ AI ได้เองผ่าน API key ของผู้ให้บริการ (เช่น Anthropic) หรือโมเดลที่รันในเครื่อง ตั้งที่การตั้งค่า Web Clipper ส่วน Interpreter แล้วใส่คำสั่งในแม่แบบแบบนี้ `{{"สรุปเป็นภาษาไทย 3 ข้อ"}}` ข้อควรรู้: API key คิดเงินตามการใช้งานแยกจากแพ็กเกจ Claude ที่ใช้ในแชต และเนื้อหาหน้าเว็บจะถูกส่งไปที่ผู้ให้บริการที่เลือก
- **โหมดอ่าน** กด `Alt+Shift+R` (Mac: `Opt+Shift+R`) หน้าเว็บจะเหลือแต่เนื้อหา อ่านง่าย และไฮไลต์ในโหมดนี้ได้
- **Clip ด่วนไม่ต้องเปิดหน้าต่าง** กด `Alt+Shift+O` (Mac: `Opt+Shift+O`)
- **เก็บลง Daily note แทนโน้ตใหม่** ในการตั้งค่า Template ของ Web Clipper ส่วน Behavior เลือก Add to daily note เหมาะกับลิงก์สั้นๆ ที่ยังไม่ต้องเป็นโน้ตของตัวเอง
- **แม่แบบเฉพาะเว็บ** ตั้งให้ Web Clipper เลือกแม่แบบเองตามที่อยู่เว็บ เช่น เว็บข่าวที่อ่านประจำ ใช้ Properties ชุดหนึ่ง เว็บรายงานใช้อีกชุด
