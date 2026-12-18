---
title: "Motion ที่ช่วยเล่าเรื่อง"
hours: 3
examples:
  - file: "drivana-deck.html"
    label: "Deck DRIVANA ที่มี Motion กดปุ่ม M เพื่อเปิดปิด Motion แล้วเทียบกัน"
---

## 📅 สัปดาห์ที่ 5 — Motion ที่ช่วยเล่าเรื่อง

### ⏱️ เวลาโดยประมาณ

ศึกษา 45 นาที + Workshop 1 (เคส DRIVANA) 1 ชม. 15 นาที + Workshop 2 (โจทย์ของคุณ) 1 ชม. = รวม 3 ชม.

---

### 🎯 สิ่งที่ทำได้เมื่อจบสัปดาห์นี้

- เลือกใช้ Motion (การเคลื่อนไหวบนหน้า) **3 แบบที่ช่วยเล่าเรื่อง**
- เขียน **Motion Plan** ว่าแต่ละหน้ากดกี่ครั้ง และแต่ละครั้งอะไรโผล่
- สั่ง Claude ใส่ Motion ที่ **สั้น ไม่เด้ง และปิดได้**
- ตัด Motion ที่ไม่ช่วยออก โดยใช้คำถามข้อเดียว

---

### 😊 Jacky ขออธิบายเพิ่มเติมว่า

<figure class="scene-fig"><img src="/courses/interactive-presentation/images/ip-w5.webp" alt="Motion คุมว่าผู้ฟังดูอะไรตอนไหน"><figcaption><b>Motion คุมว่าผู้ฟังดูอะไรตอนไหน</b><span>แต่ละชิ้นโผล่ตอนที่เราพูดถึง</span></figcaption></figure>

พอทำ deck เป็น HTML ได้ หลายคนอยากใส่ลูกเล่นเต็มที่ ตัวหนังสือบินเข้า กราฟหมุน ผู้บริหารดูแล้วจำได้ว่า deck สวย แต่จำไม่ได้ว่าเราขออะไร

Motion ที่ดีในห้องประชุมทำหน้าที่เดียว คือ **คุมว่าผู้ฟังดูอะไรตอนไหน**

ถ้าทุกอย่างโผล่พร้อมกัน ผู้ฟังจะอ่านข้อสุดท้ายขณะที่เรายังพูดข้อแรก แต่ถ้าแต่ละชิ้นโผล่ตอนที่เราพูดถึง ทุกคนจะดูจุดเดียวกับเรา

คำถามที่ใช้ตัด Motion มีข้อเดียว: **"ถ้าไม่มี Motion นี้ ผู้ฟังจะเข้าใจช้าลงไหม"** ถ้าตอบว่าไม่ ให้ตัดออก

---

### ⚡ Quick Win (ทดสอบก่อนเริ่ม 5 นาที)

เปิดไฟล์ตัวอย่าง `drivana-deck.html` ไปที่หน้า 2

1. กดปุ่ม `M` ให้ Motion ปิด (ปุ่ม Motion มุมขวาล่างเป็นสีเทา) แล้วกดลูกศรขวาผ่านหน้า 2
2. กดลูกศรซ้ายกลับไปหน้า 1 กด `M` ให้ Motion เปิด แล้วกดลูกศรขวาผ่านหน้า 2 อีกรอบ

→ ถ้าบอกได้ว่ารอบที่สอง **แท่ง EV โผล่หลังแท่งอื่น** และตาเราไปอยู่ที่แท่ง EV ทันทีที่มันโผล่ นับว่าผ่าน Quick Win แล้ว 🎉

Motion ครั้งนี้ทำหน้าที่เหมือนชี้ด้วยเลเซอร์

---

### 📖 เนื้อหาหลัก: Motion ทุกครั้งต้องมีเหตุผล

#### 1. Motion 3 แบบที่ช่วยเล่าเรื่อง

