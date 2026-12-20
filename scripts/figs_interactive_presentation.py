"""สร้างภาพ SVG ประกอบบทเรียนคอร์ส Interactive Presentation แล้วแทรกลงไฟล์ Markdown

ในไฟล์ .md ใส่ตัวบอกตำแหน่ง <!-- fig:ชื่อ --> ... <!-- /fig --> สคริปต์จะเขียนทับเนื้อหาระหว่างสองบรรทัดนี้
รันซ้ำได้: python3 scripts/figs_interactive_presentation.py
"""
import re, pathlib

BG, INK, INK2, DATA, ACC, GOOD, BAD, LINE = '#F5F6F8', '#1B1F24', '#5F6773', '#C9CED6', '#E8622C', '#1F9D6B', '#D64545', '#D5D9DF'
W, H, MX, MY = 320, 180, 20, 16          # หน้า 16:9 ย่อจาก 1920×1080 (ขอบ 120/96 → 20/16)
CW = W - 2 * MX                           # พื้นที่เนื้อหากว้าง 280
GUT = 32 / 6                              # ช่องว่างคอลัมน์ 32 px ย่อ 6 เท่า
COL = (CW - 11 * GUT) / 12

def col_x(c):            # ขอบซ้ายของคอลัมน์ที่ c (1–12)
    return MX + (c - 1) * (COL + GUT)

def span(c1, c2):        # x และความกว้างจากคอลัมน์ c1 ถึง c2
    return col_x(c1), col_x(c2) + COL - col_x(c1)

def svg(body, title, w=W, h=H):
    return (f'<svg viewBox="0 0 {w} {h}" role="img" aria-label="{title}" xmlns="http://www.w3.org/2000/svg">'
            f'<title>{title}</title>{body}</svg>')

def page(inner=''):
    return f'<rect x="0.5" y="0.5" width="{W-1}" height="{H-1}" rx="6" fill="{BG}" stroke="{LINE}"/>' + inner

def bar(x, y, w, h, c=DATA, r=1.5):
    return f'<rect x="{x:.1f}" y="{y:.1f}" width="{max(w,0):.1f}" height="{h:.1f}" rx="{r}" fill="{c}"/>'

def text(x, y, s, size=9, c=INK, w=400, anchor='start'):
    return f'<text x="{x:.1f}" y="{y:.1f}" font-size="{size}" fill="{c}" font-weight="{w}" text-anchor="{anchor}">{s}</text>'

# ---------- ส่วนประกอบมาตรฐานของหน้า ----------
def q(c=INK2):        return bar(MX, MY, 70, 5, c)                      # คำถาม (บรรทัดเล็ก)
def src(c=INK2):      return bar(MX, H - MY - 4, 110, 4, c) + bar(W - MX - 6, H - MY - 4, 6, 4, c)


def figure(svgcode, cap, sub=''):
    s = f'<span>{sub}</span>' if sub else ''
    return f'<figure class="fig">{svgcode}<figcaption><b>{cap}</b>{s}</figcaption></figure>'

def row(figs, cls=''):
    return f'<div class="fig-row {cls}">' + ''.join(figs) + '</div>'

# ---------- ภาพหน้าจอจริง ----------
# ไฟล์ภาพสร้างด้วย scripts/shots_interactive_presentation.js (ถ่ายจากไฟล์ตัวอย่าง DRIVANA)
SHOT_DIR = '/courses/interactive-presentation/shots'
def shot(name, alt, w=1600, h=900):
    return f'<img src="{SHOT_DIR}/{name}.webp" alt="{alt}" width="{w}" height="{h}" loading="lazy">'

FIGS = {}

# ===== สัปดาห์ 1 =====
FIGS['w1-anatomy'] = row([
    figure(shot('w1-q', 'คำถาม'), '1 คำถาม', 'ตัวเล็กบนสุด สิ่งที่ผู้ฟังสงสัย'),
    figure(shot('w1-h', 'หัวสไลด์'), '2 หัวสไลด์', 'ตัวใหญ่ คำตอบที่มีตัวเลข'),
    figure(shot('w1-e', 'เนื้อหา'), '3 เนื้อหา', 'หลักฐานที่พิสูจน์หัวสไลด์'),
    figure(shot('w1-s', 'ที่มา'), '4 ที่มา', 'ตัวเล็กล่างสุด ข้อมูลมาจากไหน ปีไหน'),
], 'fig-row--2')

FIGS['w1-ghost'] = row([
    figure(shot('w1-ghost-h', 'อ่านแนวนอน', 2680, 792), 'อ่านแนวนอน', 'หัวสไลด์ 8 หน้าเรียงกัน อ่านต่อกันแล้วได้เรื่องครบ'),
], 'fig-row--1') + row([
    figure(shot('w1-ghost-v', 'อ่านแนวตั้ง'), 'อ่านแนวตั้ง', 'หัวสไลด์ลงไปถึงหลักฐานในหน้าเดียวกัน กราฟพิสูจน์หัวสไลด์ได้'),
], 'fig-row--1')

# ===== สัปดาห์ 2 =====
FIGS['w2-grid'] = row([
    figure(shot('w2-safe', 'ขอบปลอดภัย'), 'ขอบปลอดภัย', 'ส่วนสีส้มอ่อนห้ามวางอะไร · ซ้ายขวา 120 บนล่าง 96'),
    figure(shot('w2-cols', 'Grid 12 คอลัมน์'), 'Grid 12 คอลัมน์', 'แถบสีฟ้าคือคอลัมน์ แบ่งได้ 2, 3, 4, 6 ส่วน'),
    figure(shot('w2-area', 'พื้นที่เนื้อหา'), 'พื้นที่เนื้อหา 1680 × 888', 'ทุกอย่างต้องอยู่ในกรอบเส้นประ'),
], 'fig-row--3')

