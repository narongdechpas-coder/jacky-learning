---
title: "ปลอดภัยและไม่หาย: Plugin, Backup, Sync, มือถือ และข้อมูลลับกับ AI"
hours: 3
---

## 📅 สัปดาห์ที่ 11 — ปลอดภัยและไม่หาย: Plugin, Backup, Sync, มือถือ และข้อมูลลับกับ AI

### ⏱️ เวลาโดยประมาณ

ศึกษา 1 ชม. + Workshop 2 ชม. = รวม 3 ชม.

---

### 🎯 สิ่งที่ทำได้เมื่อจบสัปดาห์นี้

- ตัดสินใจได้ว่า Community plugin ตัวไหนควรติดตั้ง และรู้ว่า Plugin เข้าถึงอะไรในเครื่องได้บ้าง
- แยกได้ว่า Sync กับ Backup ต่างกันอย่างไร และมีไฟล์สำรอง 2 ชั้น
- ใช้ Vault บนมือถือ โดยซิงก์ด้วยวิธีเดียว
- แบ่งข้อมูลเป็น 3 ระดับ และรู้ว่าระดับไหนให้ AI อ่านได้
- มี "กติกา Vault" 1 หน้าที่ใช้กับงานจริงได้ทันที

---

### 😊 Jacky ขออธิบายเพิ่มเติมว่า

<figure class="scene-fig"><img src="/courses/obsidian/images/ob-w11.webp" alt="กันหายด้วยสำเนา กันรั่วด้วยห้องแยก"><figcaption><b>กันหายด้วยสำเนา กันรั่วด้วยห้องแยก</b><span>ของลับอยู่ห้องที่ AI ไม่ได้รับกุญแจ</span></figcaption></figure>

10 สัปดาห์ที่ผ่านมา Vault ของเราเริ่มมีของมีค่าแล้ว ทั้งโน้ตประชุม การตัดสินใจ บทความที่คัดมา และงานเขียน เหมือนบ้านที่เริ่มมีของสำคัญ ถึงเวลาคิดเรื่องกุญแจ สำเนาเอกสาร และใครเข้าห้องไหนได้

ความเสี่ยงของ Vault มี 2 แบบ แบบแรกคือ **ข้อมูลหาย** เช่น เครื่องพัง ลบผิด ซิงก์แล้วไฟล์ทับกัน แบบที่สองคือ **ข้อมูลรั่ว** เช่น Plugin ที่ไม่น่าไว้ใจ หรือส่งข้อมูลลับให้ AI โดยไม่ตั้งใจ

กันได้ทั้งสองแบบด้วยนิสัยไม่กี่ข้อที่ทำสม่ำเสมอ บทนี้จึงจบด้วยกติกา 1 หน้า ที่ใช้จริงได้ตั้งแต่สัปดาห์หน้า

---

### ⚡ Quick Win (ทดสอบก่อนเริ่ม 5 นาที)

ตรวจ 2 เรื่องที่หลายคนไม่เคยรู้เกี่ยวกับ Vault ของตัวเอง

1. เปิด **Settings** → **Community plugins** ถ้าเห็นปุ่ม **Turn on community plugins** แปลว่า Vault ยังไม่รันโค้ดจากคนนอก
2. คลิกขวาโฟลเดอร์ไหนก็ได้ใน Sidebar ซ้าย เลือก **Show in system explorer** (Mac: **Reveal in Finder**) แล้วดูที่อยู่ของโฟลเดอร์ที่ช่องด้านบนของหน้าต่าง

Vault ที่สร้างใน Documents ตามบทที่ 1 อาจถูกซิงก์อยู่แล้วโดยไม่รู้ตัว เพราะ Windows ตั้งให้ OneDrive สำรองโฟลเดอร์ Documents ได้ และ Mac ตั้งให้ iCloud Drive เก็บโฟลเดอร์ Documents ได้

<!-- fig:w11-where -->
<div class="fig-row fig-row--2"><figure class="fig"><svg viewBox="0 0 360 162" role="img" aria-label="ที่อยู่ของ Vault" xmlns="http://www.w3.org/2000/svg"><title>ที่อยู่ของ Vault</title><rect x="0.5" y="0.5" width="359.0" height="161.0" rx="8" fill="#FFFFFF" stroke="#D5D9DF" stroke-width="1"/><rect x="1.0" y="1.0" width="358.0" height="30.0" rx="8" fill="#F5F6F8"/><line x1="1.0" y1="31.0" x2="359.0" y2="31.0" stroke="#D5D9DF" stroke-width="1"/><circle cx="14" cy="16" r="4" fill="#E6E8EC"/><circle cx="26" cy="16" r="4" fill="#E6E8EC"/><circle cx="38" cy="16" r="4" fill="#E6E8EC"/><text x="56.0" y="20.0" font-size="12" fill="#5F6773" font-weight="400" text-anchor="start">MyVault</text><rect x="10.0" y="40.0" width="340.0" height="30.0" rx="6" fill="#F1EBFF" stroke="#7C3AED" stroke-width="1.4"/><text x="20.0" y="60.0" font-size="12.5" text-anchor="start"><tspan fill="#5F6773" font-weight="400">C:\Users\…\</tspan><tspan fill="#7C3AED" font-weight="700">OneDrive</tspan><tspan fill="#5F6773" font-weight="400">\Documents\MyVault</tspan></text><rect x="8.0" y="83.0" width="344.0" height="22.0" rx="5" fill="#E9ECF0"/><path d="M18 90h4l1.5 1.5h5.5v7h-11z" fill="#A3AAB4"/><text x="38.0" y="98.0" font-size="12.5" fill="#5F6773" font-weight="400" text-anchor="start">Daily</text><path d="M18 114h4l1.5 1.5h5.5v7h-11z" fill="#A3AAB4"/><text x="38.0" y="122.0" font-size="12.5" fill="#5F6773" font-weight="400" text-anchor="start">Market</text><path d="M18 138h4l1.5 1.5h5.5v7h-11z" fill="#A3AAB4"/><text x="38.0" y="146.0" font-size="12.5" fill="#5F6773" font-weight="400" text-anchor="start">Meetings</text></svg><figcaption><b>ที่อยู่มีคำว่า OneDrive</b><span>Vault ถูกซิงก์อยู่แล้ว บน Mac ให้ดูว่ามีคำว่า iCloud Drive ไหม</span></figcaption></figure><figure class="fig"><svg viewBox="0 0 360 162" role="img" aria-label="ที่อยู่ของ Vault" xmlns="http://www.w3.org/2000/svg"><title>ที่อยู่ของ Vault</title><rect x="0.5" y="0.5" width="359.0" height="161.0" rx="8" fill="#FFFFFF" stroke="#D5D9DF" stroke-width="1"/><rect x="1.0" y="1.0" width="358.0" height="30.0" rx="8" fill="#F5F6F8"/><line x1="1.0" y1="31.0" x2="359.0" y2="31.0" stroke="#D5D9DF" stroke-width="1"/><circle cx="14" cy="16" r="4" fill="#E6E8EC"/><circle cx="26" cy="16" r="4" fill="#E6E8EC"/><circle cx="38" cy="16" r="4" fill="#E6E8EC"/><text x="56.0" y="20.0" font-size="12" fill="#5F6773" font-weight="400" text-anchor="start">MyVault</text><rect x="10.0" y="40.0" width="340.0" height="30.0" rx="6" fill="#F1EBFF" stroke="#7C3AED" stroke-width="1.4"/><text x="20.0" y="60.0" font-size="12.5" text-anchor="start"><tspan fill="#7C3AED" font-weight="700">C:\Users\…\Documents\MyVault</tspan></text><rect x="8.0" y="83.0" width="344.0" height="22.0" rx="5" fill="#E9ECF0"/><path d="M18 90h4l1.5 1.5h5.5v7h-11z" fill="#A3AAB4"/><text x="38.0" y="98.0" font-size="12.5" fill="#5F6773" font-weight="400" text-anchor="start">Daily</text><path d="M18 114h4l1.5 1.5h5.5v7h-11z" fill="#A3AAB4"/><text x="38.0" y="122.0" font-size="12.5" fill="#5F6773" font-weight="400" text-anchor="start">Market</text><path d="M18 138h4l1.5 1.5h5.5v7h-11z" fill="#A3AAB4"/><text x="38.0" y="146.0" font-size="12.5" fill="#5F6773" font-weight="400" text-anchor="start">Meetings</text></svg><figcaption><b>ที่อยู่ไม่มีชื่อบริการซิงก์</b><span>Vault อยู่ในเครื่องนี้เครื่องเดียว ยังไม่ได้ซิงก์</span></figcaption></figure></div>
<!-- /fig -->

