# Jacky Learning Hub

รวมคอร์สออนไลน์ 8 คอร์สกับหน้า E-Book ไว้ในเว็บเดียว ใช้ดีไซน์เดียวกันทั้งหมด (ยึดตามคอร์ส Data Analysis & Viz)

- Next.js 16.2.9 (static export) → ได้ไฟล์ HTML ทั้งเว็บในโฟลเดอร์ `out/`
- เนื้อหาทุกบทเป็นไฟล์ Markdown แก้เนื้อหาได้โดยไม่ต้องแตะโค้ด UI

## ลิงก์เว็บ

**GitHub Pages — เว็บตรวจงาน** (อัปเดตเองทุกครั้งที่ push เข้า `main` หรือ branch ที่กำลังเขียนงาน ฟรีไม่จำกัดครั้ง): https://narongdechpas-coder.github.io/jacky-learning/

| หน้า | ลิงก์ |
|---|---|
| หน้าแรก | https://narongdechpas-coder.github.io/jacky-learning/ |
| รวมคอร์สออนไลน์ | https://narongdechpas-coder.github.io/jacky-learning/courses/ |
| Prompt Engineering | https://narongdechpas-coder.github.io/jacky-learning/courses/prompt-engineering/ |
| Data Analysis & Viz | https://narongdechpas-coder.github.io/jacky-learning/courses/data-analysis-viz/ |
| Data Storytelling with AI | https://narongdechpas-coder.github.io/jacky-learning/courses/data-storytelling/ |
| Vibe Coder Training | https://narongdechpas-coder.github.io/jacky-learning/courses/vibe-coder/ |
| AI Agent สำหรับงานออฟฟิศ | https://narongdechpas-coder.github.io/jacky-learning/courses/ai-agent-office/ |
| AI สำหรับนักวางแผนธุรกิจ | https://narongdechpas-coder.github.io/jacky-learning/courses/ai-business-planning/ |
| Interactive Presentation ด้วย AI | https://narongdechpas-coder.github.io/jacky-learning/courses/interactive-presentation/ |
| Obsidian สมองที่สองที่ AI อ่านได้ | https://narongdechpas-coder.github.io/jacky-learning/courses/obsidian/ |
| E-Book | https://narongdechpas-coder.github.io/jacky-learning/ebooks/ |

**Netlify** (เว็บจริง, deploy เองเมื่อ merge เข้า `main`): https://jack-learning.netlify.app/ — path เหมือนตารางด้านบน แต่ไม่มี `/jacky-learning`

**ขั้นตอนตรวจงานก่อนขึ้นเว็บจริง:** ทุก PR จะได้ลิงก์ Deploy Preview จาก Netlify อัตโนมัติ (รูปแบบ `https://deploy-preview-<เลข PR>--jack-learning.netlify.app/`) เปิดตรวจจากลิงก์นี้ก่อน แล้วค่อย merge
- Deploy Preview ไม่ใช้เครดิต Netlify แต่ production deploy ใช้ 15 เครดิตต่อครั้ง จึงควรรวมงานหลายชิ้นแล้ว merge ทีเดียว

## โครงหน้าเว็บ

| URL | หน้า |
|---|---|
| `/` | หน้าหลัก: เลือก Online Training Course หรือ E-Book |
| `/courses/` | รวมคอร์สออนไลน์ทั้งหมด |
| `/courses/<slug>/` | ภาพรวมคอร์ส |
| `/courses/<slug>/phase/<n>/` | รวมสัปดาห์ใน Phase |
| `/courses/<slug>/phase/<n>/week/<w>/` | บทเรียนรายสัปดาห์ |
| `/ebooks/` | รวม E-Book (Banner แนวนอน) |

slug ของคอร์ส: `prompt-engineering`, `data-analysis-viz`, `data-storytelling`, `vibe-coder`, `ai-agent-office`, `ai-business-planning`, `interactive-presentation`, `obsidian`

## โครงโฟลเดอร์