<!-- fig:w5-good -->
<div class="fig-row fig-row--3"><figure class="fig"><svg viewBox="0 0 480 150" role="img" aria-label="build" xmlns="http://www.w3.org/2000/svg"><title>build</title><defs><marker id="mbuild" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M0 0L10 5L0 10z" fill="#5F6773"/></marker></defs><rect x="0.5" y="0.5" width="479" height="149" rx="6" fill="#FFFFFF" stroke="#D5D9DF"/><rect x="16" y="22" width="136" height="76.5" fill="#F5F6F8" stroke="#D5D9DF"/><rect x="24.0" y="30.0" width="70.0" height="5.0" rx="1.5" fill="#1B1F24"/><path d="M156 60 h12" stroke="#5F6773" stroke-width="2" marker-end="url(#mbuild)"/><text x="84.0" y="128.0" font-size="18" fill="#5F6773" font-weight="700" text-anchor="middle">1</text><rect x="26.0" y="44.0" width="36.0" height="44.0" rx="1.5" fill="#FFFFFF"/><rect x="30.0" y="50.0" width="22.0" height="4.0" rx="1.5" fill="#E8622C"/><rect x="30.0" y="60.0" width="26.0" height="4.0" rx="1.5" fill="#C9CED6"/><rect x="172" y="22" width="136" height="76.5" fill="#F5F6F8" stroke="#D5D9DF"/><rect x="180.0" y="30.0" width="70.0" height="5.0" rx="1.5" fill="#1B1F24"/><path d="M312 60 h12" stroke="#5F6773" stroke-width="2" marker-end="url(#mbuild)"/><text x="240.0" y="128.0" font-size="18" fill="#5F6773" font-weight="700" text-anchor="middle">2</text><rect x="182.0" y="44.0" width="36.0" height="44.0" rx="1.5" fill="#FFFFFF"/><rect x="186.0" y="50.0" width="22.0" height="4.0" rx="1.5" fill="#5F6773"/><rect x="186.0" y="60.0" width="26.0" height="4.0" rx="1.5" fill="#C9CED6"/><rect x="224.0" y="44.0" width="36.0" height="44.0" rx="1.5" fill="#FFFFFF"/><rect x="228.0" y="50.0" width="22.0" height="4.0" rx="1.5" fill="#E8622C"/><rect x="228.0" y="60.0" width="26.0" height="4.0" rx="1.5" fill="#C9CED6"/><rect x="328" y="22" width="136" height="76.5" fill="#F5F6F8" stroke="#D5D9DF"/><rect x="336.0" y="30.0" width="70.0" height="5.0" rx="1.5" fill="#1B1F24"/><text x="396.0" y="128.0" font-size="18" fill="#5F6773" font-weight="700" text-anchor="middle">3</text><rect x="338.0" y="44.0" width="36.0" height="44.0" rx="1.5" fill="#FFFFFF"/><rect x="342.0" y="50.0" width="22.0" height="4.0" rx="1.5" fill="#5F6773"/><rect x="342.0" y="60.0" width="26.0" height="4.0" rx="1.5" fill="#C9CED6"/><rect x="380.0" y="44.0" width="36.0" height="44.0" rx="1.5" fill="#FFFFFF"/><rect x="384.0" y="50.0" width="22.0" height="4.0" rx="1.5" fill="#5F6773"/><rect x="384.0" y="60.0" width="26.0" height="4.0" rx="1.5" fill="#C9CED6"/><rect x="422.0" y="44.0" width="36.0" height="44.0" rx="1.5" fill="#FFFFFF"/><rect x="426.0" y="50.0" width="22.0" height="4.0" rx="1.5" fill="#E8622C"/><rect x="426.0" y="60.0" width="26.0" height="4.0" rx="1.5" fill="#C9CED6"/></svg><figcaption><b>ปรากฏตามลำดับ</b><span>ชิ้นที่กำลังพูดถึงโผล่ทีละชิ้น ตามจังหวะที่พูด</span></figcaption></figure><figure class="fig"><svg viewBox="0 0 480 150" role="img" aria-label="grow" xmlns="http://www.w3.org/2000/svg"><title>grow</title><defs><marker id="mgrow" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M0 0L10 5L0 10z" fill="#5F6773"/></marker></defs><rect x="0.5" y="0.5" width="479" height="149" rx="6" fill="#FFFFFF" stroke="#D5D9DF"/><rect x="16" y="22" width="136" height="76.5" fill="#F5F6F8" stroke="#D5D9DF"/><rect x="24.0" y="30.0" width="70.0" height="5.0" rx="1.5" fill="#1B1F24"/><path d="M156 60 h12" stroke="#5F6773" stroke-width="2" marker-end="url(#mgrow)"/><text x="84.0" y="128.0" font-size="18" fill="#5F6773" font-weight="700" text-anchor="middle">1</text><rect x="30.0" y="74.0" width="20.0" height="18.0" rx="1.5" fill="#C9CED6"/><rect x="60.0" y="66.0" width="20.0" height="26.0" rx="1.5" fill="#C9CED6"/><rect x="90.0" y="78.0" width="20.0" height="14.0" rx="1.5" fill="#C9CED6"/><rect x="120.0" y="92.0" width="20.0" height="0.0" rx="1.5" fill="#E8622C"/><line x1="24" y1="92" x2="146" y2="92" stroke="#1B1F24"/><rect x="172" y="22" width="136" height="76.5" fill="#F5F6F8" stroke="#D5D9DF"/><rect x="180.0" y="30.0" width="70.0" height="5.0" rx="1.5" fill="#1B1F24"/><path d="M312 60 h12" stroke="#5F6773" stroke-width="2" marker-end="url(#mgrow)"/><text x="240.0" y="128.0" font-size="18" fill="#5F6773" font-weight="700" text-anchor="middle">2</text><rect x="186.0" y="74.0" width="20.0" height="18.0" rx="1.5" fill="#C9CED6"/><rect x="216.0" y="66.0" width="20.0" height="26.0" rx="1.5" fill="#C9CED6"/><rect x="246.0" y="78.0" width="20.0" height="14.0" rx="1.5" fill="#C9CED6"/><rect x="276.0" y="70.0" width="20.0" height="22.0" rx="1.5" fill="#E8622C"/><line x1="180" y1="92" x2="302" y2="92" stroke="#1B1F24"/><rect x="328" y="22" width="136" height="76.5" fill="#F5F6F8" stroke="#D5D9DF"/><rect x="336.0" y="30.0" width="70.0" height="5.0" rx="1.5" fill="#1B1F24"/><text x="396.0" y="128.0" font-size="18" fill="#5F6773" font-weight="700" text-anchor="middle">3</text><rect x="342.0" y="74.0" width="20.0" height="18.0" rx="1.5" fill="#C9CED6"/><rect x="372.0" y="66.0" width="20.0" height="26.0" rx="1.5" fill="#C9CED6"/><rect x="402.0" y="78.0" width="20.0" height="14.0" rx="1.5" fill="#C9CED6"/><rect x="432.0" y="52.0" width="20.0" height="40.0" rx="1.5" fill="#E8622C"/><line x1="336" y1="92" x2="458" y2="92" stroke="#1B1F24"/></svg><figcaption><b>โชว์การเปลี่ยน</b><span>แท่งยืดจาก 0 ไปค่าจริง เมื่อหัวสไลด์พูดถึงการเพิ่ม</span></figcaption></figure><figure class="fig"><svg viewBox="0 0 480 150" role="img" aria-label="keep" xmlns="http://www.w3.org/2000/svg"><title>keep</title><defs><marker id="mkeep" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M0 0L10 5L0 10z" fill="#5F6773"/></marker></defs><rect x="0.5" y="0.5" width="479" height="149" rx="6" fill="#FFFFFF" stroke="#D5D9DF"/><rect x="16" y="22" width="136" height="76.5" fill="#F5F6F8" stroke="#D5D9DF"/><rect x="24.0" y="30.0" width="70.0" height="5.0" rx="1.5" fill="#1B1F24"/><path d="M156 60 h12" stroke="#5F6773" stroke-width="2" marker-end="url(#mkeep)"/><text x="84.0" y="128.0" font-size="18" fill="#5F6773" font-weight="700" text-anchor="middle">1</text><text x="26.0" y="66.0" font-size="22" fill="#E8622C" font-weight="700" text-anchor="start">+1.98</text><rect x="96.0" y="46.0" width="18.4" height="5.0" rx="1.5" fill="#C9CED6"/><rect x="96.0" y="56.0" width="32.2" height="5.0" rx="1.5" fill="#C9CED6"/><rect x="172" y="22" width="136" height="76.5" fill="#F5F6F8" stroke="#D5D9DF"/><rect x="180.0" y="30.0" width="70.0" height="5.0" rx="1.5" fill="#1B1F24"/><path d="M312 60 h12" stroke="#5F6773" stroke-width="2" marker-end="url(#mkeep)"/><text x="240.0" y="128.0" font-size="18" fill="#5F6773" font-weight="700" text-anchor="middle">2</text><text x="182.0" y="66.0" font-size="22" fill="#E8622C" font-weight="700" text-anchor="start">+1.98</text><rect x="252.0" y="46.0" width="36.8" height="5.0" rx="1.5" fill="#C9CED6"/><rect x="252.0" y="56.0" width="13.8" height="5.0" rx="1.5" fill="#C9CED6"/><rect x="252.0" y="66.0" width="23.0" height="5.0" rx="1.5" fill="#C9CED6"/><rect x="328" y="22" width="136" height="76.5" fill="#F5F6F8" stroke="#D5D9DF"/><rect x="336.0" y="30.0" width="70.0" height="5.0" rx="1.5" fill="#1B1F24"/><text x="396.0" y="128.0" font-size="18" fill="#5F6773" font-weight="700" text-anchor="middle">3</text><text x="338.0" y="66.0" font-size="22" fill="#E8622C" font-weight="700" text-anchor="start">+1.98</text><rect x="408.0" y="46.0" width="23.0" height="5.0" rx="1.5" fill="#C9CED6"/><rect x="408.0" y="56.0" width="23.0" height="5.0" rx="1.5" fill="#C9CED6"/><rect x="408.0" y="66.0" width="23.0" height="5.0" rx="1.5" fill="#C9CED6"/><rect x="408.0" y="76.0" width="23.0" height="5.0" rx="1.5" fill="#C9CED6"/></svg><figcaption><b>คงตำแหน่งข้ามหน้า</b><span>ตัวเลขหลักอยู่ที่เดิม ผู้ฟังไม่ต้องหาใหม่</span></figcaption></figure></div>
<!-- /fig -->