→ ถ้าตอบได้ว่า "Vault ของฉันอยู่ที่ ... ซิงก์ด้วย ... (หรือไม่ได้ซิงก์) และยังไม่เปิด Community plugins" นับว่าผ่าน Quick Win แล้ว 🎉

---

### 📖 เนื้อหาหลัก: กันข้อมูลหาย และกันข้อมูลรั่ว

#### 1. Community plugins: ติดตั้งเท่าที่จำเป็น

Obsidian มีส่วนเสริม 2 แบบ

- **Core plugins** มากับ Obsidian ทีม Obsidian ดูแลเอง 10 บทที่ผ่านมาเราใช้แค่ Core plugins เช่น Daily notes, Templates, Bases, Canvas
- **Community plugins** คนนอกเขียนแล้วแจกให้ใช้ ช่วยให้ทำสิ่งที่ Core plugins ทำไม่ได้ เช่น เปิดไฟล์ชนิดอื่น หรือเชื่อมกับบริการภายนอก

ค่าเริ่มต้นของ Obsidian คือ **Restricted mode** (โหมดจำกัด) ไม่รันโค้ดจากคนนอกเลย ต้องกดเปิดเองก่อนจึงติดตั้งได้ และกดกลับเป็น Restricted mode เมื่อไหร่ก็ได้ Plugin ที่ติดตั้งไว้จะยังอยู่ แต่ไม่ทำงาน

Obsidian เขียนไว้ตรงๆ ว่าจำกัดสิทธิ์ของ Plugin ไม่ได้ Plugin จึงได้สิทธิ์เท่ากับตัว Obsidian เช่น

- อ่านและแก้ไฟล์ในเครื่อง
- เชื่อมต่ออินเทอร์เน็ต
- ติดตั้งโปรแกรมอื่นเพิ่ม

ก่อนติดตั้งทุกครั้ง ตอบ 4 ข้อนี้ให้ได้

1. **Core plugins ทำได้อยู่แล้วไหม** ถ้าได้ ไม่ต้องติดตั้ง
2. **หน้า Plugin บอกอะไร** เปิดดูที่ community.obsidian.md ทุกเวอร์ชันของทุก Plugin ผ่านการสแกนอัตโนมัติ หาช่องโหว่ คุณภาพโค้ด และมัลแวร์ ผลแสดงเป็น Safety scorecard บนหน้านั้น
3. **Vault นี้มีข้อมูลงานไหม** ถ้ามี ถามฝ่าย IT ก่อน Obsidian เองแนะนำว่าถ้าใช้กับข้อมูลอ่อนไหว ควรให้ผู้เชี่ยวชาญตรวจ Plugin ก่อน
4. **สำรองไฟล์แล้วหรือยัง** zip Vault ก่อน แล้วติดตั้งทีละตัว ถ้ามีปัญหาจะรู้ทันทีว่าตัวไหน

#### 2. Sync ไม่ใช่ Backup

สองคำนี้ฟังคล้ายกัน แต่กันความเสี่ยงคนละแบบ คู่มือของ Obsidian ย้ำไว้ว่า "Syncing is not a backup"

<!-- fig:w11-sync -->
<div class="fig-row fig-row--2"><figure class="fig"><svg viewBox="0 0 360 190" role="img" aria-label="Sync" xmlns="http://www.w3.org/2000/svg"><title>Sync</title><rect x="0.5" y="0.5" width="359.0" height="189.0" rx="8" fill="#FFFFFF" stroke="#D5D9DF" stroke-width="1"/><rect x="10.0" y="14.0" width="104.0" height="162.0" rx="10" fill="#F5F6F8" stroke="#D5D9DF" stroke-width="1"/><text x="62.0" y="36.0" font-size="12" fill="#5F6773" font-weight="700" text-anchor="middle">มือถือ</text><rect x="18.0" y="50.0" width="88.0" height="24.0" rx="5" fill="#FDECEC" stroke="#D64545" stroke-width="1.2" stroke-dasharray="4 3"/><text x="28.0" y="66.0" font-size="11.5" fill="#D64545" font-weight="600" text-anchor="start">ดีลเลอร์ ข</text><line x1="26.0" y1="62.0" x2="82.0" y2="62.0" stroke="#D64545" stroke-width="1.4"/><rect x="18.0" y="82.0" width="88.0" height="24.0" rx="5" fill="#FFFFFF" stroke="#D5D9DF" stroke-width="1"/><text x="28.0" y="98.0" font-size="11.5" fill="#A3AAB4" font-weight="400" text-anchor="start">DRIVANA</text><text x="62.0" y="128.0" font-size="11.5" fill="#D64545" font-weight="700" text-anchor="middle">ลบผิด</text><rect x="246.0" y="14.0" width="104.0" height="162.0" rx="10" fill="#F5F6F8" stroke="#D5D9DF" stroke-width="1"/><text x="298.0" y="36.0" font-size="12" fill="#5F6773" font-weight="700" text-anchor="middle">คอมพิวเตอร์</text><rect x="254.0" y="50.0" width="88.0" height="24.0" rx="5" fill="#FDECEC" stroke="#D64545" stroke-width="1.2" stroke-dasharray="4 3"/><text x="264.0" y="66.0" font-size="11.5" fill="#D64545" font-weight="600" text-anchor="start">ดีลเลอร์ ข</text><line x1="262.0" y1="62.0" x2="318.0" y2="62.0" stroke="#D64545" stroke-width="1.4"/><rect x="254.0" y="82.0" width="88.0" height="24.0" rx="5" fill="#FFFFFF" stroke="#D5D9DF" stroke-width="1"/><text x="264.0" y="98.0" font-size="11.5" fill="#A3AAB4" font-weight="400" text-anchor="start">DRIVANA</text><text x="298.0" y="128.0" font-size="11.5" fill="#D64545" font-weight="700" text-anchor="middle">หายด้วย</text><rect x="138.0" y="70.0" width="84.0" height="46.0" rx="10" fill="#FFFFFF" stroke="#5F6773" stroke-width="1.3"/><text x="180.0" y="90.0" font-size="11.5" fill="#5F6773" font-weight="700" text-anchor="middle">บริการ</text><text x="180.0" y="106.0" font-size="11.5" fill="#5F6773" font-weight="700" text-anchor="middle">ซิงก์</text><line x1="116.0" y1="93.0" x2="136.0" y2="93.0" stroke="#D64545" stroke-width="1.3"/><path d="M136.0 93.0L128.8 96.5L128.8 89.5z" fill="#D64545"/><line x1="224.0" y1="93.0" x2="244.0" y2="93.0" stroke="#D64545" stroke-width="1.3"/><path d="M244.0 93.0L236.8 96.5L236.8 89.5z" fill="#D64545"/></svg><figcaption><b>Sync: ลบที่เครื่องหนึ่ง หายทุกเครื่อง</b><span>บริการซิงก์ทำให้ทุกเครื่องเหมือนกัน รวมถึงการลบผิดด้วย</span></figcaption></figure><figure class="fig"><svg viewBox="0 0 360 190" role="img" aria-label="Backup" xmlns="http://www.w3.org/2000/svg"><title>Backup</title><rect x="0.5" y="0.5" width="359.0" height="189.0" rx="8" fill="#FFFFFF" stroke="#D5D9DF" stroke-width="1"/><rect x="10.0" y="14.0" width="120.0" height="162.0" rx="10" fill="#F5F6F8" stroke="#D5D9DF" stroke-width="1"/><text x="70.0" y="36.0" font-size="12" fill="#5F6773" font-weight="700" text-anchor="middle">MyVault</text><rect x="18.0" y="50.0" width="104.0" height="24.0" rx="5" fill="#FDECEC" stroke="#D64545" stroke-width="1.2" stroke-dasharray="4 3"/><text x="28.0" y="66.0" font-size="11.5" fill="#D64545" font-weight="600" text-anchor="start">ดีลเลอร์ ข</text><line x1="26.0" y1="62.0" x2="82.0" y2="62.0" stroke="#D64545" stroke-width="1.4"/><rect x="18.0" y="82.0" width="104.0" height="24.0" rx="5" fill="#FFFFFF" stroke="#D5D9DF" stroke-width="1"/><text x="28.0" y="98.0" font-size="11.5" fill="#A3AAB4" font-weight="400" text-anchor="start">DRIVANA</text><text x="70.0" y="128.0" font-size="11.5" fill="#D64545" font-weight="700" text-anchor="middle">ลบผิด</text><rect x="230.0" y="14.0" width="120.0" height="162.0" rx="10" fill="#F5F6F8" stroke="#D5D9DF" stroke-width="1"/><text x="290.0" y="36.0" font-size="12" fill="#5F6773" font-weight="700" text-anchor="middle">ไฟล์สำรอง zip</text><rect x="238.0" y="50.0" width="104.0" height="24.0" rx="5" fill="#F1EBFF" stroke="#7C3AED" stroke-width="1.4"/><text x="248.0" y="66.0" font-size="11.5" fill="#7C3AED" font-weight="700" text-anchor="start">ดีลเลอร์ ข</text><rect x="238.0" y="82.0" width="104.0" height="24.0" rx="5" fill="#FFFFFF" stroke="#D5D9DF" stroke-width="1"/><text x="248.0" y="98.0" font-size="11.5" fill="#A3AAB4" font-weight="400" text-anchor="start">DRIVANA</text><text x="290.0" y="128.0" font-size="11.5" fill="#7C3AED" font-weight="700" text-anchor="middle">ยังอยู่</text><text x="180.0" y="84.0" font-size="11" fill="#7C3AED" font-weight="700" text-anchor="middle">ก๊อปทางเดียว</text><line x1="134.0" y1="96.0" x2="226.0" y2="96.0" stroke="#7C3AED" stroke-width="1.8"/><path d="M226.0 96.0L218.8 99.5L218.8 92.5z" fill="#7C3AED"/></svg><figcaption><b>Backup: ก๊อปสำเนาทางเดียว</b><span>ลบผิดใน Vault แล้ว ยังเปิดโน้ตเดิมจากไฟล์ zip ได้</span></figcaption></figure></div>
<!-- /fig -->