FIGS['w2-layouts'] = row([
    figure(shot('w2-l-ask', 'สิ่งที่ขอ'), 'สิ่งที่ขอ', 'กล่อง 3 ข้อ'),
    figure(shot('w2-l-big', 'ตัวเลขใหญ่'), 'ตัวเลขใหญ่', 'ตัวเลขฝั่งซ้าย + ตารางเล็กฝั่งขวา'),
    figure(shot('w2-l-chart', 'กราฟ + ข้อสรุป'), 'กราฟ + ข้อสรุป', 'กราฟ 8 คอลัมน์ + ข้อสรุป 4 คอลัมน์'),
    figure(shot('w2-l-two', 'เทียบสองฝั่ง'), 'เทียบสองฝั่ง', '6 + 6 คอลัมน์ เรียงลำดับเดียวกัน'),
    figure(shot('w2-l-steps', 'ขั้นตอน'), 'ขั้นตอน', 'กล่องเรียงซ้ายไปขวา'),
], 'fig-row--3')

FIGS['w2-type'] = row([
    figure(shot('w2-t-q', 'คำถาม'), 'คำถาม 28 px', 'ปกติ สีรอง'),
    figure(shot('w2-t-h', 'หัวสไลด์'), 'หัวสไลด์ 60–64 px', 'หนา ไม่เกิน 2 บรรทัด'),
    figure(shot('w2-t-n', 'ตัวเลขใหญ่'), 'ตัวเลขใหญ่ 160–200 px', 'หนา'),
    figure(shot('w2-t-b', 'เนื้อหา'), 'เนื้อหา 28–32 px', 'ข้อความ ตาราง ป้ายกราฟ'),
    figure(shot('w2-t-s', 'ที่มา'), 'ที่มา 20 px', 'เล็กที่สุดในหน้า'),
], 'fig-row--3')

FIGS['w2-colors'] = row([
    figure(shot('w2-c-bg', 'พื้นหลัง'), 'พื้นหลัง #F5F6F8', 'ทุกหน้า'),
    figure(shot('w2-c-ink', 'ตัวอักษรหลัก'), 'ตัวอักษรหลัก #1B1F24', 'หัวสไลด์ เนื้อหา'),
    figure(shot('w2-c-ink2', 'ตัวอักษรรอง'), 'ตัวอักษรรอง #5F6773', 'คำถาม ที่มา ป้ายกราฟ'),
    figure(shot('w2-c-data', 'ข้อมูลทั่วไป'), 'ข้อมูลทั่วไป #C9CED6', 'แท่งที่ไม่ได้เน้น'),
    figure(shot('w2-c-acc', 'สีเน้น'), 'สีเน้น #E8622C', 'หน้าละ 1–2 จุด'),
    figure(shot('w2-c-gb', 'ดี / ไม่ดี'), 'ดี / ไม่ดี', '#1F9D6B / #D64545 ใช้เมื่อจำเป็น เช่นถึงเกณฑ์ / ไม่ถึงเกณฑ์'),
], 'fig-row--3')

FIGS['w2-wire-p3'] = row([figure(shot('w2-wire-p3', 'หน้า 3 บน Grid 12 คอลัมน์'), 'หน้า 3 จริงเมื่อทำตาม Wireframe', 'แถบสีฟ้าคือ Grid · ฝั่งซ้ายคอลัมน์ 1–6 ฝั่งขวา 7–12 · แท่งลูกค้าครอบครัวเป็นสีเน้นทั้งสองฝั่ง')], 'fig-row--1')

# ===== สัปดาห์ 1 =====
def wire(cols_hint=True, body=''):
    b = page()
    if cols_hint:
        b += ''.join(f'<rect x="{col_x(c):.1f}" y="{MY}" width="{COL:.1f}" height="{H-2*MY}" fill="#2563EB0F"/>' for c in range(1, 13))
    return b + body

def label(x, y, s):
    return text(x, y, s, 6.5, '#2563EB', 600)

# ===== สัปดาห์ 3: ชนิด Visual =====
def icon(kind):
    b = f'<rect x="0.5" y="0.5" width="{W-1}" height="{H-1}" rx="6" fill="#FFFFFF" stroke="{LINE}"/>'
    base = 140
    if kind == 'change':
        b += f'<line x1="30" y1="100" x2="290" y2="100" stroke="{INK}" stroke-width="1.5"/>'
        for i, v in enumerate([-30, 20, 80, 10]):
            x = 45 + i * 62
            b += bar(x, 100 - max(v, 0), 40, abs(v), ACC if i == 2 else DATA)
    elif kind == 'trend':
        pts = [(40, 60), (90, 70), (140, 66), (190, 95), (240, 112), (285, 128)]
        b += f'<polyline points="{" ".join(f"{x},{y}" for x,y in pts)}" fill="none" stroke="{ACC}" stroke-width="3"/>'
        b += f'<line x1="30" y1="{base}" x2="290" y2="{base}" stroke="{LINE}"/>'
    elif kind == 'share':
        for i, v in enumerate([.98, .62, .4, .3]):
            b += bar(60, 30 + i * 30, 220 * v, 18, ACC if i == 0 else DATA) + bar(20, 36 + i * 30, 30, 6, INK2)
    elif kind == 'rank':
        for i, v in enumerate([.95, .6, .27, .16]):
            b += bar(60, 30 + i * 30, 220 * v, 18, ACC if i == 3 else DATA) + bar(20, 36 + i * 30, 30, 6, INK2)
    elif kind == 'funnel':
        for i, (v, c) in enumerate([(1, DATA), (.4, DATA), (.12, ACC), (.1, DATA)]):
            w = 260 * v
            b += bar(160 - w / 2, 28 + i * 34, w, 24, c)
    elif kind == 'scatter':
        import random
        random.seed(3)
        for _ in range(22):
            b += f'<circle cx="{random.uniform(40,280):.0f}" cy="{random.uniform(30,140):.0f}" r="5" fill="{DATA}"/>'
        b += f'<circle cx="250" cy="130" r="6" fill="{ACC}"/>'
        b += f'<line x1="30" y1="150" x2="290" y2="150" stroke="{LINE}"/><line x1="30" y1="20" x2="30" y2="150" stroke="{LINE}"/>'
    elif kind == 'number':
        b += text(160, 108, '+1.98', 64, ACC, 700, 'middle') + bar(100, 124, 120, 6, DATA)
    elif kind == 'steps':
        for i in range(4):
            x = 20 + i * 72
            b += f'<rect x="{x}" y="60" width="62" height="60" rx="6" fill="{BG}" stroke="{ACC if i==0 else LINE}" stroke-width="{2 if i==0 else 1}"/>'
            b += bar(x + 8, 72, 30, 5, ACC if i == 0 else INK2) + bar(x + 8, 86, 44, 6, INK)
            if i < 3:
                b += f'<path d="M{x+64} 90 l6 0" stroke="{INK2}" stroke-width="2"/>'
    return svg(b, kind)