| แบบ | ใช้เมื่อ | ตัวอย่างใน deck DRIVANA |
| --- | --- | --- |
| **ปรากฏตามลำดับ** | หน้ามีหลายชิ้น และอยากให้ฟังทีละชิ้น | หน้า 8 กล่องขั้นตอนโผล่ทีละกล่อง |
| **โชว์การเปลี่ยน** | หัวสไลด์พูดถึงการเพิ่ม ลด หรือย้าย | หน้า 2 แท่ง EV ยืดขึ้นจากเส้น 0 |
| **คงตำแหน่งข้ามหน้า** | หลายหน้าพูดถึงตัวเลขเดียวกัน | ตัวเลขหลักอยู่ตำแหน่งเดิม เปลี่ยนหน้าแล้วตาไม่ต้องหาใหม่ |

แบบที่ 3 ไม่ต้องทำอะไรเพิ่ม แค่วางของให้ตำแหน่งตรงกันทุกหน้า

#### 2. Motion ที่ไม่ควรใช้

<!-- fig:w5-bad -->
<div class="fig-row fig-row--3"><figure class="fig"><svg viewBox="0 0 480 150" role="img" aria-label="bounce" xmlns="http://www.w3.org/2000/svg"><title>bounce</title><defs><marker id="mbounce" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M0 0L10 5L0 10z" fill="#5F6773"/></marker></defs><rect x="0.5" y="0.5" width="479" height="149" rx="6" fill="#FFFFFF" stroke="#D5D9DF"/><rect x="16" y="22" width="136" height="76.5" fill="#F5F6F8" stroke="#D5D9DF"/><rect x="24.0" y="30.0" width="70.0" height="5.0" rx="1.5" fill="#1B1F24"/><path d="M156 60 h12" stroke="#5F6773" stroke-width="2" marker-end="url(#mbounce)"/><text x="84.0" y="128.0" font-size="18" fill="#5F6773" font-weight="700" text-anchor="middle">1</text><g transform="rotate(0 84 50)"><rect x="56.0" y="40.0" width="56.0" height="22.0" rx="1.5" fill="#D64545"/></g><rect x="172" y="22" width="136" height="76.5" fill="#F5F6F8" stroke="#D5D9DF"/><rect x="180.0" y="30.0" width="70.0" height="5.0" rx="1.5" fill="#1B1F24"/><path d="M312 60 h12" stroke="#5F6773" stroke-width="2" marker-end="url(#mbounce)"/><text x="240.0" y="128.0" font-size="18" fill="#5F6773" font-weight="700" text-anchor="middle">2</text><g transform="rotate(25 240 80)"><rect x="212.0" y="70.0" width="56.0" height="22.0" rx="1.5" fill="#D64545"/></g><rect x="328" y="22" width="136" height="76.5" fill="#F5F6F8" stroke="#D5D9DF"/><rect x="336.0" y="30.0" width="70.0" height="5.0" rx="1.5" fill="#1B1F24"/><text x="396.0" y="128.0" font-size="18" fill="#5F6773" font-weight="700" text-anchor="middle">3</text><g transform="rotate(-15 396 60)"><rect x="368.0" y="50.0" width="56.0" height="22.0" rx="1.5" fill="#D64545"/></g></svg><figcaption><b>เด้ง หมุน บินเข้า</b><span>ดึงสายตาไปที่การเคลื่อนไหว ไม่ใช่ข้อมูล</span></figcaption></figure><figure class="fig"><svg viewBox="0 0 480 150" role="img" aria-label="all" xmlns="http://www.w3.org/2000/svg"><title>all</title><defs><marker id="mall" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M0 0L10 5L0 10z" fill="#5F6773"/></marker></defs><rect x="0.5" y="0.5" width="479" height="149" rx="6" fill="#FFFFFF" stroke="#D5D9DF"/><rect x="16" y="22" width="136" height="76.5" fill="#F5F6F8" stroke="#D5D9DF"/><rect x="24.0" y="30.0" width="70.0" height="5.0" rx="1.5" fill="#1B1F24"/><path d="M156 60 h12" stroke="#5F6773" stroke-width="2" marker-end="url(#mall)"/><text x="84.0" y="128.0" font-size="18" fill="#5F6773" font-weight="700" text-anchor="middle">1</text><g opacity="0.25"><rect x="26.0" y="60.0" width="24.0" height="40.0" rx="1.5" fill="#C9CED6"/><rect x="56.0" y="66.0" width="24.0" height="40.0" rx="1.5" fill="#C9CED6"/><rect x="86.0" y="60.0" width="24.0" height="40.0" rx="1.5" fill="#C9CED6"/><rect x="116.0" y="66.0" width="24.0" height="40.0" rx="1.5" fill="#C9CED6"/></g><rect x="172" y="22" width="136" height="76.5" fill="#F5F6F8" stroke="#D5D9DF"/><rect x="180.0" y="30.0" width="70.0" height="5.0" rx="1.5" fill="#1B1F24"/><path d="M312 60 h12" stroke="#5F6773" stroke-width="2" marker-end="url(#mall)"/><text x="240.0" y="128.0" font-size="18" fill="#5F6773" font-weight="700" text-anchor="middle">2</text><g opacity="0.6"><rect x="182.0" y="52.0" width="24.0" height="40.0" rx="1.5" fill="#C9CED6"/><rect x="212.0" y="58.0" width="24.0" height="40.0" rx="1.5" fill="#C9CED6"/><rect x="242.0" y="52.0" width="24.0" height="40.0" rx="1.5" fill="#C9CED6"/><rect x="272.0" y="58.0" width="24.0" height="40.0" rx="1.5" fill="#C9CED6"/></g><rect x="328" y="22" width="136" height="76.5" fill="#F5F6F8" stroke="#D5D9DF"/><rect x="336.0" y="30.0" width="70.0" height="5.0" rx="1.5" fill="#1B1F24"/><text x="396.0" y="128.0" font-size="18" fill="#5F6773" font-weight="700" text-anchor="middle">3</text><g opacity="1"><rect x="338.0" y="44.0" width="24.0" height="40.0" rx="1.5" fill="#C9CED6"/><rect x="368.0" y="50.0" width="24.0" height="40.0" rx="1.5" fill="#C9CED6"/><rect x="398.0" y="44.0" width="24.0" height="40.0" rx="1.5" fill="#C9CED6"/><rect x="428.0" y="50.0" width="24.0" height="40.0" rx="1.5" fill="#C9CED6"/></g></svg><figcaption><b>ทุกอย่างขยับพร้อมกัน</b><span>ไม่รู้ว่าต้องดูอะไรก่อน</span></figcaption></figure><figure class="fig"><svg viewBox="0 0 480 150" role="img" aria-label="count" xmlns="http://www.w3.org/2000/svg"><title>count</title><defs><marker id="mcount" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M0 0L10 5L0 10z" fill="#5F6773"/></marker></defs><rect x="0.5" y="0.5" width="479" height="149" rx="6" fill="#FFFFFF" stroke="#D5D9DF"/><rect x="16" y="22" width="136" height="76.5" fill="#F5F6F8" stroke="#D5D9DF"/><rect x="24.0" y="30.0" width="70.0" height="5.0" rx="1.5" fill="#1B1F24"/><path d="M156 60 h12" stroke="#5F6773" stroke-width="2" marker-end="url(#mcount)"/><text x="84.0" y="128.0" font-size="18" fill="#5F6773" font-weight="700" text-anchor="middle">1</text><text x="84.0" y="74.0" font-size="26" fill="#D64545" font-weight="700" text-anchor="middle">0.00</text><rect x="172" y="22" width="136" height="76.5" fill="#F5F6F8" stroke="#D5D9DF"/><rect x="180.0" y="30.0" width="70.0" height="5.0" rx="1.5" fill="#1B1F24"/><path d="M312 60 h12" stroke="#5F6773" stroke-width="2" marker-end="url(#mcount)"/><text x="240.0" y="128.0" font-size="18" fill="#5F6773" font-weight="700" text-anchor="middle">2</text><text x="240.0" y="74.0" font-size="26" fill="#D64545" font-weight="700" text-anchor="middle">0.87</text><rect x="328" y="22" width="136" height="76.5" fill="#F5F6F8" stroke="#D5D9DF"/><rect x="336.0" y="30.0" width="70.0" height="5.0" rx="1.5" fill="#1B1F24"/><text x="396.0" y="128.0" font-size="18" fill="#5F6773" font-weight="700" text-anchor="middle">3</text><text x="396.0" y="74.0" font-size="26" fill="#1B1F24" font-weight="700" text-anchor="middle">1.98</text></svg><figcaption><b>ตัวเลขวิ่ง</b><span>ผู้ฟังต้องรอ และเห็นตัวเลขผิดระหว่างทาง</span></figcaption></figure></div>
<!-- /fig -->