```
content/
  courses/<slug>/course.json        ชื่อคอร์ส คำอธิบาย Phase (ชื่อ ไอคอน สี) และลำดับสัปดาห์
  courses/<slug>/phase-N/week-M.md  เนื้อหาแต่ละสัปดาห์ (frontmatter + Markdown)
  ebooks.json                       รายการ E-Book
public/
  courses/<slug>/images|downloads   รูปและไฟล์ดาวน์โหลดของคอร์ส
  ebooks/                           รูป Banner ของ E-Book
  fonts/sarabun/                    ฟอนต์ Sarabun (โหลดจากเครื่อง ไม่พึ่ง Google Fonts)
src/
  app/                              หน้าเว็บทั้งหมด
  components/                       Sidebar, Markdown, ChartTypesDemo ฯลฯ
  lib/content.js                    ตัวอ่านเนื้อหาจาก content/
```

## งานที่ทำบ่อย

**แก้เนื้อหาบทเรียน** — แก้ไฟล์ `content/courses/<slug>/phase-N/week-M.md` ตรงๆ

frontmatter ที่ใช้ได้:

```yaml
title: "ชื่อบท"           # แสดงหัวหน้า เมนู และการ์ด
hours: 2.5               # ชั่วโมงของสัปดาห์ (รวมเป็นชั่วโมง Phase/คอร์สอัตโนมัติ)
weekLabel: "21–22"       # ใส่เมื่อหน้าเดียวครอบคลุมหลายสัปดาห์
draft: true              # บทที่ยังเขียนไม่เสร็จ: ขึ้นป้าย "กำลังเขียน" และไม่นับในตัวเลขรวม
isWorkshop: true         # หน้า Workshop (ป้ายจะเป็น Workshop A/B/C)
workshopLetter: "A"
interactive: "chart-types-demo"   # แปะคอมโพเนนต์ Interactive ท้ายบท
downloads:               # กล่องดาวน์โหลดไฟล์ด้านบนบท (ไฟล์อยู่ใน public/courses/<slug>/downloads/)
  - file: "workshop-a-sales-data.csv"
    label: "ยอดขายร้านกาแฟ 3 สาขา"
```

**เพิ่มสัปดาห์ใหม่** — สร้างไฟล์ `week-M.md` แล้วเพิ่ม `{ "id": M }` ใน `weeks` ของ Phase นั้นใน `course.json`

**เพิ่มคอร์สใหม่** — คัดลอกโฟลเดอร์คอร์สเดิมเป็นต้นแบบ เปลี่ยน `slug`, `order`, `icon` ใน `course.json` แล้วอัปเดต README นี้ 3 จุด: จำนวนคอร์สบรรทัดแรก ตารางลิงก์เว็บ และรายการ slug

**ใส่ภาพประกอบ 3D** — วางไฟล์ `.webp` (หรือ `.png`) ชื่อตามตารางนี้ที่ `public/illustrations/` แล้ว build ใหม่ ถ้ายังไม่มีไฟล์ หน้าเว็บจะใช้ภาพสำรอง (ลูกบาศก์ SVG หรือไอคอน) แทนให้เอง

| ไฟล์ | ใช้ที่ |
|---|---|
| `hero-learner` | ภาพใหญ่ด้านขวาของหน้าแรก (3:2) |
| `hub-courses` | การ์ด "คอร์สออนไลน์" หน้าแรก (1:1) |
| `hub-ebooks` | การ์ด "E-Book" หน้าแรก (1:1) |
| `course-<slug>` | การ์ดคอร์สในหน้ารวมคอร์ส (1:1) เช่น `course-vibe-coder` |
| `not-found` | หน้า 404 (1:1) |

**เพิ่ม E-Book** — วางรูปปกแนวตั้งสัดส่วน A5 (เช่น 600 × 848 px, webp) ที่ `public/ebooks/` แล้วเพิ่มใน `content/ebooks.json`

