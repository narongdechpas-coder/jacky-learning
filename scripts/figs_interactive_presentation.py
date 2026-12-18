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
def head(c=INK, lines=2):
    return ''.join(bar(MX, MY + 11 + i * 12, 230 if i == 0 else 150, 8, c) for i in range(lines))
def src(c=INK2):      return bar(MX, H - MY - 4, 110, 4, c) + bar(W - MX - 6, H - MY - 4, 6, 4, c)
def chart_bars(x, y, w, h, vals, acc=None, c=DATA):
    n = len(vals); g = w / n; out = ''
    for i, v in enumerate(vals):
        bh = h * v
        out += bar(x + i * g + g * 0.18, y + h - bh, g * 0.64, bh, ACC if i == acc else c)
    return out

def anatomy(hl):
    c = lambda k: ACC if k == hl else None
    body = page(q(c('q') or INK2) + head(c('h') or INK) +
                chart_bars(MX, 56, 180, 90, [.35, .5, 1, .3], c=c('e') or DATA) +
                ''.join(bar(220, 70 + i * 14, 80, 5, c('e') or DATA) for i in range(3)) +
                src(c('s') or INK2))
    return body

def figure(svgcode, cap, sub=''):
    s = f'<span>{sub}</span>' if sub else ''
    return f'<figure class="fig">{svgcode}<figcaption><b>{cap}</b>{s}</figcaption></figure>'

def row(figs, cls=''):
    return f'<div class="fig-row {cls}">' + ''.join(figs) + '</div>'

FIGS = {}

# ===== สัปดาห์ 1 =====
FIGS['w1-anatomy'] = row([
    figure(svg(anatomy('q'), 'คำถาม'), '1 คำถาม', 'ตัวเล็กบนสุด สิ่งที่ผู้ฟังสงสัย'),
    figure(svg(anatomy('h'), 'หัวสไลด์'), '2 หัวสไลด์', 'ตัวใหญ่ คำตอบที่มีตัวเลข'),
    figure(svg(anatomy('e'), 'เนื้อหา'), '3 เนื้อหา', 'หลักฐานที่พิสูจน์หัวสไลด์'),
    figure(svg(anatomy('s'), 'ที่มา'), '4 ที่มา', 'ตัวเล็กล่างสุด ข้อมูลมาจากไหน ปีไหน'),
], 'fig-row--4')

def mini(kind):
    """หน้าย่อของแต่ละ Layout"""
    b = q() + head()
    if kind == 'ask':
        b += ''.join(bar(col_x(1 + i * 4), 62, span(1, 4)[1], 70, '#FFFFFF') + bar(col_x(1 + i * 4), 62, span(1, 4)[1], 3, ACC if i == 0 else DATA)
                     + bar(col_x(1 + i * 4) + 8, 76, 50, 6, INK) + bar(col_x(1 + i * 4) + 8, 90, 60, 4, DATA) + bar(col_x(1 + i * 4) + 8, 98, 45, 4, DATA) for i in range(3))
    elif kind == 'big':
        b += text(MX, 112, '+1.98', 44, ACC, 700) + bar(MX, 124, 110, 5, DATA)
        x, w = span(7, 12)
        b += ''.join(bar(x, 66 + i * 14, w, 1, LINE) + bar(x, 60 + i * 14, w * 0.45, 4, DATA) + bar(x + w - 30, 60 + i * 14, 30, 4, DATA) for i in range(5))
    elif kind == 'chart':
        x, w = span(1, 8)
        b += chart_bars(x, 56, w, 92, [.3, .45, 1, .25], acc=2)
        x2, w2 = span(9, 12)
        b += bar(x2, 66, w2, 6, INK) + bar(x2, 80, w2 * .8, 4, DATA) + bar(x2, 88, w2 * .7, 4, DATA)
    elif kind == 'two':
        for side, (c1, c2) in enumerate([(1, 6), (7, 12)]):
            x, w = span(c1, c2)
            b += bar(x, 60, 60, 5, INK)
            vals = [.5, .7, .55, .28] if side == 0 else [.4, .98, .31, .31]
            b += ''.join(bar(x + 30, 72 + i * 16, (w - 50) * v, 9, ACC if i == 1 else DATA) + bar(x, 74 + i * 16, 24, 4, INK2) for i, v in enumerate(vals))
    elif kind == 'steps':
        b += ''.join(bar(col_x(1 + i * 3), 62, span(1, 3)[1], 76, '#FFFFFF') + (f'<rect x="{col_x(1+i*3):.1f}" y="62" width="{span(1,3)[1]:.1f}" height="76" rx="2" fill="none" stroke="{ACC}" stroke-width="1.5"/>' if i == 0 else '')
                     + bar(col_x(1 + i * 3) + 6, 72, 20, 4, ACC if i == 0 else INK2) + bar(col_x(1 + i * 3) + 6, 84, 44, 6, INK) + bar(col_x(1 + i * 3) + 6, 96, 50, 4, DATA) for i in range(4))
    return svg(page(b + src()), kind)

def grid_fig(part):
    b = page()
    if part in ('safe', 'area'):
        b += f'<rect x="{MX}" y="{MY}" width="{CW}" height="{H-2*MY}" fill="{"#E8622C22" if part=="area" else "none"}" stroke="{ACC}" stroke-dasharray="4 3"/>'
    if part == 'safe':
        b += text(MX / 2, H / 2 + 4, '120', 10, INK2, 700, 'middle') + text(W - MX / 2, H / 2 + 4, '120', 10, INK2, 700, 'middle')
        b += text(W / 2, MY - 4, '96', 10, INK2, 700, 'middle') + text(W / 2, H - 3, '96', 10, INK2, 700, 'middle')
    if part == 'cols':
        b += ''.join(f'<rect x="{col_x(c):.1f}" y="{MY}" width="{COL:.1f}" height="{H-2*MY}" fill="#2563EB1F" stroke="#2563EB66" stroke-width=".6"/>' + text(col_x(c) + COL / 2, MY + 14, str(c), 9, '#2563EB', 700, 'middle') for c in range(1, 13))
        b += text(W / 2, H - 3, 'ช่องว่าง 32 px', 10, INK2, 600, 'middle')
    if part == 'area':
        b += text(W / 2, H / 2 + 7, '1680 × 888', 22, ACC, 700, 'middle')
    return svg(b, part)

FIGS['w2-grid'] = row([
    figure(grid_fig('safe'), 'ขอบปลอดภัย', 'ซ้ายขวา 120 · บนล่าง 96'),
    figure(grid_fig('cols'), 'Grid 12 คอลัมน์', 'แบ่งได้ 2, 3, 4, 6 ส่วน'),
    figure(grid_fig('area'), 'พื้นที่เนื้อหา', 'ทุกอย่างต้องอยู่ในกรอบนี้'),
], 'fig-row--3')

FIGS['w2-layouts'] = row([
    figure(mini('ask'), 'สิ่งที่ขอ', 'กล่อง 3 ข้อ'),
    figure(mini('big'), 'ตัวเลขใหญ่', 'ตัวเลข 6 คอลัมน์ + ตารางเล็ก'),
    figure(mini('chart'), 'กราฟ + ข้อสรุป', 'กราฟ 8 + ข้อสรุป 4 คอลัมน์'),
    figure(mini('two'), 'เทียบสองฝั่ง', '6 + 6 คอลัมน์ ลำดับเดียวกัน'),
    figure(mini('steps'), 'ขั้นตอน', 'กล่องเรียงซ้ายไปขวา'),
], 'fig-row--5')

