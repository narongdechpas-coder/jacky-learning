"""สร้างภาพ SVG ประกอบบทเรียนคอร์ส Data Analysis (data-analysis-viz) และ Data Storytelling แล้วแทรกลงไฟล์ Markdown

ในไฟล์ .md ใส่ตัวบอกตำแหน่ง <!-- fig:ชื่อ --> ... <!-- /fig --> สคริปต์จะเขียนทับเนื้อหาระหว่างสองบรรทัดนี้
รันซ้ำได้: python3 scripts/figs_data.py

กติกาภาพ (ตาม CLAUDE.md):
- หนึ่งภาพหนึ่ง Element · สีน้ำเงิน #2F6BFF ชี้ส่วนที่กำลังพูดถึง ที่เหลือเป็นสีเทา
- ภาพเรื่องปรับกราฟ: แดงเส้นประ = ส่วนที่ลบ · น้ำเงิน = ส่วนที่เพิ่มหรือเน้น
- ตัวเลขในภาพต้องตรงกับเนื้อหาในบท · เส้นวิ่งแนวตั้ง/แนวนอน หักมุมได้
- แถว 3–5 ภาพที่มีตัวอักษรในภาพ ใช้ fig-row--m1 ให้มือถือเรียงทีละภาพ
"""
import re, pathlib, html, math

INK, INK2, MUTE, GREY, LINE, BG, WHITE = '#1B1F24', '#5F6773', '#A3AAB4', '#C9CED6', '#D5D9DF', '#F3F4F6', '#FFFFFF'
ACC, ACC2, ACC3, ACC4, ACC_BG = '#2F6BFF', '#7FA4FF', '#B7CBFF', '#DCE6FF', '#E6EEFF'
GOOD, BAD = '#1F9D6B', '#C81E1E'


def esc(s):
    return html.escape(str(s), quote=False)


def svg(body, title, w=240, h=150):
    return (f'<svg viewBox="0 0 {w} {h}" role="img" aria-label="{esc(title)}" xmlns="http://www.w3.org/2000/svg">'
            f'<title>{esc(title)}</title>{body}</svg>')


def r(x, y, w, h, fill, stroke=None, rx=3, sw=1.2, dash=None):
    s = f' stroke="{stroke}" stroke-width="{sw}"' if stroke else ''
    d = f' stroke-dasharray="{dash}"' if dash else ''
    return f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" rx="{rx}" fill="{fill}"{s}{d}/>'


def t(x, y, s, size=12, c=INK, w=400, anchor='middle'):
    return f'<text x="{x:.1f}" y="{y:.1f}" font-size="{size}" fill="{c}" font-weight="{w}" text-anchor="{anchor}">{esc(s)}</text>'


def ln(x1, y1, x2, y2, c=GREY, sw=1.4, dash=None):
    d = f' stroke-dasharray="{dash}"' if dash else ''
    return f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="{c}" stroke-width="{sw}"{d}/>'


def path(pts, c=GREY, sw=1.4, rad=5):
    d = f'M{pts[0][0]:.1f} {pts[0][1]:.1f}'
    for i in range(1, len(pts) - 1):
        (x0, y0), (x1, y1), (x2, y2) = pts[i - 1], pts[i], pts[i + 1]
        l1, l2 = abs(x1 - x0) + abs(y1 - y0), abs(x2 - x1) + abs(y2 - y1)
        k = min(rad, l1 / 2, l2 / 2)
        ux1, uy1 = (x1 - x0) / (l1 or 1), (y1 - y0) / (l1 or 1)
        ux2, uy2 = (x2 - x1) / (l2 or 1), (y2 - y1) / (l2 or 1)
        d += f' L{x1 - ux1 * k:.1f} {y1 - uy1 * k:.1f} Q{x1:.1f} {y1:.1f} {x1 + ux2 * k:.1f} {y1 + uy2 * k:.1f}'
    d += f' L{pts[-1][0]:.1f} {pts[-1][1]:.1f}'
    return f'<path d="{d}" fill="none" stroke="{c}" stroke-width="{sw}"/>'


def circle(x, y, rr, fill, stroke=None, sw=1.6, op=None):
    s = f' stroke="{stroke}" stroke-width="{sw}"' if stroke else ''
    o = f' fill-opacity="{op}"' if op else ''
    return f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{rr}" fill="{fill}"{s}{o}/>'


def bg(w=240, h=150):
    return r(0, 0, w, h, BG, rx=10)


def bars_h(x, y, widths, c=GREY, h=6, gap=10):
    """บรรทัดข้อความจำลอง (แท่งกลมๆ)"""
    return ''.join(r(x, y + i * gap, w_, h, c, rx=h / 2) for i, w_ in enumerate(widths))


def figure(s, cap, sub):
    return f'<figure class="fig">{s}<figcaption><b>{cap}</b><span>{sub}</span></figcaption></figure>'


def row(figs, n, m1=None):
    if m1 is None:
        m1 = n >= 3
    # ภาพเดี่ยวของคอร์สนี้กว้าง 360 หน่วย ใช้ fig-row--narrow (กว้างไม่เกิน 440px) ไม่ให้ภาพขยายจนตัวหนังสือใหญ่เกิน
    extra = (' fig-row--m1' if m1 else '') + (' fig-row--narrow' if n == 1 else '')
    return f'<div class="fig-row fig-row--{n}{extra}">' + ''.join(figs) + '</div>'


