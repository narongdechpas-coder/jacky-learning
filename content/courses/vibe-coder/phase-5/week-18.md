---
title: "Make.com / n8n + Webhook — ต่อหลาย Service ไม่ต้องโค้ด"
hours: 3
---

## 📅 สัปดาห์ที่ 18 — Make.com / n8n + Webhook — ต่อหลาย Service ไม่ต้องโค้ด

### ⏱️ เวลาโดยประมาณ

ศึกษา 1 ชม. + Workshop 2 ชม. = รวม 3 ชม.

---

### ⚡ Quick Win (ทดสอบก่อนเริ่ม 5 นาที)

เปิด Browser ไปที่ [make.com](https://make.com) → Sign Up ฟรี

**ถ้าเห็น Dashboard และสร้าง Scenario ได้ = พร้อมแล้ว ✅**

---

### 😊 Jacky ขออธิบายเพิ่มเติมว่า

<figure class="scene-fig"><img src="/courses/vibe-coder/images/vc-18.webp" alt="สายพานเชื่อมแอปต่างๆ"><figcaption><b>สายพานเชื่อมแอปต่างๆ</b><span>ต่อกันได้โดยไม่ต้องเขียนโค้ด</span></figcaption></figure>

**Make.com คืออะไร?**

ลองนึกถึงโรงงานที่มี "สายพาน" เชื่อมเครื่องจักรต่างๆ เข้าด้วยกัน Make.com คือ "ระบบสายพาน" ที่เชื่อม App ต่างๆ เช่น Gmail, Google Sheets, Slack, Notion, Facebook เข้าด้วยกัน โดยไม่ต้องเขียนโค้ดเลย แค่ลากและวาง

```
ตัวอย่าง Scenario ที่สร้างได้ใน 5 นาที:
"เมื่อมีอีเมลใหม่ที่มีคำว่า 'Invoice' ในหัวข้อ
→ บันทึกลง Google Sheet
→ ส่ง Notification ไป Slack
→ สร้าง Task ใน Notion"
```

**Webhook คืออะไร?**

Webhook เหมือน "กริ่งประตูบ้าน" — เมื่อมีคนกดกริ่ง (ส่ง HTTP Request) บ้านจะรู้ทันที และทำงานบางอย่างตามที่กำหนด ต่างจาก API ที่เราต้องไป "เดินไปเปิดประตูดูเอง" (Polling) ทุกครั้ง

| วิธี | ทำงานอย่างไร |
| --- | --- |
| Polling (เก่า) | เราถาม Server ทุก 1 นาทีว่า "มีอะไรใหม่ไหม?" |
| Webhook (ใหม่) | Server แจ้งเราทันทีเมื่อมีเหตุการณ์ใหม่ |

<!-- fig:w18-poll -->
<div class="fig-row fig-row--2"><figure class="fig"><svg viewBox="0 0 240 200" role="img" aria-label="Webhook poll" xmlns="http://www.w3.org/2000/svg"><title>Webhook poll</title><defs><marker id="vc9on" viewBox="0 0 10 10" refX="9" refY="5" markerUnits="userSpaceOnUse" markerWidth="9" markerHeight="9" orient="auto-start-reverse"><path d="M0 0L10 5L0 10z" fill="#2F6BFF"/></marker><marker id="vc9off" viewBox="0 0 10 10" refX="9" refY="5" markerUnits="userSpaceOnUse" markerWidth="9" markerHeight="9" orient="auto-start-reverse"><path d="M0 0L10 5L0 10z" fill="#C9CED6"/></marker></defs><rect x="0.0" y="0.0" width="240.0" height="200.0" rx="10" fill="#F3F4F6"/><rect x="14.0" y="20.0" width="72.0" height="40.0" rx="6" fill="#FFFFFF" stroke="#C9CED6" stroke-width="1.2"/><text x="50.0" y="44.3" font-size="12" fill="#1B1F24" font-weight="600" text-anchor="middle">แอปเรา</text><rect x="154.0" y="20.0" width="72.0" height="40.0" rx="6" fill="#FFFFFF" stroke="#C9CED6" stroke-width="1.2"/><text x="190.0" y="38.0" font-size="12" fill="#1B1F24" font-weight="600" text-anchor="middle">Server</text><text x="190.0" y="52.0" font-size="11" fill="#5F6773" font-weight="400" text-anchor="middle">ที่มีข้อมูล</text><line x1="50.0" y1="60.0" x2="50.0" y2="192.0" stroke="#C9CED6" stroke-width="1.4"/><line x1="190.0" y1="60.0" x2="190.0" y2="192.0" stroke="#C9CED6" stroke-width="1.4"/><line x1="50.0" y1="84.0" x2="188.0" y2="84.0" stroke="#2F6BFF" stroke-width="2.2" marker-end="url(#vc9on)"/><line x1="190.0" y1="96.0" x2="52.0" y2="96.0" stroke="#C9CED6" stroke-width="1.4" stroke-dasharray="3 3" marker-end="url(#vc9off)"/><line x1="50.0" y1="120.0" x2="188.0" y2="120.0" stroke="#2F6BFF" stroke-width="2.2" marker-end="url(#vc9on)"/><line x1="190.0" y1="132.0" x2="52.0" y2="132.0" stroke="#C9CED6" stroke-width="1.4" stroke-dasharray="3 3" marker-end="url(#vc9off)"/><line x1="50.0" y1="156.0" x2="188.0" y2="156.0" stroke="#2F6BFF" stroke-width="2.2" marker-end="url(#vc9on)"/><line x1="190.0" y1="168.0" x2="52.0" y2="168.0" stroke="#C9CED6" stroke-width="1.4" stroke-dasharray="3 3" marker-end="url(#vc9off)"/><text x="120.0" y="78.0" font-size="11" fill="#2F6BFF" font-weight="600" text-anchor="middle">มีอะไรใหม่ไหม?</text><text x="120.0" y="186.0" font-size="11" fill="#5F6773" font-weight="400" text-anchor="middle">ยังไม่มี</text></svg><figcaption><b>Polling</b><span>แอปถาม Server ทุก 1 นาที ส่วนใหญ่ได้คำตอบว่ายังไม่มี</span></figcaption></figure><figure class="fig"><svg viewBox="0 0 240 200" role="img" aria-label="Webhook hook" xmlns="http://www.w3.org/2000/svg"><title>Webhook hook</title><defs><marker id="vc10on" viewBox="0 0 10 10" refX="9" refY="5" markerUnits="userSpaceOnUse" markerWidth="9" markerHeight="9" orient="auto-start-reverse"><path d="M0 0L10 5L0 10z" fill="#2F6BFF"/></marker><marker id="vc10off" viewBox="0 0 10 10" refX="9" refY="5" markerUnits="userSpaceOnUse" markerWidth="9" markerHeight="9" orient="auto-start-reverse"><path d="M0 0L10 5L0 10z" fill="#C9CED6"/></marker></defs><rect x="0.0" y="0.0" width="240.0" height="200.0" rx="10" fill="#F3F4F6"/><rect x="14.0" y="20.0" width="72.0" height="40.0" rx="6" fill="#FFFFFF" stroke="#C9CED6" stroke-width="1.2"/><text x="50.0" y="44.3" font-size="12" fill="#1B1F24" font-weight="600" text-anchor="middle">แอปเรา</text><rect x="154.0" y="20.0" width="72.0" height="40.0" rx="6" fill="#FFFFFF" stroke="#C9CED6" stroke-width="1.2"/><text x="190.0" y="38.0" font-size="12" fill="#1B1F24" font-weight="600" text-anchor="middle">Server</text><text x="190.0" y="52.0" font-size="11" fill="#5F6773" font-weight="400" text-anchor="middle">ที่มีข้อมูล</text><line x1="50.0" y1="60.0" x2="50.0" y2="192.0" stroke="#C9CED6" stroke-width="1.4"/><line x1="190.0" y1="60.0" x2="190.0" y2="192.0" stroke="#C9CED6" stroke-width="1.4"/><rect x="160.0" y="92.0" width="60.0" height="22.0" rx="11" fill="#FFFFFF" stroke="#C9CED6" stroke-width="1.2"/><text x="190.0" y="107.0" font-size="11" fill="#5F6773" font-weight="400" text-anchor="middle">มีออเดอร์</text><line x1="190.0" y1="128.0" x2="52.0" y2="128.0" stroke="#2F6BFF" stroke-width="2.2" marker-end="url(#vc10on)"/><text x="120.0" y="122.0" font-size="11.5" fill="#2F6BFF" font-weight="700" text-anchor="middle">แจ้งทันที</text><text x="120.0" y="160.0" font-size="11" fill="#5F6773" font-weight="400" text-anchor="middle">ไม่ต้องถามซ้ำ</text></svg><figcaption><b>Webhook</b><span>Server ส่งข้อมูลมาเองครั้งเดียว ตอนที่มีเหตุการณ์ใหม่</span></figcaption></figure></div>
<!-- /fig -->

---

### 🔀 Make.com vs Zapier vs n8n — เลือกอะไร?

| เครื่องมือ | Free Tier | เหมาะกับ |
| --- | --- | --- |
| **Make.com** | 1,000 Operations/เดือน | Workflow ซับซ้อน หลาย Service |
| **Zapier** | 100 Tasks/เดือน | Workflow ง่าย 2 Step |
| **n8n** | Cloud 250 Executions/เดือน (Self-host ฟรีไม่จำกัด) | Developer ที่อยาก Control เต็มที่ |

- **Make.com** ✅ Visual Interface สวยมาก รองรับ 1,000+ Apps ทำ Conditional Logic ซับซ้อนได้ ❌ Paid Plan แพง ($9–$29/เดือน)
- **Zapier** ✅ ง่ายที่สุด มี Template เยอะ ❌ Free Tier น้อยมาก
- **n8n** ✅ Open Source มี Code Node เขียน JavaScript ได้ ❌ Self-host ต้องมี Server

**สรุป:** มือใหม่หรือ Workflow ง่ายใช้ Zapier · Workflow ซับซ้อนหลาย App ใช้ Make.com · ต้องการฟรีไม่จำกัดและมีพื้นฐาน Dev ใช้ n8n

---

### 🔗 Webhook — รับและส่งข้อมูล

**ส่ง Webhook จาก App ของเรา:**

```code JavaScript
// เมื่อเกิด Event สำคัญใน App → ส่งไปที่ Webhook URL
const notifyWebhook = async (event, data) => {
  const webhookUrl = import.meta.env.VITE_WEBHOOK_URL
  // เช่น https://hook.eu2.make.com/abc123xyz

  await fetch(webhookUrl, {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify({
      event,          // เช่น "new_order", "user_registered"
      data,           // ข้อมูลที่เกี่ยวข้อง
      timestamp: new Date().toISOString()
    })
  })
}

// ใช้งาน:
await notifyWebhook('new_order', {
  orderId: '001',
  customer: 'สมชาย',
  total: 1500
})
// → Make.com รับข้อมูลนี้ แล้วทำ Action ต่อๆ ไป
```

<!-- fig:w18-flow -->
<div class="fig-row fig-row--1"><figure class="fig"><svg viewBox="0 0 360 170" role="img" aria-label="Webhook flow" xmlns="http://www.w3.org/2000/svg"><title>Webhook flow</title><defs><marker id="vc11on" viewBox="0 0 10 10" refX="9" refY="5" markerUnits="userSpaceOnUse" markerWidth="9" markerHeight="9" orient="auto-start-reverse"><path d="M0 0L10 5L0 10z" fill="#2F6BFF"/></marker><marker id="vc11off" viewBox="0 0 10 10" refX="9" refY="5" markerUnits="userSpaceOnUse" markerWidth="9" markerHeight="9" orient="auto-start-reverse"><path d="M0 0L10 5L0 10z" fill="#C9CED6"/></marker></defs><rect x="0.0" y="0.0" width="360.0" height="170.0" rx="10" fill="#F3F4F6"/><rect x="12.0" y="65.0" width="76.0" height="40.0" rx="6" fill="#FFFFFF" stroke="#C9CED6" stroke-width="1.2"/><text x="50.0" y="83.0" font-size="12" fill="#1B1F24" font-weight="600" text-anchor="middle">แอปเรา</text><text x="50.0" y="97.0" font-size="11" fill="#5F6773" font-weight="400" text-anchor="middle">มีออเดอร์</text><rect x="128.0" y="60.0" width="92.0" height="50.0" rx="6" fill="#E6EEFF" stroke="#2F6BFF" stroke-width="2"/><text x="174.0" y="83.0" font-size="12" fill="#2F6BFF" font-weight="700" text-anchor="middle">Webhook URL</text><text x="174.0" y="97.0" font-size="11" fill="#2F6BFF" font-weight="400" text-anchor="middle">Scenario</text><rect x="258.0" y="16.0" width="90.0" height="40.0" rx="6" fill="#FFFFFF" stroke="#C9CED6" stroke-width="1.2"/><text x="303.0" y="40.1" font-size="11.5" fill="#1B1F24" font-weight="600" text-anchor="middle">บันทึกลงชีต</text><path d="M220.0 85.0 L233.0 85.0 Q239.0 85.0 239.0 79.0 L239.0 42.0 Q239.0 36.0 245.0 36.0 L258.0 36.0" fill="none" stroke="#C9CED6" stroke-width="1.4" stroke-linejoin="round" marker-end="url(#vc11off)"/><rect x="258.0" y="65.0" width="90.0" height="40.0" rx="6" fill="#FFFFFF" stroke="#C9CED6" stroke-width="1.2"/><text x="303.0" y="89.1" font-size="11.5" fill="#1B1F24" font-weight="600" text-anchor="middle">แจ้งเตือนแชท</text><path d="M220.0 85.0 L239.0 85.0 Q239.0 85.0 239.0 85.0 L239.0 85.0 Q239.0 85.0 239.0 85.0 L258.0 85.0" fill="none" stroke="#C9CED6" stroke-width="1.4" stroke-linejoin="round" marker-end="url(#vc11off)"/><rect x="258.0" y="114.0" width="90.0" height="40.0" rx="6" fill="#FFFFFF" stroke="#C9CED6" stroke-width="1.2"/><text x="303.0" y="138.1" font-size="11.5" fill="#1B1F24" font-weight="600" text-anchor="middle">ส่งอีเมล</text><path d="M220.0 85.0 L233.0 85.0 Q239.0 85.0 239.0 91.0 L239.0 128.0 Q239.0 134.0 245.0 134.0 L258.0 134.0" fill="none" stroke="#C9CED6" stroke-width="1.4" stroke-linejoin="round" marker-end="url(#vc11off)"/><line x1="88.0" y1="85.0" x2="128.0" y2="85.0" stroke="#2F6BFF" stroke-width="2.2" marker-end="url(#vc11on)"/><text x="108.0" y="78.0" font-size="11" fill="#2F6BFF" font-weight="700" text-anchor="middle" font-family="ui-monospace, SFMono-Regular, Menlo, Consolas, monospace">POST</text></svg><figcaption><b>Webhook รับแล้วส่งต่อ</b><span>แอปส่ง POST ไปที่ Webhook URL ครั้งเดียว Scenario ส่งต่อให้ทุกช่องทาง</span></figcaption></figure></div>
<!-- /fig -->

---

### 🗺️ Scenario ตัวอย่างใน Make.com

**Scenario 1: Form Submit → Slack + Sheet**

```
Trigger: Webhook (รับข้อมูลจาก Contact Form ของเรา)
    ↓
Action 1: Google Sheets → Add Row (บันทึกข้อมูล)
    ↓
Action 2: Slack → Send Message (แจ้งทีม)
    ↓
Action 3: Gmail → Send Email (ส่ง Confirmation ให้ผู้ส่ง)
```

---

### 📺 วิดีโอประกอบ

**วิดีโอ 1 — Make.com เบื้องต้น ภาษาไทย**

[![Make TH](https://img.youtube.com/vi/KBTIUhEkW_0/0.jpg)](https://www.youtube.com/watch?v=KBTIUhEkW_0)

🔗 [https://www.youtube.com/watch?v=KBTIUhEkW\_0](https://www.youtube.com/watch?v=KBTIUhEkW_0)

---

**วิดีโอ 2 — Make.com Full Tutorial (English)**

[![Make EN](https://img.youtube.com/vi/JSA2oezQWOU/0.jpg)](https://www.youtube.com/watch?v=JSA2oezQWOU)

🔗 [https://www.youtube.com/watch?v=JSA2oezQWOU](https://www.youtube.com/watch?v=JSA2oezQWOU)

> 💡 ดูช่วง 0:00–20:00 เรียนรู้วิธีสร้าง Scenario แรก

---

**วิดีโอ 3 — Webhooks Explained (Fireship — English)**

[![Webhook](https://img.youtube.com/vi/mrkQ5iLb4DM/0.jpg)](https://www.youtube.com/watch?v=mrkQ5iLb4DM)

🔗 [https://www.youtube.com/watch?v=mrkQ5iLb4DM](https://www.youtube.com/watch?v=mrkQ5iLb4DM)

> 💡 ดูเพื่อเข้าใจ Concept ของ Webhook ใน 8 นาที

---

### 📖 Further Reading

-   🔗 [make.com/en/help](https://www.make.com/en/help) — Make.com Help Center
-   🔗 [docs.n8n.io](https://docs.n8n.io) — n8n Official Docs
-   🔗 [pipedream.com](https://pipedream.com) — ตัวเลือกที่ 4 (Free tier ใจดี)

---

### 💬 Prompt สำเร็จรูป

> 🏷️ **Module ที่ใช้:** `Claude Chat` สร้างโค้ด Webhook 🏷️ **Make.com Scenario: ตั้งค่าผ่าน Make.com Dashboard**

---

**Prompt ฉุกเฉิน — Webhook ไม่ทำงาน**

```prompt claude
[Context] ส่ง Webhook แล้วไม่มีอะไรเกิดขึ้นใน Make.com
[Task] ช่วย Debug Webhook
[Spec]
โค้ดที่ส่ง Webhook:
[วางโค้ด]
Make.com Webhook URL ที่ใช้: [ไม่ต้องใส่ URL จริง แต่บอก Format]
สิ่งที่เห็นใน Network Tab: [Status Code / Response]
[Constraint]
- ตรวจ Content-Type Header
- ตรวจ Make.com Webhook History
- บอกวิธี Test Webhook โดยใช้ curl หรือ Postman
```

---

### 🖼️ Image Assets — รูปภาพที่ต้องเตรียม

> 💡 สัปดาห์นี้ทำงานกับ Automation ไม่ต้องใช้รูปภาพ

---

### 🛠️ Workshop — "Contact Form → Webhook → Multi-channel Notification"

> 🏷️ **โค้ด: ใช้ใน `Claude Chat`** 🏷️ **Make.com Scenario: ตั้งค่าผ่าน Make.com Dashboard** ⏱️ **เวลาโดยประมาณ:** 2 ชั่วโมง 📋 **ต้องมีก่อนเริ่ม:** Make.com Account + React App จากสัปดาห์ก่อน

**โจทย์ / Assignment:**

เพิ่ม Webhook Integration ให้ Portfolio Contact Form — เมื่อมีคนส่งฟอร์มจะ Trigger Make.com ซึ่งจะบันทึกลง Sheet และส่ง Notification พร้อมกัน

---

**Checkpoint ก่อนเริ่ม:**

- ✅ Portfolio App จากสัปดาห์ก่อนมี Contact Form
- ✅ สมัคร Make.com แล้ว
- ✅ สร้าง Google Sheet ใหม่สำหรับ Contact Submissions
   - Columns: timestamp | name | email | message | source

---

**Part A — ตั้งค่า Make.com Scenario (ทำผ่าน Dashboard)**

1. **Trigger:** Webhooks → Custom Webhook
   - Copy Webhook URL ที่ได้ → ใส่ใน .env `VITE_WEBHOOK_URL`
2. **Action 1:** Google Sheets → Add a Row
   - เลือก Sheet ที่สร้างไว้
   - Map Fields: timestamp, name, email, message, source
3. **Action 2:** Gmail → Send an Email
   - To: [admin email ของคุณ]
   - Subject: `Contact Form: {{name}}`
   - Body: `จาก: {{name}} ({{email}})\n\n{{message}}`
4. ทดสอบโดยคลิก Run ครั้งแรกใน Make.com แล้วส่ง Test Webhook จาก Terminal

```terminal
curl -X POST [WEBHOOK_URL] \
-H "Content-Type: application/json" \
-d '{"name":"ทดสอบ","email":"test@test.com","message":"Hello"}'
```

---

**Part B — เชื่อม Contact Form กับ Webhook (ใช้ใน `Claude Chat`)**

**Prompt: เพิ่ม Webhook ใน Contact Form**

```prompt claude
[Context] ต่อจาก Portfolio Contact Form ที่มีอยู่
[Task] เพิ่ม Webhook ส่งข้อมูลไป Make.com เมื่อ Submit
[Spec]
เมื่อ Form Submit สำเร็จ:
1. ส่ง POST ไป VITE_WEBHOOK_URL พร้อม Payload:
   { name, email, message,
     source: "portfolio-contact-form",
     timestamp: ISO string }
2. ไม่รอ Webhook Response (Fire-and-forget)
3. ถ้า Webhook พัง → แสดง Warning ใน Console แต่ UX ไม่พัง
   (Form ยังส่งได้ปกติ)

UI:
- Success Message หลัง Submit: "ส่งข้อความแล้ว จะติดต่อกลับเร็วๆ นี้"
- ปิด Form Modal หลัง Submit สำเร็จ
[Constraint] Webhook URL ต้องดึงจาก .env เท่านั้น
```

---

**Acceptance Criteria ✅**

| เกณฑ์ | ผ่าน ✅ | ไม่ผ่าน ❌ |
| --- | --- | --- |
| กรอก Form แล้วข้อมูลบันทึกลง Google Sheet | Row ใหม่ปรากฏใน Sheet | Sheet ว่าง |
| Admin ได้รับ Email Notification | Email มาภายใน 2 นาที | ไม่ได้รับ |
| ถ้า Webhook พัง Form ยังส่งได้ | UX ปกติ | Form พังตาม |
| Webhook URL อยู่ใน .env ไม่โชว์ใน Code | ตรวจใน GitHub ไม่เห็น | URL โชว์ใน Code |
| Make.com Scenario Run สำเร็จ | เห็น Execution History | Error ทุกครั้ง |
| Commit ขึ้น GitHub | มี Commit ใหม่ | ยังไม่ Commit |

---

### 🚨 Common Errors

| Error ที่เจอ | สาเหตุ | วิธีแก้ |
| --- | --- | --- |
| Make.com ไม่รับ Webhook | Scenario ยังไม่ได้ Activate | Toggle Scenario เป็น ON |
| Google Sheet ไม่ได้รับ Row | Column Mapping ผิดใน Make.com | ตรวจ Field Mapping ใน Scenario |
| CORS Error ตอนส่ง Webhook | Make.com ไม่รองรับ CORS โดยตรง | ส่งผ่าน Serverless Function แทน |
| Webhook Timeout | Make.com ตอบช้า | ใช้ `Promise.race` กับ Timeout 5 วินาที |

---

> 🎯 ผ่านทุกข้อ → **Phase 5 เสร็จสมบูรณ์!** พร้อมเข้า Phase 6

---

## 🏁 Phase 5 Summary — สิ่งที่ได้เรียนรู้ทั้งหมด

- ✅ รู้จัก Public APIs 20+ รายการ แยกตามประเภทและ Free Tier
- ✅ ค้นหา API ใหม่ได้เองจาก RapidAPI, public-apis.io
- ✅ ดึง 2+ APIs พร้อมกันด้วย Promise.all / Promise.allSettled
- ✅ ใช้ Google Sheets เป็น Database ง่ายๆ ผ่าน SheetDB
- ✅ แปลง Type จาก Sheets String → ประเภทที่ถูกต้องได้
- ✅ เขียน Apps Script สำหรับ Automate Google Workspace ได้
- ✅ ตั้ง Time-driven Trigger และ onFormSubmit Trigger ได้
- ✅ ส่ง Email อัตโนมัติจาก Apps Script ได้
- ✅ สร้าง Make.com Scenario เชื่อมหลาย Service ได้
- ✅ ส่งและรับ Webhook ใน App ได้อย่างถูกต้อง
- ✅ รู้ความต่างระหว่าง Make.com, Zapier, n8n เลือกได้ถูกโจทย์

**Deliverables (ชิ้นงาน) จาก Phase 5:**

-   📊 **Multi-API Dashboard** — ดึงข้อมูล 3 APIs พร้อมกัน Auto-refresh (สัปดาห์ 15)
-   🛍️ **Product Catalog** — Google Sheet เป็น Database แก้ไขได้ทีมทุกคน (สัปดาห์ 16)
-   📧 **Contact Automation** — Form → Sheet → Email อัตโนมัติด้วย Apps Script (สัปดาห์ 17)
-   🔗 **Webhook Integration** — Portfolio Form ส่ง Notification ผ่าน Make.com (สัปดาห์ 18)

---

> ⏭️ **Phase 6 ถัดไป:** โปรเจกต์จริง + Deploy + Portfolio — Context Setting, System Prompt, Git Branch Strategy, โปรเจกต์จบ และสร้าง Portfolio ที่แชร์ได้

---

### 🔎 อยากรู้เพิ่ม (ข้ามได้)

เก็บไว้เปิดดูตอนต้องใช้ ไม่ต้องจำ

**รับ Webhook ใน Vercel Serverless:**

```code api/webhook.js
// api/webhook.js — รับข้อมูลจาก Service ภายนอก
export default async function handler(req, res) {
  if (req.method !== 'POST') {
    return res.status(405).json({ error: 'Method Not Allowed' })
  }

  // Verify Signature (ถ้า Service รองรับ)
  // เช่น Stripe ส่ง stripe-signature header มาให้ตรวจ

  const payload = req.body
  const { event, data } = payload

  // ทำงานตาม Event Type
  switch (event) {
    case 'payment_success':
      await handlePaymentSuccess(data)
      break
    case 'new_subscriber':
      await handleNewSubscriber(data)
      break
    default:
      console.log('Unknown event:', event)
  }

  // ต้อง Return 200 เร็วๆ ไม่งั้น Service จะ Retry
  return res.status(200).json({ received: true })
}
```

**Scenario 2: New GitHub Issue → Notion Task**

```
Trigger: GitHub → Watch Issues (ดู Issue ใหม่)
    ↓
Filter: ถ้า Label = "bug"
    ↓
Action: Notion → Create Page (สร้าง Task ใน Bug Tracker)
```

**Scenario 3: RSS Feed → Daily Email Digest**

```
Trigger: RSS → Watch Items (ดู Article ใหม่)
    ↓
Aggregator: รวม Article ทั้งวัน
    ↓
Schedule: รอถึง 8:00 น.
    ↓
Action: Gmail → Send Email (ส่ง Daily Digest)
```

**Prompt เสริม — สร้าง Webhook Sender จาก App**

```prompt claude
[Context] ฉันมี [App ที่สร้างไว้] และต้องการส่ง Event ไป Make.com
[Task] สร้าง Webhook Integration ใน App
[Spec]
Events ที่ต้องการส่ง:
1. [Event 1 เช่น new_user_registered]
   Payload: [Field ที่ต้องการ]
2. [Event 2 เช่น order_placed]
   Payload: [Field ที่ต้องการ]

Webhook URL: ดึงจาก import.meta.env.VITE_WEBHOOK_URL
[Constraint]
- ส่ง Webhook แบบ Fire-and-forget (ไม่รอ Response)
- Handle Error แบบ Silent (ไม่ให้ UX พัง)
- อธิบาย วิธีสร้าง Webhook ใน Make.com ด้วย
```

**Prompt เสริม — สร้าง Webhook Receiver ใน Serverless**

```prompt claude
[Context] ต้องการรับ Webhook จาก [ชื่อ Service เช่น Stripe, GitHub]
[Task] สร้าง Vercel Serverless Function รับ Webhook
[Spec]
Service: [ชื่อ]
Events ที่รับ: [รายการ Events]
เมื่อรับแล้วต้องทำ:
1. [Action 1]
2. [Action 2]
[Constraint]
- Verify Signature ถ้า Service รองรับ
- Return 200 ทันที ทำ Heavy Processing แบบ Async
- Log ทุก Event สำหรับ Debugging
```