def type_fig(level):
    hl = lambda k, d: ACC if k == level else d
    b = bar(MX, MY, 70, 5, hl('q', INK2))
    b += bar(MX, MY + 11, 230, 9, hl('h', INK)) + bar(MX, MY + 24, 150, 9, hl('h', INK))
    b += text(MX, 104, '+1.98', 40, hl('n', DATA), 700)
    x, w = span(8, 12)
    b += ''.join(bar(x, 66 + i * 11, w * (0.9 if i % 2 else 1), 5, hl('b', DATA)) for i in range(5))
    b += bar(MX, H - MY - 4, 110, 4, hl('s', INK2))
    return svg(page(b), level)

FIGS['w2-type'] = row([
    figure(type_fig('q'), 'คำถาม 28 px', 'ปกติ สีรอง'),
    figure(type_fig('h'), 'หัวสไลด์ 60–64 px', 'หนา ไม่เกิน 2 บรรทัด'),
    figure(type_fig('n'), 'ตัวเลขใหญ่ 160–200 px', 'หนา'),
    figure(type_fig('b'), 'เนื้อหา 28–32 px', 'ข้อความ ป้ายกราฟ'),
    figure(type_fig('s'), 'ที่มา 20 px', 'เล็กที่สุดในหน้า'),
], 'fig-row--5')

def color_fig(role):
    swatch = {'bg': BG, 'ink': INK, 'ink2': INK2, 'data': DATA, 'acc': ACC, 'gb': GOOD}[role]
    dim = lambda k, d: d if role == k else '#E4E7EC'
    b = f'<rect x="0.5" y="0.5" width="{W-1}" height="{H-1}" rx="6" fill="{BG if role=="bg" else "#FFFFFF"}" stroke="{ACC if role=="bg" else LINE}" stroke-width="{2 if role=="bg" else 1}"/>'
    b += bar(MX, MY, 70, 5, dim('ink2', INK2)) + bar(MX, MY + 11, 230, 8, dim('ink', INK)) + bar(MX, MY + 23, 150, 8, dim('ink', INK))
    vals = [.35, .5, 1, .3]
    for i, v in enumerate(vals):
        c = (ACC if role == 'acc' and i == 2 else dim('data', DATA)) if role != 'gb' else (GOOD if i == 2 else BAD if i == 0 else '#E4E7EC')
        b += bar(MX + 10 + i * 45, 150 - 90 * v, 30, 90 * v, c)
    b += bar(MX, H - MY - 4, 110, 4, dim('ink2', INK2))
    b += f'<rect x="{W-MX-36}" y="{MY+44}" width="36" height="36" rx="6" fill="{swatch}" stroke="{LINE}"/>'
    if role == 'gb':
        b += f'<rect x="{W-MX-36}" y="{MY+84}" width="36" height="36" rx="6" fill="{BAD}"/>'
    return svg(b, role)

FIGS['w2-colors'] = row([
    figure(color_fig('bg'), 'พื้นหลัง #F5F6F8', 'ทุกหน้า'),
    figure(color_fig('ink'), 'ตัวอักษรหลัก #1B1F24', 'หัวสไลด์ เนื้อหา'),
    figure(color_fig('ink2'), 'ตัวอักษรรอง #5F6773', 'คำถาม ที่มา ป้ายกราฟ'),
    figure(color_fig('data'), 'ข้อมูลทั่วไป #C9CED6', 'แท่งที่ไม่ได้เน้น'),
    figure(color_fig('acc'), 'สีเน้น #E8622C', 'หน้าละ 1–2 จุด'),
    figure(color_fig('gb'), 'ดี / ไม่ดี', '#1F9D6B / #D64545 ใช้เมื่อจำเป็น'),
], 'fig-row--3')

def wire(cols_hint=True, body=''):
    b = page()
    if cols_hint:
        b += ''.join(f'<rect x="{col_x(c):.1f}" y="{MY}" width="{COL:.1f}" height="{H-2*MY}" fill="#2563EB0F"/>' for c in range(1, 13))
    return b + body

def label(x, y, s):
    return text(x, y, s, 6.5, '#2563EB', 600)

def w2_wire_p3():
    b = q() + label(MX + 74, MY + 5, 'คำถาม 28 px')
    b += bar(MX, MY + 11, span(1, 10)[1], 8, INK) + bar(MX, MY + 23, 150, 8, INK) + label(MX + 155, MY + 30, 'หัวสไลด์ คอลัมน์ 1–10')
    for side, (c1, c2) in enumerate([(1, 6), (7, 12)]):
        x, w = span(c1, c2)
        b += bar(x, 60, 50, 5, INK)
        vals = [.48, .69, .55, .28] if side == 0 else [.4, .98, .31, .31]
        b += ''.join(bar(x + 28, 72 + i * 16, (w - 34) * v, 9, ACC if i == 1 else DATA) + bar(x, 74 + i * 16, 22, 4, INK2) for i, v in enumerate(vals))
        b += label(x, 146, 'สัดส่วนยอดคัน · คอลัมน์ 1–6' if side == 0 else 'สัดส่วนกำไร · คอลัมน์ 7–12')
    b += src()
    return svg(wire(body=b), 'Wireframe หน้า 3')

FIGS['w2-wire-p3'] = row([figure(w2_wire_p3(), 'Wireframe หน้า 3', 'แท่งลูกค้าครอบครัวเป็นสีเน้นทั้งสองฝั่ง เรียงลำดับเดียวกัน')], 'fig-row--1')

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

def makeover(step):
    import math
    b = f'<rect x="0.5" y="0.5" width="{W-1}" height="{H-1}" rx="6" fill="#FFFFFF" stroke="{LINE}"/>'
    if step == 0:
        a = -math.pi / 2
        for n, v, c in PIE:
            e = a + v / 100 * 2 * math.pi
            x1, y1, x2, y2 = 90 + 60 * math.cos(a), 92 + 60 * math.sin(a), 90 + 60 * math.cos(e), 92 + 60 * math.sin(e)
            b += f'<path d="M90 92 L{x1:.1f} {y1:.1f} A60 60 0 {1 if v>50 else 0} 1 {x2:.1f} {y2:.1f}Z" fill="{c}" stroke="#fff"/>'
            a = e
        b += ''.join(bar(180, 50 + i * 22, 10, 10, c) + bar(196, 52 + i * 22, 70, 6, DATA) for i, (n, v, c) in enumerate(PIE))
        return svg(b, 'ก่อนปรับ')
    rows = [(n, r, s) for n, r, s in [('รถคันแรก', 3.4, 30), ('ครอบครัว', 12.7, 20), ('EV', 2.0, 40), ('องค์กร', 8.0, 10)]]
    if step >= 2:
        rows = sorted(rows, key=lambda t: -t[1])
    colors = {'รถคันแรก': '#4C78A8', 'ครอบครัว': '#F58518', 'EV': '#54A24B', 'องค์กร': '#B279A2'}
    if step < 3:
        b += ''.join(f'<line x1="{80 + t * 15}" y1="24" x2="{80 + t * 15}" y2="150" stroke="#E4E7EC"/>' for t in range(0, 15, 2))
    for i, (n, r, s) in enumerate(rows):
        y = 30 + i * 30
        c = colors[n] if step < 5 else (ACC if n == 'EV' else DATA)
        b += bar(80, y, r * 13, 22, c)
        b += text(74, y + 15, n, 14, ACC if (step >= 5 and n == 'EV') else INK, 400, 'end')
        if step >= 4:
            b += text(84 + r * 13, y + 15, f'{r:.1f} เท่า', 14, ACC if (step >= 5 and n == 'EV') else INK, 700)
    if step == 6:
        b += text(20, 168, 'ที่มา: ระบบขาย ปี 2025 (ข้อมูลสมมติ)', 11, INK2)
    return svg(b, f'ขั้น {step}')