FIGS['w3-visuals'] = row([
    figure(icon('change'), 'เปลี่ยนแปลง', 'แท่งบวกลบ หรือ Waterfall'),
    figure(icon('trend'), 'แนวโน้ม', 'กราฟเส้น'),
    figure(icon('share'), 'สัดส่วน', 'แท่งแนวนอนเรียงลำดับ'),
    figure(icon('rank'), 'อันดับ / เทียบ', 'แท่งแนวนอน มากไปน้อย'),
    figure(icon('funnel'), 'ช่องทางที่หลุด', 'Funnel หรืออัตราแปลงแต่ละขั้น'),
    figure(icon('scatter'), 'ความสัมพันธ์', 'Scatter'),
    figure(icon('number'), 'ตัวเลขเดียว', 'ตัวเลขใหญ่ + ตารางเล็ก'),
    figure(icon('steps'), 'ขั้นตอน / เวลา', 'Timeline กล่องเรียงกัน'),
], 'fig-row--4')

SEG = [('ครอบครัว', 12.7, 20), ('องค์กร', 8.0, 10), ('รถคันแรก', 3.4, 30), ('EV', 2.0, 40)]
PIE = [('รถคันแรก', 30, '#4C78A8'), ('ครอบครัว', 20, '#F58518'), ('EV', 40, '#54A24B'), ('องค์กร', 10, '#B279A2')]

def funnel_fig():
    data = [('องค์กร', 86), ('ครอบครัว', 53), ('รถคันแรก', 43), ('EV', 29)]
    w, h = 480, 200
    b = f'<rect x="0.5" y="0.5" width="{w-1}" height="{h-1}" rx="6" fill="#FFFFFF" stroke="{LINE}"/>'
    for i, (n, v) in enumerate(data):
        y = 24 + i * 42
        on = n == 'EV'
        b += text(130, y + 22, n, 20, ACC if on else INK, 700 if on else 400, 'end')
        b += bar(144, y, 260 * v / 100, 30, ACC if on else DATA)
        b += text(152 + 260 * v / 100, y + 22, f'{v}%', 20, ACC if on else INK, 700 if on else 400)
    return svg(b, 'อัตราจองหลังทดลองขับแยก segment', w, h)

FIGS['w3-funnel'] = row([figure(funnel_fig(), 'หน้า Appendix: จองหลังทดลองขับ', 'จอง ÷ ทดลองขับ เรียงจากมากไปน้อย · EV ต่ำที่สุด 29%')], 'fig-row--1')

# ===== Workshop A =====
def payback_fig():
    w, h = 480, 190
    b = f'<rect x="0.5" y="0.5" width="{w-1}" height="{h-1}" rx="6" fill="#FFFFFF" stroke="{LINE}"/>'
    sc = 60  # px ต่อปี
    x0 = 130
    for i, (n, v, c) in enumerate([('โซน EV', 1.7, ACC), ('ปรับทั้งโชว์รูม', 4.6, DATA)]):
        y = 40 + i * 56
        b += text(x0 - 10, y + 22, n, 13, ACC if i == 0 else INK, 700 if i == 0 else 400, 'end')
        b += bar(x0, y, v * sc, 32, c) + text(x0 + v * sc + 8, y + 22, f'ราว {v} ปี', 12, ACC if i == 0 else INK, 700)
    xl = x0 + 4 * sc
    b += f'<line x1="{xl}" y1="30" x2="{xl}" y2="156" stroke="{INK}" stroke-width="1.5" stroke-dasharray="5 4"/>'
    b += text(xl, 22, 'เกณฑ์บริษัท 4 ปี', 12, INK, 700, 'middle')
    b += ''.join(text(x0 + t * sc, 176, str(t), 10, INK2, 400, 'middle') for t in range(6))
    return svg(b, 'ระยะคืนทุนเทียบเกณฑ์', w, h)

