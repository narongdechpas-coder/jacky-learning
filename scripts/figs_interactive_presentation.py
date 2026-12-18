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