ใช้ Sync เพื่อเปิด Vault เดียวกันได้หลายเครื่อง ใช้ Backup เพื่อกู้คืนเมื่อไฟล์พังหรือหาย

#### 3. สำรอง 2 ชั้น

| ชั้น | ทำอะไร | ทำเมื่อไหร่ |
| --- | --- | --- |
| ชั้น 1: zip ในเครื่อง | zip ทั้ง Vault แบบบทที่ 8 เก็บไว้นอกโฟลเดอร์ Vault | ทุกวันศุกร์ และก่อนให้ AI ทำงานใหญ่ |
| ชั้น 2: เก็บนอกเครื่อง | ก๊อปไฟล์ zip ล่าสุดไป Flash drive, Hard disk ภายนอก หรือที่เก็บไฟล์ออนไลน์ที่บริษัทอนุญาต | เดือนละครั้ง |

- **เก็บไว้ 3 ชุดล่าสุด** ชุดที่เก่ากว่านั้นลบได้
- **ไฟล์สำรองที่ไม่เคยลองเปิด ยังไม่นับว่ามี** ลองแตกไฟล์ zip แล้วเปิดโน้ตข้างในอย่างน้อยเดือนละครั้ง
- **Vault อยู่ที่เดิม แล้วก๊อปสำเนาออกไป** Obsidian ไม่แนะนำให้ย้าย Vault ไปไว้ในโฟลเดอร์ของบริการสำรองข้อมูล
- **File recovery ไม่ใช่ Backup** เก็บแค่ 7 วัน และอยู่ในเครื่องเดียว (บทที่ 8)

#### 4. ใช้บนมือถือ: ซิงก์ด้วยวิธีเดียว

แอป Obsidian บน iPhone, iPad และ Android ใช้ฟรี แต่ Vault ในคอมพิวเตอร์จะไม่ไปอยู่ในมือถือเอง ต้องเลือกวิธีซิงก์

| วิธีซิงก์ | ใช้ได้ดีกับ | ข้อควรรู้ |
| --- | --- | --- |
| Obsidian Sync | Windows, Mac, iPhone, iPad, Android | มีค่าบริการ Obsidian ดูแลเอง เข้ารหัสแบบ End-to-end เป็นค่าเริ่มต้น |
| iCloud | Mac, iPhone, iPad | บน Windows อาจทำให้ไฟล์ซ้ำหรือเสีย บน iPhone Vault ต้องอยู่ในโฟลเดอร์ Obsidian ของ iCloud Drive |
| OneDrive | Windows, Mac | Android ใช้ได้จำกัด iPhone ไม่รองรับ ต้องตั้งโฟลเดอร์ Vault เป็น **Always keep on this device** |
| Google Drive | Windows, Mac, Android | Obsidian ไม่รองรับอย่างเป็นทางการ iPhone ไม่รองรับ ต้องตั้งให้ไฟล์ใช้แบบออฟไลน์ได้ |

**ข้อแนะนำ:** ถ้าใช้ Windows คู่กับมือถือ เลือก Obsidian Sync เพราะเป็นวิธีที่ Obsidian ทำเองและรองรับครบทุกระบบ ถ้าใช้แต่อุปกรณ์ Apple ใช้ iCloud ที่มีอยู่แล้วได้

- **End-to-end encryption** คือการเข้ารหัสตั้งแต่ก่อนข้อมูลออกจากเครื่อง ไม่มีใครอ่านได้ แม้แต่ทีม Obsidian แต่ถ้าลืมรหัส ข้อมูลบนเซิร์ฟเวอร์จะเปิดไม่ได้อีกเลย
- **ห้ามซิงก์ Vault เดียวกันด้วยหลายบริการพร้อมกัน** Obsidian เตือนว่าไฟล์อาจชนกันหรือเสียหาย เช่น Vault อยู่ใน Documents ที่ OneDrive ซิงก์อยู่แล้ว แล้วเปิด Obsidian Sync เพิ่ม
- **มือถือของบริษัท หรือ Vault งาน** ถามนโยบายบริษัทก่อนซิงก์ลงมือถือ

#### 5. ข้อมูลลับกับ AI: แบ่ง 3 ระดับ

| ระดับ | ตัวอย่าง | ให้ AI อ่านได้ไหม |
| --- | --- | --- |
| สาธารณะ | บทความที่ Clip มา ข่าว ความรู้ทั่วไป | ได้ |
| ภายใน | โน้ตประชุมทั่วไป แผนงานที่ไม่ลับ | ได้ ถ้านโยบายบริษัทอนุญาตให้ใช้ AI ตัวนั้นกับงาน |
| ลับ | ข้อมูลลูกค้ารายคน ตัวเลขการเงินที่ยังไม่ประกาศ เรื่องบุคคล | ไม่ได้ และห้ามอยู่ใน Vault ที่ AI เข้าถึง |

ข้อมูลลับต้องแยกไปอีก Vault การแยกโฟลเดอร์ใน MyVault ไม่พอ เพราะ

- **Cowork อ่าน เขียน และลบได้ทุกไฟล์ในโฟลเดอร์ที่เชื่อม** คำสั่งว่า "ห้ามเปิดโฟลเดอร์นี้" เป็นแค่คำขอ ไม่ใช่กุญแจ
- **โน้ตที่ AI อ่านจะกลายเป็นส่วนหนึ่งของบทสนทนา** และถูกประมวลผลโดยโมเดล AI ที่เราใช้ (คู่มือ Obsidian) งานของ Cowork รันบนเซิร์ฟเวอร์ของ Anthropic (คู่มือ Claude)
- **Anthropic แนะนำ** ให้ระวังการให้ Claude เข้าถึงไฟล์ที่มีข้อมูลอ่อนไหว เช่น เอกสารการเงิน รหัสผ่าน หรือข้อมูลส่วนบุคคล