def gp_fig():
    w, h = 480, 210
    b = f'<rect x="0.5" y="0.5" width="{w-1}" height="{h-1}" rx="6" fill="#FFFFFF" stroke="{LINE}"/>'
    sc = 70; zero = 270
    items = [('EV เพิ่ม 86 คัน', 1.29), ('ครอบครัวหาย 26 คัน', -0.988), ('บริการหลังการขาย', 1.10), ('สุทธิต่อปี', 1.402)]
    b += f'<line x1="{zero}" y1="20" x2="{zero}" y2="190" stroke="{INK}"/>'
    for i, (n, v) in enumerate(items):
        y = 28 + i * 42
        c = BAD if v < 0 else (INK if i == 3 else DATA)
        if i == 1: c = ACC
        x = zero if v >= 0 else zero + v * sc
        b += bar(x, y, abs(v) * sc, 26, c)
        b += text(20, y + 18, n, 12, ACC if i == 1 else INK, 700 if i in (1, 3) else 400)
        b += text((x + abs(v) * sc + 6) if v >= 0 else zero + 6, y + 18, f'{v:+.2f} ล้าน'.replace('-', '−'), 12, ACC if i == 1 else INK, 700)
    return svg(b, 'กำไรขั้นต้นที่เปลี่ยนของการปรับทั้งโชว์รูม', w, h)

FIGS['wa-payback'] = row([figure(payback_fig(), 'หน้า 4: ระยะคืนทุนเทียบเกณฑ์', 'แท่งแนวนอน 2 แท่ง + เส้นประที่ 4 ปี')], 'fig-row--1')
FIGS['wa-gp'] = row([figure(gp_fig(), 'หน้า 5: ทำไมยอดคันมากกว่า แต่ไม่คุ้มกว่า', 'ลูกค้าครอบครัวที่หายไปหักกำไรจาก EV ไปเกือบหมด')], 'fig-row--1')


def order_fig():
    w, h = 640, 150
    steps = [('1', 'เราขออะไร', True), ('2', 'ทำไมตอนนี้', False), ('3', 'หลักฐาน 1', False), ('4', 'หลักฐาน 2', False),
             ('5', 'หลักฐาน 3', False), ('6', 'ทางอื่น', False), ('7', 'ความเสี่ยง', False), ('8', 'ทำอะไรต่อ', True)]
    b = f'<rect x="0.5" y="0.5" width="{w-1}" height="{h-1}" rx="6" fill="#FFFFFF" stroke="{LINE}"/>'
    for i, (n, t, key) in enumerate(steps):
        x = 14 + i * 78
        fill = '#FBE3D8' if key else ('#EEF0F3' if i in (2, 3, 4) else BG)
        b += f'<rect x="{x}" y="34" width="68" height="60" rx="6" fill="{fill}" stroke="{ACC if key else LINE}"/>'
        b += text(x + 34, 58, n, 16, ACC if key else INK, 700, 'middle') + text(x + 34, 80, t, 10, INK, 400, 'middle')
    b += f'<path d="M170 106 h226" stroke="{INK2}" stroke-width="1"/><path d="M170 102 v8 M396 102 v8" stroke="{INK2}"/>'
    b += text(283, 124, 'หลักฐาน 3 ข้อ ข้อละหน้า', 10, INK2, 400, 'middle')
    b += text(48, 124, 'ขอก่อน', 10, ACC, 600, 'middle') + text(594, 124, 'ย้ำสิ่งที่ขอ', 10, ACC, 600, 'middle')
    return svg(b, 'ลำดับเรื่อง 8 หน้า', w, h)

FIGS['w1-order'] = row([figure(order_fig(), 'ลำดับเรื่องขออนุมัติ 8 หน้า', 'เปิดและปิดด้วยสิ่งที่ขอ ตรงกลางคือหลักฐาน')], 'fig-row--1')

def source_fig():
    w, h = 640, 120
    parts = [('ที่มา:', INK2, 'คำนำ'), ('ระบบขาย DRIVANA', ACC, 'ระบบ/หน่วยงาน'), ('กำไรขั้นต้นต่อ segment', INK, 'ชื่อข้อมูล'),
             ('ปี 2025', ACC, 'ปีของข้อมูล'), ('· (ข้อมูลสมมติ)', INK2, 'หมายเหตุ')]
    widths = [50, 140, 170, 60, 130]
    b = f'<rect x="0.5" y="0.5" width="{w-1}" height="{h-1}" rx="6" fill="#FFFFFF" stroke="{LINE}"/>'
    x = 24
    for (t, c, lab), wd in zip(parts, widths):
        b += f'<rect x="{x}" y="30" width="{wd-6}" height="32" rx="4" fill="{BG}" stroke="{c}"/>'
        b += text(x + (wd - 6) / 2, 51, t, 11, c if c != INK2 else INK, 600, 'middle')
        b += f'<path d="M{x+(wd-6)/2} 64 v10" stroke="{c}"/>' + text(x + (wd - 6) / 2, 90, lab, 10, INK2, 400, 'middle')
        x += wd
    return svg(b, 'ส่วนประกอบบรรทัดที่มา', w, h)

FIGS['w3-source'] = row([figure(source_fig(), 'บรรทัดที่มา 5 ส่วน', 'ส่วนที่ลืมบ่อยที่สุดคือปีของข้อมูล')], 'fig-row--1')

def wa_wire_p4():
    b = q() + label(MX + 74, MY + 5, 'คำถาม · คอลัมน์ 1–12')
    b += bar(MX, MY + 11, span(1, 12)[1] * .7, 8, INK) + bar(MX, MY + 23, span(1, 12)[1] * .85, 8, INK) + label(MX + 245, MY + 18, 'หัวสไลด์ 2 บรรทัด')
    x, w = span(1, 8)
    sc = (w - 40) / 5
    b += bar(x + 30, 66, 1.7 * sc, 16, ACC) + bar(x + 30, 92, 4.6 * sc, 16, DATA)
    b += bar(x, 71, 24, 5, INK2) + bar(x, 97, 24, 5, INK2)
    lx = x + 30 + 4 * sc
    b += f'<line x1="{lx:.1f}" y1="58" x2="{lx:.1f}" y2="118" stroke="{INK}" stroke-dasharray="3 2"/>'
    b += label(x, 136, 'กราฟ คอลัมน์ 1–8 · เส้นประ 4 ปี')
    x2, w2 = span(9, 12)
    b += bar(x2, 68, w2, 6, INK) + bar(x2, 82, w2 * .8, 4, DATA) + bar(x2, 96, w2, 6, INK) + bar(x2, 110, w2 * .7, 4, DATA)
    b += label(x2, 136, 'ข้อสรุป 9–12')
    b += src()
    return svg(wire(body=b), 'Wireframe หน้า 4')