| แบบ | ทำไมไม่ควรใช้ | ใช้อะไรแทน |
| --- | --- | --- |
| เด้ง หมุน บินเข้าจากขอบจอ | สายตาไปอยู่ที่การเคลื่อนไหว ไม่ใช่ข้อมูล | จางเข้าและเลื่อนขึ้นเล็กน้อย |
| ทุกชิ้นขยับพร้อมกัน | ไม่มีลำดับ เท่ากับไม่มี Motion แต่ช้ากว่า | ให้โผล่ทีละชิ้นตามที่พูด หรือไม่ต้องขยับเลย |
| ตัวเลขวิ่งจาก 0 | ผู้ฟังต้องรอ และเห็นตัวเลขผิดระหว่างทาง | แสดงตัวเลขจริงทันที |
| เปลี่ยนหน้าแบบพลิก หมุน 3D | ช้า และทำให้บางคนเวียนหัว | จางเปลี่ยนหน้าสั้นๆ หรือเปลี่ยนทันที |

#### 3. ระยะเวลาและจังหวะ

<!-- fig:w5-timing -->
<div class="fig-row fig-row--1"><figure class="fig"><svg viewBox="0 0 480 140" role="img" aria-label="ระยะเวลาของ Motion" xmlns="http://www.w3.org/2000/svg"><title>ระยะเวลาของ Motion</title><rect x="0.5" y="0.5" width="479" height="139" rx="6" fill="#FFFFFF" stroke="#D5D9DF"/><line x1="40" y1="80" x2="440" y2="80" stroke="#5F6773"/><line x1="40" y1="76" x2="40" y2="84" stroke="#5F6773"/><text x="40.0" y="100.0" font-size="11" fill="#5F6773" font-weight="400" text-anchor="middle">0.0 วิ</text><line x1="120.0" y1="76" x2="120.0" y2="84" stroke="#5F6773"/><text x="120.0" y="100.0" font-size="11" fill="#5F6773" font-weight="400" text-anchor="middle">0.2 วิ</text><line x1="200.0" y1="76" x2="200.0" y2="84" stroke="#5F6773"/><text x="200.0" y="100.0" font-size="11" fill="#5F6773" font-weight="400" text-anchor="middle">0.4 วิ</text><line x1="280.0" y1="76" x2="280.0" y2="84" stroke="#5F6773"/><text x="280.0" y="100.0" font-size="11" fill="#5F6773" font-weight="400" text-anchor="middle">0.6 วิ</text><line x1="360.0" y1="76" x2="360.0" y2="84" stroke="#5F6773"/><text x="360.0" y="100.0" font-size="11" fill="#5F6773" font-weight="400" text-anchor="middle">0.8 วิ</text><line x1="440.0" y1="76" x2="440.0" y2="84" stroke="#5F6773"/><text x="440.0" y="100.0" font-size="11" fill="#5F6773" font-weight="400" text-anchor="middle">1.0 วิ</text><rect x="120.0" y="60.0" width="80.0" height="16.0" rx="3" fill="#E8622C"/><text x="160.0" y="52.0" font-size="12" fill="#E8622C" font-weight="700" text-anchor="middle">ใช้ช่วงนี้</text><rect x="280.0" y="60.0" width="160.0" height="16.0" rx="3" fill="#C9CED6"/><text x="360.0" y="52.0" font-size="12" fill="#5F6773" font-weight="600" text-anchor="middle">ช้าจนต้องรอ</text><text x="40.0" y="126.0" font-size="11" fill="#5F6773" font-weight="400" text-anchor="start">ต่ำกว่า 0.2 วิ แทบไม่เห็นว่าขยับ</text></svg><figcaption><b>ระยะเวลาที่คอร์สนี้ใช้</b><span>ไม่ถึงครึ่งวินาที (0.2–0.4) เร็วตอนเริ่ม แล้วค่อยๆ ช้าลงตอนจบ</span></figcaption></figure></div>
<!-- /fig -->