**รหัสผ่านไม่ควรอยู่ใน Vault ไหนเลย** Obsidian ไม่เข้ารหัสไฟล์ในเครื่อง ใครเปิดโฟลเดอร์ได้ก็อ่านได้ ใช้โปรแกรมเก็บรหัสผ่านแทน

<!-- fig:w11-vaults -->
<div class="fig-row fig-row--2"><figure class="fig"><svg viewBox="0 0 360 176" role="img" aria-label="Manage Vaults" xmlns="http://www.w3.org/2000/svg"><title>Manage Vaults</title><rect x="0.5" y="0.5" width="359.0" height="175.0" rx="8" fill="#FFFFFF" stroke="#D5D9DF" stroke-width="1"/><rect x="1.0" y="1.0" width="120.0" height="174.0" rx="8" fill="#F5F6F8"/><line x1="120.0" y1="1.0" x2="120.0" y2="175.0" stroke="#D5D9DF" stroke-width="1"/><rect x="8.0" y="14.0" width="104.0" height="42.0" rx="6" fill="#E9ECF0"/><text x="16.0" y="32.0" font-size="12.5" fill="#5F6773" font-weight="700" text-anchor="start">MyVault</text><text x="16.0" y="48.0" font-size="11" fill="#A3AAB4" font-weight="400" text-anchor="start">…\Documents</text><text x="134.0" y="36.0" font-size="12" fill="#1B1F24" font-weight="600" text-anchor="start">Create new vault</text><rect x="134.0" y="46.0" width="130.0" height="6.0" rx="3" fill="#E9ECF0"/><rect x="290.0" y="20.0" width="58.0" height="26.0" rx="6" fill="#7C3AED"/><text x="319.0" y="38.0" font-size="11.5" fill="#FFFFFF" font-weight="700" text-anchor="middle">Create</text><text x="134.0" y="92.0" font-size="12" fill="#5F6773" font-weight="400" text-anchor="start">Open folder as vault</text><rect x="134.0" y="102.0" width="130.0" height="6.0" rx="3" fill="#E9ECF0"/><rect x="298.0" y="76.0" width="50.0" height="26.0" rx="6" fill="#FFFFFF" stroke="#D5D9DF" stroke-width="1"/><text x="323.0" y="94.0" font-size="11.5" fill="#5F6773" font-weight="600" text-anchor="middle">Open</text></svg><figcaption><b>สร้าง Vault ใหม่</b><span>Command palette → Open another vault → Create</span></figcaption></figure><figure class="fig"><svg viewBox="0 0 360 176" role="img" aria-label="Vault งานลับ ไม่เชื่อมกับ AI" xmlns="http://www.w3.org/2000/svg"><title>Vault งานลับ ไม่เชื่อมกับ AI</title><rect x="0.5" y="0.5" width="359.0" height="175.0" rx="8" fill="#FFFFFF" stroke="#D5D9DF" stroke-width="1"/><rect x="12.0" y="14.0" width="132.0" height="60.0" rx="10" fill="#F5F6F8" stroke="#D5D9DF" stroke-width="1"/><path d="M24 32h4l1.5 1.5h5.5v7h-11z" fill="#5F6773"/><text x="40.0" y="40.0" font-size="12.5" fill="#5F6773" font-weight="700" text-anchor="start">MyVault</text><text x="24.0" y="60.0" font-size="11" fill="#A3AAB4" font-weight="400" text-anchor="start">สาธารณะ · ภายใน</text><rect x="12.0" y="100.0" width="132.0" height="60.0" rx="10" fill="#F1EBFF" stroke="#7C3AED" stroke-width="1.5"/><path d="M26 121v-3a4 4 0 0 1 8 0v3" fill="none" stroke="#7C3AED" stroke-width="1.6"/><rect x="24.0" y="121.0" width="12.0" height="10.0" rx="2" fill="#7C3AED"/><text x="44.0" y="128.0" font-size="12.5" fill="#7C3AED" font-weight="700" text-anchor="start">งานลับ</text><text x="24.0" y="148.0" font-size="11" fill="#7C3AED" font-weight="400" text-anchor="start">ข้อมูลลับ</text><rect x="250.0" y="58.0" width="98.0" height="54.0" rx="10" fill="#FFFFFF" stroke="#5F6773" stroke-width="1.3"/><text x="299.0" y="82.0" font-size="13" fill="#1B1F24" font-weight="700" text-anchor="middle">Claude</text><text x="299.0" y="99.0" font-size="11" fill="#A3AAB4" font-weight="400" text-anchor="middle">Cowork</text><line x1="248.0" y1="72.0" x2="148.0" y2="44.0" stroke="#C9CED6" stroke-width="1.3"/><path d="M148.0 44.0L155.9 42.6L154.0 49.3z" fill="#C9CED6"/><line x1="248.0" y1="100.0" x2="148.0" y2="130.0" stroke="#7C3AED" stroke-width="1.5" stroke-dasharray="5 4"/><circle cx="198" cy="115" r="11" fill="#FFFFFF" stroke="#7C3AED" stroke-width="1.5"/><line x1="193.0" y1="110.0" x2="203.0" y2="120.0" stroke="#7C3AED" stroke-width="1.8"/><line x1="203.0" y1="110.0" x2="193.0" y2="120.0" stroke="#7C3AED" stroke-width="1.8"/></svg><figcaption><b>Vault งานลับ ไม่เชื่อมกับ AI</b><span>Cowork เห็นเฉพาะ MyVault ส่วนงานลับไม่เคยเชื่อม</span></figcaption></figure></div>
<!-- /fig -->

วิธีสร้าง Vault แยก

1. เปิด Command palette เลือก **Open another vault**
2. ข้าง **Create new vault** กด **Create**
3. ช่อง **Vault name** พิมพ์ `งานลับ` กด **Browse** เลือกที่เก็บที่ไม่ใช่ข้างใน MyVault แล้วกด **Create**
4. ไม่เลือกโฟลเดอร์นี้ให้ Cowork และไม่แนบไฟล์จาก Vault นี้ในแชต

> ⚠️ **นโยบายบริษัทมาก่อนเสมอ** บางบริษัทห้ามใช้ AI ภายนอกกับเอกสารภายในทุกระดับ บางบริษัทให้ใช้ได้เฉพาะบัญชีองค์กร (เช่น Claude แพ็กเกจ Team หรือ Enterprise) ถามฝ่าย IT หรือฝ่ายกำกับดูแลก่อนใช้ Vault กับงานจริง

#### 6. กติกา Vault 1 หน้า

รวมทุกเรื่องในบทนี้เป็นโน้ตเดียวชื่อ `กติกา Vault` วางไว้ชั้นบนสุดของ Vault เปิดดูก่อนติดตั้ง Plugin ก่อนให้ AI ทำงานใหญ่ และทุกครั้งที่ไฟล์หาย

กติกามี 6 หัวข้อ: เก็บอะไร · AI · Plugin · สำรองไฟล์ · ซิงก์ · ถ้าไฟล์หาย ใน Workshop ใช้ Template 1 ให้ Claude ถามทีละข้อแล้วร่างให้ ตัวอย่างเต็มอยู่ท้ายบท

---

### 💬 Prompt สำเร็จรูป

#### Template 1: ร่างกติกา Vault แบบสัมภาษณ์

```prompt claude
ช่วยฉันเขียน "กติกา Vault" 1 หน้า สำหรับ Vault ใน Obsidian ที่ใช้กับงาน [ตำแหน่งหรือชนิดงาน]
ถามฉันทีละข้อ รอคำตอบก่อนถามข้อต่อไป รวมไม่เกิน 6 ข้อ ครอบคลุม
1. Vault นี้เก็บข้อมูลระดับไหน (สาธารณะ ภายใน ลับ) และอะไรที่ห้ามเก็บ
2. AI อ่าน Vault ได้ทางไหน และมีกติกาอะไร
3. Community plugins ที่ใช้ และเหตุผล
4. สำรองไฟล์ชั้นไหน ทำเมื่อไหร่ เก็บที่ไหน
5. ซิงก์ด้วยวิธีอะไร กับอุปกรณ์ไหน
6. ถ้าไฟล์หายหรือพัง จะกู้อย่างไร
เมื่อครบแล้ว เขียนเป็น Markdown 6 หัวข้อตามลำดับนี้ หัวข้อละไม่เกิน 4 ข้อย่อย ภาษาสั้น ทำตามได้ทันที
```