FIGS['wa-wire-p4'] = row([figure(wa_wire_p4(), 'Wireframe หน้า 4', 'สีเน้นที่แท่งโซน EV · เส้นเกณฑ์สีตัวอักษรหลัก')], 'fig-row--1')


# ===================== Phase 2 =====================
def card(w=W, h=H, fill='#FFFFFF'):
    return f'<rect x="0.5" y="0.5" width="{w-1}" height="{h-1}" rx="6" fill="{fill}" stroke="{LINE}"/>'

def timing_fig():
    w, h = 480, 140
    b = card(w, h)
    x0, sc = 40, 400  # 1 วินาที = 400 px
    b += f'<line x1="{x0}" y1="80" x2="{x0+sc}" y2="80" stroke="{INK2}"/>'
    b += ''.join(f'<line x1="{x0+t*sc}" y1="76" x2="{x0+t*sc}" y2="84" stroke="{INK2}"/>' + text(x0 + t * sc, 100, f'{t:.1f} วิ', 11, INK2, 400, 'middle') for t in (0, .2, .4, .6, .8, 1.0))
    b += bar(x0 + .2 * sc, 60, .2 * sc, 16, ACC, 3) + text(x0 + .3 * sc, 52, 'ใช้ช่วงนี้', 12, ACC, 700, 'middle')
    b += bar(x0 + .6 * sc, 60, .4 * sc, 16, DATA, 3) + text(x0 + .8 * sc, 52, 'ช้าจนต้องรอ', 12, INK2, 600, 'middle')
    b += text(x0, 126, 'ต่ำกว่า 0.2 วิ แทบไม่เห็นว่าขยับ', 11, INK2)
    return svg(b, 'ระยะเวลาของ Motion', w, h)

FIGS['w5-timing'] = row([figure(timing_fig(), 'ระยะเวลาที่คอร์สนี้ใช้', 'ไม่ถึงครึ่งวินาที (0.2–0.4) เร็วตอนเริ่ม แล้วค่อยๆ ช้าลงตอนจบ')], 'fig-row--1')

# ===================== Phase 3 =====================
# ===== ภาพหน้าจอจริง Phase 3–4 =====
M3 = (2016, 408)
FIGS['w7-patterns'] = row([
    figure(shot('w7-p-tip', 'Tooltip'), 'Tooltip', 'ชี้แท่ง EV (แท่งล่างสุด) แล้วเห็นตัวเลขละเอียด หน้าหลักไม่รก'),
    figure(shot('w7-p-drill', 'Drill-down'), 'Drill-down', 'กดแท่ง EV แล้วไปหน้า Funnel ของ EV'),
    figure(shot('w7-p-back', 'ทางกลับ 3 ทาง'), 'ทางกลับ 3 ทาง', 'ปุ่ม ← ภาพรวม · Esc · ปุ่ม Back ของเบราว์เซอร์'),
], 'fig-row--3')

FIGS['w7-input'] = row([
    figure(shot('w7-i-mouse', 'เมาส์', 1120, 630), 'เมาส์', 'ชี้ค้างไว้ Tooltip ขึ้น คลิกเพื่อเจาะดู'),
    figure(shot('w7-i-touch', 'มือถือ', 1688, 780), 'มือถือ', 'ไม่มีการชี้ จึงแบ่งเป็นแตะ 2 ครั้ง (วงกลมคือจุดที่แตะครั้งแรก)'),
], 'fig-row--2')

FIGS['w8-slider'] = row([
    figure(shot('w8-s-value', 'ค่าปัจจุบันตัวใหญ่'), 'ค่าปัจจุบันตัวใหญ่', 'รู้ทันทีว่ากำลังลองค่าไหน'),
    figure(shot('w8-s-mark', 'เครื่องหมายข้อเสนอ'), 'เครื่องหมายข้อเสนอ', 'ลากไปถึง 3.6 ล้านแล้ว ก็ยังเห็นค่าที่เสนอ 2.4 ล้าน'),
    figure(shot('w8-s-warn', 'เตือนเมื่อเกินช่วงที่ทดลอง'), 'เตือนเมื่อเกินช่วงที่ทดลอง', 'เกิน 2 ล้านต่อ segment ตัวเลขเชื่อได้น้อยลง'),
], 'fig-row--3')

FIGS['w8-explain'] = row([
    figure(shot('w8-e-1', 'ขั้น 1'), 'ขั้น 1', 'รถคันแรก −1.85 ล้าน มีแท่งเดียวบนจอ'),
    figure(shot('w8-e-3', 'ขั้น 3'), 'ขั้น 3', 'ต่อด้วย EV −0.90 แล้วครอบครัว +3.65 ก้อนใหญ่ที่สุด'),
    figure(shot('w8-e-5', 'ขั้น 5'), 'ขั้น 5', 'องค์กร +1.08 แล้วจบที่รวม +1.98 สีเน้น'),
], 'fig-row--3')