def mark(x, y, ok):
    """✓ เขียว / ✕ แดง มุมภาพ"""
    c = GOOD if ok else BAD
    if ok:
        icon = f'<path d="M{x-5} {y} L{x-1.5} {y+3.5} L{x+5} {y-3.5}" fill="none" stroke="#fff" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"/>'
    else:
        icon = (f'<path d="M{x-4} {y-4} L{x+4} {y+4} M{x+4} {y-4} L{x-4} {y+4}" stroke="#fff" stroke-width="2.2" stroke-linecap="round"/>')
    return circle(x, y, 10, c) + icon


def slide(x=20, y=10, w=200, h=112.5):
    """กรอบสไลด์ 16:9 สีขาว"""
    return r(x, y, w, h, WHITE, LINE, rx=4)


FIGS = {}

# =====================================================================
# Data Storytelling
# =====================================================================

# ---------- บท 1: หน้าจอ Google Slides ----------
def gs_ui(focus):
    b = bg(240, 160) + r(8, 8, 224, 144, WHITE, LINE, rx=6)
    on = lambda k: k == focus
    # Menu Bar
    b += r(14, 14, 212, 18, ACC_BG if on('menu') else BG, ACC if on('menu') else None, rx=4, sw=1.8)
    for i in range(5):
        b += r(22 + i * 30, 20, 22, 6, ACC if on('menu') else GREY, rx=3)
    # Slide Panel
    b += r(14, 38, 50, 108, ACC_BG if on('panel') else BG, ACC if on('panel') else None, rx=4, sw=1.8)
    for i in range(3):
        b += r(20, 44 + i * 33, 38, 21.4, WHITE, ACC if on('panel') else GREY, rx=2, sw=1.4 if i == 0 and on('panel') else 1)
    # พื้นที่แก้ไขสไลด์
    b += r(70, 38, 156, 108, ACC_BG if on('edit') else BG, ACC if on('edit') else None, rx=4, sw=1.8)
    b += r(80, 50, 136, 76.5, WHITE, ACC if on('edit') else LINE, rx=3, sw=1.4)
    b += r(92, 62, 70, 8, ACC if on('edit') else GREY, rx=4) + bars_h(92, 80, (100, 84, 92), ACC3 if on('edit') else LINE)
    return svg(b, 'Google Slides ' + focus, 240, 160)

def ratio(kind):
    b = bg(240, 150)
    if kind == '169':
        b += r(40, 26, 160, 90, WHITE, ACC, rx=4, sw=2) + t(120, 78, '16:9', 22, ACC, 700)
    else:
        b += r(40, 26, 160, 90, 'none', GREY, rx=4, dash='4 3')
        b += r(60, 26, 120, 90, WHITE, ACC, rx=4, sw=2) + t(120, 78, '4:3', 22, ACC, 700)
    return svg(b, 'ขนาดสไลด์ ' + kind)

FIGS['ds-w1-ui'] = row([
    figure(gs_ui('menu'), 'Menu Bar', 'แถบเมนูบนสุด File, Edit, View, Insert'),
    figure(gs_ui('panel'), 'Slide Panel', 'รายการสไลด์ทางซ้าย คลิกขวาเพื่อเพิ่ม ลบ หรือ Duplicate'),
    figure(gs_ui('edit'), 'พื้นที่แก้ไขสไลด์', 'ตรงกลางจอ ใช้แก้สไลด์ที่เลือกอยู่'),
], 3)
FIGS['ds-w1-ratio'] = row([
    figure(ratio('169'), '16:9 แนะนำ', 'เต็มจอ Monitor และ Projector สมัยนี้'),
    figure(ratio('43'), '4:3 ขนาดเก่า', 'แคบกว่า 16:9 (เส้นประ) ขึ้นจอใหม่จะมีขอบดำสองข้าง'),
], 2)

# ---------- บท 1: หลัก 1-3-5 ----------
def rule135(n):
    b = bg(240, 135) + slide(20, 11, 200, 112.5)
    if n == 1:
        b += r(36, 24, 120, 10, ACC, rx=5)
        for i, h in enumerate((30, 46, 62)):
            b += r(60 + i * 44, 108 - h, 28, h, ACC)
    elif n == 3:
        b += r(36, 24, 110, 10, GREY, rx=5)
        for i in range(3):
            b += circle(42, 52 + i * 20, 3.5, ACC) + r(52, 48 + i * 20, (130, 110, 120)[i], 8, ACC3, rx=4)
    else:
        b += r(36, 24, 100, 10, GREY, rx=5) + bars_h(36, 46, (90, 70), LINE)
        b += circle(166, 74, 26, WHITE, ACC, 3) + r(161, 42, 10, 6, ACC, rx=2)
        b += t(166, 81, '5 วิ', 15, ACC, 700)
    return svg(b, f'หลัก {n}', 240, 135)