- **สั้น** ไม่ถึงครึ่งวินาที พอเห็นว่ามีอะไรเปลี่ยน แต่ไม่ต้องรอ
- **ขยับนิดเดียว** จางเข้าและเลื่อนขึ้นเล็กน้อย แค่บอกว่ามีของใหม่
- **หน้าละไม่เกิน 3 ครั้งกด** ถ้าต้องกดมากกว่านั้น หน้านั้นมักมีหลายความคิด ให้แยกหน้า

ค่าเหล่านี้เป็นแนวทางของคอร์สนี้ ปรับได้ แต่ทั้ง deck ต้องใช้ค่าเดียวกัน ค่าละเอียดอยู่ใน Template 2 แล้ว ไม่ต้องจำ

#### 4. ปิดได้เสมอ

บางคนตั้งเครื่องให้ **ลดการเคลื่อนไหว** (Reduce motion) เพราะ Motion ทำให้เวียนหัว deck ที่ดีต้องปิด Motion ให้เองเมื่อเจอเครื่องแบบนี้ และมีปุ่มเปิดปิดเอง (ไฟล์ตัวอย่างใช้ปุ่ม `M`)

ตอนปิด Motion ทุกชิ้นยังโผล่ตามลำดับเหมือนเดิม แค่ไม่ขยับระหว่างทาง