DB = (1600, 1169)
FIGS['w9-parts'] = row([
    figure(shot('w9-filter', 'ตัวกรอง', *DB), 'ตัวกรอง', 'เลือกโชว์รูมและช่วงเวลา ทุกส่วนเปลี่ยนตาม'),
    figure(shot('w9-kpi', 'KPI 4 ตัว', *DB), 'KPI 4 ตัว', 'ตัวเลขที่ผู้บริหารถามบ่อยที่สุด อยู่บนสุด'),
    figure(shot('w9-insight', 'ข้อความสรุป', *DB), 'ข้อความสรุป', 'ประโยคเดียว เปลี่ยนตามตัวกรอง'),
    figure(shot('w9-cross', 'กดกราฟเพื่อกรอง', *DB), 'กดกราฟเพื่อกรอง', 'กดแท่งโชว์รูม 3 กราฟรายเดือนเหลือแค่โชว์รูม 3'),
], 'fig-row--2')

FIGS['wc-parts'] = row([
    figure(shot('wc-preset', 'ปุ่มทางเลือก'), 'ปุ่มทางเลือก', 'กดแล้วช่องเลื่อนทุกช่องไปที่ค่าของทางนั้น'),
    figure(shot('wc-need', 'จุดคุ้มทุน'), 'จุดคุ้มทุน', 'กรณีครึ่งเดียว ขาย EV เพิ่มแค่ 15 คันก็คืนทุนใน 4 ปี'),
], 'fig-row--2') + \
    row([figure(shot('wc-payback', 'ระยะคืนทุนเทียบเกณฑ์', *M3), 'ระยะคืนทุนเทียบเกณฑ์', 'โซน EV 1.7 ปี · ครึ่งเดียว 3.3 ปี · ทั้งโชว์รูม 4.6 ปี เกินเกณฑ์ 4 ปี')], 'fig-row--1')

FIGS['w10-screens'] = row([
    figure(shot('w10-s-proj', 'โปรเจกเตอร์ 4:3', 1024, 768), 'โปรเจกเตอร์ 4:3', 'แถบมืดบนล่าง หน้ายังครบ'),
    figure(shot('w10-s-wide', 'จอกว้าง 21:9 ที่ถูก', 2100, 900), 'จอกว้าง 21:9 ที่ถูก', 'แถบมืดซ้ายขวา หน้ายังครบ'),
    figure(shot('w10-s-cut', 'จอกว้าง 21:9 ที่ผิด', 2100, 900), 'จอกว้าง 21:9 ที่ผิด', 'ย่อตามความกว้างอย่างเดียว บรรทัดที่มาและเลขหน้าหายไป'),
    figure(shot('w10-s-phone', 'มือถือแนวนอน', 1688, 780), 'มือถือแนวนอน', 'หน้าเล็กสุดที่ยังต้องอ่านได้'),
], 'fig-row--2')

A = (960, 540)
FIGS['w10-a11y'] = row([
    figure(shot('w10-a-lo', 'ตัวอักษรจางเกิน', *A), 'ตัวอักษรจางเกิน', 'บรรทัดที่มาสีเทาอ่อนบนพื้นเทา อ่านยากโดยเฉพาะบนโปรเจกเตอร์'),
    figure(shot('w10-a-hi', 'ตัวอักษรอ่านชัด', *A), 'ตัวอักษรอ่านชัด', 'สีเทาเข้มของ DRIVANA ใช้กับตัวอักษรเล็กได้'),
    figure(shot('w10-a-noring', 'กรอบ Focus หายไป', 840, 280), 'กรอบ Focus หายไป', 'กด Tab มาที่ปุ่ม → แล้ว แต่ไม่มีอะไรบอกว่าอยู่ที่ปุ่มไหน'),
    figure(shot('w10-a-ring', 'กรอบ Focus ชัด', 840, 280), 'กรอบ Focus ชัด', 'กรอบสีเน้นรอบปุ่ม → ที่เลือกอยู่'),
], 'fig-row--2')

def size_fig():
    w, h = 480, 190
    b = card(w, h)
    x0, k = 150, 300 / 6.0          # 6 MB = 300 px
    rows = [('deck สัปดาห์ที่ 4', 0.03, DATA, '30 KB'), ('deck ฉบับสมบูรณ์', 0.15, INK2, '152 KB'), ('ฝังภาพปกขนาดเต็ม', 6.0, BAD, '6 MB')]
    for i, (n, v, c, lab) in enumerate(rows):
        y = 34 + i * 44
        b += text(x0 - 10, y + 20, n, 14, INK, 400, 'end') + bar(x0, y, max(v * k, 3), 28, c)
        b += text(x0 + max(v * k, 3) + 8, y + 20, lab, 15, c if c != DATA else INK, 700) if v < 5 else text(x0 + v * k - 8, y + 20, lab, 15, '#FFFFFF', 700, 'end')
    b += f'<line x1="{x0 + 2*k}" y1="24" x2="{x0 + 2*k}" y2="166" stroke="{INK}" stroke-width="2" stroke-dasharray="5 4"/>'
    b += text(x0 + 2 * k, 182, 'เกณฑ์ของคอร์ส 2 MB', 14, INK, 700, 'middle')
    return svg(b, 'ขนาดไฟล์', w, h)

FIGS['w10-size'] = row([figure(size_fig(), 'ขนาดไฟล์เทียบเกณฑ์ 2 MB', 'deck ที่ฝังฟอนต์แล้วยังเล็กกว่าเกณฑ์มาก · ภาพที่ไม่ได้ลดขนาดทำให้เกินเกณฑ์')], 'fig-row--1')

FIGS['w11-deliver'] = row([
    figure(shot('w11-offline', 'เปิดได้แม้ไม่มีเน็ต'), 'เปิดได้แม้ไม่มีเน็ต', 'ถ่ายตอนตัดเน็ตทั้งหมด ฟอนต์และภาพยังครบ เพราะอยู่ในไฟล์'),
    figure(shot('w11-present', 'โหมดผู้นำเสนอ'), 'โหมดผู้นำเสนอ', 'จอของเรา เห็นเวลา โน้ต และหน้าถัดไป · ผู้ชมเห็นแต่สไลด์อีกจอหนึ่ง'),
    figure(shot('w11-source', 'ใครก็เปิดดูโค้ดได้'), 'ใครก็เปิดดูโค้ดได้', 'โน้ตผู้พูดที่ซ่อนจากหน้าจอ ยังอ่านได้ในไฟล์'),
], 'fig-row--3') + \
    row([figure(shot('w11-pdf', 'ส่งออก PDF', 2680, 1176), 'ส่งออก PDF', 'หน้าละแผ่น ทุกชิ้นโผล่ครบ deck DRIVANA ได้ 10 หน้า')], 'fig-row--1')