FIGS['ds-w1-135'] = row([
    figure(rule135(1), '1 ความคิดต่อ 1 สไลด์', 'หัวข้อเดียว กราฟเดียว เล่าเรื่องเดียว'),
    figure(rule135(3), 'Bullet ไม่เกิน 3 ข้อ', 'เกิน 3 ข้อให้แตกเป็นสไลด์ใหม่'),
    figure(rule135(5), 'เข้าใจใน 5 วินาที', 'คนดูเห็นปุ๊บรู้ทันทีว่าสไลด์บอกอะไร'),
], 3, m1=False)

# ---------- บท 2: Pyramid Principle ----------
def pyramid(level):
    b = bg(240, 160)
    on = lambda k: k == level
    def box(x, y, w, h, lab, k, size=11.5):
        return r(x, y, w, h, ACC_BG if on(k) else WHITE, ACC if on(k) else GREY, rx=5, sw=2 if on(k) else 1.2) + \
            (t(x + w / 2, y + h / 2 + 4, lab, size, ACC if on(k) else INK, 700 if on(k) else 600) if lab else '')
    xs = (12, 88, 164)
    for x in xs:  # เส้นจาก Key Message ลงเหตุผล
        b += path([(120, 42), (120, 52), (x + 32, 52), (x + 32, 62)], ACC if on('reason') else GREY)
    for i, x in enumerate(xs):
        for j in range(2):
            ex = x + j * 34
            b += path([(x + 32, 90), (x + 32, 100), (ex + 15, 100), (ex + 15, 112)], ACC if on('evidence') else GREY)
    b += box(70, 12, 100, 30, 'Key Message', 'key', 12)
    for i, x in enumerate(xs):
        b += box(x, 62, 64, 28, f'เหตุผล {i + 1}', 'reason', 11.5)
        for j in range(2):
            b += box(x + j * 34, 112, 30, 30, '', 'evidence')
            b += bars_h(x + j * 34 + 6, 121, (18, 12), ACC if on('evidence') else LINE, 4, 8)
    return svg(b, 'Pyramid ' + level, 240, 160)

FIGS['ds-w2-pyramid'] = row([
    figure(pyramid('key'), 'บนสุด: Key Message', 'บอกข้อสรุปก่อนเลยในประโยคแรก'),
    figure(pyramid('reason'), 'กลาง: เหตุผล 3 ข้อ', 'ทำไมข้อสรุปนั้นถึงจริง'),
    figure(pyramid('evidence'), 'ล่าง: หลักฐาน', 'ตัวเลขหรือข้อมูลที่รองรับเหตุผลแต่ละข้อ'),
], 3)

# ---------- บท 4: C.A.R.P. ----------
def carp(k):
    b = bg(240, 135)
    if k == 'R':
        for i in range(3):
            x = 12 + i * 74
            b += r(x, 38, 68, 46, WHITE, LINE, rx=3) + r(x + 6, 44, 40, 6, ACC, rx=3) + bars_h(x + 6, 58, (52, 40, 46), LINE, 4, 8)
        return svg(b, 'Repetition', 240, 135)
    b += slide(20, 11, 200, 112.5)
    if k == 'C':
        b += t(70, 78, '2x', 40, ACC, 700) + bars_h(122, 50, (80, 64, 72, 50), LINE, 6, 12)
    elif k == 'A':
        b += ln(36, 18, 36, 118, ACC, 1.6, '4 3')
        b += r(36, 26, 110, 10, GREY, rx=5) + bars_h(36, 46, (150, 120), LINE)
        b += r(36, 70, 60, 36, GREY, rx=3) + r(104, 70, 60, 36, GREY, rx=3)
    else:  # P
        for x in (32, 124):
            b += r(x, 26, 84, 86, 'none', ACC, rx=6, sw=1.6, dash='4 3')
            b += r(x + 8, 34, 50, 8, GREY, rx=4) + bars_h(x + 8, 52, (66, 54, 60, 44), LINE, 5, 11)
    return svg(b, k, 240, 135)

FIGS['ds-w4-carp'] = row([
    figure(carp('C'), 'C · Contrast', 'ตัวเลขหลักใหญ่กว่าข้อความอื่น 2 เท่า'),
    figure(carp('A'), 'A · Alignment', 'ทุกอย่างชิดเส้นเดียวกัน (เส้นประ)'),
    figure(carp('R'), 'R · Repetition', 'หัวข้อทุกสไลด์ใช้ Font และสีเดิม'),
    figure(carp('P'), 'P · Proximity', 'เรื่องเดียวกันวางใกล้กัน ต่างเรื่องเว้นระยะ'),
], 2)

# ---------- บท 4: ขนาดตัวอักษร ----------
def type_scale():
    b = bg(360, 170)
    rows = (('หัวข้อ', 36, 'Heading'), ('หัวข้อรอง', 28, 'Subheading'), ('เนื้อหา', 24, 'Body Text'), ('คำอธิบาย', 18, 'Caption / Label'))
    y = 14
    for s, pt, name in rows:
        size = pt * 0.75
        y += size + 10
        b += t(24, y, s, size, INK, 700 if pt >= 28 else 400, 'start')
        b += t(336, y - size * 0.3, f'{pt}pt', 13, ACC, 700, 'end')
        b += t(270, y - size * 0.3, name, 11.5, INK2, 400, 'end')
    return svg(b, 'ขนาดตัวอักษร', 360, 170)