#### 5. Motion Plan

เขียน Motion Plan ก่อนสั่ง Claude ทุกครั้ง ตารางนี้คือสิ่งที่ Claude ต้องการ

```
MOTION PLAN — [ชื่อ deck]
หน้า | กดครั้งที่ | อะไรโผล่หรือเปลี่ยน | แบบ | เหตุผล (ถ้าไม่มี ผู้ฟังจะ...)
```

หน้าที่ไม่ต้องมี Motion ให้เขียนว่า "ไม่มี" ด้วย Claude จะได้ไม่ใส่เพิ่มเอง

---

### 💬 Prompt สำเร็จรูป

#### Template 1: ร่าง Motion Plan

```prompt claude
นี่คือ Visual Plan ของ deck ฉัน
[วาง Visual Plan]

ช่วยร่าง Motion Plan ตามกติกานี้
- ใช้ได้แค่ 3 แบบ: ปรากฏตามลำดับ · โชว์การเปลี่ยน · คงตำแหน่งข้ามหน้า
- ไม่เกิน 3 ครั้งกดต่อหน้า
- ทุกครั้งต้องมีเหตุผลว่า ถ้าไม่มี Motion นี้ ผู้ฟังจะเข้าใจช้าลงยังไง
- หน้าไหนไม่จำเป็น ให้เขียนว่า "ไม่มี"
ทำตาราง: หน้า / กดครั้งที่ / อะไรโผล่หรือเปลี่ยน / แบบ / เหตุผล
```

#### Template 2: ใส่ Motion ลงในไฟล์

```prompt claude
ช่วยใส่ Motion ในไฟล์ deck นี้ตาม Motion Plan
[แนบไฟล์ deck]
[วาง Motion Plan]

ข้อกำหนด:
1) ชิ้นที่โผล่ตามลำดับ ใส่ data-step="เลขครั้งที่กด" ไม่ต้องย้ายตำแหน่งชิ้นงาน
2) กดถัดไป: ถ้าหน้านั้นยังมีชิ้นที่ไม่โผล่ ให้โผล่ก่อน ครบแล้วค่อยไปหน้าถัดไป
   กดย้อนกลับ: ซ่อนชิ้นล่าสุดก่อน ถ้าย้อนไปหน้าก่อนหน้า ให้หน้านั้นแสดงครบทุกชิ้น
3) ระยะเวลา 0.2–0.4 วินาที ease-out เลื่อนไม่เกิน 16 px ห้ามเด้ง หมุน หรือตัวเลขวิ่ง
4) แท่งกราฟที่ "โชว์การเปลี่ยน" ให้ยืดจากเส้น 0 ไปค่าจริง แท่งลบให้ยืดลง
5) ถ้าเครื่องตั้ง prefers-reduced-motion ให้ปิด Motion ตั้งแต่เปิดไฟล์ และมีปุ่ม M เปิดปิดเอง
   ตอนปิด ชิ้นงานยังโผล่ตามลำดับเหมือนเดิม
6) ตอนสั่งพิมพ์ ให้ทุกชิ้นแสดงครบ
อย่าแก้ส่วนอื่นของไฟล์ ส่งไฟล์ทั้งไฟล์กลับมา
```