PLAN = [('ปก', 20), ('1', 60), ('2', 60), ('3', 70), ('4', 70), ('5', 90), ('6', 70), ('7', 80), ('8', 50)]
def plan_fig():
    w, h = 480, 126
    b = card(w, h)
    x, k = 20, 440 / 600          # 10 นาที = 440 px
    for i, (n, sec) in enumerate(PLAN):
        c = ACC if n == '5' else (INK2 if i % 2 else DATA)
        b += f'<rect x="{x:.1f}" y="40" width="{sec*k:.1f}" height="44" fill="{c}"/>'
        if n != 'ปก': b += text(x + sec * k / 2, 68, n, 15, '#FFFFFF' if c != DATA else INK, 700, 'middle')
        x += sec * k
    b += f'<rect x="{x:.1f}" y="40" width="{30*k:.1f}" height="44" fill="#FFFFFF" stroke="{INK2}" stroke-dasharray="3 3"/>'
    for m in range(0, 11, 2):
        b += text(20 + m * 60 * k, 108, f'{m}', 14, INK2, 400, 'middle')
    return svg(b, 'แผนเวลา', w, h)

FIGS['wd-plan'] = row([figure(plan_fig(), 'แผนเวลา 9 นาทีครึ่ง', 'แกนล่างเป็นนาที · ช่องแรกสุดคือปก 20 วินาที · หน้า 5 ใช้นานที่สุด 90 วินาที · ช่องเส้นประท้ายสุดคือเวลาเผื่อ 30 วินาที')], 'fig-row--1')

# ===== ภาพหน้าจอจริง สัปดาห์ 3–5 และ Workshop B =====
M3, M2, M9 = (2016, 408), (1352, 408), (2016, 1176)     # ขนาดภาพที่รวมหลายจังหวะ (3 ภาพ / 2 ภาพ / 3×3)
FIGS['w3-makeover'] = row([
    figure(shot('w3-mk-0', 'ก่อนปรับ', 1280, 720), 'ก่อนปรับ', 'วงกลมสีรุ้ง + legend'),
    figure(shot('w3-mk-1', 'ขั้น 1', 1280, 720), 'ขั้น 1 เปลี่ยนชนิด', 'แท่งแนวนอน'),
    figure(shot('w3-mk-2', 'ขั้น 2', 1280, 720), 'ขั้น 2 เรียงลำดับ', 'มากไปน้อย'),
    figure(shot('w3-mk-3', 'ขั้น 3', 1280, 720), 'ขั้น 3 ตัดสิ่งที่ไม่ช่วย', 'ไม่มีเส้น Grid และแกนตัวเลข'),
    figure(shot('w3-mk-4', 'ขั้น 4', 1280, 720), 'ขั้น 4 ป้ายที่ตัวข้อมูล', 'ไม่ต้องมี legend'),
    figure(shot('w3-mk-6', 'ขั้น 5–6', 1280, 720), 'ขั้น 5–6 สีเน้น + หัวสไลด์ + ที่มา', 'เน้น EV แท่งเดียว'),
], 'fig-row--3')

FIGS['w4-scale'] = row([
    figure(shot('w4-s-laptop', 'โน้ตบุ๊ก 16:10', 1440, 900), 'โน้ตบุ๊ก 16:10', 'เหลือแถบมืดบนล่างเล็กน้อย'),
    figure(shot('w4-s-wide', 'จอกว้าง 21:9', 2100, 900), 'จอกว้าง 21:9', 'เหลือแถบมืดซ้ายขวา'),
    figure(shot('w4-s-phone', 'มือถือแนวตั้ง'), 'มือถือแนวตั้ง', 'หน้าเล็กมาก ให้หมุนจอเป็นแนวนอน'),
], 'fig-row--3')

FIGS['w4-parts'] = row([
    figure(shot('w4-p-style', 'Design Spec ในโค้ด'), '1 Design Spec', 'สีและตัวอักษรเป็นตัวแปร CSS ชุดเดียว บนสุดของไฟล์'),
    figure(shot('w4-p-stage', 'เวที 1920×1080'), '2 เวที 1920×1080', 'กรอบเดียว แล้วคำนวณย่อขยายตามจอ'),
    figure(shot('w4-p-slides', 'หน้า'), '3 หน้า', 'หนึ่งหน้าคือหนึ่ง section มีคำถาม หัวสไลด์ เนื้อหา ที่มา'),
    figure(shot('w4-p-script', 'Script'), '4 Script', 'ปุ่มคีย์บอร์ดเปลี่ยนหน้า เต็มจอ เปิดตัวช่วย'),
], 'fig-row--2')

FIGS['w4-rounds'] = row([
    figure(shot('w4-r-1', 'รอบ 1', *M9), 'รอบ 1 โครง + 3 หน้า', 'ทำแค่ปก หน้า 1 และหน้า 2 ช่องเส้นประคือหน้าที่ยังไม่ทำ'),
    figure(shot('w4-r-2', 'รอบ 2', *M9), 'รอบ 2 หน้าที่เหลือ', 'ใช้โครงเดิม 3 หน้าแรกไม่แตะ (สีจาง)'),
    figure(shot('w4-r-3', 'รอบ 3', *M9), 'รอบ 3 ตรวจ', 'ตรวจทุกหน้ากับ Checklist แล้วแก้ทีละจุด'),
], 'fig-row--3')