FIGS['ds-w4-type'] = row([
    figure(type_scale(), 'ขนาดตัวอักษรขั้นต่ำ', 'หัวข้อ 36pt ลดลงทีละขั้นจนถึงคำอธิบาย 18pt'),
], 1)

# ---------- บท 4: สี 3-2-1 ----------
def color321():
    W, H = 360, 160
    b = bg(W, H)
    x = 20
    parts = ((0.6, '#E9ECF0', 'Base', '60%'), (0.3, '#4F7DF3', 'Support', '30%'), (0.1, '#F07C2B', 'Accent', '10%'))
    for p, c, name, pct in parts:
        w_ = 320 * p
        b += r(x, 22, w_, 30, c, rx=0)
        b += t(x + w_ / 2, 70, name, 12, INK, 700) + t(x + w_ / 2, 86, pct, 12, INK2)
        x += w_
    b += r(20, 22, 320, 30, 'none', LINE, rx=4)
    # สไลด์ตัวอย่างใช้สีตามสัดส่วน
    b += r(90, 98, 180, 54, WHITE, LINE, rx=4)
    b += r(100, 106, 70, 7, '#5F6773', rx=3)
    for i, h in enumerate((18, 26, 22)):
        b += r(104 + i * 18, 146 - h, 12, h, '#4F7DF3' if i != 1 else '#8FB0F7', rx=1)
    b += r(104 + 3 * 18, 146 - 30, 12, 30, '#F07C2B', rx=1)
    b += t(236, 132, '+', 18, '#F07C2B', 700)
    return svg(b, 'สี 3-2-1', W, H)

FIGS['ds-w4-color'] = row([
    figure(color321(), 'สัดส่วนสี 60 · 30 · 10', 'พื้นหลังและข้อความ 60% กราฟ 30% สีเน้นแค่ 10% ใช้กับจุดสำคัญที่สุด'),
], 1)

# ---------- บท 5: Chart Selection Guide 8 แบบ ----------
def ch_axes(b):
    return b + ln(30, 18, 30, 124) + ln(30, 124, 222, 124)

def chart_kind(k):
    b = bg(240, 140)
    if k == 'bar':
        b = ch_axes(b)
        for i, h in enumerate((70, 92, 56, 80)):
            b += r(46 + i * 44, 124 - h, 28, h, ACC)
    elif k == 'line':
        b = ch_axes(b)
        pts = [(40 + i * 25, y) for i, y in enumerate((98, 90, 94, 72, 76, 56, 50, 34))]
        b += f'<polyline points="{" ".join(f"{x},{y}" for x, y in pts)}" fill="none" stroke="{ACC}" stroke-width="2.6" stroke-linejoin="round"/>'
    elif k in ('pie', 'pie8'):
        parts = (0.4, 0.27, 0.18, 0.15) if k == 'pie' else (0.17, 0.15, 0.14, 0.13, 0.12, 0.11, 0.1, 0.08)
        cols = (ACC, ACC2, ACC3, ACC4) if k == 'pie' else ('#9AA1AC', '#A9AFB9', '#B6BCC5', '#C3C8D0', '#CDD1D8', '#D6DAE0', '#DFE2E7', '#E8EAEE')
        cx, cy, R, a = 120, 70, 54, -math.pi / 2
        for p, c in zip(parts, cols):
            a2 = a + p * 2 * math.pi
            b += (f'<path d="M{cx} {cy} L{cx + R * math.cos(a):.1f} {cy + R * math.sin(a):.1f} A{R} {R} 0 0 1 '
                  f'{cx + R * math.cos(a2):.1f} {cy + R * math.sin(a2):.1f} Z" fill="{c}" stroke="#fff" stroke-width="2"/>')
            a = a2
        if k == 'pie':
            b += circle(cx, cy, 26, BG)
    elif k in ('barh', 'barh8', 'manybar'):
        n = 8 if k != 'barh' else 5
        ws = (180, 158, 140, 120, 100, 84, 66, 50)[:n]
        hgt = 108 / n
        for i, w_ in enumerate(ws):
            c = ACC if (k == 'barh' or i == 0 or k == 'manybar') else GREY
            b += r(30, 14 + i * hgt + 2, w_, hgt - 5, c, rx=2)
        b += ln(30, 10, 30, 126)
    elif k == 'scatter':
        b = ch_axes(b)
        for x, y in ((44, 110), (58, 100), (70, 106), (84, 88), (98, 92), (110, 76), (124, 80), (138, 62), (152, 68), (166, 50), (182, 54), (198, 36), (212, 30)):
            b += circle(x, y, 4.5, ACC, op='.85')
    elif k == 'area':
        b = ch_axes(b)
        top = [(30, 76), (68, 64), (106, 70), (144, 50), (182, 46), (222, 32)]
        mid = [(30, 100), (68, 94), (106, 96), (144, 84), (182, 82), (222, 74)]
        poly = lambda up, low, c: f'<polygon points="{" ".join(f"{x},{y}" for x, y in up + low[::-1])}" fill="{c}"/>'
        b += poly(top, mid, ACC3) + poly(mid, [(x, 124) for x, _ in mid], ACC)
    elif k == 'big':
        b += r(50, 26, 140, 54, ACC, rx=8) + bars_h(50, 94, (140, 100), GREY, 7, 14)
    elif k == 'bar12':
        b = ch_axes(b)
        for i in range(12):
            h = 40 + 40 * math.sin((i - 2) / 11 * math.pi)
            b += r(36 + i * 15.5, 124 - h, 10, h, GREY, rx=1)
    elif k == 'line12':
        b = ch_axes(b)
        pts = [(40 + i * 16.5, 124 - (40 + 40 * math.sin((i - 2) / 11 * math.pi))) for i in range(12)]
        b += f'<polyline points="{" ".join(f"{x:.1f},{y:.1f}" for x, y in pts)}" fill="none" stroke="{ACC}" stroke-width="2.6" stroke-linejoin="round"/>'
        for x, y in pts:
            b += circle(x, y, 3, WHITE, ACC, 1.8)
    return b