#### Template 3: ตรวจ Motion

```prompt claude
ช่วยตรวจ Motion ในไฟล์ deck นี้ เทียบกับ Motion Plan ที่แนบ
[แนบไฟล์ deck]
[วาง Motion Plan]

ตรวจ:
1) มี Motion ที่ไม่อยู่ใน Plan ไหม
2) มีหน้าไหนต้องกดเกิน 3 ครั้ง
3) ระยะเวลาและความเร็วเป็นค่าเดียวกันทั้งไฟล์ไหม
4) ตั้ง prefers-reduced-motion แล้ว ยังมีอะไรขยับอยู่ไหม
5) กดย้อนกลับแล้ว ลำดับถูกไหม
ตอบเป็นตาราง ยังไม่ต้องแก้
```

---

### 💼 ทำไมเรื่องนี้สำคัญในงาน

ในห้องประชุม ถ้าผู้บริหารอ่านล่วงหน้าไปถึงข้อสุดท้ายแล้วถามเรื่องนั้นก่อน เรื่องที่เราเตรียมเล่าตามลำดับจะขาดตอน

ส่วน deck ที่ส่งให้อ่านเองหลังประชุม คนที่กดผ่านเร็วๆ หรือสั่งพิมพ์ ต้องเห็นทุกชิ้นครบ ข้อ 2 และ 6 ใน Template 2 มีไว้เพื่อเรื่องนี้

---

### 🛠️ Workshop 1 — เคส DRIVANA: "Motion Plan ของ deck งบการตลาด"

**ใช้:** deck DRIVANA จากสัปดาห์ที่ 4 · Visual Plan สัปดาห์ที่ 3

**ขั้นตอน:**

1.  **ร่าง Motion Plan เอง** ก่อนใช้ Claude ทีละหน้า ใช้คำถาม "ถ้าไม่มี Motion นี้ ผู้ฟังจะเข้าใจช้าลงไหม"
2.  **ให้ Claude ร่าง** ใช้ Template 1 แล้วเทียบกับของตัวเอง เลือกข้อที่ดีกว่า
3.  **ใส่ Motion** ใช้ Template 2 กับหน้า 1–4 ที่ทำไว้
4.  **ทดสอบ 4 ข้อ** กดไปข้างหน้าจนจบ · กดย้อนจนถึงปก · กด `M` ปิดแล้วกดผ่านอีกรอบ · สั่งพิมพ์เป็น PDF
5.  **ตรวจ** ใช้ Template 3
6.  **เทียบกับไฟล์ตัวอย่าง** และเฉลยด้านล่าง

**เฉลย** (ลองทำเองให้เสร็จก่อนอ่าน)

| หน้า | กดกี่ครั้ง | อะไรโผล่หรือเปลี่ยน | เหตุผล |
| --- | --- | --- | --- |
| ปก · 1 | ไม่มี | — | หน้า 1 คือสิ่งที่ขอ ผู้บริหารต้องเห็นครบทันที |
| 2 | 1 | แท่ง EV ยืดขึ้น | ให้ฟังก่อนว่า segment อื่นแทบไม่โต แล้วค่อยเห็น EV |
| 3 | 1 | ฝั่งสัดส่วนกำไรโผล่ | ให้จำฝั่งยอดคันก่อน ความต่างจะชัดกว่า |
| 4 | 1 | แท่ง EV เปลี่ยนเป็นสีเน้น | เห็นอันดับทั้งหมดก่อน แล้วค่อยถูกชี้ไปที่ EV |
| 5 | 1 | ตารางแยก segment โผล่ | ให้จำตัวเลขหลักก่อน แล้วค่อยดูว่ามาจากไหน |
| 6 | 1 | แท่งครอบครัวโผล่ | ตอบเรื่อง EV ก่อน แล้วค่อยเทียบ |
| 7 | 1 | กล่องถึงเกณฑ์ / ไม่ถึงเกณฑ์ โผล่ | ตกลงเกณฑ์ก่อน แล้วค่อยคุยว่าทำอะไรต่อ |
| 8 | 3 | กล่องขั้นตอนโผล่ทีละกล่อง | เล่าทีละช่วงเวลา |

**สิ่งที่ควรสังเกต:**

- หน้า 1 ไม่มี Motion ตั้งใจ เพราะเป็นหน้าที่ผู้บริหารต้องเห็นครบที่สุด ถ้าซ่อนสิ่งที่ขอไว้ เท่ากับให้ผู้บริหารรอ
- หน้า 4 ใช้การ **เปลี่ยนสี** ไม่ใช่การโผล่ เพราะต้องให้เห็นว่า EV อยู่อันดับสุดท้ายเทียบกับทุก segment ถ้าซ่อนแท่ง EV ไว้ ผู้ฟังจะไม่รู้ว่าอันดับสุดท้ายคือใคร
- ทั้ง deck กดรวมกัน 9 ครั้ง ถ้า Plan ของคุณเกินมากๆ ลองตัดดูอีกรอบ