FIGS['w5-good'] = row([figure(shot('w5-g-build', 'ปรากฏตามลำดับ', *M3), 'ปรากฏตามลำดับ', 'กดทีละครั้ง กล่องโผล่ทีละกล่องตามจังหวะที่พูด (ซ้ายไปขวา = ลำดับเวลา)')], 'fig-row--1') + \
    row([figure(shot('w5-g-grow', 'โชว์การเปลี่ยน', *M3), 'โชว์การเปลี่ยน', 'แท่ง EV ยืดจาก 0 ไปค่าจริง ตอนหัวสไลด์พูดถึงยอดที่เพิ่ม')], 'fig-row--1') + \
    row([figure(shot('w5-g-keep', 'คงตำแหน่ง', *M2), 'คงตำแหน่ง', 'ตารางโผล่ข้างๆ ตัวเลขใหญ่อยู่ที่เดิม ผู้ฟังไม่ต้องหาใหม่')], 'fig-row--1')

FIGS['w5-bad'] = row([figure(shot('w5-b-bounce', 'เด้ง หมุน บินเข้า', *M3), 'เด้ง หมุน บินเข้า', 'แท่ง EV หมุนบินเข้ามา ดึงสายตาไปที่การเคลื่อนไหว ไม่ใช่ข้อมูล')], 'fig-row--1') + \
    row([figure(shot('w5-b-all', 'ทุกอย่างขยับพร้อมกัน', *M3), 'ทุกอย่างขยับพร้อมกัน', 'ทั้งหน้าลอยเข้ามาพร้อมกัน ไม่รู้ว่าต้องดูอะไรก่อน')], 'fig-row--1') + \
    row([figure(shot('w5-b-count', 'ตัวเลขวิ่ง', *M3), 'ตัวเลขวิ่ง', 'ผู้ฟังต้องรอ และเห็นตัวเลขผิดระหว่างทาง')], 'fig-row--1')

DECKMAP = [('ปก · ภาพประกอบ', 'ไม่มี Motion'), ('หน้า 1', 'ไม่มี Motion'), ('หน้า 2', 'Motion: ทีละชิ้น'), ('หน้า 3', 'Motion: ทีละชิ้น'),
           ('หน้า 4', 'Motion: เปลี่ยนสี'), ('หน้า 5', 'Motion: ทีละชิ้น'), ('หน้า 6', 'Motion: ทีละชิ้น'), ('หน้า 7', 'Motion: ทีละชิ้น'), ('หน้า 8', 'Motion: ทีละชิ้น')]
FIGS['wb-map'] = row([figure(shot(f'deck-{i}', cap), cap, sub) for i, (cap, sub) in enumerate(DECKMAP)], 'fig-row--3')

# ===== สัปดาห์ 6: ภาพจากเครื่องมือสร้างภาพ วางลงใน deck DRIVANA จริง =====
FIGS['w6-use'] = row([
    figure(shot('w6-u-cover', 'ปก'), 'ปก', 'ภาพอยู่ฝั่งขวา หัวเรื่องอยู่ฝั่งซ้าย'),
    figure(shot('w6-u-section', 'หน้าคั่นส่วน'), 'หน้าคั่นส่วน', 'ภาพเต็มหน้า มีชั้นสีเข้มทับให้อ่านชื่อส่วน'),
    figure(shot('w6-u-concept', 'ภาพแนวคิด'), 'ภาพแนวคิด', 'ช่วยให้เห็นสิ่งที่ยังไม่มีจริง เช่น ผังโซน EV'),
    figure(shot('w6-u-data', 'อย่าใช้แทนข้อมูล'), '❌ อย่าใช้แทนข้อมูล', 'ตัวเลขในภาพวาดไม่ตรงกับข้อมูลจริง ตัวเลขต้องเป็นกราฟ'),
], 'fig-row--2')

FIGS['w6-compose'] = row([
    figure(shot('w6-c-space', 'เว้นที่ว่าง'), 'สั่งให้เว้นที่ว่าง', 'บอกในคำสั่งว่าซีกซ้ายต้องโล่ง กรอบเส้นประคือที่วางหัวเรื่อง'),
    figure(shot('w6-c-shade', 'ไล่สีพื้นทับ'), 'ไล่สีพื้นทับ', 'ตัวหนังสืออ่านชัด แม้ภาพมีรายละเอียด'),
    figure(shot('w6-c-text', 'มีตัวหนังสือในภาพ'), '❌ มีตัวหนังสือในภาพ', 'ป้ายในภาพชนหัวเรื่อง และแก้ข้อความไม่ได้ ใส่ข้อความด้วย HTML แทน'),
    figure(shot('w6-c-busy', 'ภาพรก'), '❌ ภาพรกแย่งสายตา', 'สีเยอะ มีส้มหลายจุด ชนกับสีเน้นของ deck'),
], 'fig-row--2')

# ---------- แทรกลงไฟล์ ----------
ROOT = pathlib.Path(__file__).resolve().parent.parent / 'content/courses/interactive-presentation'
pat = re.compile(r'<!-- fig:([\w-]+) -->.*?<!-- /fig -->', re.S)
used = set()
for md in sorted(ROOT.rglob('*.md')):
    s = md.read_text(encoding='utf8')
    def rep(m):
        used.add(m.group(1))
        return f'<!-- fig:{m.group(1)} -->\n{FIGS[m.group(1)]}\n<!-- /fig -->'
    n = pat.sub(rep, s)
    if n != s:
        md.write_text(n, encoding='utf8'); print('updated', md.relative_to(ROOT))
print('unused:', sorted(set(FIGS) - used))