def chart_fig(k, ok=None):
    b = chart_kind(k)
    if ok is not None:
        b += mark(222, 18, ok)
    return svg(b, k, 240, 140)

FIGS['ds-w5-guide'] = row([
    figure(chart_fig('bar'), 'เปรียบเทียบค่า', 'Bar Chart แนวตั้งหรือแนวนอน'),
    figure(chart_fig('line'), 'แนวโน้มตามเวลา', 'Line Chart'),
    figure(chart_fig('pie'), 'สัดส่วนไม่เกิน 5 ชิ้น', 'Pie หรือ Donut Chart'),
    figure(chart_fig('manybar'), 'สัดส่วนเกิน 5 ชิ้น', 'ใช้ Bar Chart แทน Pie'),
], 4, m1=False) + '\n' + row([
    figure(chart_fig('scatter'), 'ความสัมพันธ์', 'Scatter Plot'),
    figure(chart_fig('area'), 'ส่วนประกอบเปลี่ยนตามเวลา', 'Stacked Area Chart'),
    figure(chart_fig('big'), 'ตัวเลขเดียวที่สำคัญมาก', 'Big Number + Text'),
    figure(chart_fig('barh8'), 'การจัดอันดับ', 'Horizontal Bar Chart เรียงมากไปน้อย'),
], 4, m1=False)

FIGS['ds-w5-wrong'] = row([
    figure(chart_fig('pie8', False), '❌ ยอดขาย 8 ทีมเป็น Pie', 'ชิ้นขนาดใกล้กัน ตาต้องเดาว่าทีมไหนอันดับ 1'),
    figure(chart_fig('barh8', True), '✅ Horizontal Bar เรียงมากไปน้อย', 'เห็นทันทีว่าทีมไหนอันดับ 1'),
], 2) + '\n' + row([
    figure(chart_fig('bar12', False), '❌ อุณหภูมิ 12 เดือนเป็น Bar', 'แท่งดูแยกจากกัน ไม่เห็น Trend'),
    figure(chart_fig('line12', True), '✅ Line Chart', 'เห็นขึ้นลงตลอดปีชัดเจน'),
], 2)

# ---------- บท 5: ปรับแต่ง Chart 6 ขั้น ----------
HS = (100, 84, 70, 56, 42)

def polish(step):
    b = bg(240, 170)
    x0, y0 = 36, 140
    if step <= 1:
        for y in (44, 76, 108):
            b += ln(x0, y, 226, y, BAD if step == 1 else GREY, 1.2, '4 3')
    b += ln(x0, 16, x0, y0) + ln(x0, y0, 226, y0)
    if step <= 2:
        on = step == 2
        b += r(156, 14, 66, 20, WHITE, BAD if on else GREY, rx=4, dash='4 3' if on else None)
        b += r(162, 21, 8, 6, GREY, rx=1) + r(174, 22, 40, 4, GREY, rx=2)
    for i, h in enumerate(HS):
        c = ACC if (step >= 4 and i == 0) else (GREY if step >= 4 else MUTE)
        b += r(52 + i * 34, y0 - h, 24, h, c)
    if step >= 3:
        for i, h in enumerate(HS):
            c = ACC if step == 3 or (step >= 4 and i == 0) else GREY
            b += r(50 + i * 34, y0 - h - 15, 28, 11, c, rx=5)
    if step >= 5:
        on = step == 5
        b += t(131, 162, 'ทีม', 15, ACC if on else INK2, 700 if on else 400)
        b += t(40, 14, '↑ ยอดขาย', 15, ACC if on else INK2, 700 if on else 400, 'start')
    return svg(b, f'ปรับ Chart ขั้น {step}', 240, 170)

def decimals():
    b = bg(240, 170)
    b += t(120, 62, '1,234,567.23', 22, BAD, 700) + ln(162, 55, 192, 55, BAD, 2.4)
    b += t(120, 122, '1,234,567', 26, ACC, 700)
    return svg(b, 'ตัดทศนิยม', 240, 170)