FIGS['w3-makeover'] = row([
    figure(makeover(0), 'ก่อนปรับ', 'วงกลมสีรุ้ง + legend'),
    figure(makeover(1), 'ขั้น 1 เปลี่ยนชนิด', 'แท่งแนวนอน'),
    figure(makeover(2), 'ขั้น 2 เรียงลำดับ', 'มากไปน้อย'),
    figure(makeover(3), 'ขั้น 3 ตัดสิ่งที่ไม่ช่วย', 'ไม่มีเส้น Grid'),
    figure(makeover(4), 'ขั้น 4 ป้ายที่ตัวข้อมูล', 'ไม่ต้องมี legend'),
    figure(makeover(6), 'ขั้น 5–6 สีเน้น + ที่มา', 'เน้น EV แท่งเดียว'),
], 'fig-row--3')

def funnel_fig():
    data = [('รถคันแรก', [23.3, 42.9, 62.2]), ('ครอบครัว', [45.0, 53.3, 83.3]), ('EV', [40.0, 29.2, 84.2]), ('องค์กร', [60.0, 85.7, 88.9])]
    w, h = 480, 200
    b = f'<rect x="0.5" y="0.5" width="{w-1}" height="{h-1}" rx="6" fill="#FFFFFF" stroke="{LINE}"/>'
    heads = ['Lead → ทดลองขับ', 'ทดลองขับ → จอง', 'จอง → ส่งมอบ']
    for j, hd in enumerate(heads):
        b += text(130 + j * 115, 24, hd, 10, INK2, 600)
    for i, (n, vals) in enumerate(data):
        y = 40 + i * 38
        b += text(120, y + 14, n, 11, ACC if n == 'EV' else INK, 700 if n == 'EV' else 400, 'end')
        for j, v in enumerate(vals):
            on = n == 'EV' and j == 1
            b += bar(130 + j * 115, y, 90 * v / 100, 20, ACC if on else DATA)
            b += text(134 + j * 115 + 90 * v / 100, y + 14, f'{v:.0f}%', 10, ACC if on else INK, 700 if on else 400)
    return svg(b, 'อัตราแปลงแยก segment', w, h)

FIGS['w3-funnel'] = row([figure(funnel_fig(), 'หน้า Appendix: อัตราแปลง 3 ขั้น', 'EV หลุดมากที่สุดหลังทดลองขับ (29%)')], 'fig-row--1')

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


def thumb(x, y, w, h, hl=None, label_txt='', ev=True, n=''):
    b = f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="3" fill="{BG}" stroke="{ACC if hl else LINE}" stroke-width="{1.6 if hl else 1}"/>'
    b += bar(x + 5, y + 5, w * .35, 2.5, INK2) + bar(x + 5, y + 10, w * .8, 4, ACC if hl == 'h' else INK)
    if ev:
        b += bar(x + 5, y + 20, w - 10, h - 30, ACC + '33' if hl == 'v' else '#E4E7EC')
    if n:
        b += text(x + w / 2, y + h + 15, n, 12, INK2, 700, 'middle')
    return b

def ghost(kind):
    w, h = 480, 170
    b = f'<rect x="0.5" y="0.5" width="{w-1}" height="{h-1}" rx="6" fill="#FFFFFF" stroke="{LINE}"/>'
    tw, th = 50, 34
    for i in range(8):
        x = 16 + i * 57
        if kind == 'h':
            b += thumb(x, 40, tw, th, 'h', ev=False, n=str(i + 1))
        else:
            b += thumb(x, 40, tw, th, 'v' if i == 3 else None, n=str(i + 1))
    if kind == 'h':
        b += f'<path d="M20 108 H460" stroke="{ACC}" stroke-width="2" marker-end="url(#ah)"/>'
        b += text(240, 145, 'อ่านเฉพาะหัวสไลด์ต่อกัน ได้เรื่องครบไหม', 17, INK, 600, 'middle')
    else:
        x = 16 + 3 * 57 + tw / 2
        b += f'<path d="M{x} 20 V100" stroke="{ACC}" stroke-width="2" marker-end="url(#ah)"/>'
        b += text(240, 145, 'แต่ละหน้า เนื้อหาพิสูจน์หัวสไลด์ได้ไหม', 17, INK, 600, 'middle')
    defs = f'<defs><marker id="ah" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M0 0L10 5L0 10z" fill="{ACC}"/></marker></defs>'
    return svg(defs + b, 'อ่านแนวนอน' if kind == 'h' else 'อ่านแนวตั้ง', w, h)

FIGS['w1-ghost'] = row([
    figure(ghost('h'), 'อ่านแนวนอน', 'หัวสไลด์ 8 หน้าเรียงกัน = ข้อความหลัก'),
    figure(ghost('v'), 'อ่านแนวตั้ง', 'หัวสไลด์ลงไปถึงหลักฐานในหน้าเดียวกัน'),
], 'fig-row--2')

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

def stage_in(x, y, w, h):
    """เวที 16:9 ที่ย่อให้พอดีกรอบ x,y,w,h แล้วจัดกลาง คืน (sx, sy, sw, sh)"""
    s = min(w / 16, h / 9)
    sw, sh = 16 * s, 9 * s
    return x + (w - sw) / 2, y + (h - sh) / 2, sw, sh

def mini_slide(x, y, w, h):
    k = w / 160
    return (f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" fill="{BG}" stroke="{ACC}" stroke-width="1.5"/>'
            + bar(x + 12 * k, y + 10 * k, 50 * k, 5 * k, INK) + bar(x + 12 * k, y + 19 * k, 80 * k, 5 * k, INK)
            + chart_bars(x + 12 * k, y + 32 * k, 90 * k, 46 * k, [.4, .55, 1, .3], acc=2))

def screen_fig(kind):
    b = card()
    if kind == 'laptop':        # 16:10
        x, y, w, h = 70, 22, 180, 112
        b += f'<rect x="{x-6}" y="{y-6}" width="{w+12}" height="{h+12}" rx="6" fill="{INK}"/><rect x="40" y="{y+h+6}" width="240" height="10" rx="4" fill="{INK2}"/>'
    elif kind == 'wide':        # 21:9
        x, y, w, h = 26, 40, 268, 115
        b += f'<rect x="{x-6}" y="{y-6}" width="{w+12}" height="{h+12}" rx="6" fill="{INK}"/><rect x="150" y="{y+h+6}" width="20" height="12" fill="{INK2}"/>'
    else:                       # มือถือแนวตั้ง
        x, y, w, h = 128, 14, 64, 140
        b += f'<rect x="{x-5}" y="{y-6}" width="{w+10}" height="{h+12}" rx="10" fill="{INK}"/>'
    b += f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="#111418"/>'
    sx, sy, sw, sh = stage_in(x, y, w, h)
    b += mini_slide(sx, sy, sw, sh)
    return svg(b, kind)

FIGS['w4-scale'] = row([
    figure(screen_fig('laptop'), 'โน้ตบุ๊ก 16:10', 'เหลือแถบมืดบนล่างเล็กน้อย'),
    figure(screen_fig('wide'), 'จอกว้าง 21:9', 'เหลือแถบมืดซ้ายขวา'),
    figure(screen_fig('phone'), 'มือถือแนวตั้ง', 'หน้าเล็กมาก ให้หมุนจอเป็นแนวนอน'),
], 'fig-row--3')