#### Template 2: ตรวจ Plugin ก่อนติดตั้ง

```prompt claude
ฉันกำลังจะติดตั้ง Community plugin ของ Obsidian ชื่อ [ชื่อ Plugin] ด้านล่างคือข้อมูลจากหน้า Plugin (คำอธิบาย ผลตรวจความปลอดภัย วันอัปเดตล่าสุด)
Vault นี้มีข้อมูลระดับ [สาธารณะ หรือ ภายใน]
ช่วยตอบเป็นข้อ
1. Plugin นี้ต้องใช้อินเทอร์เน็ต หรือส่งข้อมูลออกไปที่ไหนไหม ถ้าข้อมูลด้านล่างไม่ได้บอก ให้เขียนว่า "ไม่ระบุ"
2. งานที่ฉันอยากทำคือ [งาน] Core plugins ของ Obsidian ทำได้แทนไหม
3. ความเสี่ยงที่ควรรู้ 2 ข้อ
4. ข้อแนะนำ: ติดตั้ง / ไม่ติดตั้ง / ถาม IT ก่อน พร้อมเหตุผล 1 ประโยค
ห้ามเดาข้อมูลที่ไม่มีด้านล่าง

[วางข้อมูลจากหน้า Plugin]
```

#### Template 3: คัดแยกระดับข้อมูลจากรายชื่อโน้ต

ส่งเฉพาะชื่อโฟลเดอร์และชื่อโน้ต ไม่ส่งเนื้อหา

```prompt claude
นี่คือรายชื่อโฟลเดอร์และโน้ตใน Vault ของฉัน (ไม่มีเนื้อหา)
ใช้เกณฑ์นี้: สาธารณะ = ข้อมูลที่เผยแพร่แล้ว · ภายใน = เรื่องงานที่ไม่ลับ · ลับ = ข้อมูลลูกค้ารายคน ตัวเลขการเงินที่ยังไม่ประกาศ เรื่องบุคคล
ทำตาราง 3 คอลัมน์: ชื่อโน้ต | ระดับที่น่าจะเป็น | เหตุผลสั้นๆ
โน้ตที่ดูจากชื่ออย่างเดียวแล้วตัดสินไม่ได้ ให้เขียนว่า "ต้องเปิดดูเอง"
แล้วสรุปท้ายตารางว่าโน้ตไหนควรย้ายไป Vault งานลับ

[วางรายชื่อโฟลเดอร์และโน้ต]
```

---

### 💼 ทำไมเรื่องนี้สำคัญในงาน

โน้ตที่สะสมมาหลายเดือนคือความรู้ที่หาที่อื่นไม่ได้ เครื่องพังวันเดียวแล้วไม่มีไฟล์สำรอง ก็เท่ากับเสียงานหลายเดือน ส่วนข้อมูลลับที่รั่วไปกับ AI หรือ Plugin เพียงครั้งเดียว อาจกลายเป็นเรื่องใหญ่กว่างานทั้งหมดที่ทำมา

กติกา 1 หน้าทำให้เรื่องเหล่านี้ไม่ต้องพึ่งความจำ เขียนครั้งเดียว ทำตามทุกสัปดาห์ และเมื่อหัวหน้าหรือฝ่าย IT ถามว่า "ใช้ AI กับโน้ตงานยังไง ปลอดภัยไหม" เราตอบได้ทันทีพร้อมเอกสาร

---

### 🛠️ Workshop — "กติกา Vault 1 หน้า"

**โจทย์:** ทำให้ Vault ปลอดภัยครบทั้งกันหายและกันรั่ว แล้วเขียนกติกา 1 หน้าที่เปิดดูได้ทุกครั้งก่อนใช้ AI

**ขั้นตอน:**

1. **จดสถานะตอนนี้** จาก Quick Win: Vault อยู่ที่ไหน ซิงก์ด้วยอะไร เปิด Community plugins ไหม
2. **ดึงรายชื่อโน้ต** เปิด Command palette เลือก **Bases: Create new base** ตั้งชื่อ `รายชื่อโน้ต` ไม่ต้องใส่ Filter จะเห็นทุกไฟล์ใน Vault กดตัวเลขจำนวนแถว เลือก **Copy to clipboard**
3. **คัดแยกระดับข้อมูล** ใช้ Template 3 วางรายชื่อที่ก๊อปมา พิมพ์ชื่อโฟลเดอร์เพิ่มเอง แล้วเปิดดูเองทุกโน้ตที่ขึ้นว่า "ต้องเปิดดูเอง" เสร็จแล้วลบ Base `รายชื่อโน้ต` ได้
4. **ย้ายข้อมูลลับออก** ถ้ามี สร้าง Vault `งานลับ` ตามหัวข้อ 5 แล้วย้ายไฟล์ด้วยโปรแกรมจัดการไฟล์ของเครื่อง ลิงก์ใน MyVault ที่ชี้ไปโน้ตที่ย้ายออกจะกลายเป็นสีจาง ให้ลบลิงก์นั้น (ถ้า Vault นี้มีแต่ข้อมูลสมมติของคอร์ส ข้ามข้อนี้ได้)
5. **สำรองชั้น 2** zip Vault ใหม่ แล้วก๊อปไฟล์ zip ไปเก็บนอกเครื่อง
6. **ตั้งเตือนสำรองชั้น 1** เปิดโน้ต `Templates/Daily` ใต้หัวข้อ **3 เรื่องที่ต้องเสร็จวันนี้** เพิ่มบรรทัด `- วันศุกร์: เคลียร์ Inbox และ zip Vault` (เป็นข้อความธรรมดา ไม่ใช่ Task จะได้ไม่ค้างในรายการงาน)
7. **ตัดสินเรื่องมือถือ** เลือกวิธีซิงก์ 1 วิธีตามตาราง หรือเลือกไม่ซิงก์ ถ้าซิงก์ ให้ทดลองจดโน้ต 1 อันบนมือถือลง Inbox แล้วดูว่าขึ้นบนคอมพิวเตอร์
8. **ทบทวน Plugin** ถ้าเคยติดตั้ง Community plugin ใช้ Template 2 ตรวจทีละตัว ถ้าไม่เคย เขียนในกติกาว่า "ใช้ Core plugins เท่านั้น"
9. **เขียนกติกา** ใช้ Template 1 วางผลในโน้ตใหม่ `กติกา Vault` ในหัวข้อเรื่อง AI ใส่ลิงก์ `[[กติกา AI]]` แล้วย้ายโน้ตไปชั้นบนสุดของ Vault (คลิกขวา **Move file to...** แล้วเลือก `/`)
10. **ซ้อมกู้ 1 ครั้ง** แตกไฟล์ zip จากข้อ 5 ไว้นอก Vault เปิดไฟล์ `Market/ดีลเลอร์ ข.md` ที่อยู่ข้างในด้วย Notepad (Mac: TextEdit) ดูว่าเนื้อหาครบ แล้วจดวันที่ซ้อมลงหัวข้อ "ถ้าไฟล์หาย" ในกติกา

---

### ✅ Acceptance Criteria