FIGS['ds-w5-polish'] = row([
    figure(polish(1), '1. ลบ Gridlines', 'เส้นแดงประคือเส้นตารางที่ลบออก กราฟโล่งขึ้น'),
    figure(polish(2), '2. ลบ Legend', 'มีข้อมูลชุดเดียว Legend ไม่ได้บอกอะไรเพิ่ม'),
    figure(polish(3), '3. เพิ่ม Data Labels', 'ใส่ตัวเลขบนแท่ง คนดูไม่ต้องเดาจากแกน'),
    figure(polish(4), '4. สีเน้นแท่งเดียว', 'แท่งที่อยากให้เห็นใช้สีเน้น ที่เหลือเป็นสีเทา'),
    figure(polish(5), '5. ชื่อแกน X และ Y', 'บอกว่าแกนนอนคือทีม แกนตั้งคือยอดขาย'),
    figure(decimals(), '6. ตัดทศนิยม', '1,234,567 อ่านเร็วกว่า 1,234,567.23'),
], 3, m1=False)

# ---------- บท 7: Layout 7 แบบ ----------
def layout(k):
    b = bg(240, 135) + slide(20, 11, 200, 112.5)
    if k == 'title':
        b += r(50, 48, 140, 14, ACC, rx=7) + r(80, 72, 80, 7, GREY, rx=3.5)
    elif k == 'section':
        b = bg(240, 135) + r(20, 11, 200, 112.5, ACC_BG, ACC, rx=4, sw=1.6) + r(40, 60, 110, 14, ACC, rx=7)
    elif k == 'content':
        b += r(36, 24, 110, 10, GREY, rx=5) + bars_h(36, 48, (160, 140, 150, 120, 100), ACC3, 6, 12)
    elif k == 'two':
        b += r(36, 24, 110, 10, GREY, rx=5)
        for x in (36, 124):
            b += r(x, 44, 80, 66, ACC_BG, ACC, rx=4, sw=1.4) + bars_h(x + 8, 54, (58, 46, 52, 40), ACC3, 5, 11)
    elif k == 'big':
        b += r(60, 36, 120, 40, ACC, rx=8) + r(70, 88, 100, 7, GREY, rx=3.5)
    elif k == 'chart':
        b += r(36, 20, 90, 8, GREY, rx=4)
        for i, h in enumerate((40, 62, 52, 78, 70)):
            b += r(44 + i * 34, 114 - h, 22, h, ACC)
    elif k == 'closing':
        b += r(36, 24, 90, 10, GREY, rx=5)
        for i in range(3):
            b += r(36, 46 + i * 20, 12, 12, WHITE, ACC, rx=3, sw=1.6) + r(56, 49 + i * 20, (120, 100, 110)[i], 6, ACC3, rx=3)
    return svg(b, 'Layout ' + k, 240, 135)

FIGS['ds-w7-layouts'] = row([
    figure(layout('title'), '1. Title Slide', 'ชื่อเรื่องตรงกลาง ผู้นำเสนอด้านล่าง'),
    figure(layout('section'), '2. Section Header', 'สีพื้นต่างจากหน้าปกติ คั่นหัวข้อใหม่'),
    figure(layout('content'), '3. Content + Text', 'หัวข้อด้านบน เนื้อหาด้านล่าง'),
    figure(layout('two'), '4. Two Column', 'สองช่องซ้ายขวา เทียบ 2 ด้าน'),
], 4, m1=False) + '\n' + row([
    figure(layout('big'), '5. Big Number', 'ตัวเลขใหญ่กลางหน้า ประโยคสั้นใต้ตัวเลข'),
    figure(layout('chart'), '6. Chart Full Page', 'กราฟใหญ่เต็มหน้า หัวข้อสั้นด้านบน'),
    figure(layout('closing'), '7. Closing Slide', 'สรุป และ Next Steps เป็นข้อๆ'),
], 3, m1=False)

# =====================================================================
# Data Analysis
# =====================================================================

# ---------- บท 3: ส่วนประกอบ Pivot Table ----------
PIV = (('สาขา A', '245', '-', '245'), ('สาขา B', '-', '175', '175'), ('สาขา C', '140', '-', '140'), ('Grand Total', '385', '175', '490'))

def pivot(focus):
    b = bg(240, 172)
    on = lambda k: k == focus
    b += r(8, 8, 224, 22, ACC_BG if on('filters') else WHITE, ACC if on('filters') else LINE, rx=4, sw=1.8 if on('filters') else 1)
    b += t(16, 23, 'Filter: ปี 2026', 11, ACC if on('filters') else INK2, 700 if on('filters') else 400, 'start')
    cx = (8, 82, 132, 182, 232)
    y0, rh = 40, 24
    def cell(i, j, s, zone, head=False):
        x, w_ = cx[j], cx[j + 1] - cx[j]
        y = y0 + i * rh
        hl = on(zone)
        out = r(x, y, w_, rh, ACC_BG if hl else (BG if head else WHITE), LINE, rx=0, sw=0.8)
        anchor, tx = ('start', x + 6) if j == 0 else ('end', x + w_ - 6)
        return out + t(tx, y + 16, s, 11, ACC if hl else INK, 700 if (hl or head) else 400, anchor)
    heads = ('สาขา', 'กาแฟ', 'ชานม', 'Total')
    for j, s in enumerate(heads):
        b += cell(0, j, s, 'columns' if j in (1, 2) else '-', True)
    for i, rowv in enumerate(PIV):
        for j, s in enumerate(rowv):
            zone = 'rows' if (j == 0 and i < 3) else ('values' if j > 0 else '-')
            b += cell(i + 1, j, s, zone, i == 3 and j == 0)
    hl = {'rows': (cx[0], y0 + rh, cx[1] - cx[0], rh * 3), 'columns': (cx[1], y0, cx[3] - cx[1], rh),
          'values': (cx[1], y0 + rh, cx[4] - cx[1], rh * 4)}.get(focus)
    if hl:
        b += r(*hl, 'none', ACC, rx=2, sw=2)
    return svg(b, 'Pivot ' + focus, 240, 172)