def part_fig(kind):
    b = card()
    def code_line(x, y, w, c=DATA): return bar(x, y, w, 6, c)
    # กรอบไฟล์ HTML
    b += f'<rect x="20" y="16" width="280" height="148" rx="6" fill="#1E232A"/>'
    rows = [('style', 26, 3), ('stage', 62, 1), ('slides', 80, 3), ('script', 126, 3)]
    for name, y, n in rows:
        on = name == kind
        c = ACC if on else '#3A414B'
        for i in range(n):
            b += code_line(34 + (12 if i else 0), y + i * 11, (150 if on else 120) - i * 20, c)
    if kind == 'style':
        b += ''.join(f'<rect x="{220 + i*18}" y="26" width="14" height="14" rx="3" fill="{c}"/>' for i, c in enumerate([BG, INK, DATA, ACC]))
    if kind == 'stage':
        b += f'<rect x="216" y="52" width="72" height="40.5" fill="{BG}" stroke="{ACC}" stroke-width="1.5"/>' + text(252, 76, '1920×1080', 9, ACC, 700, 'middle')
    if kind == 'slides':
        b += ''.join(f'<rect x="{214 + i*9}" y="{78 + i*6}" width="56" height="31.5" fill="{BG}" stroke="{ACC if i==2 else DATA}"/>' for i in range(3))
    if kind == 'script':
        b += text(256, 140, '← →', 16, ACC, 700, 'middle')
    return svg(b, kind)

FIGS['w4-parts'] = row([
    figure(part_fig('style'), '1 Design Spec', 'สีและตัวอักษรเป็นตัวแปร CSS ชุดเดียว'),
    figure(part_fig('stage'), '2 เวที 1920×1080', 'กรอบเดียวที่ย่อขยายตามจอ'),
    figure(part_fig('slides'), '3 หน้า', 'หนึ่งหน้าคือหนึ่ง section'),
    figure(part_fig('script'), '4 Script', 'ย่อขยาย เปลี่ยนหน้า เลขหน้า'),
], 'fig-row--4')