---

### 🛠️ Workshop 2 — โจทย์ของคุณ: "Motion Plan ของ deck คุณ"

**โจทย์:** ทำ Motion Plan และใส่ Motion ใน deck ของคุณจากสัปดาห์ที่ 4

**ขั้นตอน:**

1.  **ร่าง Motion Plan เอง** ทุกหน้า รวมหน้าที่ "ไม่มี"
2.  **ซ้อมพูดกับ Plan** อ่านออกเสียงหน้าละรอบ ดูว่าจังหวะที่กดตรงกับคำที่พูดไหม
3.  **ใส่ Motion** ใช้ Template 2
4.  **ทดสอบ 4 ข้อ** เดียวกับ Workshop 1
5.  **ให้เพื่อนร่วมงานกดดู** โดยไม่บอกอะไร ถามว่าหน้าไหนรู้สึกช้า หรือหาไม่เจอว่าต้องดูตรงไหน

---

### ✅ Acceptance Criteria

| เกณฑ์ | ผ่าน ✅ | ไม่ผ่าน ❌ |
| --- | --- | --- |
| Quick Win | อธิบายได้ว่า Motion หน้า 2 ช่วยให้ดูอะไร | บอกแค่ว่า "สวยขึ้น" |
| Motion Plan | ทุกครั้งกดมีเหตุผล หน้าที่ไม่มีเขียนว่า "ไม่มี" | มี Motion ทุกหน้าเพราะ "ใส่ได้" |
| ชนิด | ใช้แค่ 3 แบบ ไม่มีเด้ง หมุน ตัวเลขวิ่ง | มีตัวหนังสือบินเข้าหรือกราฟหมุน |
| ปิดได้ | ตั้ง Reduce motion หรือกด M แล้วไม่มีอะไรขยับ แต่ยังโผล่ตามลำดับ | ปิดไม่ได้ หรือปิดแล้วชิ้นงานหาย |
| ย้อนกลับและพิมพ์ | ย้อนกลับถูกลำดับ พิมพ์แล้วเห็นทุกชิ้น | พิมพ์แล้วบางชิ้นหาย |
| โจทย์ของคุณ | ใส่ Motion ครบตาม Plan และมีคนอื่นลองกดแล้ว | ทดสอบเองคนเดียว |

---

### 🚨 Common Errors

| ปัญหาที่เจอบ่อย | สาเหตุ | วิธีแก้ทันที |
| --- | --- | --- |
| Claude ใส่ Motion เกิน Plan | สั่งแค่ "ใส่ animation ให้สวย" | แนบ Motion Plan และเขียน "ห้ามใส่ Motion ที่ไม่อยู่ใน Plan" |
| กดถัดไปแล้วข้ามชิ้นที่ซ่อนไปหน้าใหม่เลย | ไฟล์ไม่ได้นับว่าหน้านี้ยังมีชิ้นรอโผล่ | สั่งแก้ตามข้อ 2 ใน Template 2 |
| ย้อนกลับมาแล้วหน้าว่าง | ย้อนกลับแล้วรีเซ็ตเป็นครั้งกดที่ 0 | สั่ง "ย้อนไปหน้าก่อนหน้า ให้แสดงครบทุกชิ้น" |
| พิมพ์แล้วกราฟหายครึ่งหนึ่ง | ชิ้นที่ยังไม่โผล่โปร่งใสอยู่ | สั่ง "ตอนสั่งพิมพ์ ให้ทุกชิ้นแสดงครบ" |
| แท่งลบยืดขึ้นแทนที่จะยืดลง | ตั้งจุดเริ่มยืดผิดด้าน | สั่ง "แท่งลบให้ยืดจากเส้น 0 ลงล่าง" |
| ฉายแล้วกระตุก | Motion หลายชิ้นพร้อมกันบนเครื่องช้า | ลดชิ้นที่ขยับพร้อมกัน หรือปิด Motion ตอนฉายบนเครื่องนั้น |

---

### 🔎 อยากรู้เพิ่ม (ข้ามได้)

**คำสั่งที่ทำให้ชิ้นงานโผล่และปิด Motion ได้** Claude เขียนให้ตาม Template 2 หน้าตาประมาณนี้ บรรทัดล่างคือส่วนที่ปิด Motion เมื่อเครื่องตั้งให้ลดการเคลื่อนไหว

```
/* ชิ้นที่ยังไม่ถึงคิว: จางและต่ำลงเล็กน้อย */
[data-step] { opacity: 0; transform: translateY(16px);
  transition: opacity .4s ease-out, transform .4s ease-out; }
[data-step].shown { opacity: 1; transform: none; }

/* เครื่องที่ตั้งให้ลดการเคลื่อนไหว: โผล่ทันที ไม่ขยับ */
@media (prefers-reduced-motion: reduce) {
  * { transition: none !important; animation: none !important; }
}
```

---

### 📖 Further Reading

- [MDN — prefers-reduced-motion](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/At-rules/@media/prefers-reduced-motion) — วิธีที่เบราว์เซอร์บอกหน้าเว็บว่าผู้ใช้ตั้งให้ลดการเคลื่อนไหว