FIGS['da-w3-pivot'] = row([
    figure(pivot('rows'), 'Rows', 'หมวดหมู่ที่แยกเป็นแถว เช่น สาขา'),
    figure(pivot('columns'), 'Columns', 'หมวดหมู่ที่แยกเป็นคอลัมน์ เช่น สินค้า'),
    figure(pivot('values'), 'Values', 'ตัวเลขที่สรุป เช่น ผลรวมยอดขาย'),
    figure(pivot('filters'), 'Filters', 'กรองข้อมูลก่อนสรุป เช่น เฉพาะปี 2026'),
], 2)

# ---------- บท 4: Mean vs Median ----------
def mean_median(k):
    W, H = 360, 150
    b = bg(W, H)
    X = lambda v: 30 + v / 5000 * 300
    b += ln(30, 112, 330, 112, MUTE)
    for v, s in ((0, '0'), (1000, '1,000'), (5000, '5,000')):
        b += ln(X(v), 108, X(v), 116, MUTE) + t(X(v), 132, s, 11, INK2)
    for i in range(4):
        b += circle(X(100), 100 - i * 13, 5.5, GREY)
    b += circle(X(5000), 100, 5.5, GREY) + t(X(5000), 84, 'โน้ตบุ๊ก', 11, INK2)
    v, lab = (1080, 'Mean = 1,080') if k == 'mean' else (100, 'Median = 100')
    b += ln(X(v), 22, X(v), 112, ACC, 2.4)
    b += t(X(v) + 6, 28, lab, 13, ACC, 700, 'start')
    return svg(b, k, W, H)

FIGS['da-w4-mean'] = row([
    figure(mean_median('mean'), 'Mean ถูกดึงไปทางค่าผิดปกติ', 'วันที่ซื้อโน้ตบุ๊ก 5,000 ทำให้ค่าเฉลี่ยเป็น 1,080 ทั้งที่วันปกติใช้ 100'),
    figure(mean_median('median'), 'Median อยู่ตรงกลางจริง', 'เรียง 5 วันแล้วหยิบตัวกลาง ได้ 100 ตรงกับวันปกติ'),
], 2)

# ---------- บท 4: สัดส่วน ----------
def proportion():
    W, H = 360, 112
    b = bg(W, H)
    b += t(30, 26, 'ค่าใช้จ่ายรวม 10,000 บาท', 12, INK2, 400, 'start')
    b += r(30, 38, 300, 34, GREY, rx=4) + r(30, 38, 90, 34, ACC, rx=4) + r(116, 38, 4, 34, ACC, rx=0)
    b += t(75, 60, '30%', 14, WHITE, 700)
    b += t(30, 94, 'ค่าอาหาร 3,000', 12, ACC, 700, 'start')
    return svg(b, 'สัดส่วน', W, H)

FIGS['da-w4-share'] = row([
    figure(proportion(), 'ค่าอาหารคิดเป็น 30%', '3,000 ÷ 10,000 × 100 = 30% ของค่าใช้จ่ายทั้งหมด'),
], 1)

# ---------- บท 4: แนวโน้ม ----------
def growth():
    W, H = 360, 170
    b = bg(W, H)
    base = 146
    k = 100 / 12000
    for x, v, lab in ((90, 10000, 'เดือนก่อน'), (210, 12000, 'เดือนนี้')):
        h = v * k
        b += r(x, base - h, 60, h, GREY, rx=3)
        b += t(x + 30, base + 16, lab, 11.5, INK2)
        b += t(x + 30, base - h - 6, f'{v:,}', 12, INK, 600)
    # ส่วนที่เพิ่ม
    hd = 2000 * k
    top = base - 12000 * k
    b += r(210, top, 60, hd, ACC, rx=3)
    b += ln(150, base - 10000 * k, 286, base - 10000 * k, ACC, 1.4, '4 3')
    b += t(296, top + hd / 2 + 5, '+20%', 14, ACC, 700, 'start')
    return svg(b, 'แนวโน้ม', W, H)

FIGS['da-w4-growth'] = row([
    figure(growth(), 'ยอดขายเพิ่มขึ้น 20%', 'ส่วนสีน้ำเงินคือที่เพิ่มมา 2,000 เทียบกับเดือนก่อน 10,000'),
], 1)