def round_fig(n):
    b = card()
    for i in range(9):
        x, y = 22 + (i % 5) * 58, 34 + (i // 5) * 58
        done = (n == 1 and i < 3) or (n == 2) or (n == 3)
        stroke = ACC if (n == 1 and i < 3) or (n == 2 and i >= 3) else LINE
        fill = BG if done else '#FFFFFF'
        b += f'<rect x="{x}" y="{y}" width="50" height="28" rx="2" fill="{fill}" stroke="{stroke}" stroke-width="{1.5 if stroke==ACC else 1}"/>'
        if done:
            b += bar(x + 4, y + 4, 30, 3, INK) + bar(x + 4, y + 12, 40, 12, DATA if stroke != ACC else '#F3C9B4')
    if n == 3:
        b += f'<circle cx="262" cy="106" r="22" fill="{GOOD}"/><path d="M251 106 l8 8 l14 -16" stroke="#fff" stroke-width="4" fill="none"/>'
    return svg(b, f'รอบ {n}')

FIGS['w4-rounds'] = row([
    figure(round_fig(1), 'รอบ 1 โครง + 3 หน้า', 'ปก หน้า 1 และหน้า 2 ตั้งค่ากลางให้ถูกก่อน'),
    figure(round_fig(2), 'รอบ 2 หน้าที่เหลือ', 'ใช้โครงเดิม ไม่สร้างใหม่ทั้งไฟล์'),
    figure(round_fig(3), 'รอบ 3 ตรวจ', 'ตรวจกับ Checklist แล้วแก้ทีละจุด'),
], 'fig-row--3')

def frames(kind, good=True):
    """ภาพ 3 เฟรมเรียงซ้ายไปขวา แสดงการเคลื่อนไหว"""
    w, h = 480, 150
    b = card(w, h)
    fx = [16, 172, 328]
    defs = f'<defs><marker id="m{kind}" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M0 0L10 5L0 10z" fill="{INK2}"/></marker></defs>'
    for i, x in enumerate(fx):
        b += f'<rect x="{x}" y="22" width="136" height="76.5" fill="{BG}" stroke="{LINE}"/>'
        b += bar(x + 8, 30, 70, 5, INK)
        if i < 2:
            b += f'<path d="M{x+140} 60 h12" stroke="{INK2}" stroke-width="2" marker-end="url(#m{kind})"/>'
        b += text(x + 68, 128, str(i + 1), 18, INK2, 700, 'middle')
        if kind == 'build':
            vis = [[0], [0, 1], [0, 1, 2]][i]
            for j in range(3):
                if j in vis:
                    b += bar(x + 10 + j * 42, 44, 36, 44, '#FFFFFF') + bar(x + 14 + j * 42, 50, 22, 4, ACC if j == vis[-1] else INK2) + bar(x + 14 + j * 42, 60, 26, 4, DATA)
        elif kind == 'grow':
            hgt = [0, 22, 40][i]
            for j, v in enumerate([18, 26, 14]):
                b += bar(x + 14 + j * 30, 92 - v, 20, v, DATA)
            b += bar(x + 104, 92 - hgt, 20, hgt, ACC)
            b += f'<line x1="{x+8}" y1="92" x2="{x+130}" y2="92" stroke="{INK}"/>'
        elif kind == 'keep':
            # ตัวเลขใหญ่ อยู่ตำแหน่งเดิมทั้ง 3 หน้า เนื้อหาอื่นเปลี่ยน
            b += text(x + 10, 66, '+1.98', 22, ACC, 700)
            other = [[.4, .7], [.8, .3, .5], [.5, .5, .5, .5]][i]
            b += ''.join(bar(x + 80, 46 + k * 10, 46 * v, 5, DATA) for k, v in enumerate(other))
        elif kind == 'bounce':
            ys = [30, 60, 40][i]
            ang = [0, 25, -15][i]
            b += f'<g transform="rotate({ang} {x+68} {ys+20})">' + bar(x + 40, ys + 10, 56, 22, BAD) + '</g>'
        elif kind == 'all':
            off = [16, 8, 0][i]
            op = [.25, .6, 1][i]
            b += f'<g opacity="{op}">' + ''.join(bar(x + 10 + j * 30, 44 + off + (j % 2) * 6, 24, 40, DATA) for j in range(4)) + '</g>'
        elif kind == 'count':
            b += text(x + 68, 74, ['0.00', '0.87', '1.98'][i], 26, BAD if i < 2 else INK, 700, 'middle')
    return svg(defs + b, kind, w, h)

FIGS['w5-good'] = row([
    figure(frames('build'), 'ปรากฏตามลำดับ', 'ชิ้นที่กำลังพูดถึงโผล่ทีละชิ้น ตามจังหวะที่พูด'),
    figure(frames('grow'), 'โชว์การเปลี่ยน', 'แท่งยืดจาก 0 ไปค่าจริง เมื่อหัวสไลด์พูดถึงการเพิ่ม'),
    figure(frames('keep'), 'คงตำแหน่งข้ามหน้า', 'ตัวเลขหลักอยู่ที่เดิม ผู้ฟังไม่ต้องหาใหม่'),
], 'fig-row--3')

FIGS['w5-bad'] = row([
    figure(frames('bounce'), 'เด้ง หมุน บินเข้า', 'ดึงสายตาไปที่การเคลื่อนไหว ไม่ใช่ข้อมูล'),
    figure(frames('all'), 'ทุกอย่างขยับพร้อมกัน', 'ไม่รู้ว่าต้องดูอะไรก่อน'),
    figure(frames('count'), 'ตัวเลขวิ่ง', 'ผู้ฟังต้องรอ และเห็นตัวเลขผิดระหว่างทาง'),
], 'fig-row--3')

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

FIGS['w5-timing'] = row([figure(timing_fig(), 'ระยะเวลาที่คอร์สนี้ใช้', '0.2–0.4 วินาที ค่อยๆ ช้าลงตอนจบ (ease-out)')], 'fig-row--1')

def use_fig(kind):
    b = card()
    b += f'<rect x="20" y="16" width="280" height="148" fill="{BG}" stroke="{LINE}"/>'
    if kind == 'cover':
        b += f'<rect x="160" y="16" width="140" height="148" fill="#E4E7EC"/><circle cx="250" cy="60" r="22" fill="#F3C9B4"/><rect x="190" y="110" width="80" height="24" rx="12" fill="{INK}"/>'
        b += bar(34, 70, 100, 10, INK) + bar(34, 86, 80, 10, INK) + bar(34, 104, 70, 5, INK2)
    elif kind == 'section':
        b += f'<rect x="20" y="16" width="280" height="148" fill="#E4E7EC"/><rect x="20" y="16" width="280" height="148" fill="{INK}" opacity=".55"/>'
        b += text(40, 96, 'ส่วนที่ 2', 22, '#FFFFFF', 700) + bar(40, 106, 90, 5, '#FFFFFF')
    elif kind == 'concept':
        b += bar(34, 28, 120, 7, INK) + bar(34, 40, 90, 7, INK)
        b += f'<rect x="34" y="60" width="160" height="90" fill="#E4E7EC"/><rect x="44" y="96" width="60" height="44" fill="{ACC}" opacity=".85"/><rect x="114" y="96" width="70" height="44" fill="{DATA}"/>'
        b += bar(210, 70, 76, 5, INK2) + bar(210, 82, 60, 5, DATA) + bar(210, 94, 70, 5, DATA)
    else:  # ข้อมูล ไม่ใช้ภาพ
        b += bar(34, 28, 120, 7, INK) + bar(34, 40, 90, 7, INK)
        b += f'<rect x="34" y="60" width="160" height="90" fill="#E4E7EC"/>' + ''.join(f'<circle cx="{60+i*34}" cy="104" r="{8+i*3}" fill="{DATA}"/>' for i in range(4))
        b += f'<line x1="40" y1="64" x2="190" y2="146" stroke="{BAD}" stroke-width="4"/><line x1="190" y1="64" x2="40" y2="146" stroke="{BAD}" stroke-width="4"/>'
        b += chart_bars(210, 64, 76, 80, [.4, .7, 1, .3], acc=2)
    return svg(b, kind)

FIGS['w6-use'] = row([
    figure(use_fig('cover'), 'ปก', 'ภาพอยู่ฝั่งขวา หัวเรื่องอยู่ฝั่งซ้าย'),
    figure(use_fig('section'), 'หน้าคั่นส่วน', 'ภาพเต็มหน้า มีชั้นสีเข้มทับให้อ่านชื่อส่วน'),
    figure(use_fig('concept'), 'ภาพแนวคิด', 'ช่วยให้เห็นสิ่งที่ยังไม่มีจริง เช่น ผังโซน EV'),
    figure(use_fig('data'), 'อย่าใช้แทนข้อมูล', 'ตัวเลขต้องเป็นกราฟ ไม่ใช่ภาพวาดตัวเลข'),
], 'fig-row--4')

def compose_fig(kind):
    b = card()
    b += f'<rect x="20" y="16" width="280" height="148" fill="#E4E7EC"/>'
    if kind in ('space', 'shade'):
        b += f'<circle cx="250" cy="56" r="26" fill="#F3C9B4"/><rect x="190" y="112" width="96" height="28" rx="14" fill="{INK}"/><rect x="150" y="122" width="44" height="18" rx="9" fill="{INK2}"/>'
    if kind == 'space':
        x, w = 20, span(1, 5)[1] * 1.0
        b += f'<rect x="20" y="16" width="{140}" height="148" fill="none" stroke="{ACC}" stroke-width="2" stroke-dasharray="5 4"/>'
    if kind == 'shade':
        b += f'<defs><linearGradient id="sh" x1="0" x2="1"><stop offset=".35" stop-color="{BG}"/><stop offset=".7" stop-color="{BG}" stop-opacity="0"/></linearGradient></defs><rect x="20" y="16" width="280" height="148" fill="url(#sh)"/>'
        b += bar(34, 70, 100, 10, INK) + bar(34, 86, 80, 10, INK)
    if kind == 'text':
        b += f'<circle cx="160" cy="70" r="30" fill="#F3C9B4"/>' + text(160, 130, 'DRlVANA ยอดขาย', 18, INK, 700, 'middle') + text(160, 150, 'ปร26 เพิมม', 12, INK2, 600, 'middle')
    if kind == 'busy':
        import random
        random.seed(7)
        for _ in range(26):
            b += f'<rect x="{random.uniform(20,270):.0f}" y="{random.uniform(16,140):.0f}" width="{random.uniform(14,40):.0f}" height="{random.uniform(10,30):.0f}" rx="4" fill="{random.choice([ACC, GOOD, "#4C78A8", INK2, "#F58518"])}" opacity=".8"/>'
        b += bar(34, 70, 100, 10, INK) + bar(34, 86, 80, 10, INK)
    return svg(b, kind)

FIGS['w6-compose'] = row([
    figure(compose_fig('space'), 'สั่งให้เว้นที่ว่าง', 'บอกในคำสั่งว่าซีกซ้ายต้องโล่ง'),
    figure(compose_fig('shade'), 'ไล่สีพื้นทับ', 'ตัวหนังสืออ่านชัด แม้ภาพมีรายละเอียด'),
    figure(compose_fig('text'), 'ห้ามมีตัวหนังสือในภาพ', 'ภาษาไทยในภาพมักสะกดผิด ใส่ข้อความด้วย HTML แทน'),
    figure(compose_fig('busy'), 'ภาพรกแย่งสายตา', 'สีเยอะชนกับสีเน้นของ deck'),
], 'fig-row--4')

def deckmap():
    items = [('ปก', 'cover', ''), ('1', 'ask', ''), ('2', 'chart', 'ทีละชิ้น'), ('3', 'two', 'ทีละชิ้น'), ('4', 'chart', 'เปลี่ยนสี'),
             ('5', 'big', 'ทีละชิ้น'), ('6', 'chart', 'ทีละชิ้น'), ('7', 'ask', 'ทีละชิ้น'), ('8', 'steps', 'ทีละชิ้น')]
    figs = []
    for n, kind, mo in items:
        if kind == 'cover':
            s = svg(page(f'<rect x="170" y="0.5" width="149" height="179" fill="#E4E7EC"/><circle cx="270" cy="60" r="24" fill="#F3C9B4"/><rect x="200" y="120" width="96" height="28" rx="14" fill="{INK}"/>' + bar(MX, 70, 120, 10, INK) + bar(MX, 86, 100, 10, INK) + bar(MX, 110, 90, 5, INK2)), 'ปก')
        else:
            s = mini(kind)
        figs.append(figure(s, f'หน้า {n}' if n != 'ปก' else 'ปก · ภาพประกอบ', f'Motion: {mo}' if mo else 'ไม่มี Motion'))
    return row(figs, 'fig-row--3')

FIGS['wb-map'] = deckmap()


# ===================== Phase 3 =====================
def hbars(x, y, w, vals, hl=None, bh=20, gap=10, names=None, size=15):
    """แท่งแนวนอนตามค่า 0–1 คืน svg ของแท่ง"""
    out = ''
    for i, v in enumerate(vals):
        yy = y + i * (bh + gap)
        out += bar(x, yy, w * v, bh, ACC if i == hl else DATA)
        if names:
            out += text(x - 8, yy + bh * 0.75, names[i], size, ACC if i == hl else INK, 700 if i == hl else 400, 'end')
    return out

def cursor(x, y, c=INK):
    return f'<path d="M{x} {y} l0 22 l6 -6 l5 11 l4 -2 l-5 -11 l8 0 z" fill="#FFFFFF" stroke="{c}" stroke-width="1.6" stroke-linejoin="round"/>'

def finger(x, y, n=None):
    s = f'<circle cx="{x}" cy="{y}" r="14" fill="{ACC}" opacity=".25"/><circle cx="{x}" cy="{y}" r="7" fill="{ACC}"/>'
    if n: s += f'<circle cx="{x+16}" cy="{y-16}" r="10" fill="{INK}"/>' + text(x + 16, y - 11, n, 13, '#FFFFFF', 700, 'middle')
    return s

RATIO = [12.7, 8.0, 3.4, 2.0]        # กำไรขั้นต้นต่องบ 1 บาท ตามหน้า 4 (ครอบครัว องค์กร คันแรก EV)
def explore_fig(kind):
    b = card()
    if kind == 'tip':
        b += hbars(30, 34, 260, [r / 12.7 for r in RATIO], hl=3)
        b += f'<rect x="166" y="52" width="140" height="66" rx="8" fill="{INK}"/>'
        b += text(180, 80, 'EV', 18, '#FFFFFF', 700) + text(180, 106, '2.0 เท่า', 22, '#FFFFFF', 700)
        b += cursor(58, 126)
    elif kind == 'drill':
        b += hbars(20, 40, 90, [r / 12.7 for r in RATIO], hl=3, bh=16, gap=10)
        b += f'<path d="M126 80 h34" stroke="{INK2}" stroke-width="3"/><path d="M156 72 l10 8 l-10 8 z" fill="{INK2}"/>'
        f = [6500, 2600, 760, 640]
        for i, v in enumerate(f):
            h = max(4, v / 6500 * 110)
            b += bar(182 + i * 30, 146 - h, 22, h, ACC if i == 2 else DATA)
        b += text(243, 30, '29%', 20, ACC, 700, 'middle')
    else:  # back
        b += f'<rect x="20" y="20" width="132" height="34" rx="17" fill="{ACC}"/>' + text(86, 43, '← ภาพรวม', 16, '#FFFFFF', 700, 'middle')
        b += text(168, 43, 'Esc', 16, INK, 700) + text(214, 43, 'Back', 16, INK, 700)
        f = [6500, 2600, 760, 640]
        for i, v in enumerate(f):
            h = max(4, v / 6500 * 90)
            b += bar(40 + i * 64, 156 - h, 44, h, DATA)
    return svg(b, kind)

FIGS['w7-patterns'] = row([
    figure(explore_fig('tip'), 'Tooltip', 'ชี้แท่ง EV (แท่งล่างสุด) แล้วเห็นตัวเลขละเอียด หน้าหลักไม่รก'),
    figure(explore_fig('drill'), 'Drill-down', 'กดแท่ง EV แล้วไปหน้า Funnel ของ EV'),
    figure(explore_fig('back'), 'ทางกลับ 3 ทาง', 'ปุ่ม · Esc · ปุ่ม Back ของเบราว์เซอร์'),
], 'fig-row--3')

def input_fig(kind):
    b = card()
    if kind == 'mouse':
        b += bar(30, 56, 160, 22, ACC) + cursor(150, 62)
        b += f'<rect x="196" y="30" width="104" height="54" rx="8" fill="{INK}"/>' + text(248, 64, '2.0 เท่า', 18, '#FFFFFF', 700, 'middle')
        b += text(30, 130, 'ชี้ = ดู', 20, INK, 700) + text(30, 158, 'คลิก = เจาะดู', 20, INK, 700)
    else:
        b += bar(30, 56, 160, 22, ACC) + finger(120, 67, '1')
        b += f'<rect x="196" y="30" width="104" height="54" rx="8" fill="{INK}"/>' + text(248, 64, '2.0 เท่า', 18, '#FFFFFF', 700, 'middle')
        b += text(30, 130, 'แตะครั้งที่ 1 = ดู', 20, INK, 700) + text(30, 158, 'แตะครั้งที่ 2 = เจาะดู', 20, INK, 700)
    return svg(b, kind)

FIGS['w7-input'] = row([
    figure(input_fig('mouse'), 'เมาส์', 'ชี้ค้างไว้ Tooltip ขึ้น คลิกเพื่อเจาะดู'),
    figure(input_fig('touch'), 'มือถือ', 'ไม่มีการชี้ จึงแบ่งเป็นแตะ 2 ครั้ง'),
], 'fig-row--2')

def slider_fig(kind):
    b = card()
    x0, x1, y = 30, 290, 112
    pos = lambda v: x0 + (x1 - x0) * v / 4
    if kind == 'warn':
        b += f'<rect x="{pos(2):.1f}" y="{y-14}" width="{x1-pos(2):.1f}" height="28" fill="#FFF4E5"/>'
    b += f'<line x1="{x0}" y1="{y}" x2="{x1}" y2="{y}" stroke="{DATA}" stroke-width="6" stroke-linecap="round"/>'
    v = 3.2 if kind == 'warn' else 2.4
    b += f'<line x1="{x0}" y1="{y}" x2="{pos(v):.1f}" y2="{y}" stroke="{ACC if kind != "mark" else INK2}" stroke-width="6" stroke-linecap="round"/>'
    b += f'<circle cx="{pos(v):.1f}" cy="{y}" r="11" fill="#FFFFFF" stroke="{ACC if kind != "mark" else INK2}" stroke-width="4"/>'
    if kind == 'value':
        b += text(x0, 70, '2.4 ล้าน', 40, ACC, 700)
    if kind == 'mark':
        b += text(x0, 70, '2.4 ล้าน', 40, DATA, 700)
        b += text(pos(2.4), 152, '▲ ข้อเสนอ', 18, ACC, 700, 'middle')
    if kind == 'warn':
        b += text(x0, 70, '3.2 ล้าน', 40, INK, 700)
        b += f'<line x1="{pos(2):.1f}" y1="{y-22}" x2="{pos(2):.1f}" y2="{y+22}" stroke="{INK}" stroke-width="2" stroke-dasharray="4 3"/>'
        b += text(pos(2), 156, 'ทดลองไว้ถึง 2', 16, INK, 700, 'middle')
        b += text(pos(3.2), 70, '⚠', 34, ACC, 700, 'middle')
    return svg(b, kind)

FIGS['w8-slider'] = row([
    figure(slider_fig('value'), 'ค่าปัจจุบันตัวใหญ่', 'รู้ทันทีว่ากำลังลองค่าไหน'),
    figure(slider_fig('mark'), 'เครื่องหมายข้อเสนอ', 'ลากไปไกลแค่ไหนก็ยังเห็นค่าที่เสนอ'),
    figure(slider_fig('warn'), 'เตือนเมื่อเกินช่วงที่ทดลอง', 'เกิน 2 ล้านต่อ segment ตัวเลขเชื่อได้น้อยลง'),
], 'fig-row--3')

WF = [(-1.85, 'คันแรก'), (-0.90, 'EV'), (3.65, 'ครอบครัว'), (1.08, 'องค์กร'), (1.98, 'รวม')]
def wf_fig(upto):
    b = card()
    base, k, x0, cw = 86, 22, 22, 60
    b += f'<line x1="14" y1="{base}" x2="306" y2="{base}" stroke="{INK}" stroke-width="1.5"/>'
    run = 0
    for i, (v, n) in enumerate(WF):
        total = i == 4
        frm, to = (0, v) if total else (run, run + v)
        if not total: run += v
        if i > upto: continue
        top = base - max(frm, to) * k; h = abs(to - frm) * k
        c = ACC if total else (DATA if v < 0 else INK2)
        if i == upto and not total: c = ACC if upto < 4 else c
        b += bar(x0 + i * cw, top, 40, h, c)
        lab = ('+' if v > 0 else '−') + f'{abs(v):.2f}'
        b += text(x0 + i * cw + 20, top - 8, lab, 19, ACC if i == upto else INK, 700, 'middle')
    return svg(b, f'ขั้น {upto+1}')

FIGS['w8-explain'] = row([
    figure(wf_fig(0), 'ขั้น 1', 'รถคันแรก −1.85 ล้าน มีแท่งเดียวบนจอ'),
    figure(wf_fig(2), 'ขั้น 3', 'ต่อด้วย EV −0.90 แล้วครอบครัว +3.65 ก้อนใหญ่ที่สุด'),
    figure(wf_fig(4), 'ขั้น 5', 'องค์กร +1.08 แล้วจบที่รวม +1.98 สีเน้น'),
], 'fig-row--3')

def dash_fig(part):
    b = card()
    c = lambda k, base: ACC if k == part else base
    # ตัวกรอง
    for i in range(5):
        b += f'<rect x="{20 + i*34}" y="16" width="28" height="16" rx="8" fill="{c("filter", INK) if i == 0 else "#FFFFFF"}" stroke="{c("filter", LINE)}"/>'
    # KPI
    for i in range(4):
        x = 20 + i * 71
        b += f'<rect x="{x}" y="40" width="64" height="36" rx="4" fill="#FFFFFF" stroke="{c("kpi", LINE)}" stroke-width="{2 if part=="kpi" else 1}"/>'
        b += bar(x + 6, 46, 30, 4, INK2) + bar(x + 6, 56, 44, 10, c('kpi', INK))
    # ข้อความสรุป
    b += f'<rect x="20" y="82" width="277" height="16" rx="3" fill="{"#FFF4E5" if part=="insight" else "#FFFFFF"}" stroke="{c("insight", LINE)}" stroke-width="{2 if part=="insight" else 1}"/>'
    b += f'<rect x="20" y="82" width="4" height="16" fill="{c("insight", DATA)}"/>' + bar(30, 87, 180, 6, c('insight', INK2))
    # กราฟ 2 ชิ้น
    b += f'<rect x="20" y="104" width="170" height="62" rx="4" fill="#FFFFFF" stroke="{c("cross", LINE)}" stroke-width="{2 if part=="cross" else 1}"/>'
    for i in range(12):
        h = 18 + (i % 4) * 6 + (i // 9) * 10
        b += bar(28 + i * 13.5, 160 - h, 9, h, DATA) + bar(28 + i * 13.5, 160 - h * .3, 9, h * .3, c('cross', INK2) if part == 'cross' else ACC)
    b += f'<rect x="196" y="104" width="101" height="62" rx="4" fill="#FFFFFF" stroke="{c("cross", LINE)}" stroke-width="{2 if part=="cross" else 1}"/>'
    for i in range(4):
        b += bar(204, 112 + i * 13, [80, 76, 68, 60][i], 9, ACC if (part == 'cross' and i == 2) else DATA)
    if part == 'cross':
        b += cursor(262, 136, ACC)
    return svg(b, part)

FIGS['w9-parts'] = row([
    figure(dash_fig('filter'), 'ตัวกรอง', 'เลือกโชว์รูมและช่วงเวลา ทุกส่วนเปลี่ยนตาม'),
    figure(dash_fig('kpi'), 'KPI 4 ตัว', 'ตัวเลขที่ผู้บริหารถามบ่อยที่สุด อยู่บนสุด'),
    figure(dash_fig('insight'), 'ข้อความสรุป', 'ประโยคเดียว เปลี่ยนตามตัวกรอง'),
    figure(dash_fig('cross'), 'กราฟกรองไขว้', 'กดแท่งโชว์รูม 3 กราฟรายเดือนเหลือแค่โชว์รูม 3'),
], 'fig-row--4')

PB = [('โซน EV', 1.7, GOOD), ('ครึ่งเดียว', 3.3, GOOD), ('ทั้งโชว์รูม', 4.6, BAD)]
def sr_fig(part):
    b = card()
    if part == 'preset':
        for i, (n, _, _) in enumerate(PB):
            y = 28 + i * 44
            on = i == 0
            b += f'<rect x="60" y="{y}" width="200" height="34" rx="17" fill="{INK if on else "#FFFFFF"}" stroke="{INK}" stroke-width="2"/>'
            b += text(160, y + 23, n, 17, '#FFFFFF' if on else INK, 700, 'middle')
    elif part == 'payback':
        k, x0 = 38, 96
        for i, (n, v, c) in enumerate(PB):
            y = 30 + i * 38
            b += text(x0 - 8, y + 19, n, 16, INK, 400, 'end') + bar(x0, y, v * k, 26, c) + text(x0 + v * k + 6, y + 19, f'{v}', 17, c, 700)
        b += f'<line x1="{x0 + 4*k}" y1="22" x2="{x0 + 4*k}" y2="148" stroke="{INK}" stroke-width="2" stroke-dasharray="5 4"/>'
        b += text(x0 + 4 * k, 168, 'เกณฑ์ 4 ปี', 16, INK, 700, 'middle')
    else:  # need
        b += f'<rect x="20" y="40" width="280" height="100" rx="6" fill="#FFF4E5"/><rect x="20" y="40" width="8" height="100" fill="{ACC}"/>'
        b += text(44, 78, 'จุดคุ้มทุน 4 ปี', 18, INK2, 600) + text(44, 116, 'EV +15 คัน', 30, ACC, 700)
    return svg(b, part)

FIGS['wc-parts'] = row([
    figure(sr_fig('preset'), 'ปุ่มทางเลือก', 'กดแล้วช่องเลื่อนทุกช่องไปที่ค่าของทางนั้น'),
    figure(sr_fig('payback'), 'ระยะคืนทุนเทียบเกณฑ์', 'โซน EV 1.7 ปี · ครึ่งเดียว 3.3 ปี · ทั้งโชว์รูม 4.6 ปี'),
    figure(sr_fig('need'), 'จุดคุ้มทุน', 'กรณีครึ่งเดียว ขาย EV เพิ่มแค่ 15 คันก็คืนทุนใน 4 ปี'),
], 'fig-row--3')


# ===================== Phase 4 =====================
def screen4(kind):
    b = card()
    if kind == 'proj':          # 4:3
        x, y, w, h = 90, 18, 140, 105
        b += f'<rect x="{x-6}" y="{y-6}" width="{w+12}" height="{h+12}" rx="4" fill="{INK}"/><rect x="150" y="{y+h+6}" width="20" height="30" fill="{INK2}"/>'
    elif kind in ('wide', 'cut'):
        x, y, w, h = 26, 40, 268, 115
        b += f'<rect x="{x-6}" y="{y-6}" width="{w+12}" height="{h+12}" rx="6" fill="{INK}"/>'
    else:                       # มือถือแนวนอน
        x, y, w, h = 40, 50, 240, 108
        b += f'<rect x="{x-10}" y="{y-6}" width="{w+20}" height="{h+12}" rx="14" fill="{INK}"/>'
    b += f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="#111418"/>'
    if kind == 'cut':
        sw = w; sh = sw * 9 / 16
        b += f'<svg x="{x}" y="{y}" width="{w}" height="{h}" overflow="hidden">' + mini_slide(0, 0, sw, sh).replace(f'stroke="{ACC}"', f'stroke="{BAD}"') + '</svg>'
        b += f'<rect x="{x}" y="{y+h-4}" width="{w}" height="4" fill="{BAD}"/>' + text(160, 30, 'ล่างหาย', 18, BAD, 700, 'middle')
    else:
        sx, sy, sw, sh = stage_in(x, y, w, h)
        b += mini_slide(sx, sy, sw, sh)
    return svg(b, kind)

FIGS['w10-screens'] = row([
    figure(screen4('proj'), 'โปรเจกเตอร์ 4:3', 'แถบมืดบนล่าง หน้ายังครบ'),
    figure(screen4('wide'), 'จอกว้าง 21:9 ที่ถูก', 'แถบมืดซ้ายขวา หน้ายังครบ'),
    figure(screen4('cut'), 'จอกว้าง 21:9 ที่ผิด', 'ย่อตามความกว้างอย่างเดียว ส่วนล่างของหน้าหาย'),
    figure(screen4('phone'), 'มือถือแนวนอน', 'หน้าเล็กสุดที่ยังต้องอ่านได้'),
], 'fig-row--4')

def a11y_fig(kind):
    b = card()
    if kind in ('lo', 'hi'):
        b += f'<rect x="20" y="20" width="280" height="140" fill="{BG}" stroke="{LINE}"/>'
        b += bar(36, 40, 180, 12, INK) + bar(36, 60, 120, 12, INK)
        c = '#B3B9C2' if kind == 'lo' else INK2
        b += text(36, 122, 'ที่มา: ระบบขาย 2025', 22, c, 400)
        b += text(290, 152, '1.8 : 1' if kind == 'lo' else '5.3 : 1', 24, BAD if kind == 'lo' else GOOD, 700, 'end')
    else:
        for i, lab in enumerate(['←', '→', '?']):
            x = 60 + i * 74
            b += f'<rect x="{x}" y="64" width="56" height="52" rx="10" fill="#2A2F36"/>' + text(x + 28, 98, lab, 22, '#FFFFFF', 700, 'middle')
        if kind == 'ring':
            b += f'<rect x="130" y="56" width="72" height="68" rx="14" fill="none" stroke="{ACC}" stroke-width="5"/>'
    return svg(b, kind)

FIGS['w10-a11y'] = row([
    figure(a11y_fig('lo'), 'ตัวอักษรจางเกิน', 'สีเทาอ่อนบนพื้นเทา ความต่างของสี 1.8 : 1'),
    figure(a11y_fig('hi'), 'ตัวอักษรอ่านชัด', 'สีตัวอักษรรองของ DRIVANA 5.3 : 1 ผ่านเกณฑ์ 4.5 : 1'),
    figure(a11y_fig('noring'), 'กรอบ Focus หายไป', 'คนที่ใช้คีย์บอร์ดไม่รู้ว่าอยู่ที่ปุ่มไหน'),
    figure(a11y_fig('ring'), 'กรอบ Focus ชัด', 'กรอบสีเน้นรอบปุ่มที่เลือกอยู่'),
], 'fig-row--4')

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

FIGS['w10-size'] = row([figure(size_fig(), 'ขนาดไฟล์เทียบเกณฑ์ 2 MB', 'ฟอนต์ 6 ไฟล์ฝังแล้วราว 100 KB · ภาพที่ไม่ได้ลดขนาดเพิ่มเป็น MB')], 'fig-row--1')

def deliver_fig(kind):
    b = card()
    if kind == 'offline':
        sx, sy, sw, sh = stage_in(30, 40, 170, 110); b += mini_slide(sx, sy, sw, sh)
        b += '<g transform="translate(250 70)" fill="none" stroke-linecap="round">'
        for r in (34, 22, 10):
            b += f'<path d="M{-r} 0 A{r} {r} 0 0 1 {r} 0" stroke="{INK2}" stroke-width="5" transform="translate(0 {20 - r*0.2:.0f})"/>'
        b += f'<line x1="-38" y1="-26" x2="38" y2="40" stroke="{BAD}" stroke-width="6"/></g>'
    elif kind == 'pdf':
        for i in range(4):
            x, y = 30 + i * 16, 22 + i * 14
            b += f'<rect x="{x}" y="{y}" width="150" height="84" fill="#FFFFFF" stroke="{LINE if i < 3 else ACC}" stroke-width="{1 if i < 3 else 2}"/>'
        b += bar(86, 72, 60, 6, INK) + bar(86, 84, 90, 6, INK) + chart_bars(86, 96, 80, 34, [.4, .6, 1, .3], acc=2)
        b += text(272, 104, '10', 44, ACC, 700, 'middle') + text(272, 134, 'หน้า', 20, INK2, 700, 'middle')
    elif kind == 'present':
        b += f'<rect x="16" y="20" width="180" height="104" rx="4" fill="{INK}"/>'
        sx, sy, sw, sh = stage_in(22, 26, 168, 92); b += mini_slide(sx, sy, sw, sh)
        b += f'<rect x="206" y="50" width="100" height="66" rx="4" fill="{INK}"/>'
        b += text(214, 70, '3:30', 16, '#FFFFFF', 700) + bar(214, 80, 82, 5, '#9AA3AE') + bar(214, 90, 70, 5, '#9AA3AE') + bar(214, 100, 76, 5, '#9AA3AE')
    else:  # source
        b += f'<rect x="20" y="16" width="280" height="148" rx="6" fill="#1E232A"/>'
        for i, w in enumerate([150, 200, 120]):
            b += bar(34, 30 + i * 14, w, 6, '#3A414B')
        b += f'<rect x="28" y="76" width="264" height="26" rx="3" fill="{ACC}" opacity=".25"/>' + text(36, 96, 'บริษัท ก. ลด 12%', 20, '#FFFFFF', 700)
        for i, w in enumerate([180, 140]):
            b += bar(34, 116 + i * 14, w, 6, '#3A414B')
    return svg(b, kind)

FIGS['w11-deliver'] = row([
    figure(deliver_fig('offline'), 'เปิดได้แม้ไม่มีเน็ต', 'ปิดเน็ตแล้วยังเปิดได้ เพราะฟอนต์และข้อมูลอยู่ในไฟล์'),
    figure(deliver_fig('pdf'), 'ส่งออก PDF', 'หน้าละแผ่น ทุกชิ้นโผล่ครบ deck DRIVANA ได้ 10 หน้า'),
    figure(deliver_fig('present'), 'โหมดผู้นำเสนอ', 'จอใหญ่ซ้ายคือจอผู้ชม เห็นแต่สไลด์ · จอเล็กขวาคือจอเรา เห็นเวลาและโน้ต'),
    figure(deliver_fig('source'), 'ใครก็เปิดดูโค้ดได้', 'ข้อมูลที่ซ่อนจากหน้าจอ ยังอ่านได้ในไฟล์'),
], 'fig-row--4')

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