| เกณฑ์ | ผ่าน ✅ | ไม่ผ่าน ❌ |
| --- | --- | --- |
| กติกา 1 หน้า | มีครบ 6 หัวข้อ ยาวไม่เกิน 1 หน้า ทำตามได้ทันที | เขียนกว้างๆ เช่น "ระวังข้อมูลลับ" โดยไม่บอกว่าทำอะไร |
| ระดับข้อมูล | บอกได้ว่าทุกโฟลเดอร์ใน MyVault อยู่ระดับไหน และไม่มีข้อมูลลับใน Vault ที่ AI เข้าถึง | ยังมีโน้ตที่ไม่แน่ใจว่าลับไหม ค้างอยู่ใน MyVault |
| สำรอง 2 ชั้น | มี zip ล่าสุดในเครื่อง 1 ชุด และนอกเครื่อง 1 ชุด ซ้อมเปิดแล้ว | มีแต่การซิงก์ หรือไม่เคยลองเปิดไฟล์สำรอง |
| ซิงก์ | ใช้วิธีเดียว (หรือไม่ซิงก์) และเขียนไว้ในกติกา | Vault ซิงก์ด้วย 2 บริการพร้อมกัน |
| Plugin | มีรายชื่อพร้อมเหตุผล หรือเขียนว่าใช้ Core plugins เท่านั้น | ติดตั้ง Plugin โดยไม่รู้ว่าทำอะไรได้บ้าง |

---

### 🚨 Common Errors

| ปัญหาที่เจอบ่อย | สาเหตุ | วิธีแก้ทันที |
| --- | --- | --- |
| มีโน้ตชื่อซ้ำ หรือเนื้อหาในโน้ตเพี้ยน หลังเปิดซิงก์ | ซิงก์ Vault เดียวกันด้วยหลายบริการพร้อมกัน | เลือกวิธีซิงก์เดียว ปิดอีกวิธี แล้วรวมเนื้อหาจากไฟล์ซ้ำเอง (กู้จาก zip ถ้าเพี้ยนมาก) |
| Obsidian บอกว่าไฟล์หาย ทั้งที่ยังอยู่ใน OneDrive | OneDrive ย้ายไฟล์ไปเก็บบนคลาวด์อย่างเดียว เพื่อประหยัดพื้นที่ | คลิกขวาโฟลเดอร์ Vault เลือก **Always keep on this device** |
| iPhone ไม่เห็น Vault หรือซิงก์ผ่าน iCloud ไม่ขึ้น | Vault ไม่ได้อยู่ในโฟลเดอร์ Obsidian ของ iCloud Drive | ย้าย Vault ไปไว้ใน iCloud Drive → Obsidian |
| ติดตั้ง Plugin แล้วแอปช้าหรือทำงานแปลก | Plugin มีปัญหา หรือชนกับตัวอื่น | ปิด Plugin ทีละตัวด้วยสวิตช์เพื่อหาตัวต้นเหตุ หรือเปิด Restricted mode ชั่วคราว |
| ลืมรหัสเข้ารหัสของ Obsidian Sync | End-to-end encryption กู้รหัสให้ไม่ได้ | ไฟล์ในเครื่องยังอยู่ zip Vault ในเครื่องหลักก่อน แล้วตั้ง Sync ใหม่ตามคู่มือ Obsidian และเก็บรหัสใหม่ในโปรแกรมเก็บรหัสผ่าน |
| ย้ายโน้ตไป Vault งานลับแล้ว ลิงก์ใน MyVault เป็นสีจาง | ลิงก์ข้าม Vault ไม่ได้ | ลบลิงก์ หรือเปลี่ยนเป็นข้อความธรรมดา |

---

### 📖 Further Reading