# ---------- บท 5: Priority ----------
def priority():
    W, H = 360, 150
    b = bg(W, H)
    items = (('สาขา B โต 20%', 2, 3, True), ('ค่าอาหาร 30%', 1, 2, True), ('บิลเฉลี่ยใกล้เคียง', 1, 1, False))
    U = 34
    for i, (lab, s, im, keep) in enumerate(items):
        y = 18 + i * 40
        c1, c2 = (ACC, ACC2) if keep else (GREY, '#DDE1E7')
        b += t(122, y + 17, lab, 12, INK if keep else MUTE, 600, 'end')
        b += r(132, y, im * U, 24, c1, rx=3) + r(132 + im * U, y, s * U, 24, c2, rx=3)
        b += t(132 + (s + im) * U + 8, y + 17, f'{s + im}', 13, ACC if keep else MUTE, 700, 'start')
        if not keep:
            b += t(132 + (s + im) * U + 24, y + 17, 'ตัดออก', 11, BAD, 700, 'start')
    b += ln(132, 10, 132, 140, MUTE)
    return svg(b, 'Priority', W, H)

FIGS['da-w5-priority'] = row([
    figure(priority(), 'เรียง Insight ตามคะแนนรวม', 'แท่งเข้ม = มีผลต่อการตัดสินใจ แท่งอ่อน = น่าตกใจ คะแนนรวมสูงสุดนำเสนอก่อน'),
], 1)

# ---------- บท 7: กราฟพื้นฐาน 4 แบบ ----------
def basic(k):
    b = bg(240, 170)
    ax = ln(30, 20, 30, 146) + ln(30, 146, 226, 146)
    if k == 'bar':
        b += ax
        for i, h in enumerate((96, 70, 112)):
            b += r(56 + i * 56, 146 - h, 36, h, ACC)
        for i, s in enumerate(('สาขา A', 'สาขา B', 'สาขา C')):
            b += t(74 + i * 56, 162, s, 11, INK2)
    elif k == 'line':
        b += ax
        pts = [(42 + i * 25, y) for i, y in enumerate((110, 96, 104, 80, 86, 62, 54, 40))]
        b += f'<polyline points="{" ".join(f"{x},{y}" for x, y in pts)}" fill="none" stroke="{ACC}" stroke-width="2.6" stroke-linejoin="round"/>'
        for x, y in pts:
            b += circle(x, y, 3.5, WHITE, ACC, 2)
        b += t(128, 162, 'สัปดาห์ที่ 1 → 8', 11, INK2)
    elif k == 'pie':
        cx, cy, R, a = 120, 85, 62, -math.pi / 2
        for p, c in zip((0.38, 0.27, 0.2, 0.15), (ACC, ACC2, ACC3, ACC4)):
            a2 = a + p * 2 * math.pi
            b += (f'<path d="M{cx} {cy} L{cx + R * math.cos(a):.1f} {cy + R * math.sin(a):.1f} A{R} {R} 0 0 1 '
                  f'{cx + R * math.cos(a2):.1f} {cy + R * math.sin(a2):.1f} Z" fill="{c}" stroke="#fff" stroke-width="2"/>')
            a = a2
    else:
        b += ax + ln(42, 130, 214, 36, ACC2, 1.6, '4 3')
        for x, y in ((48, 128), (62, 118), (70, 122), (84, 104), (96, 108), (108, 92), (118, 96), (132, 80), (144, 84), (156, 66), (170, 70), (184, 52), (198, 46), (210, 38), (90, 124), (150, 92)):
            b += circle(x, y, 4.5, ACC, op='.85')
        b += t(128, 162, 'จำนวนบิล →', 11, INK2) + t(34, 13, '↑ ยอดขาย', 11, INK2, 400, 'start')
    return svg(b, k, 240, 170)

FIGS['da-w7-charts'] = row([
    figure(basic('bar'), 'Bar Chart (แท่ง)', 'เทียบหมวดหมู่ เช่น ยอดขายแต่ละสาขา'),
    figure(basic('line'), 'Line Chart (เส้น)', 'ดูแนวโน้มตามเวลา เช่น ค่าใช้จ่ายรายสัปดาห์'),
    figure(basic('pie'), 'Pie Chart (วงกลม)', 'ดูสัดส่วนเทียบทั้งหมด ไม่เกิน 5–6 ส่วน'),
    figure(basic('scatter'), 'Scatter Plot (จุดกระจาย)', 'ดูความสัมพันธ์ของตัวเลข 2 ชุด'),
], 2)

# ---------- แทรกลงไฟล์ ----------
BASE = pathlib.Path(__file__).resolve().parent.parent / 'content/courses'
pat = re.compile(r'<!-- fig:([\w-]+) -->.*?<!-- /fig -->', re.S)
used = set()
for course in ('data-analysis-viz', 'data-storytelling'):
    for md in sorted((BASE / course).rglob('*.md')):
        s = md.read_text(encoding='utf8')
        def rep(m):
            used.add(m.group(1))
            return f'<!-- fig:{m.group(1)} -->\n{FIGS[m.group(1)]}\n<!-- /fig -->'
        n = pat.sub(rep, s)
        if n != s:
            md.write_text(n, encoding='utf8'); print('updated', md.relative_to(BASE))
print('unused:', sorted(set(FIGS) - used))