```json
[
  {
    "slug": "my-book",
    "title": "ชื่อหนังสือ",
    "description": "คำอธิบายสั้นๆ",
    "cover": "/ebooks/my-book.webp",
    "status": "available",
    "link": "https://ลิงก์ไปหน้าขายหรืออ่าน"
  }
]
```

`status`: `available` (อ่านได้แล้ว) / `writing` (กำลังเขียน) / `soon` (เร็วๆ นี้) — ไม่มี `link` การ์ดจะกดไม่ได้ ไม่มี `cover` จะใช้ปกสำรอง "Coming Soon" ตัวเลข E-Book บนหน้าแรกนับเฉพาะเล่มที่ไม่ใช่ `soon`

## รันและ Deploy

```bash
npm install
npm run dev      # เปิด http://localhost:3000
npm run build    # สร้างเว็บไว้ที่ out/
```

Netlify: เชื่อม repo ไว้แล้ว (เว็บชื่อ `jack-learning`) ค่า build ตั้งไว้ใน `netlify.toml` (`npm run build`, publish `out`)

GitHub Pages: push เข้า `main` หรือ branch ที่กำลังเขียนงาน (ตั้งไว้ใน `.github/workflows/pages.yml`) แล้วจะ build และ deploy ให้เอง ถ้า deploy จาก branch ไม่ผ่าน ให้เพิ่มชื่อ branch ใน Settings → Environments → github-pages → Deployment branches and tags เว็บอยู่ที่ `https://narongdechpas-coder.github.io/jacky-learning/` (ต้องตั้ง Settings → Pages → Source เป็น GitHub Actions ไว้ครั้งเดียว)

เว็บบน GitHub Pages อยู่ใต้ `/jacky-learning/` ไม่ได้อยู่ที่ราก ตอน build จึงตั้ง `BASE_PATH=/jacky-learning` ถ้าจะทดสอบแบบเดียวกันในเครื่อง:

```bash
BASE_PATH=/jacky-learning npm run build
```

ในโค้ด `<Link>` ต่อ path ให้เอง ส่วน `<img>` หรือ `<a>` ธรรมดาที่ชี้ไฟล์ใน `public/` ต้องครอบด้วย `withBase()` จาก `src/lib/basePath.js` ส่วนรูปในไฟล์ Markdown เขียน `/courses/...` ตามเดิมได้ เพราะตัวแสดง Markdown ต่อให้แล้ว

## ข้อตกลงด้านการแสดงผล (ให้ทุกคอร์สเหมือนกัน)

- สีหลักของเว็บอยู่ใน `:root` ของ `src/app/globals.css` (Cobalt `#2F6BFF`, Lavender `#7C8DFF`, Sky `#C6E7FF`, Mint `#DFF7EC`, ตัวอักษร Deep Navy `#172B4D`)
- สีประจำ Phase ไล่ตามลำดับ (โทนเดียวกับพาเลต แต่เข้มพอให้อ่านเป็นตัวอักษรได้): Cobalt `#2563EB` → Indigo `#4F46E5` → Sky `#0369A1` → Mint `#047857` → Violet `#7C3AED` → Teal `#0F766E`
- ป้ายสัปดาห์ใน UI ใช้ "สัปดาห์ N" หัวบทในเนื้อหาใช้ "📅 สัปดาห์ที่ N — ชื่อบท"
- หัวข้อมาตรฐานในบท: ⏱️ เวลาโดยประมาณ · 😊 Jacky ขออธิบายเพิ่มเติมว่า · ⚡ Quick Win (…) · 📖 เนื้อหาหลัก · 💬 Prompt สำเร็จรูป · 🛠️ Workshop — … · ✅ Acceptance Criteria · 🚨 Common Errors · 📖 Further Reading
- ตารางที่หัวคอลัมน์มีคำว่า "ผ่าน" / "ไม่ผ่าน" จะเป็นสีเขียว / แดงอัตโนมัติ

ดูรายการที่ปรับชื่อหัวข้อทั้งหมดได้ใน `CHANGELOG.md`