- [Plugin security](https://help.obsidian.md/plugin-security) — Restricted mode และสิ่งที่ Plugin ทำได้
- [Community plugins](https://help.obsidian.md/community-plugins) — ติดตั้ง อัปเดต และถอน Plugin
- [Back up your Obsidian files](https://help.obsidian.md/backup) — วิธีสำรองแบบต่างๆ
- [Sync your notes across devices](https://help.obsidian.md/sync-notes) — วิธีซิงก์แต่ละแบบ และข้อควรระวัง
- [Obsidian Sync security and privacy](https://help.obsidian.md/sync/security) — การเข้ารหัสแบบ End-to-end
- [Mobile app](https://help.obsidian.md/mobile) — ใช้ Obsidian บนมือถือ
- [Use Claude Cowork safely](https://support.claude.com/en/articles/13364135-use-claude-cowork-safely) — ข้อแนะนำของ Anthropic เรื่องไฟล์ในเครื่องและข้อมูลอ่อนไหว

---

### 🔎 อยากรู้เพิ่ม (ข้ามได้)

- **สำรองอัตโนมัติด้วย Plugin** คู่มือของ Obsidian พูดถึง Community plugin 2 ตัวที่คนใช้สำรอง Vault กันมาก คือ Local Backup (ก๊อปสำเนา Vault ลงโฟลเดอร์ที่เลือกให้เอง) และ Obsidian Git (เก็บทุกเวอร์ชันของไฟล์ไว้ใน Git ซึ่งมักอยู่บนเซิร์ฟเวอร์ภายนอก) ใช้หลักตรวจ 4 ข้อในหัวข้อ 1 ก่อนติดตั้ง
- **ประวัติไฟล์ของ Obsidian Sync** ย้อนดูเวอร์ชันเก่าได้ ระยะเวลาขึ้นกับแพ็กเกจ แต่คู่มือของ Obsidian ย้ำว่าบริการซิงก์ไม่ได้ออกแบบมาเพื่อสำรองข้อมูล
- **Plugin ไม่อัปเดตเอง** Obsidian ตั้งไว้แบบนี้เพื่อความปลอดภัย ต้องกด **Check for updates** ในหน้า Community plugins เอง นอกจากนี้ Obsidian ตรวจรายชื่อ Plugin เวอร์ชันที่มีปัญหาเป็นระยะ และปิดเวอร์ชันนั้นให้จากระยะไกล
- **Obsidian ทำงานได้โดยไม่ต่ออินเทอร์เน็ต** จะเชื่อมต่อเฉพาะตอนใช้บริการที่ต้องใช้ เช่น Sync, Publish, ตรวจอัปเดต และ Plugin ที่เปิดไว้
- **ใช้ในบริษัทได้ฟรี** Commercial license ของ Obsidian เป็นแบบสมัครใจ ไม่บังคับซื้อสำหรับใช้ในงาน (obsidian.md/pricing ตรวจเมื่อ ธ.ค. 2026)

**หน้าตั้งค่า Community plugins**

<!-- fig:w11-plugins -->
<div class="fig-row fig-row--2"><figure class="fig"><svg viewBox="0 0 360 196" role="img" aria-label="Restricted mode เปิดอยู่" xmlns="http://www.w3.org/2000/svg"><title>Restricted mode เปิดอยู่</title><rect x="0.5" y="0.5" width="359.0" height="195.0" rx="8" fill="#FFFFFF" stroke="#D5D9DF" stroke-width="1"/><rect x="1.0" y="1.0" width="128.0" height="194.0" rx="8" fill="#F5F6F8"/><line x1="128.0" y1="1.0" x2="128.0" y2="195.0" stroke="#D5D9DF" stroke-width="1"/><text x="12.0" y="24.0" font-size="10.5" fill="#A3AAB4" font-weight="700" text-anchor="start">Options</text><text x="14.0" y="45.0" font-size="11.5" fill="#5F6773" font-weight="400" text-anchor="start">General</text><text x="14.0" y="66.0" font-size="11.5" fill="#5F6773" font-weight="400" text-anchor="start">Editor</text><text x="14.0" y="87.0" font-size="11.5" fill="#5F6773" font-weight="400" text-anchor="start">Files and links</text><text x="14.0" y="108.0" font-size="11.5" fill="#5F6773" font-weight="400" text-anchor="start">Appearance</text><text x="14.0" y="129.0" font-size="11.5" fill="#5F6773" font-weight="400" text-anchor="start">Hotkeys</text><text x="14.0" y="150.0" font-size="11.5" fill="#5F6773" font-weight="400" text-anchor="start">Core plugins</text><rect x="6.0" y="158.0" width="116.0" height="19.0" rx="4" fill="#E9ECF0"/><text x="14.0" y="171.0" font-size="11.5" fill="#1B1F24" font-weight="600" text-anchor="start">Community plugins</text><text x="142.0" y="30.0" font-size="13.5" fill="#1B1F24" font-weight="700" text-anchor="start">Community plugins</text><line x1="142.0" y1="40.0" x2="348.0" y2="40.0" stroke="#E9ECF0" stroke-width="1"/><rect x="142.0" y="56.0" width="196.0" height="6.0" rx="3" fill="#E9ECF0"/><rect x="142.0" y="69.0" width="180.0" height="6.0" rx="3" fill="#E9ECF0"/><rect x="142.0" y="82.0" width="120.0" height="6.0" rx="3" fill="#E9ECF0"/><rect x="142.0" y="106.0" width="196.0" height="30.0" rx="6" fill="#7C3AED"/><text x="240.0" y="125.0" font-size="11.5" fill="#FFFFFF" font-weight="700" text-anchor="middle">Turn on community plugins</text></svg><figcaption><b>Restricted mode เปิดอยู่</b><span>ยังไม่รันโค้ดจากคนนอก กดปุ่มนี้เมื่อจะติดตั้ง</span></figcaption></figure><figure class="fig"><svg viewBox="0 0 360 196" role="img" aria-label="Plugin ที่ติดตั้งแล้ว" xmlns="http://www.w3.org/2000/svg"><title>Plugin ที่ติดตั้งแล้ว</title><rect x="0.5" y="0.5" width="359.0" height="195.0" rx="8" fill="#FFFFFF" stroke="#D5D9DF" stroke-width="1"/><text x="16.0" y="30.0" font-size="13.5" fill="#1B1F24" font-weight="700" text-anchor="start">Installed plugins</text><line x1="16.0" y1="40.0" x2="344.0" y2="40.0" stroke="#E9ECF0" stroke-width="1"/><text x="16.0" y="70.0" font-size="12.5" fill="#5F6773" font-weight="600" text-anchor="start">Example plugin</text><rect x="16.0" y="79.0" width="120.0" height="6.0" rx="3" fill="#E9ECF0"/><circle cx="196" cy="66" r="4" fill="none" stroke="#C9CED6" stroke-width="1.5"/><line x1="200.0" y1="66.0" x2="202.5" y2="66.0" stroke="#C9CED6" stroke-width="1.8"/><line x1="198.8" y1="68.8" x2="200.6" y2="70.6" stroke="#C9CED6" stroke-width="1.8"/><line x1="196.0" y1="70.0" x2="196.0" y2="72.5" stroke="#C9CED6" stroke-width="1.8"/><line x1="193.2" y1="68.8" x2="191.4" y2="70.6" stroke="#C9CED6" stroke-width="1.8"/><line x1="192.0" y1="66.0" x2="189.5" y2="66.0" stroke="#C9CED6" stroke-width="1.8"/><line x1="193.2" y1="63.2" x2="191.4" y2="61.4" stroke="#C9CED6" stroke-width="1.8"/><line x1="196.0" y1="62.0" x2="196.0" y2="59.5" stroke="#C9CED6" stroke-width="1.8"/><line x1="198.8" y1="63.2" x2="200.6" y2="61.4" stroke="#C9CED6" stroke-width="1.8"/><circle cx="196" cy="66" r="1.4" fill="#C9CED6"/><circle cx="222" cy="66" r="6" fill="none" stroke="#C9CED6" stroke-width="1.4"/><line x1="219.0" y1="66.0" x2="225.0" y2="66.0" stroke="#C9CED6" stroke-width="1.4"/><line x1="222.0" y1="63.0" x2="222.0" y2="69.0" stroke="#C9CED6" stroke-width="1.4"/><path d="M243 62h10M246 62v-2h4v2M244 62l1 10h6l1-10" fill="none" stroke="#C9CED6" stroke-width="1.4" stroke-linejoin="round"/><rect x="300.0" y="48.0" width="44.0" height="30.0" rx="6" fill="#F1EBFF" stroke="#7C3AED" stroke-width="1.4"/><rect x="309.0" y="63.0" width="26.0" height="14.0" rx="7" fill="#7C3AED" stroke="#7C3AED" stroke-width="1"/><circle cx="328" cy="70" r="5" fill="#FFFFFF"/><text x="16.0" y="122.0" font-size="12.5" fill="#A3AAB4" font-weight="600" text-anchor="start">Another plugin</text><rect x="16.0" y="131.0" width="120.0" height="6.0" rx="3" fill="#E9ECF0"/><circle cx="196" cy="118" r="4" fill="none" stroke="#C9CED6" stroke-width="1.5"/><line x1="200.0" y1="118.0" x2="202.5" y2="118.0" stroke="#C9CED6" stroke-width="1.8"/><line x1="198.8" y1="120.8" x2="200.6" y2="122.6" stroke="#C9CED6" stroke-width="1.8"/><line x1="196.0" y1="122.0" x2="196.0" y2="124.5" stroke="#C9CED6" stroke-width="1.8"/><line x1="193.2" y1="120.8" x2="191.4" y2="122.6" stroke="#C9CED6" stroke-width="1.8"/><line x1="192.0" y1="118.0" x2="189.5" y2="118.0" stroke="#C9CED6" stroke-width="1.8"/><line x1="193.2" y1="115.2" x2="191.4" y2="113.4" stroke="#C9CED6" stroke-width="1.8"/><line x1="196.0" y1="114.0" x2="196.0" y2="111.5" stroke="#C9CED6" stroke-width="1.8"/><line x1="198.8" y1="115.2" x2="200.6" y2="113.4" stroke="#C9CED6" stroke-width="1.8"/><circle cx="196" cy="118" r="1.4" fill="#C9CED6"/><circle cx="222" cy="118" r="6" fill="none" stroke="#C9CED6" stroke-width="1.4"/><line x1="219.0" y1="118.0" x2="225.0" y2="118.0" stroke="#C9CED6" stroke-width="1.4"/><line x1="222.0" y1="115.0" x2="222.0" y2="121.0" stroke="#C9CED6" stroke-width="1.4"/><path d="M243 114h10M246 114v-2h4v2M244 114l1 10h6l1-10" fill="none" stroke="#C9CED6" stroke-width="1.4" stroke-linejoin="round"/><rect x="309.0" y="115.0" width="26.0" height="14.0" rx="7" fill="#FFFFFF" stroke="#C9CED6" stroke-width="1"/><circle cx="316" cy="122" r="5" fill="#C9CED6"/><line x1="16.0" y1="146.0" x2="344.0" y2="146.0" stroke="#E9ECF0" stroke-width="1"/><text x="16.0" y="170.0" font-size="11.5" fill="#7C3AED" font-weight="700" text-anchor="start">สวิตช์: เปิดหรือปิด</text><text x="166.0" y="170.0" font-size="11.5" fill="#A3AAB4" font-weight="400" text-anchor="start">ถังขยะ: ถอนออก</text></svg><figcaption><b>ปิด Plugin ด้วยสวิตช์</b><span>Plugin ยังอยู่แต่ไม่ทำงาน ถ้าจะถอนออก กดไอคอนถังขยะ</span></figcaption></figure></div>
<!-- /fig -->

**วิธีติดตั้ง Community plugin**

1. **Settings** → **Community plugins** → **Turn on community plugins**
2. กด **Browse** พิมพ์ชื่อ Plugin ในช่องค้นหา แล้วคลิกเลือก
3. กด **Install** แล้วกด **Enable**

**Sync เทียบกับ Backup**

| | Sync | Backup |
| --- | --- | --- |
| ทำอะไร | ทำให้ไฟล์ทุกเครื่องเหมือนกัน | ก๊อปสำเนาทางเดียวไปเก็บอีกที่ |
| ลบผิดที่เครื่องหนึ่ง | หายทุกเครื่อง | สำเนายังอยู่ |
| ใช้เพื่อ | เปิด Vault เดียวกันได้หลายเครื่อง | กู้คืนเมื่อพังหรือหาย |

**สำรองไฟล์: ข้อควรรู้เพิ่ม**

- **ใช้หลายเครื่อง** เลือกเครื่องหลัก 1 เครื่องเป็นเครื่องที่ทำ Backup
- **ไดรฟ์ที่มีข้อมูลงาน** เก็บไว้ในที่ปลอดภัย เพราะหายหรือถูกหยิบไปได้

**หน้าจอบนมือถือ**

หน้าจอบนมือถือต่างจากคอมพิวเตอร์ 2 จุด

1. **ไม่มี Ribbon** ปุ่มที่เคยอยู่บน Ribbon ย้ายไปอยู่ในปุ่ม **Open menu** ซึ่งเป็นปุ่มสุดท้ายของแถบด้านล่าง
2. **ดึงหน้าจอลงจากด้านบน** จะเปิด Command palette เหมือนกด Ctrl+P บนคอมพิวเตอร์

<!-- fig:w11-mobile -->
<div class="fig-row fig-row--2"><figure class="fig"><svg viewBox="0 0 360 236" role="img" aria-label="แถบด้านล่างบนมือถือ" xmlns="http://www.w3.org/2000/svg"><title>แถบด้านล่างบนมือถือ</title><rect x="0.5" y="0.5" width="359.0" height="235.0" rx="8" fill="#FFFFFF" stroke="#D5D9DF" stroke-width="1"/><rect x="22.0" y="10.0" width="136.0" height="216.0" rx="18" fill="#FFFFFF" stroke="#5F6773" stroke-width="1.4"/><rect x="72.0" y="17.0" width="36.0" height="5.0" rx="3" fill="#C9CED6"/><text x="36.0" y="50.0" font-size="12.5" fill="#5F6773" font-weight="700" text-anchor="start">ดีลเลอร์ ข</text><rect x="36.0" y="66.0" width="100.0" height="6.0" rx="3" fill="#E9ECF0"/><rect x="36.0" y="80.0" width="86.0" height="6.0" rx="3" fill="#E9ECF0"/><rect x="36.0" y="94.0" width="104.0" height="6.0" rx="3" fill="#E9ECF0"/><rect x="36.0" y="108.0" width="70.0" height="6.0" rx="3" fill="#E9ECF0"/><rect x="36.0" y="122.0" width="92.0" height="6.0" rx="3" fill="#E9ECF0"/><line x1="23.0" y1="190.0" x2="157.0" y2="190.0" stroke="#D5D9DF" stroke-width="1"/><path d="M41 203l-5 5 5 5" fill="none" stroke="#C9CED6" stroke-width="1.6"/><path d="M61 203l5 5-5 5" fill="none" stroke="#C9CED6" stroke-width="1.6"/><circle cx="90" cy="208" r="6" fill="none" stroke="#C9CED6" stroke-width="1.4"/><line x1="87.0" y1="208.0" x2="93.0" y2="208.0" stroke="#C9CED6" stroke-width="1.4"/><line x1="90.0" y1="205.0" x2="90.0" y2="211.0" stroke="#C9CED6" stroke-width="1.4"/><rect x="110.0" y="202.0" width="12.0" height="12.0" rx="2" fill="none" stroke="#C9CED6" stroke-width="1.4"/><text x="116.0" y="212.0" font-size="9" fill="#A3AAB4" font-weight="700" text-anchor="middle">2</text><rect x="132.0" y="198.0" width="20.0" height="20.0" rx="5" fill="#F1EBFF" stroke="#7C3AED" stroke-width="1.4"/><line x1="137.0" y1="204.0" x2="147.0" y2="204.0" stroke="#7C3AED" stroke-width="1.6"/><line x1="137.0" y1="208.0" x2="147.0" y2="208.0" stroke="#7C3AED" stroke-width="1.6"/><line x1="137.0" y1="212.0" x2="147.0" y2="212.0" stroke="#7C3AED" stroke-width="1.6"/><line x1="154.0" y1="208.0" x2="186.0" y2="208.0" stroke="#7C3AED" stroke-width="1.2" stroke-dasharray="3 3"/><text x="192.0" y="202.0" font-size="12.5" fill="#7C3AED" font-weight="700" text-anchor="start">Open menu</text><text x="192.0" y="220.0" font-size="11.5" fill="#5F6773" font-weight="400" text-anchor="start">ปุ่มที่เคยอยู่บน Ribbon</text></svg><figcaption><b>ปุ่ม Open menu แทน Ribbon</b><span>ปุ่มสุดท้ายของแถบด้านล่าง กดแล้วเห็นคำสั่งที่เคยอยู่บน Ribbon</span></figcaption></figure><figure class="fig"><svg viewBox="0 0 360 236" role="img" aria-label="ดึงลงเปิด Command palette" xmlns="http://www.w3.org/2000/svg"><title>ดึงลงเปิด Command palette</title><rect x="0.5" y="0.5" width="359.0" height="235.0" rx="8" fill="#FFFFFF" stroke="#D5D9DF" stroke-width="1"/><rect x="22.0" y="10.0" width="136.0" height="216.0" rx="18" fill="#FFFFFF" stroke="#5F6773" stroke-width="1.4"/><rect x="72.0" y="17.0" width="36.0" height="5.0" rx="3" fill="#C9CED6"/><text x="36.0" y="142.0" font-size="12.5" fill="#5F6773" font-weight="700" text-anchor="start">ดีลเลอร์ ข</text><rect x="36.0" y="158.0" width="100.0" height="6.0" rx="3" fill="#E9ECF0"/><rect x="36.0" y="172.0" width="86.0" height="6.0" rx="3" fill="#E9ECF0"/><rect x="36.0" y="186.0" width="104.0" height="6.0" rx="3" fill="#E9ECF0"/><rect x="30.0" y="32.0" width="120.0" height="96.0" rx="8" fill="#F1EBFF" stroke="#7C3AED" stroke-width="1.4"/><rect x="38.0" y="40.0" width="104.0" height="20.0" rx="5" fill="#FFFFFF" stroke="#C4B0F7" stroke-width="1"/><rect x="40.0" y="74.0" width="88.0" height="6.0" rx="3" fill="#C4B0F7"/><rect x="40.0" y="90.0" width="72.0" height="6.0" rx="3" fill="#C4B0F7"/><rect x="40.0" y="106.0" width="96.0" height="6.0" rx="3" fill="#C4B0F7"/><line x1="176.0" y1="26.0" x2="176.0" y2="84.0" stroke="#7C3AED" stroke-width="1.8"/><path d="M176.0 84.0L172.5 76.8L179.5 76.8z" fill="#7C3AED"/><text x="192.0" y="48.0" font-size="12.5" fill="#7C3AED" font-weight="700" text-anchor="start">Command palette</text><text x="192.0" y="66.0" font-size="11.5" fill="#5F6773" font-weight="400" text-anchor="start">ดึงลงจากด้านบน</text></svg><figcaption><b>ดึงลงเพื่อเปิด Command palette</b><span>แล้วพิมพ์ชื่อคำสั่งได้เหมือนบนคอมพิวเตอร์</span></figcaption></figure></div>
<!-- /fig -->

**ตัวอย่างกติกา Vault 1 หน้า**

ตัวอย่างกติกาของผู้เรียนคนหนึ่ง

```
# กติกา Vault

## 1. เก็บอะไร
- เก็บข้อมูลระดับสาธารณะและภายในเท่านั้น
- ข้อมูลลับเก็บใน Vault งานลับ ห้ามคัดลอกมาที่นี่
- ไม่เก็บรหัสผ่าน

## 2. AI
- Cowork เชื่อมเฉพาะโฟลเดอร์ MyVault ใช้บัญชีที่บริษัทอนุญาต
- ทำตาม [[กติกา AI]] ทุกครั้ง

## 3. Plugin
- ใช้ Core plugins เท่านั้น

## 4. สำรองไฟล์
- ชั้น 1: zip ทุกวันศุกร์ เก็บใน Documents 3 ชุดล่าสุด
- ชั้น 2: ก๊อปไป Hard disk ภายนอก ทุกสิ้นเดือน

## 5. ซิงก์
- Obsidian Sync กับคอมพิวเตอร์และมือถือ ไม่ใช้บริการอื่นซ้อน

## 6. ถ้าไฟล์หาย
- ไฟล์เดียว ไม่เกิน 7 วัน: File recovery
- ไฟล์เยอะ หรือนานกว่านั้น: แตก zip ล่าสุด ก๊อปไฟล์ที่หายกลับมา
- ซ้อมกู้ล่าสุด: 2026-12-21 กู้สำเร็จ
```
