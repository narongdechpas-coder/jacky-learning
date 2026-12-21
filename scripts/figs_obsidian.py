"""สร้างภาพ SVG ประกอบบทเรียนคอร์ส Obsidian แล้วแทรกลงไฟล์ Markdown

ในไฟล์ .md ใส่ตัวบอกตำแหน่ง <!-- fig:ชื่อ --> ... <!-- /fig --> สคริปต์จะเขียนทับเนื้อหาระหว่างสองบรรทัดนี้
รันซ้ำได้: python3 scripts/figs_obsidian.py

กติกาภาพ (ตาม CLAUDE.md): หนึ่งภาพหนึ่ง Element · สีม่วงชี้ส่วนที่กำลังพูดถึง ที่เหลือเป็นสีเทา
ภาพทุกภาพกว้าง 360 หน่วย ตัวอักษรเล็กสุด 11–12 หน่วย เพื่อให้อ่านได้บนมือถือ (แถวละไม่เกิน 2 ภาพ)
ภาพเป็นหน้าจอจำลองแบบย่อ ไม่ใช่ภาพหน้าจอจริง ชื่อเมนูในภาพต้องตรงกับเนื้อหาในบท
"""
import re, pathlib, html

INK, INK2, MUTE, GREY, LINE, BG, WHITE = '#1B1F24', '#5F6773', '#A3AAB4', '#C9CED6', '#D5D9DF', '#F5F6F8', '#FFFFFF'
FAINT = '#E9ECF0'
ACC, ACC_BG, ACC_LINE = '#7C3AED', '#F1EBFF', '#C4B0F7'
GOOD, BAD = '#1F9D6B', '#D64545'
MONO = 'ui-monospace, SFMono-Regular, Menlo, Consolas, monospace'
W, H = 360, 220


def esc(s):
    return html.escape(str(s), quote=False)


def svg(body, title, w=W, h=H):
    return (f'<svg viewBox="0 0 {w} {h}" role="img" aria-label="{esc(title)}" xmlns="http://www.w3.org/2000/svg">'
            f'<title>{esc(title)}</title>{body}</svg>')


def r(x, y, w, h, fill=WHITE, stroke=None, rx=4, sw=1, dash=None):
    s = f' stroke="{stroke}" stroke-width="{sw}"' if stroke else ''
    d = f' stroke-dasharray="{dash}"' if dash else ''
    return f'<rect x="{x:.1f}" y="{y:.1f}" width="{max(w, 0):.1f}" height="{max(h, 0):.1f}" rx="{rx}" fill="{fill}"{s}{d}/>'


def t(x, y, s, size=12, c=INK, w=400, anchor='start', mono=False):
    fam = f' font-family="{MONO}"' if mono else ''
    return (f'<text x="{x:.1f}" y="{y:.1f}" font-size="{size}" fill="{c}" font-weight="{w}" '
            f'text-anchor="{anchor}"{fam}>{esc(s)}</text>')


def rich(x, y, segs, size=12, anchor='start'):
    """ข้อความหลายสีในบรรทัดเดียว segs = [(ข้อความ, สี, น้ำหนัก, mono)]"""
    out = []
    for seg in segs:
        s = seg[0]
        c = seg[1] if len(seg) > 1 else INK
        w = seg[2] if len(seg) > 2 else 400
        m = seg[3] if len(seg) > 3 else False
        fam = f' font-family="{MONO}"' if m else ''
        out.append(f'<tspan fill="{c}" font-weight="{w}"{fam}>{esc(s)}</tspan>')
    return f'<text x="{x:.1f}" y="{y:.1f}" font-size="{size}" text-anchor="{anchor}">{"".join(out)}</text>'


def line(x1, y1, x2, y2, c=LINE, sw=1, dash=None):
    d = f' stroke-dasharray="{dash}"' if dash else ''
    return f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="{c}" stroke-width="{sw}"{d}/>'


def badge(x, y, n, c=ACC):
    return f'<circle cx="{x}" cy="{y}" r="9" fill="{c}"/>' + t(x, y + 4, n, 11, WHITE, 700, 'middle')


def frame(w=W, h=H):
    return r(0.5, 0.5, w - 1, h - 1, WHITE, LINE, 8)


def file_icon(x, y, c):
    return (f'<path d="M{x} {y}h6l3 3v8h-9z" fill="none" stroke="{c}" stroke-width="1.2"/>')


def folder_icon(x, y, c):
    return f'<path d="M{x} {y+2}h4l1.5 1.5h5.5v7h-11z" fill="{c}"/>'


def cursor(x, y, h=14, c=ACC):
    return f'<rect x="{x:.1f}" y="{y:.1f}" width="1.6" height="{h}" fill="{c}"/>'


# ---------- หน้าต่าง Obsidian จำลอง ----------
# พื้นที่: left (Sidebar ซ้าย = ไฟล์) · editor (พื้นที่เขียน) · right (Sidebar ขวา) · status (แถบล่างขวา)
# Vault ใหม่ซ่อน Ribbon (แถบไอคอนซ้ายสุด) ไว้ ภาพจึงไม่วาด Ribbon (RIB_W = 0)
RIB_W, LEFT_W = 0, 104


def note_lines(x, y, lines, focus, maxw):
    """วาดเนื้อหาโน้ต lines = [(ชนิด, ข้อความ)] ชนิด: h1 h2 p li task done raw link prop quote"""
    b = ''
    ink = INK if focus else MUTE
    for kind, s in lines:
        if kind == 'h1':
            b += t(x, y + 4, s, 15, ink, 700); y += 24
        elif kind == 'h2':
            b += t(x, y + 2, s, 13, ink, 700); y += 20
        elif kind == 'li':
            b += f'<circle cx="{x+3}" cy="{y-4}" r="2" fill="{ink}"/>' + t(x + 10, y, s, 12, ink); y += 18
        elif kind in ('task', 'done'):
            b += r(x, y - 10, 10, 10, WHITE, ink, 2)
            if kind == 'done':
                b += f'<path d="M{x+2} {y-5}l2.5 2.5 4-5" fill="none" stroke="{ink}" stroke-width="1.5"/>'
            b += t(x + 15, y, s, 12, MUTE if kind == 'done' else ink); y += 18
        elif kind == 'raw':
            b += t(x, y, s, 11.5, ink, 400, mono=True); y += 18
        elif kind == 'link':
            b += t(x, y, s, 12, ACC if focus else MUTE, 600); y += 18
        elif kind == 'rich':
            b += rich(x, y, s, 12); y += 18
        elif kind == 'gap':
            y += int(s) if s else 6
        else:
            b += t(x, y, s, 12, ink); y += 18
    return b


def obs(files=(), title='', lines=(), right=None, hl=None, tab=None, status='', vault='MyVault',
        sel=None, h=H, ribbon_hl=None, extra=''):
    """files = [(ชื่อ, 'f'|'d', ระดับย่อหน้า)] · right = (หัวข้อ, [บรรทัด]) · hl = พื้นที่ที่เน้น"""
    b = frame(W, h)
    ed_x = RIB_W + LEFT_W
    ed_w = (W - ed_x) if right is None else 166
    rx = ed_x + ed_w
    # ---- Ribbon (วาดเฉพาะเมื่อ RIB_W > 0) ----
    if RIB_W:
        on = hl == 'ribbon'
        if on:
            b += r(2, 2, RIB_W - 3, h - 4, ACC_BG, ACC, 6, 1.5)
        for i in range(5):
            c = ACC if on or ribbon_hl == i else GREY
            b += r(7, 12 + i * 22, 11, 11, c, None, 3)
        b += line(RIB_W, 1, RIB_W, h - 1)
    # ---- Sidebar ซ้าย ----
    on = hl == 'left'
    lx = RIB_W
    if on:
        b += r(lx + 2, 2, LEFT_W - 4, h - 4, ACC_BG, ACC, 6, 1.5)
    y = 22
    for name, kind, lvl in files:
        c = INK if (on or hl is None) else MUTE
        if sel == name:
            b += r(lx + 4, y - 12, LEFT_W - 8, 17, ACC_LINE if on else FAINT, None, 3)
        ix = lx + 8 + lvl * 10
        b += (folder_icon(ix, y - 9, c) if kind == 'd' else file_icon(ix + 1, y - 10, c))
        b += t(ix + 15, y, name, 11.5, c, 600 if kind == 'd' else 400)
        y += 19
    b += line(lx + 6, h - 24, lx + LEFT_W - 6, h - 24, FAINT)
    b += t(lx + 10, h - 9, '▾ ' + vault, 11.5, INK if (on or hl is None) else MUTE, 600)
    b += line(ed_x, 1, ed_x, h - 1)
    # ---- พื้นที่เขียน ----
    on = hl == 'editor'
    if on:
        b += r(ed_x + 2, 2, ed_w - 4, h - 26, ACC_BG, ACC, 6, 1.5)
    tb = tab if tab is not None else title
    if tb:
        b += r(ed_x + 8, 6, min(10 + len(tb) * 7.2, ed_w - 16), 18, WHITE if on else BG, LINE, 4)
        b += t(ed_x + 14, 19, tb, 11, INK2 if (on or hl is None) else MUTE)
    focus = on or hl is None
    y = 46
    if title:
        b += t(ed_x + 12, y, title, 15, INK if focus else MUTE, 700); y += 24
    b += note_lines(ed_x + 12, y, lines, focus, ed_w - 24)
    # ---- Sidebar ขวา ----
    if right is not None:
        on = hl == 'right'
        b += line(rx, 1, rx, h - 1)
        if on:
            b += r(rx + 2, 2, W - rx - 4, h - 26, ACC_BG, ACC, 6, 1.5)
        head, items = right
        c = INK if (on or hl is None) else MUTE
        b += t(rx + 8, 22, head, 11, c, 700)
        yy = 42
        for it in items:
            if isinstance(it, tuple):
                kind, s = it
            else:
                kind, s = 'p', it
            if kind == 'link':
                b += t(rx + 8, yy, s, 11, ACC if on else c, 600)
            elif kind == 'small':
                b += t(rx + 8, yy, s, 11, INK2 if on else MUTE)
            else:
                b += t(rx + 8, yy, s, 11, c)
            yy += 17
    # ---- Status bar ----
    on = hl == 'status'
    b += line(ed_x, h - 22, W - 1, h - 22, FAINT)
    if on:
        b += r(ed_x + 2, h - 21, W - ed_x - 4, 19, ACC_BG, ACC, 5, 1.5)
    if status:
        b += t(W - 10, h - 8, status, 11, INK if on else (INK2 if hl is None else MUTE), 400, 'end')
    return b + extra


def figure(svgcode, cap, sub=''):
    s = f'<span>{sub}</span>' if sub else ''
    return f'<figure class="fig">{svgcode}<figcaption><b>{cap}</b>{s}</figcaption></figure>'


def row(figs, n=2):
    return f'<div class="fig-row fig-row--{n}">' + ''.join(figs) + '</div>'


# ---------- หน้าต่างโปรแกรมอื่น ----------
def finder(path, rows, hl_rows=(), title='', h=H, dim_rows=()):
    """หน้าต่างจัดการไฟล์ของเครื่อง rows = [(ชื่อ, 'f'|'d', คำอธิบาย)]"""
    b = frame(W, h) + r(1, 1, W - 2, 30, BG, None, 8) + line(1, 31, W - 1, 31)
    for i, c in enumerate(['#E6E8EC', '#E6E8EC', '#E6E8EC']):
        b += f'<circle cx="{14 + i * 12}" cy="16" r="4" fill="{c}"/>'
    b += t(56, 20, path, 12, INK2)
    y = 56
    for name, kind, note in rows:
        on = name in hl_rows
        dim = name in dim_rows
        if on:
            b += r(8, y - 15, W - 16, 22, ACC_BG, ACC, 5, 1.2)
        c = ACC if on else (MUTE if dim else INK2)
        b += (folder_icon(18, y - 10, c) if kind == 'd' else file_icon(19, y - 11, c))
        b += t(38, y, name, 12.5, INK if on else (MUTE if dim else INK2), 600 if on else 400)
        if note:
            b += t(W - 16, y, note, 11, ACC if on else MUTE, 400, 'end')
        y += 27
    return b


def plain_editor(name, lines, hl_marks=True, h=H):
    """โปรแกรมแก้ข้อความธรรมดา (เช่น Notepad) เปิดไฟล์ .md ตรงๆ"""
    b = frame(W, h) + r(1, 1, W - 2, 30, BG, None, 8) + line(1, 31, W - 1, 31)
    b += t(14, 20, name + ' — โปรแกรมแก้ข้อความ', 12, INK2)
    b += r(8, 40, W - 16, len(lines) * 22 + 10, ACC_BG, ACC, 5, 1.2)
    y = 58
    for s in lines:
        b += t(16, y, s, 12, INK, 400, mono=True)
        y += 22
    return b


def pane(body, h=150, tab='ประชุมทีม', icon='book', icon_hl=False):
    """พื้นที่เขียนอย่างเดียว (ไม่มี Sidebar) มุมขวาบนคือปุ่มสลับโหมด"""
    b = frame(W, h) + r(1, 1, W - 2, 28, BG, None, 8) + line(1, 29, W - 1, 29)
    b += r(10, 6, 12 + len(tab) * 8, 18, WHITE, LINE, 4) + t(17, 19, tab, 11, INK2)
    c = ACC if icon_hl else GREY
    if icon_hl:
        b += r(W - 34, 4, 24, 22, ACC_BG, ACC, 5, 1.5)
    if icon == 'book':
        b += f'<path d="M{W-28} 9v12h6c1 0 2 .6 2 1.5V10.5C{W-20} 9.6 {W-21} 9 {W-22} 9zM{W-16} 9v12h-6" fill="none" stroke="{c}" stroke-width="1.5"/>'
    else:
        b += f'<path d="M{W-28} 21l1-4 8-8 3 3-8 8z" fill="none" stroke="{c}" stroke-width="1.5"/>'
    return b + body


FIGS = {}

# ===== สัปดาห์ 1 =====
FILES1 = [('Daily', 'd', 0), ('DRIVANA', 'f', 0), ('ประชุมทีม', 'f', 0), ('ไอเดีย', 'f', 0), ('แหล่งข้อมูล', 'f', 0)]
NOTE1 = [('h2', 'ตัดสินใจ'), ('li', 'เพิ่มงบ EV ปีหน้า'), ('h2', 'งานต่อ'), ('task', 'ส่งตัวเลขให้ฝ่ายขาย')]

FIGS['w1-vault'] = row([
    figure(svg(finder('Documents › MyVault', [
        ('.obsidian', 'd', 'การตั้งค่า (ซ่อนอยู่)'), ('DRIVANA.md', 'f', ''), ('ประชุมทีม.md', 'f', ''),
        ('ไอเดีย.md', 'f', ''), ('แหล่งข้อมูล.md', 'f', '')],
        hl_rows=('DRIVANA.md', 'ประชุมทีม.md', 'ไอเดีย.md', 'แหล่งข้อมูล.md'), dim_rows=('.obsidian',)), 'Vault คือโฟลเดอร์'),
        'Vault คือโฟลเดอร์ธรรมดาในเครื่อง', 'โน้ต 1 อัน = ไฟล์ .md 1 ไฟล์ ส่วน .obsidian เก็บการตั้งค่า ห้ามลบ'),
    figure(svg(obs(FILES1[1:], 'ประชุมทีม', NOTE1, hl='left', sel='ประชุมทีม'), 'Obsidian เปิดโฟลเดอร์'),
        'Obsidian เปิดโฟลเดอร์นั้นมาแสดง', 'ไฟล์ชุดเดียวกัน แสดงเป็นรายการโน้ตใน Sidebar ซ้าย'),
    figure(svg(plain_editor('ประชุมทีม.md', ['## ตัดสินใจ', '- เพิ่มงบ EV ปีหน้า', '## งานต่อ', '- [ ] ส่งตัวเลขให้ฝ่ายขาย'], h=150), 'เปิดด้วยโปรแกรมอื่น', h=150),
        'เปิดด้วยโปรแกรมอื่นก็อ่านได้', 'เป็นข้อความธรรมดา วันหนึ่งเลิกใช้ Obsidian โน้ตก็ยังอยู่ครบ'),
])

AREA_BADGE = {'left': (RIB_W + LEFT_W - 14, 16), 'editor': (RIB_W + LEFT_W + 152, 16), 'right': (W - 35, H - 40), 'status': (RIB_W + LEFT_W + 16, H - 11)}
def area(hl, n):
    x, y = AREA_BADGE[hl]
    return svg(obs(FILES1, 'ประชุมทีม', NOTE1, right=('Outline', [('small', 'ตัดสินใจ'), ('small', 'งานต่อ')]),
                   hl=hl, sel='ประชุมทีม', status='12 words', extra=badge(x, y, n)), f'ส่วนที่ {n}')

FIGS['w1-areas'] = row([
    figure(area('left', '1'), '1 Sidebar ซ้าย', 'รายการโน้ตและโฟลเดอร์ทั้งหมดใน Vault คลิกเพื่อเปิด'),
    figure(area('editor', '2'), '2 พื้นที่เขียน', 'โน้ตที่เปิดอยู่ เปิดหลายโน้ตพร้อมกันเป็นแท็บได้'),
    figure(area('right', '3'), '3 Sidebar ขวา', 'ข้อมูลของโน้ตที่เปิด เช่น หัวข้อในโน้ต (Outline) และลิงก์'),
    figure(area('status', '4'), '4 Status bar', 'แถบล่างขวา บอกจำนวนคำ และมีปุ่มสลับโหมดเขียน (หัวข้อ 5)'),
])

def mode_src():
    b = rich(16, 58, [('## ', ACC, 700, True), ('ตัดสินใจ', INK, 400, True)], 12.5)
    b += rich(16, 84, [('**', ACC, 700, True), ('เพิ่มงบ EV', INK, 400, True), ('**', ACC, 700, True), (' ปีหน้า', INK, 400, True)], 12.5)
    b += rich(16, 110, [('- [ ] ', ACC, 700, True), ('ส่งตัวเลขให้ฝ่ายขาย', INK, 400, True)], 12.5)
    return svg(pane(b, 136), 'Source mode', h=136)

def mode_live():
    b = t(16, 60, 'ตัดสินใจ', 15, INK, 700)
    b += r(8, 70, W - 16, 22, ACC_BG, None, 4)
    b += rich(16, 86, [('**', ACC, 700, True), ('เพิ่มงบ EV', INK, 700), ('**', ACC, 700, True), (' ปีหน้า', INK)], 12.5)
    b += cursor(150, 74, 15)
    b += r(16, 102, 11, 11, WHITE, INK, 2) + t(33, 112, 'ส่งตัวเลขให้ฝ่ายขาย', 12.5, INK)
    return svg(pane(b, 136, icon='pencil'), 'Live Preview', h=136)

def mode_read():
    b = t(16, 60, 'ตัดสินใจ', 15, INK, 700)
    b += rich(16, 86, [('เพิ่มงบ EV', INK, 700), (' ปีหน้า', INK)], 12.5)
    b += r(16, 102, 11, 11, WHITE, INK, 2) + t(33, 112, 'ส่งตัวเลขให้ฝ่ายขาย', 12.5, INK)
    return svg(pane(b, 136, icon='book', icon_hl=True), 'Reading view', h=136)

FIGS['w1-modes'] = row([
    figure(mode_live(), 'Live Preview (ค่าเริ่มต้น)', 'จัดรูปให้ทันที เครื่องหมายโผล่เฉพาะบรรทัดที่เคอร์เซอร์อยู่ (แถบม่วง)'),
    figure(mode_src(), 'Source mode', 'เห็นเครื่องหมาย Markdown ทุกตัว (สีม่วง) เหมือนเปิดด้วยโปรแกรมแก้ข้อความ'),
    figure(mode_read(), 'Reading view', 'โหมดอ่านอย่างเดียว ปุ่มมุมขวาบน (หรือ Ctrl+E) สลับกลับไปเขียน'),
])

def md_typed():
    L = [
        [('## ', ACC, 700, True), ('งานสัปดาห์นี้', INK, 400, True)],
        [('- [ ] ', ACC, 700, True), ('ส่งสรุปยอดขาย', INK, 400, True)],
        [('- ', ACC, 700, True), ('ประชุมงบ', INK, 400, True), ('**', ACC, 700, True), ('วันศุกร์', INK, 400, True), ('**', ACC, 700, True)],
        [('==', ACC, 700, True), ('ยังขาดข้อมูลคู่แข่ง', INK, 400, True), ('==', ACC, 700, True)],
        [('[', ACC, 700, True), ('ข่าวรถยนต์', INK, 400, True), ('](https://...)', ACC, 700, True)],
    ]
    b = ''.join(rich(16, 60 + i * 26, segs, 12.5) for i, segs in enumerate(L))
    return svg(pane(b, 192, tab='งานสัปดาห์นี้', icon='pencil'), 'สิ่งที่พิมพ์', h=192)

def md_result():
    b = t(16, 62, 'งานสัปดาห์นี้', 15, INK, 700)
    b += r(16, 76, 11, 11, WHITE, INK, 2) + t(33, 86, 'ส่งสรุปยอดขาย', 12.5, INK)
    b += f'<circle cx="19" cy="108" r="2" fill="{INK}"/>' + rich(27, 112, [('ประชุมงบ', INK), ('วันศุกร์', INK, 700)], 12.5)
    b += r(14, 125, 128, 19, '#FFE9A8', None, 3) + t(17, 139, 'ยังขาดข้อมูลคู่แข่ง', 12.5, INK)
    b += t(16, 164, 'ข่าวรถยนต์', 12.5, ACC, 600) + line(16, 167, 78, 167, ACC, 1)
    return svg(pane(b, 192, tab='งานสัปดาห์นี้', icon='pencil'), 'สิ่งที่ได้', h=192)

FIGS['w1-md'] = row([
    figure(md_typed(), 'พิมพ์แบบนี้', 'เครื่องหมายสีม่วงคือ Markdown ที่พิมพ์เอง'),
    figure(md_result(), 'ได้แบบนี้', 'Obsidian จัดรูปให้ทันที: หัวข้อ เช็คลิสต์ ตัวหนา ไฮไลต์ ลิงก์เว็บ'),
])

# ===== สัปดาห์ 2 =====
def link_suggest():
    b = rich(16, 58, [('- ขายรถ ', INK), ('[[Brand', INK, 400, True), ], 12.5)
    b += cursor(126, 46, 15)
    px, py = 60, 68
    b += r(px, py, 200, 92, WHITE, ACC, 6, 1.5)
    for i, (nm, sub) in enumerate([('Brand A', ''), ('Brand B', ''), ('Brand C', '')]):
        y = py + 22 + i * 26
        if i == 1:
            b += r(px + 4, y - 15, 192, 22, ACC_BG, None, 4)
        b += file_icon(px + 12, y - 11, ACC if i == 1 else INK2) + t(px + 30, y, nm, 12.5, INK, 600 if i == 1 else 400)
    b += t(px + 196, py + 48, 'Enter', 11, ACC, 600, 'end')
    return svg(pane(b, 176, tab='ดีลเลอร์ ง', icon='pencil'), 'พิมพ์ [[ แล้วเลือกโน้ต', h=176)

def link_states():
    b = t(16, 60, 'ขายอะไร', 14, INK, 700)
    b += f'<circle cx="19" cy="80" r="2" fill="{INK}"/>' + t(27, 84, 'Brand B', 12.5, INK2, 600) + line(27, 87, 79, 87, GREY)
    b += t(16, 114, 'ลูกค้าที่เน้น', 14, INK, 700)
    b += r(10, 122, 210, 24, ACC_BG, ACC, 5, 1.2)
    b += f'<circle cx="19" cy="134" r="2" fill="{INK}"/>' + f'<text x="27" y="138" font-size="12.5" fill="{ACC}" font-weight="600" opacity=".55">องค์กรและ SME</text>'
    b += t(232, 138, '← ยังไม่มีโน้ต', 11.5, ACC, 600)
    return svg(pane(b, 166, tab='ดีลเลอร์ ค', icon='pencil'), 'ลิงก์ที่ยังไม่มีโน้ต', h=166)

FIGS['w2-link'] = row([
    figure(link_suggest(), 'พิมพ์ [[ แล้วเลือกจากรายการ', 'พิมพ์ชื่อบางส่วน รายการโน้ตที่ตรงกันจะขึ้นมา กด Enter เพื่อใส่ลิงก์'),
    figure(link_states(), 'ลิงก์ไปโน้ตที่ยังไม่มี', 'แสดงเป็นสีจาง คลิกแล้ว Obsidian สร้างโน้ตชื่อนั้นให้ทันที'),
])

def side_groups(x, w, head, groups, focus, h=H):
    """แผง Sidebar ขวาแบบแบ่งกลุ่ม groups = [(หัวกลุ่ม, [รายการ], ปุ่ม)]"""
    b = line(x, 1, x, h - 1) + t(x + 10, 22, head, 12, INK, 700)
    y = 44
    for gi, (gt, items, btn) in enumerate(groups):
        on = gi == focus
        gh = 20 + len(items) * 18
        if on:
            b += r(x + 4, y - 15, w - 8, gh + 4, ACC_BG, ACC, 5, 1.5)
        b += t(x + 10, y, '▾ ' + gt, 11, INK2 if on else MUTE, 600)
        y += 19
        for it in items:
            b += t(x + 20, y, it, 11.5, (ACC if on else MUTE), 600 if on else 400)
            if btn and on:
                b += r(x + w - 42, y - 12, 32, 16, WHITE, ACC, 4, 1) + t(x + w - 26, y, btn, 10.5, ACC, 700, 'middle')
            y += 18
        y += 12
    return b

def backlinks(focus):
    ed_x = RIB_W + LEFT_W
    rx = 240
    body = obs([('Brand A', 'f', 0), ('Brand B', 'f', 0), ('Brand C', 'f', 0), ('DRIVANA', 'f', 0), ('ดีลเลอร์ ข', 'f', 0), ('ไอเดีย', 'f', 0)],
               '', [], hl='none', sel='Brand B', tab='Brand B')
    # พื้นที่เขียนแบบแคบ (วาดทับ)
    body += r(ed_x + 1, 30, rx - ed_x - 2, H - 53, WHITE, None, 0)
    body += t(ed_x + 12, 50, 'Brand B', 15, MUTE, 700) + t(ed_x + 12, 74, 'EV ผู้ผลิตใหม่', 12, MUTE)
    body += t(ed_x + 12, 94, 'รุ่นใหม่ออกทุกปี', 12, MUTE)
    body += r(rx + 1, 1, W - rx - 2, H - 23, WHITE, None, 0)
    body += side_groups(rx, W - rx, 'Backlinks', [('Linked mentions', ['DRIVANA', 'ดีลเลอร์ ข', 'ดีลเลอร์ ง'], None),
                                                   ('Unlinked mentions', ['ไอเดีย'], 'Link')], focus)
    return svg(body, 'Backlinks')

FIGS['w2-backlinks'] = row([
    figure(backlinks(0), 'Linked mentions', 'โน้ตที่ลิงก์มาหา Brand B แล้ว คลิกชื่อเพื่อเปิดโน้ตนั้น'),
    figure(backlinks(1), 'Unlinked mentions', 'โน้ตที่พิมพ์คำว่า Brand B แต่ยังไม่ลิงก์ กด Link เพื่อเปลี่ยนเป็นลิงก์'),
])

GN = {'DRIVANA': (182, 106), 'ประชุมทีม': (176, 40), 'ย้ายมาใช้ EV': (262, 84), 'ครอบครัวเปลี่ยนรถ': (104, 84),
      'Brand A': (66, 148), 'Brand B': (298, 148), 'Brand C': (182, 172), 'ดีลเลอร์ ก': (34, 100),
      'ดีลเลอร์ ข': (322, 46), 'ดีลเลอร์ ค': (114, 196), 'ดีลเลอร์ ง': (252, 196), 'ซื้อรถคันแรก': (112, 30),
      'องค์กรและ SME': (42, 192), 'งานสัปดาห์นี้': (330, 102), 'ไอเดีย': (28, 30), 'แหล่งข้อมูล': (250, 22)}
GE = [('DRIVANA', x) for x in ['Brand A', 'Brand B', 'Brand C', 'ย้ายมาใช้ EV', 'ครอบครัวเปลี่ยนรถ', 'ซื้อรถคันแรก', 'องค์กรและ SME']] + \
     [('ประชุมทีม', 'DRIVANA'), ('ประชุมทีม', 'ย้ายมาใช้ EV'), ('ดีลเลอร์ ก', 'Brand A'), ('ดีลเลอร์ ก', 'ครอบครัวเปลี่ยนรถ'),
      ('ดีลเลอร์ ข', 'Brand B'), ('ดีลเลอร์ ข', 'ย้ายมาใช้ EV'), ('ดีลเลอร์ ข', 'DRIVANA'), ('ดีลเลอร์ ค', 'Brand A'),
      ('ดีลเลอร์ ค', 'Brand C'), ('ดีลเลอร์ ค', 'ครอบครัวเปลี่ยนรถ'), ('ดีลเลอร์ ค', 'องค์กรและ SME'),
      ('ดีลเลอร์ ง', 'Brand B'), ('ดีลเลอร์ ง', 'Brand C'), ('ดีลเลอร์ ง', 'ย้ายมาใช้ EV')]
GHOST = {'ซื้อรถคันแรก', 'องค์กรและ SME'}

def gsize(n):
    return 4 + 1.6 * sum(1 for a, b in GE if b == n)

def gnode(n, x, y, c, rr, lab=None, lc=INK, above=False):
    ghost = n in GHOST
    s = (f'<circle cx="{x}" cy="{y}" r="{rr:.1f}" fill="{WHITE if ghost else c}" stroke="{c}" stroke-width="{1.5 if ghost else 0}"/>')
    if lab:
        anc, lx = ('end', x + rr + 2) if x > W - 60 else (('start', x - rr - 2) if x < 50 else ('middle', x))
        s += t(lx, y - rr - 5 if above else y + rr + 13, lab, 11.5, lc, 600, anc)
    return s

def graph(hl=(), labels=(), edge_hl=(), above=()):
    b = frame()
    for a, c in GE:
        on = (a, c) in edge_hl or (c, a) in edge_hl
        (x1, y1), (x2, y2) = GN[a], GN[c]
        b += line(x1, y1, x2, y2, ACC if on else FAINT, 1.6 if on else 1)
    for n, (x, y) in GN.items():
        on = n in hl
        b += gnode(n, x, y, ACC if on else GREY, gsize(n), n if n in labels else None, ACC if on else INK2, n in above)
    return b

def local_graph():
    b = frame()
    c = (180, 112)
    nb = {'DRIVANA': (78, 70), 'ประชุมทีม': (286, 66), 'ดีลเลอร์ ข': (92, 172), 'ดีลเลอร์ ง': (276, 170)}
    for n, (x, y) in nb.items():
        b += line(c[0], c[1], x, y, ACC_LINE, 1.6)
    for n, (x, y) in nb.items():
        b += gnode(n, x, y, INK2, 7, n, INK2)
    b += gnode('ย้ายมาใช้ EV', c[0], c[1], ACC, 11, 'ย้ายมาใช้ EV', ACC)
    return b

EVE = [e for e in GE if 'ย้ายมาใช้ EV' in e]
FIGS['w2-graph'] = row([
    figure(svg(graph(hl=('ย้ายมาใช้ EV',), labels=('ย้ายมาใช้ EV',), edge_hl=EVE, above=('ย้ายมาใช้ EV',)), 'Graph view'),
           'Graph view: วงใหญ่ = ถูกลิงก์ถึงเยอะ', 'ในเคสนี้คือโน้ต ย้ายมาใช้ EV มีโน้ตลิงก์มา 4 อัน วงกลมกลวงคือลิงก์ที่ยังไม่มีโน้ต'),
    figure(svg(local_graph(), 'Local graph'), 'Local graph', 'เฉพาะโน้ตที่ต่อกับโน้ตที่เปิดอยู่ อ่านง่ายกว่าดูทั้ง Vault'),
    figure(svg(graph(hl=('งานสัปดาห์นี้', 'ไอเดีย', 'แหล่งข้อมูล'), labels=('งานสัปดาห์นี้', 'ไอเดีย', 'แหล่งข้อมูล')), 'Orphan'),
           'Orphan: โน้ตที่ลอยเดี่ยว', 'ไม่มีลิงก์เข้าหรือออก โน้ตจากบทที่ 1 ที่ยังไม่ได้ลิงก์จะเป็นแบบนี้'),
])

# ===== สัปดาห์ 3 =====
def w3_note(focus):
    """โน้ตคู่แข่ง 1 อัน เน้นเครื่องมือจัดระเบียบทีละอย่าง: folder link prop tag"""
    b = frame()
    lx, lw = 1, 118
    b += line(lx + lw, 1, lx + lw, H - 1)
    rows = [('Inbox', 'd', 0), ('Market', 'd', 0), ('ดีลเลอร์ ข', 'f', 1), ('Brand B', 'f', 1), ('Meetings', 'd', 0)]
    y = 26
    for name, kind, lvl in rows:
        on = focus == 'folder' and name == 'Market'
        if on:
            b += r(lx + 5, y - 14, lw - 10, 20, ACC_BG, ACC, 4, 1.4)
        elif name == 'ดีลเลอร์ ข':
            b += r(lx + 5, y - 14, lw - 10, 20, FAINT, None, 4)
        c = ACC if on else (INK2 if name == 'ดีลเลอร์ ข' else MUTE)
        ix = lx + 10 + lvl * 12
        b += folder_icon(ix, y - 10, c) if kind == 'd' else file_icon(ix + 1, y - 11, c)
        b += t(ix + 16, y, name, 12, c, 700 if on else 400)
        y += 24
    ex = lx + lw + 12
    b += t(ex, 30, 'ดีลเลอร์ ข', 15, INK2, 700)
    # Properties
    on = focus == 'prop'
    if on:
        b += r(ex - 6, 40, W - ex, 50, ACC_BG, ACC, 5, 1.4)
    pc, vc = (INK2, ACC) if on else (MUTE, MUTE)
    b += t(ex, 60, 'type', 12, pc) + t(ex + 62, 60, 'คู่แข่ง', 12, vc, 600 if on else 400)
    b += t(ex, 81, 'threat', 12, pc) + t(ex + 62, 81, 'สูง', 12, vc, 600 if on else 400)
    b += line(ex, 98, W - 12, 98, FAINT)
    b += t(ex, 122, 'ขายอะไร', 13, MUTE, 700)
    # Link
    on = focus == 'link'
    if on:
        b += r(ex + 2, 131, 76, 22, ACC_BG, ACC, 5, 1.4)
    b += f'<circle cx="{ex+3}" cy="143" r="2" fill="{MUTE}"/>' + t(ex + 11, 147, 'Brand B', 12.5, ACC if on else MUTE, 600)
    b += t(ex, 176, 'ความเคลื่อนไหว', 13, MUTE, 700)
    # Tag
    on = focus == 'tag'
    b += r(ex, 188, 10, 10, WHITE, MUTE, 2) + t(ex + 15, 198, 'เช็คโปรใหม่', 12, MUTE)
    tx = ex + 92
    b += r(tx, 185, 72, 19, ACC_BG if on else FAINT, ACC if on else None, 9, 1.4) + t(tx + 36, 199, '#followup', 11.5, ACC if on else MUTE, 600, 'middle')
    return svg(b, 'เครื่องมือจัดระเบียบ')

FIGS['w3-where'] = row([
    figure(w3_note('folder'), 'Folder: เป็นโน้ตชนิดไหน', 'ดีลเลอร์ ข อยู่ในโฟลเดอร์ Market กับโน้ตตลาดอื่นๆ'),
    figure(w3_note('link'), 'Link: เกี่ยวกับเรื่องไหน', 'ลิงก์ไปโน้ต Brand B ที่คู่แข่งรายนี้ขาย'),
    figure(w3_note('prop'), 'Property: ค่าที่จะเอาไปกรอง', 'threat: สูง ใช้ค้นหาและทำตารางในบทที่ 5'),
    figure(w3_note('tag'), 'Tag: เรื่องที่ต้องตามต่อ', '#followup ใส่ได้ทุกโน้ต คลิกแล้วเห็นทุกจุดที่ต้องตาม'),
])

FIGS['w3-folders'] = row([
    figure(svg(finder('MyVault', [
        ('Inbox', 'd', 'สร้างบทนี้'), ('Meetings', 'd', 'สร้างบทนี้'), ('Market', 'd', 'สร้างบทนี้'),
        ('Daily · Templates', 'd', 'บทที่ 4'), ('Projects', 'd', 'บทที่ 5'), ('Clippings', 'd', 'บทที่ 7'),
        ('งานสัปดาห์นี้.md', 'f', 'วางชั้นนอกได้')],
        hl_rows=('Inbox', 'Meetings', 'Market'), dim_rows=('Daily · Templates', 'Projects', 'Clippings'), h=232), 'โครงโฟลเดอร์', h=232),
        'โครงโฟลเดอร์ทั้งคอร์ส', 'สีม่วงคือ 3 โฟลเดอร์ที่สร้างสัปดาห์นี้ สีเทาสร้างตอนถึงบทนั้น'),
], 1)

def props_live():
    b = t(16, 54, 'ดีลเลอร์ ข', 15, INK, 700)
    b += r(8, 64, W - 16, 92, ACC_BG, ACC, 6, 1.4)
    b += t(18, 82, 'Properties', 11, INK2, 700)
    for i, (k, v, ic) in enumerate([('type', 'คู่แข่ง', 'Aa'), ('threat', 'สูง', 'Aa'), ('updated', '2026-12-14', '▦')]):
        y = 104 + i * 21
        b += t(18, y, ic, 10.5, MUTE, 700) + t(40, y, k, 12, INK2) + t(120, y, v, 12, INK, 600)
    b += t(16, 182, 'ขายอะไร', 13, MUTE, 700)
    return svg(pane(b, 196, tab='ดีลเลอร์ ข', icon='pencil'), 'Properties ในโหมดเขียน', h=196)

def props_src():
    L = [[('---', ACC, 700, True)], [('type: ', INK2, 400, True), ('คู่แข่ง', INK, 400, True)], [('threat: ', INK2, 400, True), ('สูง', INK, 400, True)],
         [('updated: ', INK2, 400, True), ('2026-12-14', INK, 400, True)], [('---', ACC, 700, True)], [('# ดีลเลอร์ ข', MUTE, 400, True)]]
    b = ''.join(rich(16, 56 + i * 23, segs, 12.5) for i, segs in enumerate(L))
    return svg(pane(b, 196, tab='ดีลเลอร์ ข', icon='pencil'), 'Properties ใน Source mode', h=196)

FIGS['w3-props'] = row([
    figure(props_live(), 'ที่เห็นใน Obsidian', 'แถว Properties ด้านบนโน้ต แต่ละแถวมีไอคอนชนิด ชื่อ และค่า'),
    figure(props_src(), 'ที่อยู่ในไฟล์จริง', 'ข้อความระหว่างเส้น --- สองเส้น (ดูได้ใน Source mode)'),
])

def search_panel(focus):
    h = 190
    b = frame(W, h)
    b += t(14, 24, 'Search', 12, INK, 700)
    on = focus == 'query'
    b += r(10, 34, W - 20, 28, ACC_BG if on else WHITE, ACC if on else LINE, 6, 1.4 if on else 1)
    b += t(20, 53, '⌕', 13, INK2) + t(38, 53, '[threat:สูง]', 12.5, ACC if on else INK2, 600, mono=True)
    on = focus == 'result'
    b += t(14, 84, '2 results', 11, INK2 if on else MUTE)
    for i, nm in enumerate(['ดีลเลอร์ ข', 'ดีลเลอร์ ง']):
        y = 108 + i * 40
        if on:
            b += r(10, y - 16, W - 20, 36, ACC_BG, ACC, 5, 1.2)
        b += t(20, y, '▾ ' + nm, 12, INK if on else MUTE, 700)
        b += t(34, y + 15, 'threat: สูง', 11.5, ACC if on else MUTE, 600)
    return svg(b, 'Search', h=h)

FIGS['w3-search'] = row([
    figure(search_panel('query'), 'ช่องค้นหา', 'พิมพ์คำหรือคำสั่งค้นหา เช่น [threat:สูง] หา Property ที่มีค่านี้'),
    figure(search_panel('result'), 'ผลการค้นหา', 'บอกจำนวนโน้ตที่เจอ และบรรทัดที่ตรง คลิกเพื่อเปิดโน้ต'),
])

# ===== สัปดาห์ 4 =====
def settings_win(nav, sel, title, fields, h=210, hl_fields=True):
    """หน้าต่าง Settings จำลอง nav = [(ชื่อ, ระดับ)] ระดับ 0 = หัวกลุ่ม · fields = [(ชื่อช่อง, ค่า)]"""
    b = frame(W, h)
    nw = 112
    b += r(1, 1, nw, h - 2, BG, None, 8) + line(nw, 1, nw, h - 1)
    y = 24
    for name, lvl in nav:
        if lvl == 0:
            b += t(12, y, name, 10.5, MUTE, 700)
        else:
            if name == sel:
                b += r(6, y - 13, nw - 12, 19, ACC_LINE, None, 4)
            b += t(14, y, name, 11.5, INK if name == sel else INK2, 600 if name == sel else 400)
        y += 21
    x = nw + 14
    b += t(x, 28, title, 14, INK, 700) + line(x, 38, W - 12, 38, FAINT)
    y = 60
    for name, val in fields:
        b += t(x, y, name, 12, INK, 600)
        bx, bw = x, W - x - 14
        b += r(bx, y + 8, bw, 24, ACC_BG if hl_fields else WHITE, ACC if hl_fields else LINE, 5, 1.4 if hl_fields else 1)
        b += t(bx + 8, y + 25, val, 12, ACC if hl_fields else INK2, 600, mono=True)
        y += 50
    return b

NAV4 = [('Options', 0), ('General', 1), ('Editor', 1), ('Files and links', 1), ('Hotkeys', 1),
        ('Core plugins', 0), ('Daily notes', 1), ('Templates', 1)]

def daily_settings():
    return svg(settings_win(NAV4, 'Daily notes', 'Daily notes', [
        ('Date format', 'YYYY-MM-DD'), ('New file location', 'Daily'), ('Template file location', 'Templates/Daily')], h=210),
        'ตั้งค่า Daily notes', h=210)

DAILY_FILES = [('Daily', 'd', 0), ('2026-12-14', 'f', 1), ('2026-12-15', 'f', 1), ('2026-12-16', 'f', 1),
               ('Market', 'd', 0), ('Meetings', 'd', 0), ('Templates', 'd', 0)]

def daily_result():
    lines = [('h2', '3 เรื่องที่ต้องเสร็จวันนี้'), ('task', ''), ('task', ''), ('h2', 'จดระหว่างวัน'), ('li', ''),
             ('h2', 'ประชุมวันนี้'), ('li', '')]
    return svg(obs(DAILY_FILES, '2026-12-16', lines, hl='editor', sel='2026-12-16', h=232), 'Daily note ของวันนี้', h=232)

FIGS['w4-daily'] = row([
    figure(daily_settings(), 'ตั้งค่า 3 ช่อง ครั้งเดียว', 'รูปแบบชื่อโน้ต · โฟลเดอร์ที่เก็บ · แม่แบบที่ใช้ทุกวัน'),
    figure(daily_result(), 'ได้โน้ตวันนี้พร้อมหัวข้อ', 'ชื่อโน้ตเป็นวันที่ อยู่ในโฟลเดอร์ Daily หัวข้อมาจากแม่แบบ'),
])

def tpl_source():
    V = (ACC, 700, True)
    L = [[('---', INK2, 400, True)], [('type: ', INK2, 400, True), ('ประชุม', INK, 400, True)],
         [('date: "', INK2, 400, True), ('{{date}}',) + V, ('"', INK2, 400, True)], [('---', INK2, 400, True)],
         [('# ', INK2, 400, True), ('{{title}}',) + V], [('## ประเด็น', INK2, 400, True)], [('## ตัดสินใจ', INK2, 400, True)]]
    b = ''.join(rich(16, 56 + i * 22, segs, 12.5) for i, segs in enumerate(L))
    return svg(pane(b, 214, tab='Templates/ประชุม', icon='pencil'), 'แม่แบบประชุม', h=214)

def tpl_picker():
    b = t(16, 56, 'ประชุมงบการตลาด 2026-12-16', 14, MUTE, 700)
    b += cursor(16, 70, 14, MUTE)
    px, py, pw = 36, 82, 288
    b += r(px, py, pw, 118, WHITE, ACC, 8, 1.5)
    b += r(px + 8, py + 8, pw - 16, 24, BG, None, 5) + cursor(px + 16, py + 13, 14)
    for i, nm in enumerate(['Daily', 'ประชุม', 'คู่แข่ง']):
        y = py + 56 + i * 24
        if i == 1:
            b += r(px + 6, y - 16, pw - 12, 22, ACC_BG, None, 4)
        b += file_icon(px + 14, y - 11, ACC if i == 1 else INK2) + t(px + 32, y, nm, 12.5, INK, 600 if i == 1 else 400)
    b += t(px + pw - 12, py + 80, 'Enter', 11, ACC, 600, 'end')
    return svg(pane(b, 214, tab='ประชุมงบการตลาด', icon='pencil'), 'เลือกแม่แบบ', h=214)

def tpl_result():
    b = r(8, 38, W - 16, 66, ACC_BG, ACC, 6, 1.4)
    b += t(18, 56, 'Properties', 11, INK2, 700)
    b += t(18, 76, 'Aa', 10.5, MUTE, 700) + t(40, 76, 'type', 12, INK2) + t(110, 76, 'ประชุม', 12, INK, 600)
    b += t(18, 96, '▦', 10.5, MUTE, 700) + t(40, 96, 'date', 12, INK2) + t(110, 96, '2026-12-16', 12, ACC, 700)
    b += r(8, 112, W - 16, 30, ACC_BG, ACC, 6, 1.4)
    b += t(16, 133, 'ประชุมงบการตลาด 2026-12-16', 14.5, ACC, 700)
    b += t(16, 166, 'ประเด็น', 13, INK2, 700) + t(16, 194, 'ตัดสินใจ', 13, INK2, 700)
    return svg(pane(b, 214, tab='ประชุมงบการตลาด', icon='pencil'), 'ตัวแปรกลายเป็นค่าจริง', h=214)

FIGS['w4-template'] = row([
    figure(tpl_source(), 'แม่แบบมีตัวแปรใน {{ }}', 'แม่แบบประชุมใน Source mode ตัวแปรสีม่วงจะถูกแทนตอนใส่ลงโน้ต'),
    figure(tpl_picker(), 'Insert template: เลือกแม่แบบ', 'รายการแม่แบบทั้งหมดในโฟลเดอร์ Templates เลือกแล้วกด Enter'),
    figure(tpl_result(), 'ตัวแปรกลายเป็นค่าจริง', '{{date}} เป็นวันที่วันนี้ {{title}} เป็นชื่อโน้ต'),
])

def routine(focus):
    """Daily note วันเดียวกัน เน้นทีละช่วงของ Routine: morning · day · evening"""
    h = 282
    b = t(16, 52, '2026-12-16', 15, INK2, 700)
    blocks = {
        'morning': [('h2', '3 เรื่องที่ต้องเสร็จวันนี้'), ('task', 'เตรียมข้อมูลประชุมงบ'), ('task', 'อัปเดตโน้ต ดีลเลอร์ ข'), ('task', 'ตอบอีเมลฝ่ายขาย')],
        'day': [('h2', 'จดระหว่างวัน'), ('linkli', ('', 'ดีลเลอร์ ข', ' ลดราคารุ่น EV')), ('h2', 'ประชุมวันนี้'), ('linkli', ('', 'ประชุมงบการตลาด 2026-12-16', ''))],
        'evening': [('h2', 'ตัดสินใจ/เรียนรู้วันนี้'), ('li', 'ยังไม่ตัดสินงบ รอดูกำไรต่อคันก่อน')],
    }
    y = 80
    for key, items in blocks.items():
        on = key == focus
        hh = sum(19 if k == 'h2' else 17 for k, _ in items) + 6
        if on:
            b += r(8, y - 16, W - 16, hh, ACC_BG, ACC, 6, 1.4)
        ink = INK if on else MUTE
        for i, (k, s) in enumerate(items):
            if k == 'h2':
                b += t(16, y, s, 12.5, ink, 700); y += 19
            elif k == 'task':
                done = focus == 'evening' and key == 'morning' and i < 3
                b += r(16, y - 10, 10, 10, WHITE, ink, 2)
                if done:
                    b += f'<path d="M18 {y-5}l2.5 2.5 4-5" fill="none" stroke="{ink}" stroke-width="1.5"/>'
                b += t(31, y, s, 12, ink); y += 17
            elif k == 'li':
                b += f'<circle cx="19" cy="{y-4}" r="2" fill="{ink}"/>' + t(27, y, s, 12, ink); y += 17
            elif k == 'linkli':
                pre, lk, post = s
                b += f'<circle cx="19" cy="{y-4}" r="2" fill="{ink}"/>'
                b += rich(27, y, [(lk, ACC if on else MUTE, 600), (post, ink)], 12); y += 17
        y += 14
    return svg(pane(b, h, tab='2026-12-16', icon='pencil'), 'Routine ' + focus, h=h)

FIGS['w4-routine'] = row([
    figure(routine('morning'), 'เช้า 5 นาที', 'เปิด Daily note เลือกงานที่ต้องเสร็จวันนี้ไม่เกิน 3 เรื่อง'),
    figure(routine('day'), 'ระหว่างวัน', 'จดบรรทัดเดียวตอนเกิดเรื่อง ใส่ลิงก์ไปคู่แข่งและโน้ตประชุม'),
    figure(routine('evening'), 'เย็น 5 นาที', 'ติ๊กงานที่เสร็จ แล้วเขียนสิ่งที่ตัดสินใจหรือเรียนรู้ 1–2 ข้อ'),
])

# ===== สัปดาห์ 5 =====
PROJ = [('สำรวจราคาคู่แข่ง', 'เสร็จ', 'ฉัน', '2026-12-18'),
        ('งบการตลาดปีหน้า', 'รอตัดสินใจ', 'ฉัน', '2026-12-30'),
        ('เปิดตัว EV รุ่นใหม่', 'กำลังทำ', 'ฝ่ายการตลาด', '2027-01-15'),
        ('ทดลองขับออนไลน์', 'กำลังทำ', 'ทีมดิจิทัล', '2027-01-31'),
        ('แพ็กเกจลูกค้าองค์กร', 'ยังไม่เริ่ม', 'ฝ่ายขาย', '2027-02-26')]
BCOL = [('file name', 10, 120), ('status', 132, 72), ('owner', 206, 78), ('due', 286, 66)]

def base_head(view, view_hl=False, count='5 results', icon='▦', h=212):
    b = frame(W, h) + r(1, 1, W - 2, 28, BG, None, 8) + line(1, 29, W - 1, 29)
    b += r(10, 6, 118, 18, WHITE, LINE, 4) + t(17, 19, 'ทะเบียนโปรเจกต์.base', 11, INK2)
    vw = 26 + len(view) * 7.5
    if view_hl:
        b += r(6, 36, vw, 22, ACC_BG, ACC, 5, 1.4)
    b += t(12, 52, f'{icon} {view} ▾', 12, ACC if view_hl else INK, 700)
    b += t(W - 160, 52, count, 11, MUTE, 400, 'end')
    for lab, x in [('Sort', W - 126), ('Filter', W - 84), ('Properties', W - 12)]:
        b += t(x, 52, lab, 11, INK2, 600, 'end')
    return b

def base_table(hl_row=None, hl_col=None, view='ทั้งหมด', view_hl=False, sort_due=False, h=212):
    b = base_head(view, view_hl, h=h)
    top = 62
    b += r(1, top, W - 2, 22, BG, None, 0) + line(1, top + 22, W - 1, top + 22)
    if hl_col is not None:
        nm, x, w = BCOL[hl_col]
        b += r(x - 5, top + 1, w + 2, 22 + 24 * len(PROJ), ACC_BG, ACC, 4, 1.4)
    for i, (nm, x, w) in enumerate(BCOL):
        c = ACC if hl_col == i else INK2
        b += t(x, top + 15, nm + (' ↑' if sort_due and nm == 'due' else ''), 11, c, 700)
    for j, row in enumerate(PROJ):
        y = top + 22 + j * 24
        if hl_row == j:
            b += r(5, y + 2, W - 10, 21, ACC_BG, ACC, 4, 1.4)
        b += line(6, y + 24, W - 6, y + 24, FAINT)
        for i, (nm, x, w) in enumerate(BCOL):
            if hl_row is not None:
                c = INK if hl_row == j else MUTE
            elif hl_col is not None:
                c = INK if hl_col == i else MUTE
            else:
                c = INK if i == 0 else INK2
            b += t(x, y + 17, row[i], 11 if i == 3 else 11.5, c, 600 if (i == 0 and c == INK) else 400)
    return b

FIGS['w5-base'] = row([
    figure(svg(base_table(hl_row=3), 'แถว = โน้ต 1 อัน', h=212), 'แถว = โน้ต 1 อัน', 'แถวนี้คือโน้ต ทดลองขับออนไลน์ ในโฟลเดอร์ Projects'),
    figure(svg(base_table(hl_col=1), 'คอลัมน์ = Property 1 ตัว', h=212), 'คอลัมน์ = Property 1 ตัว', 'คอลัมน์ status ดึงค่า status จากทุกโน้ตมาเรียงกัน'),
])

def base_bg(h=212):
    """ตารางจางๆ อยู่ด้านหลังเมนูที่เปิด"""
    b = base_head('ทั้งหมด', h=h)
    b += r(1, 62, W - 2, 22, BG, None, 0)
    for j in range(5):
        b += line(6, 84 + j * 24 + 24, W - 6, 84 + j * 24 + 24, FAINT)
        b += r(10, 84 + j * 24 + 8, 90, 8, FAINT, None, 3) + r(132, 84 + j * 24 + 8, 46, 8, FAINT, None, 3)
    return b

def chip(x, y, w, s, on=True, mono=False):
    return r(x, y, w, 24, WHITE, ACC if on else LINE, 5, 1.3 if on else 1) + t(x + 8, y + 16, s, 12, ACC if on else INK2, 600 if on else 400, mono=mono)

def menu_filter():
    b = base_bg()
    px, py, pw, ph = 28, 58, 316, 128
    b += r(px, py, pw, ph, WHITE, LINE, 8, 1) + f'<rect x="{px}" y="{py}" width="{pw}" height="{ph}" rx="8" fill="none" stroke="{INK}" stroke-opacity=".08" stroke-width="4"/>'
    b += t(px + 12, py + 22, 'All views', 11.5, INK, 700)
    b += r(px + 6, py + 30, pw - 12, 34, ACC_BG, ACC, 6, 1.4)
    b += chip(px + 12, py + 35, 70, 'type') + chip(px + 88, py + 35, 50, 'is') + chip(px + 144, py + 35, 92, 'โปรเจกต์')
    b += t(px + 12, py + 88, 'This view', 11.5, INK2, 700)
    b += r(px + 12, py + 96, pw - 24, 22, WHITE, LINE, 5, 1, '3 3') + t(px + 22, py + 111, '+', 12, MUTE, 700)
    return svg(b, 'Filter', h=212)

def menu_sort():
    b = base_bg()
    px, py, pw, ph = 120, 58, 228, 96
    b += r(px, py, pw, ph, WHITE, LINE, 8, 1) + f'<rect x="{px}" y="{py}" width="{pw}" height="{ph}" rx="8" fill="none" stroke="{INK}" stroke-opacity=".08" stroke-width="4"/>'
    b += t(px + 12, py + 22, 'Sort', 11.5, INK, 700)
    b += r(px + 6, py + 30, pw - 12, 34, ACC_BG, ACC, 6, 1.4)
    b += chip(px + 12, py + 35, 64, 'due') + chip(px + 82, py + 35, 128, 'Old to new')
    b += t(px + 12, py + 84, '+ Add sort', 11.5, INK2, 600)
    return svg(b, 'Sort', h=212)

FIGS['w5-menus'] = row([
    figure(menu_filter(), 'Filter: เลือกเฉพาะโน้ตที่ต้องการ', 'เงื่อนไขใน All views ใช้กับทุก View: type is โปรเจกต์'),
    figure(menu_sort(), 'Sort: เรียงลำดับ', 'เรียงตาม due จากเก่าไปใหม่ งานที่ใกล้ครบกำหนดขึ้นก่อน'),
])

KCOLS = [('ยังไม่เริ่ม', [('แพ็กเกจลูกค้า', 'องค์กร')]),
         ('กำลังทำ', [('เปิดตัว EV', 'รุ่นใหม่'), ('ทดลองขับ', 'ออนไลน์')]),
         ('รอตัดสินใจ', [('งบการตลาด', 'ปีหน้า')]),
         ('เสร็จ', [('สำรวจราคา', 'คู่แข่ง')])]

def kcard(x, y, l1, l2, on=False, ghost=False):
    if ghost:
        return r(x, y, 78, 38, WHITE, ACC_LINE, 5, 1.2, '4 3')
    b = r(x, y, 78, 38, ACC_BG if on else WHITE, ACC if on else LINE, 5, 1.5 if on else 1)
    c = ACC if on else INK
    return b + t(x + 7, y + 16, l1, 11, c, 600) + t(x + 7, y + 31, l2, 11, c, 600)

def kanban(moved=False, view_hl=False, h=212):
    b = base_head('บอร์ดสถานะ', view_hl, icon='▥', h=h)
    cols = [list(cards) for _, cards in KCOLS]
    if moved:
        cols[1] = [cols[1][0]]
        cols[2] = cols[2] + [('ทดลองขับ', 'ออนไลน์')]
    for i, (head, _) in enumerate(KCOLS):
        x = 6 + i * 88
        b += r(x, 64, 84, h - 72, BG, None, 6)
        b += t(x + 8, 81, head, 11.5, INK2, 700)
        for k, (l1, l2) in enumerate(cols[i]):
            on = moved and i == 2 and k == 1
            b += kcard(x + 3, 90 + k * 44, l1, l2, on=on)
        if moved and i == 1:
            b += kcard(x + 3, 90 + 44, '', '', ghost=True)
        b += t(x + 8, h - 16, '+ New', 11, MUTE, 600)
    if moved:
        b += (f'<path d="M{6 + 88 + 81} {90 + 44 + 19} C{6 + 88 + 92} {90 + 44 + 30} {6 + 176 + 1} {90 + 44 + 30} {6 + 176 + 3} {90 + 44 + 21}" '
              f'fill="none" stroke="{ACC}" stroke-width="1.6"/>'
              f'<path d="M{6 + 176 + 3} {90 + 44 + 21}l-6 -1 3 5z" fill="{ACC}"/>')
    return b

FIGS['w5-views'] = row([
    figure(svg(base_table(view_hl=True, sort_due=True), 'View ตาราง', h=212), 'View ทั้งหมด (Table)', 'ดูทุก Property พร้อมกัน เรียงตาม due'),
    figure(svg(kanban(view_hl=True), 'View บอร์ด', h=212), 'View บอร์ดสถานะ (Kanban)', 'โน้ตชุดเดียวกัน แบ่งคอลัมน์ตาม status'),
])

def note_after():
    b = t(16, 56, 'ทดลองขับออนไลน์', 15, INK, 700)
    b += t(16, 82, 'Properties', 11, INK2, 700)
    props = [('Aa', 'type', 'โปรเจกต์'), ('Aa', 'status', 'รอตัดสินใจ'), ('Aa', 'owner', 'ทีมดิจิทัล'), ('▦', 'due', '2027-01-31')]
    for i, (ic, k, v) in enumerate(props):
        y = 104 + i * 23
        on = k == 'status'
        if on:
            b += r(8, y - 16, W - 16, 23, ACC_BG, ACC, 5, 1.4)
        b += t(18, y, ic, 10.5, MUTE, 700) + t(40, y, k, 12, INK2 if on else MUTE) + t(120, y, v, 12, ACC if on else MUTE, 700 if on else 400)
    b += t(16, 196, 'เป้าหมาย', 13, MUTE, 700)
    return svg(pane(b, 212, tab='ทดลองขับออนไลน์', icon='pencil'), 'status ในโน้ตเปลี่ยนตาม', h=212)

FIGS['w5-drag'] = row([
    figure(svg(kanban(moved=True), 'ลากการ์ด', h=212), 'ลากการ์ดไปคอลัมน์อื่น', 'ลาก ทดลองขับออนไลน์ จากกำลังทำไปรอตัดสินใจ'),
    figure(note_after(), 'status ในโน้ตเปลี่ยนตาม', 'เปิดโน้ตดู ค่า status กลายเป็น รอตัดสินใจ แล้ว'),
])

# ===== สัปดาห์ 6 =====
CV_BG = '#FAFBFC'
YEL, YEL_LINE = '#FFF4CC', '#E0B83A'

def canvas_bg(h=212, tab='วิเคราะห์ยอดขาย EV.canvas', tool=None):
    b = frame(W, h) + r(1, 1, W - 2, 28, BG, None, 8) + line(1, 29, W - 1, 29)
    b += r(10, 6, 14 + len(tab) * 6.2, 18, WHITE, LINE, 4) + t(17, 19, tab, 11, INK2)
    b += r(1, 30, W - 2, h - 31, CV_BG, None, 0)
    if tool is not None:
        cx, cy = W / 2, h - 22
        b += r(cx - 54, cy - 13, 108, 26, WHITE, LINE, 13)
        for i, x in enumerate([cx - 30, cx, cx + 30]):
            on = i == tool
            c = ACC if on else MUTE
            if on:
                b += f'<circle cx="{x}" cy="{cy}" r="11" fill="{ACC_BG}" stroke="{ACC}" stroke-width="1.2"/>'
            if i == 0:
                b += r(x - 5, cy - 6, 10, 12, 'none', c, 2, 1.3)
            elif i == 1:
                b += file_icon(x - 4.5, cy - 6.5, c)
            else:
                b += r(x - 6, cy - 5, 12, 10, 'none', c, 2, 1.3) + f'<path d="M{x-5} {cy+4}l3.5-4 3 3 2-2 2.5 3" fill="none" stroke="{c}" stroke-width="1.2"/>'
    return b

def cv_text(x, y, w, h, lines, on=False, size=12, fill=WHITE, stroke=LINE, bold=False, c=None):
    if on:
        fill, stroke = ACC_BG, ACC
    b = r(x, y, w, h, fill, stroke, 6, 1.6 if on else 1.2)
    n = len(lines)
    y0 = y + h / 2 - (n - 1) * (size + 3) / 2 + size * 0.36
    for i, s in enumerate(lines):
        b += t(x + 9, y0 + i * (size + 3), s, size, c or (ACC if on else INK), 700 if (bold or on) else 400)
    return b

def cv_note(x, y, w, h, name, lines=(), on=False, bars=0):
    b = t(x + 2, y - 5, name, 11, ACC if on else INK2, 700 if on else 600)
    b += r(x, y, w, h, ACC_BG if on else WHITE, ACC if on else LINE, 6, 1.6 if on else 1.2)
    yy = y + 18
    for kind, s in lines:
        if kind == 'h':
            b += t(x + 9, yy, s, 11.5, INK if on else INK2, 700); yy += 17
        else:
            b += f'<circle cx="{x+12}" cy="{yy-4}" r="1.8" fill="{INK2}"/>' + t(x + 18, yy, s, 11.5, INK2); yy += 17
    for i in range(bars):
        b += r(x + 9, y + 9 + i * 9, w - 18 - i * 22, 5, ACC_LINE if on else FAINT, None, 2)
    return b

def cv_edge(x1, y1, x2, y2, on=False, label=None, c=None):
    import math
    col = c or (ACC if on else GREY)
    b = line(x1, y1, x2, y2, col, 1.8 if on else 1.3)
    a = math.atan2(y2 - y1, x2 - x1)
    p1 = (x2 - 8 * math.cos(a - 0.45), y2 - 8 * math.sin(a - 0.45))
    p2 = (x2 - 8 * math.cos(a + 0.45), y2 - 8 * math.sin(a + 0.45))
    b += f'<path d="M{x2:.1f} {y2:.1f}L{p1[0]:.1f} {p1[1]:.1f}L{p2[0]:.1f} {p2[1]:.1f}z" fill="{col}"/>'
    if label:
        mx, my = (x1 + x2) / 2, (y1 + y2) / 2
        lw = 12 + len(label) * 6.4
        b += r(mx - lw / 2, my - 10, lw, 20, WHITE, col, 10, 1.2) + t(mx, my + 4, label, 11, col, 700, 'middle')
    return b

def cv_group(x, y, w, h, name, on=False):
    b = t(x + 2, y - 6, name, 11.5, ACC if on else INK2, 700)
    return b + r(x, y, w, h, ACC_BG if on else '#F1F3F6', ACC if on else LINE, 10, 1.6 if on else 1.2)

def w6_text_card():
    b = canvas_bg(tool=0)
    b += cv_text(214, 52, 120, 30, ['ลูกค้าเข้าน้อยลง'], c=MUTE, stroke=FAINT)
    b += cv_text(214, 98, 120, 30, ['เข้ามาแล้วซื้อน้อย'], c=MUTE, stroke=FAINT)
    b += cv_text(26, 64, 150, 58, ['ทำไมยอดขาย EV', 'ต่ำกว่าเป้า?'], on=True, size=13)
    b += cursor(150, 96, 14)
    return svg(b, 'การ์ดข้อความ', h=212)

def w6_note_card():
    b = canvas_bg(tool=1)
    b += cv_text(26, 52, 120, 30, ['ลูกค้าเข้าน้อยลง'], c=MUTE, stroke=FAINT)
    b += cv_note(170, 58, 168, 100, 'ดีลเลอร์ ข', [('h', 'ขายอะไร'), ('li', 'Brand B (EV)'), ('h', 'ความเคลื่อนไหว'), ('li', 'โชว์รูม EV ใหม่')], on=True)
    return svg(b, 'การ์ดโน้ต', h=212)

FIGS['w6-cards'] = row([
    figure(w6_text_card(), 'การ์ดข้อความ', 'ดับเบิลคลิกพื้นที่ว่างแล้วพิมพ์ ใช้กับคำถามหรือหัวข้อสั้นๆ'),
    figure(w6_note_card(), 'การ์ดโน้ต', 'ลากโน้ตจาก Sidebar มาวาง ชื่อโน้ตอยู่เหนือการ์ด เนื้อหาคือโน้ตจริง'),
])

def w6_edge():
    b = canvas_bg()
    b += cv_text(20, 84, 116, 36, ['ลูกค้าเข้าน้อยลง'], c=INK2)
    b += cv_note(214, 72, 126, 60, 'ดีลเลอร์ ข', bars=3)
    b += cv_edge(136, 102, 212, 102, on=True, label='หลักฐาน')
    b += f'<circle cx="136" cy="102" r="5" fill="{ACC}" stroke="{WHITE}" stroke-width="1.5"/>'
    return svg(b, 'เส้นเชื่อม', h=212)

def w6_group():
    b = canvas_bg()
    b += cv_text(20, 88, 112, 34, ['ราคาเฉลี่ยลดลง'], c=INK2)
    b += cv_group(170, 54, 170, 122, 'ต้องหาข้อมูลเพิ่ม', on=True)
    b += cv_text(186, 70, 138, 38, ['ขายรุ่นเล็กมากขึ้น?'], fill=YEL, stroke=YEL_LINE)
    b += cv_text(186, 120, 138, 38, ['ลดราคาตามคู่แข่ง?'], fill=YEL, stroke=YEL_LINE)
    b += cv_edge(132, 105, 184, 89, c=GREY) + cv_edge(132, 105, 184, 139, c=GREY)
    return svg(b, 'กลุ่ม', h=212)

FIGS['w6-connect'] = row([
    figure(w6_edge(), 'เส้นเชื่อม + ป้าย', 'ลากจากจุดวงกลมที่ขอบการ์ด ดับเบิลคลิกเส้นเพื่อใส่ป้าย'),
    figure(w6_group(), 'กลุ่ม (Group)', 'กรอบรวมการ์ดหลายใบ มีชื่อกลุ่มอยู่ด้านบน การ์ดสีเหลืองคือกิ่งที่ยังไม่มีข้อมูล'),
])

def w6_tree():
    h = 292
    b = canvas_bg(h=h)
    # ปลายกิ่ง (โน้ตจริง)
    leaves = [('ดีลเลอร์ ข', 48), ('ดีลเลอร์ ง', 100), ('ทดลองขับออนไลน์', 152), ('สำรวจราคาคู่แข่ง', 204)]
    for name, cy in leaves:
        b += cv_note(246, cy - 13, 106, 26, name, on=True, bars=1)
    b += cv_group(242, 248, 114, 38, 'ต้องหาข้อมูลเพิ่ม')
    b += cv_text(248, 253, 102, 28, ['ขายรุ่นเล็กมากขึ้น?'], size=11, fill=YEL, stroke=YEL_LINE)
    # กิ่งกลาง
    br = [(['ลูกค้า', 'เข้าน้อยลง'], 74), (['เข้ามาแล้ว', 'ซื้อน้อย'], 178), (['ราคาเฉลี่ย', 'ลดลง'], 267)]
    for lines_, cy in br:
        b += cv_text(124, cy - 19, 92, 38, lines_, size=11.5, c=INK)
    # คำถาม
    b += cv_text(6, 138, 96, 64, ['ทำไมยอดขาย', 'EV ต่ำกว่า', 'เป้า?'], size=12, bold=True, fill=WHITE, stroke=INK2)
    for _, cy in br:
        b += cv_edge(102, 170, 122, cy, c=GREY)
    for (name, cy), (_, bcy) in zip(leaves, [br[0], br[0], br[1], br[1]]):
        b += cv_edge(216, bcy, 244, cy, c=GREY)
    b += cv_edge(216, 267, 246, 267, c=GREY)
    return svg(b, 'Issue tree ยอดขาย EV', h=h)

FIGS['w6-tree'] = row([
    figure(w6_tree(), 'Issue tree ที่เสร็จแล้ว', 'คำถาม → 3 กิ่ง → หลักฐาน การ์ดสีม่วงคือโน้ตจริงใน Vault การ์ดสีเหลืองคือกิ่งที่ยังไม่มีข้อมูล'),
], 1)

# ===== สัปดาห์ 7 =====
HL_YEL = '#FFE9A8'

def browser(focus, h=236):
    """เบราว์เซอร์ + หน้าต่าง Web Clipper ด้านขวา focus: props · highlight · footer"""
    b = frame(W, h) + r(1, 1, W - 2, 30, BG, None, 8) + line(1, 31, W - 1, 31)
    for i in range(3):
        b += f'<circle cx="{14 + i * 12}" cy="16" r="4" fill="#E6E8EC"/>'
    b += r(54, 8, 196, 16, WHITE, LINE, 8) + t(64, 20, 'news.example.com/ev-2027', 10.5, INK2)
    on_ext = focus != 'highlight'
    b += r(W - 26, 8, 16, 16, ACC if on_ext else GREY, None, 4) + t(W - 18, 20, 'O', 10, WHITE, 700, 'middle')
    # หน้าเว็บ (ซ้าย)
    b += t(12, 56, 'ตลาด EV 2027', 13.5, INK if focus == 'highlight' else INK2, 700)
    b += t(12, 72, '5 เรื่องที่ดีลเลอร์ต้องรู้', 11, MUTE)
    y = 86
    for i, wd in enumerate([150, 138, 156, 120, 150, 144, 98, 150, 132]):
        hl = focus == 'highlight' and i in (2, 3, 6)
        if hl:
            b += r(10, y - 3, wd + 4, 12, HL_YEL, None, 2)
        b += r(12, y, wd, 6, INK2 if hl else FAINT, None, 3)
        y += 14
    if focus == 'highlight':
        b += r(6, 112, 166, 30, 'none', ACC, 5, 1.5) + r(6, 168, 166, 16, 'none', ACC, 5, 1.5)
    # หน้าต่าง Web Clipper (ขวา)
    px, pw = 182, 170
    b += r(px, 38, pw, h - 46, WHITE, LINE, 8, 1) + f'<rect x="{px}" y="38" width="{pw}" height="{h-46}" rx="8" fill="none" stroke="{INK}" stroke-opacity=".08" stroke-width="4"/>'
    b += t(px + 10, 57, 'Default ▾', 11, INK2, 600)
    for i, x in enumerate([px + pw - 56, px + pw - 36, px + pw - 16]):
        on = focus == 'highlight' and i == 0
        if on:
            b += f'<circle cx="{x}" cy="53" r="9" fill="{ACC_BG}" stroke="{ACC}" stroke-width="1.3"/>'
        if i == 0:
            b += f'<path d="M{x-4} {57}l6-8 3 2-6 8h-3z" fill="none" stroke="{ACC if on else MUTE}" stroke-width="1.3"/>'
        else:
            b += f'<circle cx="{x}" cy="53" r="3.5" fill="none" stroke="{MUTE}" stroke-width="1.3"/>'
    b += line(px + 1, 66, px + pw - 1, 66, FAINT)
    # Properties
    on = focus == 'props'
    if on:
        b += r(px + 4, 70, pw - 8, 72, ACC_BG, ACC, 5, 1.4)
    pc, vc = (INK2, INK) if on else (MUTE, MUTE)
    b += t(px + 10, 86, 'Properties', 10.5, pc, 700)
    for i, (k, v) in enumerate([('source', 'news.example…'), ('author', 'กองบรรณาธิการ'), ('published', '2026-12-10')]):
        y = 103 + i * 15
        b += t(px + 10, y, k, 10.5, pc) + t(px + 72, y, v, 10.5, vc, 600 if on else 400)
    # เนื้อหา
    for i, wd in enumerate([140, 120, 132]):
        b += r(px + 10, 152 + i * 11, wd, 5, FAINT, None, 3)
    # ส่วนท้าย
    on = focus == 'footer'
    fy = h - 58
    if on:
        b += r(px + 4, fy - 4, pw - 8, 50, ACC_BG, ACC, 5, 1.4)
    b += t(px + 10, fy + 11, 'MyVault ▾', 10.5, INK2 if on else MUTE, 600)
    b += r(px + 76, fy + 1, 84, 15, WHITE, ACC if on else LINE, 4, 1) + t(px + 82, fy + 12, 'Clippings', 10.5, ACC if on else MUTE, 600)
    b += r(px + 10, fy + 22, pw - 20, 18, ACC if on else GREY, None, 5) + t(px + pw / 2, fy + 35, 'Add to Obsidian', 11, WHITE, 700, 'middle')
    return svg(b, 'Web Clipper ' + focus, h=h)

FIGS['w7-clip'] = row([
    figure(browser('props'), 'Properties จากหน้าเว็บ', 'ลิงก์ต้นทาง ผู้เขียน วันเผยแพร่ ดึงมาให้เอง'),
    figure(browser('highlight'), 'Highlighter', 'กดปุ่มปากกา แล้วลากคลุมท่อนสำคัญ จะเก็บแค่ท่อนสีเหลือง'),
    figure(browser('footer'), 'ส่วนท้าย: ที่เก็บและปุ่มบันทึก', 'เลือก Vault และโฟลเดอร์ แล้วกด Add to Obsidian'),
])

CLIP_FILES = [('Clippings', 'd', 0), ('ตลาด EV 2027', 'f', 1), ('EV มือสอง', 'f', 1), ('สถานีชาร์จ', 'f', 1),
              ('Daily', 'd', 0), ('Market', 'd', 0), ('Projects', 'd', 0)]

def clip_in_vault():
    lines = [('rich', [('source', INK2), ('  news.example…', INK2)]), ('rich', [('published', INK2), ('  2026-12-10', INK2)]),
             ('gap', '6'), ('h2', 'เนื้อหา'), ('p', 'ปีหน้าตลาด EV ...')]
    return svg(obs(CLIP_FILES, 'ตลาด EV 2027', lines, hl='left', sel='ตลาด EV 2027', h=220), 'บทความใน Clippings', h=220)

def clip_summary():
    h = 220
    b = t(16, 54, 'ตลาด EV 2027', 15, INK2, 700)
    b += t(16, 74, 'source  news.example…', 11, MUTE) + t(190, 74, 'published  2026-12-10', 11, MUTE)
    b += r(8, 84, W - 16, 106, ACC_BG, ACC, 6, 1.4)
    b += t(16, 102, 'สรุป', 13, INK, 700)
    for i, wd in enumerate([230, 200]):
        b += f'<circle cx="19" cy="{114 + i * 16}" r="2" fill="{INK}"/>' + r(27, 111 + i * 16, wd, 6, INK2, None, 3)
    b += f'<circle cx="19" cy="{146}" r="2" fill="{INK}"/>' + rich(27, 150, [('ผลต่อเรา: ', INK, 700), ('ลูกค้า EV เปรียบเทียบราคามากขึ้น', INK)], 11.5)
    b += t(16, 170, 'เกี่ยวกับ', 13, INK, 700)
    b += f'<circle cx="19" cy="{180}" r="2" fill="{INK}"/>' + rich(27, 184, [('ย้ายมาใช้ EV', ACC, 600), ('  ·  ', MUTE), ('ดีลเลอร์ ง', ACC, 600)], 11.5)
    b += t(16, 208, 'เนื้อหา', 13, MUTE, 700)
    return svg(pane(b, h, tab='ตลาด EV 2027', icon='pencil'), 'สรุปและลิงก์', h=h)

FIGS['w7-note'] = row([
    figure(clip_in_vault(), 'บทความอยู่ในโฟลเดอร์ Clippings', 'ชื่อโน้ตตามชื่อบทความ Properties บอกต้นทาง'),
    figure(clip_summary(), 'เพิ่มสรุปและลิงก์ไว้ด้านบน', 'สรุปที่ตรวจแล้ว + ลิงก์ไปโน้ตตลาด เนื้อหาเต็มอยู่ด้านล่าง'),
])

# ===== สัปดาห์ 8 =====
def w8_zip(h=176):
    rows = [('MyVault', 'd', 'AI ทำงานในนี้'), ('MyVault-backup-2026-12-21.zip', 'f', 'อยู่นอก Vault'), ('งานอื่น', 'd', '')]
    b = finder('Documents', rows, hl_rows=('MyVault-backup-2026-12-21.zip',), h=h, dim_rows=('งานอื่น',))
    b += r(8, 41, W - 16, 22, 'none', GREY, 5, 1.2, '4 3')
    return svg(b, 'ไฟล์สำรอง zip', h=h)

def w8_recovery(h=176):
    b = frame(W, h)
    b += r(10, 10, W - 20, 26, WHITE, LINE, 6) + t(20, 27, 'งานสัปดาห์นี้', 12, INK2) + cursor(96, 16, 14, INK2)
    b += line(1, 46, W - 1, 46, FAINT)
    snaps = ['2026-12-21 09:40', '2026-12-18 16:30', '2026-12-16 10:05']
    for i, s in enumerate(snaps):
        y = 70 + i * 26
        on = i == 1
        if on:
            b += r(8, y - 16, 140, 23, ACC_BG, ACC, 5, 1.4)
        b += t(16, y, s, 11.5, ACC if on else MUTE, 600 if on else 400)
    b += line(156, 46, 156, h - 40, FAINT)
    b += t(166, 66, 'งานสัปดาห์นี้', 12, INK2, 700)
    for i, wd in enumerate([150, 120, 160, 96]):
        b += r(166, 78 + i * 13, wd, 6, FAINT, None, 3)
    b += line(1, h - 40, W - 1, h - 40, FAINT)
    # Show changes + ปุ่ม
    yb = h - 20
    b += r(12, yb - 9, 22, 12, WHITE, GREY, 6) + f'<circle cx="18" cy="{yb - 3}" r="4" fill="{GREY}"/>'
    b += t(40, yb + 1, 'Show changes', 11, MUTE)
    b += r(W - 168, yb - 13, 66, 22, WHITE, LINE, 5) + t(W - 135, yb + 2, 'Copy', 11.5, MUTE, 600, 'middle')
    b += r(W - 94, yb - 13, 82, 22, ACC, None, 5) + t(W - 53, yb + 2, 'Restore', 11.5, WHITE, 700, 'middle')
    return svg(b, 'File recovery', h=h)

FIGS['w8-backup'] = row([
    figure(w8_zip(), 'สำรองทั้ง Vault เป็นไฟล์ zip', 'ไฟล์ zip อยู่ข้างโฟลเดอร์ MyVault ไม่ได้อยู่ข้างใน AI จึงแตะไม่ถึง'),
    figure(w8_recovery(), 'File recovery กู้โน้ตทีละไฟล์', 'พิมพ์ชื่อโน้ต เลือกเวลาของสำเนา แล้วกด Restore'),
])

def w8_path(mode, h=200):
    """mode A = แนบไฟล์ในแชต · B = Cowork ในโฟลเดอร์ Vault"""
    b = frame(W, h)
    vx, vw = 10, 142
    b += r(vx, 12, vw, h - 24, BG, LINE, 10)
    b += folder_icon(vx + 12, 21, INK2) + t(vx + 28, 31, 'MyVault', 12.5, INK, 700)
    ys = [44, 74, 104]
    for y, f in zip(ys, ['Daily', 'Meetings', 'Projects']):
        b += r(vx + 10, y, vw - 20, 24, WHITE, LINE, 6) + folder_icon(vx + 20, y + 7, MUTE) + t(vx + 36, y + 16, f, 12, INK2)
    b += line(vx + 10, 140, vx + vw - 10, 140, LINE, 1, '3 3')
    ay = 150
    on_ai = True
    b += r(vx + 10, ay, vw - 20, 26, ACC_BG if on_ai else WHITE, ACC if on_ai else LINE, 6, 1.4)
    b += folder_icon(vx + 20, ay + 8, ACC) + t(vx + 36, ay + 18, 'AI', 12.5, ACC, 700)
    # กล่อง Claude
    cx, cy, cw, ch = 252, 66, 98, 64
    b += r(cx, cy, cw, ch, WHITE, INK2, 10, 1.3)
    b += t(cx + cw / 2, cy + 28, 'Claude', 13.5, INK, 700, 'middle')
    b += t(cx + cw / 2, cy + 47, 'แชต' if mode == 'A' else 'Cowork', 11.5, MUTE, 400, 'middle')
    if mode == 'A':
        b += cv_edge(vx + vw - 8, 86, cx - 2, 86, on=True, label='เราแนบไฟล์')
        b += cv_edge(cx - 2, 118, vx + vw - 8, 160, on=True, label='เราวางเอง')
    else:
        for y in ys:
            b += cv_edge(vx + vw - 8, y + 12, cx - 2, 86, c=GREY)
        b += r(176, 52, 40, 20, WHITE, GREY, 10, 1.2) + t(196, 66, 'อ่าน', 11, MUTE, 700, 'middle')
        b += cv_edge(cx - 2, 118, vx + vw - 8, 160, on=True, label='เขียนไฟล์ใหม่')
    return svg(b, 'ทาง ' + mode, h=h)

FIGS['w8-paths'] = row([
    figure(w8_path('A'), 'ทาง A: แนบไฟล์ในแชต', 'Claude เห็นเฉพาะไฟล์ที่แนบ เราวางผลลงโฟลเดอร์ AI เอง'),
    figure(w8_path('B'), 'ทาง B: Cowork ในโฟลเดอร์ Vault', 'Claude อ่านได้ทุกโฟลเดอร์ แต่เขียนได้เฉพาะไฟล์ใหม่ใน AI'),
])

AI_FILES = [('AI', 'd', 0), ('กติกา AI', 'f', 1), ('สรุปสัปดาห์…', 'f', 1), ('Clippings', 'd', 0), ('Daily', 'd', 0),
            ('Market', 'd', 0), ('Meetings', 'd', 0), ('Projects', 'd', 0)]

def w8_ai_folder(h=232):
    lines = [('rich', [('type', MUTE), ('  ร่างจาก AI', MUTE)]), ('rich', [('checked', MUTE), ('  ☐', MUTE)]),
             ('gap', '6'), ('h2', 'งานที่เสร็จ'), ('li', 'สำรวจราคาคู่แข่ง'), ('h2', 'สิ่งที่ตัดสินใจ'), ('li', 'ยังไม่ตัดสินงบ…')]
    b = obs(AI_FILES, 'สรุปสัปดาห์ 2026-12-18', lines, hl='left', sel='สรุปสัปดาห์…', h=h)
    return svg(b, 'โฟลเดอร์ AI', h=h)

def w8_review(h=232):
    b = t(16, 54, 'สรุปสัปดาห์ 2026-12-18', 15, INK2, 700)
    b += t(16, 74, 'type  ร่างจาก AI', 11, MUTE) + t(150, 74, 'checked  ☐', 11, MUTE)
    b += r(8, 86, W - 16, 132, ACC_BG, ACC, 6, 1.4)
    b += t(16, 106, 'สิ่งที่ตัดสินใจ', 13, INK, 700)
    b += f'<circle cx="19" cy="{122}" r="2" fill="{INK}"/>' + t(27, 126, 'ยังไม่ตัดสินงบการตลาด ขอดูกำไรต่อคันก่อน', 12, INK)
    b += t(27, 144, '(ประชุมงบการตลาด 2026-12-16)', 12, ACC, 600)
    b += t(16, 170, 'โปรเจกต์ที่ต้องจับตา', 13, INK, 700)
    b += f'<circle cx="19" cy="{186}" r="2" fill="{INK}"/>' + t(27, 190, 'งบการตลาดปีหน้า รอตัดสินใจ ครบ 30 ธ.ค.', 12, INK)
    b += t(27, 208, '(งบการตลาดปีหน้า)', 12, ACC, 600)
    return svg(pane(b, h, tab='สรุปสัปดาห์ 2026-12-18', icon='pencil'), 'ทุกข้อมีลิงก์ที่มา', h=h)

FIGS['w8-review'] = row([
    figure(w8_ai_folder(), 'ไฟล์ที่ Claude เขียนอยู่ในโฟลเดอร์ AI', 'โน้ตในโฟลเดอร์อื่นไม่ถูกแตะ ชื่อยาวจะถูกย่อด้วย … ใน Sidebar'),
    figure(w8_review(), 'ทุกข้อมีลิงก์กลับไปโน้ตต้นทาง', 'ข้อแรกมาจากโน้ตประชุม ข้อสองมาจากโน้ตโปรเจกต์'),
])

def w8_faded(h=176):
    b = t(16, 58, 'สิ่งที่ตัดสินใจ', 13, INK, 700)
    b += f'<circle cx="19" cy="{76}" r="2" fill="{INK2}"/>' + t(27, 80, 'ยังไม่ตัดสินงบการตลาด', 12, INK2)
    b += t(27, 98, '(ประชุมงบการตลาด 2026-12-16)', 12, INK2, 600) + line(35, 101, 216, 101, GREY)
    b += r(8, 112, W - 16, 52, ACC_BG, ACC, 6, 1.4)
    b += f'<circle cx="19" cy="{128}" r="2" fill="{INK}"/>' + t(27, 132, 'ฝ่ายการตลาดอยากเพิ่มงบให้กลุ่ม EV', 12, INK)
    b += f'<text x="27" y="152" font-size="12" fill="{ACC}" font-weight="600" opacity=".55">(ประชุมงบการตลาด)</text>'
    b += t(W - 18, 152, '← ไม่มีโน้ตชื่อนี้', 11.5, ACC, 600, 'end')
    return svg(pane(b, h, tab='สรุปสัปดาห์ 2026-12-18', icon='pencil'), 'ลิงก์สีจาง', h=h)

def w8_base_check(h=176):
    b = frame(W, h) + r(1, 1, W - 2, 28, BG, None, 8) + line(1, 29, W - 1, 29)
    b += r(10, 6, 92, 18, WHITE, LINE, 4) + t(17, 19, 'ตรวจไฟล์.base', 11, INK2)
    b += t(12, 52, '▦ Table ▾', 12, INK, 700)
    b += r(W - 216, 37, 68, 22, ACC_BG, ACC, 5, 1.4) + t(W - 182, 52, '0 results', 11, ACC, 700, 'middle')
    for lab, x in [('Sort', W - 112), ('Filter', W - 72), ('Properties', W - 12)]:
        b += t(x, 52, lab, 11, MUTE, 600, 'end')
    top = 64
    b += r(1, top, W - 2, 22, BG, None, 0) + line(1, top + 22, W - 1, top + 22)
    b += t(10, top + 15, 'file name', 11, MUTE, 700)
    b += r(8, top + 30, W - 16, h - top - 38, ACC_BG, ACC, 6, 1.4, '5 4')
    b += t(W / 2, top + 30 + (h - top - 38) / 2 + 4, 'ไม่มีไฟล์ = โน้ตเดิมไม่ถูกแตะ', 12.5, ACC, 700, 'middle')
    return svg(b, 'Base ตรวจไฟล์', h=h)

FIGS['w8-check'] = row([
    figure(w8_faded(), 'ลิงก์สีจาง = ไม่มีโน้ตชื่อนี้', 'Claude ตัดวันที่ออกจากชื่อโน้ต ต้องแก้ให้ตรงชื่อไฟล์'),
    figure(w8_base_check(), 'Base ตรวจไฟล์ต้องว่าง', 'ไม่มีไฟล์นอกโฟลเดอร์ AI ที่ถูกแก้ใน 1 วันที่ผ่านมา'),
])

# ===== สัปดาห์ 9 =====
def chat_bg(h, question):
    """หน้าต่างแชต Claude แบบย่อ: แถบหัว + คำถามของเรา (กล่องเทาด้านขวา)"""
    b = frame(W, h) + r(1, 1, W - 2, 28, BG, None, 8) + line(1, 29, W - 1, 29)
    b += t(14, 19, 'Claude', 12, INK2, 700)
    qw = 22 + len(question) * 7.4
    b += r(W - 12 - qw, 38, qw, 24, BG, None, 12) + t(W - 12 - qw / 2, 54, question, 11.5, INK2, 400, 'middle')
    return b

def w9_answer(focus, h=258):
    b = chat_bg(h, 'ควรเพิ่มงบการตลาด EV ไหม')
    secs = [
        ('fact', 'ข้อเท็จจริงจากโน้ต', 76, [('t', 'ฝ่ายการตลาดอยากเพิ่มงบ EV เพราะโตเร็ว'), ('l', '[[ประชุมงบการตลาด 2026-12-16]]')]),
        ('interp', 'ตีความ', 140, [('t', 'ตีความ: ถ้าคู่แข่งตัดราคา งบที่เพิ่ม'), ('c', 'อาจได้ลูกค้าเพิ่ม แต่กำไรต่อคันลดลง')]),
        ('missing', 'ไม่พบในโน้ต', 204, [('t', 'กำไรต่อคันของแต่ละกลุ่มลูกค้า')]),
    ]
    for key, head, y, items in secs:
        on = key == focus
        hh = 22 + len(items) * 18
        if on:
            b += r(8, y - 4, W - 16, hh + 4, ACC_BG, ACC, 6, 1.4)
        b += t(16, y + 12, head, 12.5, INK if on else MUTE, 700)
        yy = y + 32
        for kind, s in items:
            if kind == 't':
                b += f'<circle cx="19" cy="{yy - 4}" r="2" fill="{INK if on else MUTE}"/>' + t(27, yy, s, 11.5, INK if on else MUTE)
            elif kind == 'c':
                b += t(27, yy, s, 11.5, INK if on else MUTE)
            else:
                b += t(27, yy, s, 11.5, ACC if on else MUTE, 600)
            yy += 18
    return svg(b, 'คำตอบส่วน ' + focus, h=h)

FIGS['w9-answer'] = row([
    figure(w9_answer('fact'), 'ข้อเท็จจริง + ลิงก์ที่มา', 'ทุกข้อมีชื่อโน้ตต้นทาง คลิกตรวจได้'),
    figure(w9_answer('interp'), 'ตีความ: แยกจากข้อเท็จจริง', 'ความเห็นของ Claude ขึ้นต้นด้วยคำว่าตีความ เราตัดสินเองว่าเห็นด้วยไหม'),
    figure(w9_answer('missing'), 'ไม่พบในโน้ต', 'เรื่องที่ต้องรู้แต่ยังไม่มีข้อมูล คือรายการงานหาข้อมูลเพิ่ม'),
])

def mouse(x, y, c=INK):
    return f'<path d="M{x} {y}l0 13 3.5-3.2 2.6 5.6 2.2-1-2.6-5.4 4.6-.4z" fill="{WHITE}" stroke="{c}" stroke-width="1.2" stroke-linejoin="round"/>'

def w9_preview(ok, h=206):
    claim = 'ยังไม่ตัดสินงบ รอดูกำไรต่อคันก่อน' if ok else 'หัวหน้าอนุมัติเพิ่มงบ EV แล้ว'
    b = t(16, 58, 'หลักฐาน', 13, INK2, 700)
    if not ok:
        b += r(8, 64, W - 16, 42, ACC_BG, ACC, 6, 1.4)
    b += f'<circle cx="19" cy="{76}" r="2" fill="{INK}"/>' + t(27, 80, claim, 12, INK)
    b += t(27, 98, 'ประชุมงบการตลาด 2026-12-16', 12, ACC, 600) + line(27, 101, 196, 101, ACC_LINE)
    if not ok:
        b += t(W - 18, 80, '← ไม่ตรงกับโน้ต', 11.5, ACC, 700, 'end')
    b += mouse(188, 94)
    # หน้าต่างดูตัวอย่างโน้ตต้นทาง
    px, py, pw, ph = 36, 112, 300, 84
    b += r(px, py, pw, ph, WHITE, LINE, 8) + f'<rect x="{px}" y="{py}" width="{pw}" height="{ph}" rx="8" fill="none" stroke="{INK}" stroke-opacity=".08" stroke-width="4"/>'
    b += t(px + 12, py + 20, 'ประชุมงบการตลาด 2026-12-16', 11.5, INK2, 700)
    b += t(px + 12, py + 40, 'ตัดสินใจ', 11.5, INK2, 700)
    if ok:
        b += r(px + 6, py + 47, pw - 12, 22, ACC_BG, ACC, 5, 1.4)
    b += f'<circle cx="{px + 15}" cy="{py + 58}" r="2" fill="{INK}"/>' + t(px + 22, py + 62, 'ตกลงว่ายังไม่ตัดสินงบ ขอดูกำไรต่อคันก่อน', 11.5, INK, 600 if ok else 400)
    b += r(px + 12, py + 74, 150, 5, FAINT, None, 3)
    return svg(pane(b, h, tab='ควรเพิ่มงบการตลาด EV ไหม', icon='pencil'), 'ตรวจลิงก์', h=h)

FIGS['w9-verify'] = row([
    figure(w9_preview(True), 'กด Ctrl แล้วชี้ที่ลิงก์', 'หน้าต่างเล็กแสดงโน้ตต้นทาง ประโยคตรงกัน ข้อนี้ใช้ได้'),
    figure(w9_preview(False), 'ลิงก์ถูก แต่ข้อความไม่ตรง', 'โน้ตบอกว่ายังไม่ตัดสินงบ ข้อนี้ต้องลบทิ้ง'),
])

def w9_page(h=330):
    b = t(16, 54, 'ควรเพิ่มงบการตลาด EV ไหม', 15, INK, 700)
    b += t(16, 72, 'type  ร่างจาก AI      checked  ☑', 11, MUTE)
    y = 98
    def head(s):
        return t(16, y, s, 13, ACC, 700)
    def li(s, link=None, yy=0):
        o = f'<circle cx="19" cy="{yy - 4}" r="2" fill="{INK2}"/>'
        if link:
            return o + rich(27, yy, [(s, INK2), ('  ' + link, ACC, 600)], 11.5)
        return o + t(27, yy, s, 11.5, INK2)
    b += head('คำถาม'); b += t(16, y + 18, 'ปีหน้าควรเพิ่มงบการตลาดให้ลูกค้ากลุ่ม EV ไหม', 11.5, INK2); y += 42
    b += head('คำตอบสั้น'); b += t(16, y + 18, 'ยังตัดสินไม่ได้ ขาดข้อมูลกำไรต่อคัน · ความมั่นใจ: ต่ำ', 11.5, INK2); y += 42
    b += head('หลักฐาน')
    for i, (s, l) in enumerate([('ฝ่ายการตลาดเห็นว่า EV โตเร็ว', 'ประชุมงบการตลาด…'),
                                ('ดีลเลอร์ ข และ ง ภัยคุกคามสูง', 'ดีลเลอร์ ข · ดีลเลอร์ ง'),
                                ('EV รุ่นใหม่เปิดตัว 15 ม.ค.', 'เปิดตัว EV รุ่นใหม่')]):
        b += li(s, l, y + 18 + i * 18)
    y += 18 * 3 + 24
    b += head('สิ่งที่ยังไม่รู้'); b += li('กำไรต่อคันของแต่ละกลุ่มลูกค้า → ขอฝ่ายบัญชี', yy=y + 18); y += 42
    b += head('ขั้นต่อไป'); b += li('ทำตารางเทียบกำไรต่อคัน แล้วนัดตัดสินใจ', yy=y + 18)
    return svg(pane(b, h, tab='ควรเพิ่มงบการตลาด EV ไหม', icon='book'), 'สรุป 1 หน้า', h=h)

FIGS['w9-page'] = row([
    figure(w9_page(), 'สรุป 1 หน้า 5 หัวข้อ', 'ผู้บริหารอ่านคำตอบสั้นก่อน แล้วไล่ดูหลักฐานที่มีลิงก์ และสิ่งที่ยังไม่รู้'),
], 1)

# ===== สัปดาห์ 10 =====
DOC = 'ข้อเสนอ ทดลองแคมเปญ EV'

def w10_outline(h=292):
    b = t(16, 54, DOC, 15, INK2, 700)
    secs = [('สรุปและสิ่งที่ขออนุมัติ', [('ควรเพิ่มงบการตลาด EV ไหม', ACC, 600)]),
            ('สถานการณ์', [('ย้ายมาใช้ EV', ACC, 600), (' · ', MUTE), ('ดีลเลอร์ ข', ACC, 600), (' · ', MUTE), ('ดีลเลอร์ ง', ACC, 600)]),
            ('ทางเลือก', [('ยังไม่มีวัตถุดิบ (กำไรต่อคัน)', ACC, 700)]),
            ('ข้อแนะนำ', [('เขียนเอง', INK2, 400)]),
            ('สิ่งที่ต้องทำต่อ', [('แผนขอข้อมูล ยอดขาย EV', ACC, 600)])]
    y = 84
    for head, segs in secs:
        b += t(16, y, head, 12.5, INK, 700)
        if head == 'ทางเลือก':
            b += r(8, y + 6, W - 16, 22, ACC_BG, ACC, 5, 1.3)
            b += t(W - 16, y + 22, '← ต้องหาเพิ่ม', 11, ACC, 700, 'end')
        b += rich(16, y + 22, [('วัตถุดิบ: ', MUTE, 600)] + segs, 11.5)
        y += 42
    return svg(pane(b, h, tab=DOC, icon='pencil'), 'โครงและวัตถุดิบ', h=h)

def w10_embed(h=292):
    b = t(16, 58, 'สถานการณ์', 13, INK, 700)
    b += t(16, 80, 'คู่แข่งที่น่ากังวลที่สุดในกลุ่ม EV คือ', 12, INK2)
    b += t(16, 98, 'ดีลเลอร์ ข ซึ่งเก่งเรื่อง EV กว่าเรา', 12, INK2)
    b += t(16, 128, 'พิมพ์', 11, MUTE, 600)
    b += r(52, 114, 196, 22, BG, LINE, 5) + t(60, 129, '![[ดีลเลอร์ ข#จุดแข็ง]]', 12, INK2, 600)
    b += t(16, 160, 'ได้', 11, ACC, 700)
    bx, by, bw, bh = 46, 146, W - 58, 76
    b += r(bx, by, bw, bh, ACC_BG, ACC, 6, 1.4) + r(bx, by, 4, bh, ACC, None, 2)
    b += t(bx + 14, by + 22, 'จุดแข็ง', 12.5, INK, 700)
    b += f'<circle cx="{bx + 17}" cy="{by + 40}" r="2" fill="{INK}"/>' + t(bx + 24, by + 44, 'พนักงานขายรู้เรื่อง EV ลึก', 12, INK)
    b += t(bx + 24, by + 62, 'ทดลองขับได้นานกว่าที่อื่น', 12, INK)
    b += f'<path d="M{bx + bw - 22} {by + 10}h8v8M{bx + bw - 14} {by + 10}l-8 8" fill="none" stroke="{ACC}" stroke-width="1.4"/>'
    b += t(16, 256, 'แก้ที่โน้ต ดีลเลอร์ ข แล้วตรงนี้เปลี่ยนตาม', 11.5, MUTE)
    return svg(pane(b, h, tab=DOC, icon='pencil'), 'Embed หัวข้อ', h=h)

FIGS['w10-outline'] = row([
    figure(w10_outline(), 'โครง + บรรทัดวัตถุดิบ', 'ใต้ทุกหัวข้อบอกว่าจะใช้โน้ตไหน หัวข้อที่ยังไม่มีวัตถุดิบเห็นได้ทันที'),
    figure(w10_embed(), 'Embed หัวข้อจากโน้ตอื่น', 'พิมพ์ ! หน้าลิงก์ และ # ตามด้วยชื่อหัวข้อ เนื้อหายังอยู่ที่เดิม'),
])

def toggle(x, y, on):
    c = ACC if on else GREY
    return r(x, y - 10, 26, 14, c if on else WHITE, c, 7) + f'<circle cx="{x + (19 if on else 7)}" cy="{y - 3}" r="5" fill="{WHITE if on else GREY}"/>'

def w10_export(h=240):
    b = frame(W, h) + r(1, 1, W - 2, 30, BG, None, 8) + line(1, 31, W - 1, 31)
    b += t(14, 21, 'Export to PDF', 12.5, INK, 700)
    rows_ = [('Include file name as title', 'tog', True), ('Page size', 'A4', None), ('Landscape', 'tog', False),
             ('Margin', 'Default', None), ('Downscale percent', '100', None)]
    y = 58
    for lab, val, on in rows_:
        hl = lab == 'Page size'
        if hl:
            b += r(8, y - 17, W - 16, 26, ACC_BG, ACC, 5, 1.4)
        b += t(16, y, lab, 12, INK if hl else INK2, 600 if hl else 400)
        if val == 'tog':
            b += toggle(W - 46, y, on)
        else:
            vw = 74
            b += r(W - 16 - vw, y - 14, vw, 20, WHITE, ACC if hl else LINE, 4, 1.2)
            b += t(W - 16 - vw + 8, y + 1, val, 11.5, ACC if hl else INK2, 700 if hl else 400)
            if val != '100':
                b += t(W - 24, y + 1, '▾', 11, ACC if hl else MUTE, 400, 'end')
        y += 32
    b += line(1, h - 44, W - 1, h - 44, FAINT)
    b += r(W - 130, h - 34, 118, 24, GREY, None, 5) + t(W - 71, h - 18, 'Export to PDF', 11.5, WHITE, 700, 'middle')
    return svg(b, 'ตั้งค่า Export to PDF', h=h)

def w10_pdf_page(h=240):
    b = frame(W, h) + r(1, 1, W - 2, h - 2, '#EEF0F3', None, 8)
    px, py, pw, ph = 92, 12, 176, h - 24
    b += r(px + 3, py + 3, pw, ph, '#DADDE2', None, 2) + r(px, py, pw, ph, WHITE, LINE, 2)
    x0 = px + 14
    b += t(x0, py + 26, 'ข้อเสนอ ทดลองแคมเปญ EV', 11.5, INK2, 700)
    b += r(x0, py + 40, 110, 6, GREY, None, 3)
    for i, wd in enumerate([146, 132, 140]):
        b += r(x0, py + 54 + i * 11, wd, 5, FAINT, None, 3)
    b += r(x0, py + 94, 80, 6, GREY, None, 3)
    for i, wd in enumerate([140, 120, 146, 100]):
        b += r(x0, py + 108 + i * 11, wd, 5, FAINT, None, 3)
    b += t(x0 + 104, py + 151, '1', 9, ACC, 700)
    # เชิงอรรถท้ายเอกสาร
    fy = py + ph - 46
    b += line(x0, fy, x0 + 60, fy, MUTE)
    b += r(px + 6, fy + 6, pw - 12, 30, ACC_BG, ACC, 4, 1.3)
    b += t(x0, fy + 25, '1. ประชุมงบการตลาด 16 ธ.ค.', 11, ACC, 700)
    b += t(px + pw + 14, py + 30, 'A4', 12, MUTE, 700)
    return svg(b, 'PDF ที่ได้', h=h)

FIGS['w10-pdf'] = row([
    figure(w10_export(), 'ตั้งค่า Export to PDF', 'เลือก Page size เป็น A4 ค่าอื่นตั้งตามตารางด้านล่าง'),
    figure(w10_pdf_page(), 'PDF ที่ได้', 'ชื่อโน้ตเป็นหัวเรื่อง เลขเชิงอรรถในเนื้อหาชี้ไปที่มาท้ายเอกสาร'),
])

# ---------- บท 11 ----------
def win_dots(b=''):
    for i in range(3):
        b += f'<circle cx="{14 + i * 12}" cy="16" r="4" fill="#E6E8EC"/>'
    return b

def w11_where(onedrive, h=162):
    b = frame(W, h) + r(1, 1, W - 2, 30, BG, None, 8) + line(1, 31, W - 1, 31) + win_dots()
    b += t(56, 20, 'MyVault', 12, INK2)
    b += r(10, 40, W - 20, 30, ACC_BG, ACC, 6, 1.4)
    if onedrive:
        segs = [('C:\\Users\\…\\', INK2), ('OneDrive', ACC, 700), ('\\Documents\\MyVault', INK2)]
    else:
        segs = [('C:\\Users\\…\\Documents\\MyVault', ACC, 700)]
    b += rich(20, 60, segs, 12.5)
    y = 98
    for i, name in enumerate(['Daily', 'Market', 'Meetings']):
        if i == 0:
            b += r(8, y - 15, W - 16, 22, FAINT, None, 5)
        b += folder_icon(18, y - 10, MUTE) + t(38, y, name, 12.5, INK2)
        y += 24
    return svg(b, 'ที่อยู่ของ Vault', h=h)

FIGS['w11-where'] = row([
    figure(w11_where(True), 'ที่อยู่มีคำว่า OneDrive', 'Vault ถูกซิงก์อยู่แล้ว บน Mac ให้ดูว่ามีคำว่า iCloud Drive ไหม'),
    figure(w11_where(False), 'ที่อยู่ไม่มีชื่อบริการซิงก์', 'Vault อยู่ในเครื่องนี้เครื่องเดียว ยังไม่ได้ซิงก์'),
])

NAV11 = [('Options', 0), ('General', 1), ('Editor', 1), ('Files and links', 1), ('Appearance', 1),
         ('Hotkeys', 1), ('Core plugins', 1), ('Community plugins', 1)]

def w11_restricted(h=196):
    b = frame(W, h)
    nw = 128
    b += r(1, 1, nw, h - 2, BG, None, 8) + line(nw, 1, nw, h - 1)
    y = 24
    for name, lvl in NAV11:
        if lvl == 0:
            b += t(12, y, name, 10.5, MUTE, 700)
        else:
            on = name == 'Community plugins'
            if on:
                b += r(6, y - 13, nw - 12, 19, FAINT, None, 4)
            b += t(14, y, name, 11.5, INK if on else INK2, 600 if on else 400)
        y += 21
    x = nw + 14
    b += t(x, 30, 'Community plugins', 13.5, INK, 700) + line(x, 40, W - 12, 40, FAINT)
    for i, wd in enumerate([196, 180, 120]):
        b += r(x, 56 + i * 13, wd, 6, FAINT, None, 3)
    b += r(x, 106, 196, 30, ACC, None, 6)
    b += t(x + 98, 125, 'Turn on community plugins', 11.5, WHITE, 700, 'middle')
    return svg(b, 'Restricted mode เปิดอยู่', h=h)

def icon_gear(x, y, c):
    import math
    b = f'<circle cx="{x}" cy="{y}" r="4" fill="none" stroke="{c}" stroke-width="1.5"/>'
    for i in range(8):
        a = i * math.pi / 4
        b += line(x + 4 * math.cos(a), y + 4 * math.sin(a), x + 6.5 * math.cos(a), y + 6.5 * math.sin(a), c, 1.8)
    return b + f'<circle cx="{x}" cy="{y}" r="1.4" fill="{c}"/>'

def icon_plus(x, y, c):
    return (f'<circle cx="{x}" cy="{y}" r="6" fill="none" stroke="{c}" stroke-width="1.4"/>'
            + line(x - 3, y, x + 3, y, c, 1.4) + line(x, y - 3, x, y + 3, c, 1.4))

def icon_trash(x, y, c):
    return (f'<path d="M{x-5} {y-4}h10M{x-2} {y-4}v-2h4v2M{x-4} {y-4}l1 10h6l1-10" fill="none" stroke="{c}" stroke-width="1.4" stroke-linejoin="round"/>')

def w11_installed(h=196):
    b = frame(W, h)
    b += t(16, 30, 'Installed plugins', 13.5, INK, 700) + line(16, 40, W - 16, 40, FAINT)
    rows_ = [('Example plugin', True, False), ('Another plugin', False, True)]
    y = 70
    for name, on, dim in rows_:
        c = MUTE if dim else INK2
        b += t(16, y, name, 12.5, c, 600)
        b += r(16, y + 9, 120, 6, FAINT, None, 3)
        ix = 196
        b += icon_gear(ix, y - 4, GREY) + icon_plus(ix + 26, y - 4, GREY) + icon_trash(ix + 52, y - 4, GREY)
        if on:
            b += r(W - 60, y - 22, 44, 30, ACC_BG, ACC, 6, 1.4)
        b += toggle(W - 51, y + 3, on)
        y += 52
    b += line(16, h - 50, W - 16, h - 50, FAINT)
    b += t(16, h - 26, 'สวิตช์: เปิดหรือปิด', 11.5, ACC, 700) + t(166, h - 26, 'ถังขยะ: ถอนออก', 11.5, MUTE)
    return svg(b, 'Plugin ที่ติดตั้งแล้ว', h=h)

FIGS['w11-plugins'] = row([
    figure(w11_restricted(), 'Restricted mode เปิดอยู่', 'ยังไม่รันโค้ดจากคนนอก กดปุ่มนี้เมื่อจะติดตั้ง'),
    figure(w11_installed(), 'ปิด Plugin ด้วยสวิตช์', 'Plugin ยังอยู่แต่ไม่ทำงาน ถ้าจะถอนออก กดไอคอนถังขยะ'),
])

def chip_file(x, y, w, name, state):
    """state: 'gone' = ถูกลบ (แดง) · 'ok' = ยังอยู่ (ม่วง) · 'dim' = ไฟล์อื่น"""
    if state == 'gone':
        b = r(x, y, w, 24, '#FDECEC', BAD, 5, 1.2, '4 3')
        b += t(x + 10, y + 16, name, 11.5, BAD, 600) + line(x + 8, y + 12, x + 12 + len(name) * 5.2, y + 12, BAD, 1.4)
        return b
    if state == 'ok':
        return r(x, y, w, 24, ACC_BG, ACC, 5, 1.4) + t(x + 10, y + 16, name, 11.5, ACC, 700)
    return r(x, y, w, 24, WHITE, LINE, 5) + t(x + 10, y + 16, name, 11.5, MUTE)

def device(x, y, w, h, title, files, note=None, note_c=BAD):
    b = r(x, y, w, h, BG, LINE, 10) + t(x + w / 2, y + 22, title, 12, INK2, 700, 'middle')
    fy = y + 36
    for name, state in files:
        b += chip_file(x + 8, fy, w - 16, name, state)
        fy += 32
    if note:
        b += t(x + w / 2, fy + 14, note, 11.5, note_c, 700, 'middle')
    return b

def w11_sync(h=190):
    b = frame(W, h)
    b += device(10, 14, 104, h - 28, 'มือถือ', [('ดีลเลอร์ ข', 'gone'), ('DRIVANA', 'dim')], 'ลบผิด')
    b += device(246, 14, 104, h - 28, 'คอมพิวเตอร์', [('ดีลเลอร์ ข', 'gone'), ('DRIVANA', 'dim')], 'หายด้วย')
    b += r(138, 70, 84, 46, WHITE, INK2, 10, 1.3) + t(180, 90, 'บริการ', 11.5, INK2, 700, 'middle') + t(180, 106, 'ซิงก์', 11.5, INK2, 700, 'middle')
    b += cv_edge(116, 93, 136, 93, c=BAD) + cv_edge(224, 93, 244, 93, c=BAD)
    return svg(b, 'Sync', h=h)

def w11_backup(h=190):
    b = frame(W, h)
    b += device(10, 14, 120, h - 28, 'MyVault', [('ดีลเลอร์ ข', 'gone'), ('DRIVANA', 'dim')], 'ลบผิด')
    b += device(230, 14, 120, h - 28, 'ไฟล์สำรอง zip', [('ดีลเลอร์ ข', 'ok'), ('DRIVANA', 'dim')], 'ยังอยู่', ACC)
    b += t(180, 84, 'ก๊อปทางเดียว', 11, ACC, 700, 'middle')
    b += cv_edge(134, 96, 226, 96, on=True)
    return svg(b, 'Backup', h=h)

FIGS['w11-sync'] = row([
    figure(w11_sync(), 'Sync: ลบที่เครื่องหนึ่ง หายทุกเครื่อง', 'บริการซิงก์ทำให้ทุกเครื่องเหมือนกัน รวมถึงการลบผิดด้วย'),
    figure(w11_backup(), 'Backup: ก๊อปสำเนาทางเดียว', 'ลบผิดใน Vault แล้ว ยังเปิดโน้ตเดิมจากไฟล์ zip ได้'),
])

def phone(h, body):
    px, py, pw, ph = 22, 10, 136, h - 20
    b = frame(W, h) + r(px, py, pw, ph, WHITE, INK2, 18, 1.4) + r(px + 50, py + 7, 36, 5, GREY, None, 3)
    return b + body(px, py, pw, ph)

def note_screen(px, py, pw, y0=26, n=5):
    b = t(px + 14, py + y0 + 14, 'ดีลเลอร์ ข', 12.5, INK2, 700)
    for i, wd in enumerate([100, 86, 104, 70, 92][:n]):
        b += r(px + 14, py + y0 + 30 + i * 14, wd, 6, FAINT, None, 3)
    return b

def w11_mobile_nav(h=236):
    def body(px, py, pw, ph):
        b = note_screen(px, py, pw)
        ny = py + ph - 36
        b += line(px + 1, ny, px + pw - 1, ny, LINE)
        cy = ny + 18
        xs = [px + 16 + i * 26 for i in range(5)]
        b += f'<path d="M{xs[0]+3} {cy-5}l-5 5 5 5" fill="none" stroke="{GREY}" stroke-width="1.6"/>'
        b += f'<path d="M{xs[1]-3} {cy-5}l5 5-5 5" fill="none" stroke="{GREY}" stroke-width="1.6"/>'
        b += icon_plus(xs[2], cy, GREY)
        b += r(xs[3] - 6, cy - 6, 12, 12, 'none', GREY, 2, 1.4) + t(xs[3], cy + 4, '2', 9, MUTE, 700, 'middle')
        b += r(xs[4] - 10, cy - 10, 20, 20, ACC_BG, ACC, 5, 1.4)
        for d in (-4, 0, 4):
            b += line(xs[4] - 5, cy + d, xs[4] + 5, cy + d, ACC, 1.6)
        b += line(xs[4] + 12, cy, 186, cy, ACC, 1.2, '3 3')
        b += t(192, cy - 6, 'Open menu', 12.5, ACC, 700) + t(192, cy + 12, 'ปุ่มที่เคยอยู่บน Ribbon', 11.5, INK2)
        return b
    return svg(phone(h, body), 'แถบด้านล่างบนมือถือ', h=h)

def w11_mobile_pull(h=236):
    def body(px, py, pw, ph):
        b = note_screen(px, py, pw, 118, 3)
        cx, cy, cw = px + 8, py + 22, pw - 16
        b += r(cx, cy, cw, 96, ACC_BG, ACC, 8, 1.4)
        b += r(cx + 8, cy + 8, cw - 16, 20, WHITE, ACC_LINE, 5)
        for i, wd in enumerate([88, 72, 96]):
            b += r(cx + 10, cy + 42 + i * 16, wd, 6, ACC_LINE, None, 3)
        b += cv_edge(176, 26, 176, 84, on=True)
        b += t(192, 48, 'Command palette', 12.5, ACC, 700) + t(192, 66, 'ดึงลงจากด้านบน', 11.5, INK2)
        return b
    return svg(phone(h, body), 'ดึงลงเปิด Command palette', h=h)

FIGS['w11-mobile'] = row([
    figure(w11_mobile_nav(), 'ปุ่ม Open menu แทน Ribbon', 'ปุ่มสุดท้ายของแถบด้านล่าง กดแล้วเห็นคำสั่งที่เคยอยู่บน Ribbon'),
    figure(w11_mobile_pull(), 'ดึงลงเพื่อเปิด Command palette', 'แล้วพิมพ์ชื่อคำสั่งได้เหมือนบนคอมพิวเตอร์'),
])

def w11_manage(h=176):
    b = frame(W, h)
    lw = 120
    b += r(1, 1, lw, h - 2, BG, None, 8) + line(lw, 1, lw, h - 1)
    b += r(8, 14, lw - 16, 42, FAINT, None, 6)
    b += t(16, 32, 'MyVault', 12.5, INK2, 700) + t(16, 48, '…\\Documents', 11, MUTE)
    x = lw + 14
    opts = [('Create new vault', 'Create', True), ('Open folder as vault', 'Open', False)]
    y = 36
    for lab, btn, on in opts:
        b += t(x, y, lab, 12, INK if on else INK2, 600 if on else 400)
        b += r(x, y + 10, 130, 6, FAINT, None, 3)
        bw = 58 if btn == 'Create' else 50
        bx = W - 12 - bw
        if on:
            b += r(bx, y - 16, bw, 26, ACC, None, 6) + t(bx + bw / 2, y + 2, btn, 11.5, WHITE, 700, 'middle')
        else:
            b += r(bx, y - 16, bw, 26, WHITE, LINE, 6) + t(bx + bw / 2, y + 2, btn, 11.5, INK2, 600, 'middle')
        y += 56
    return svg(b, 'Manage Vaults', h=h)

def lock_icon(x, y, c):
    return (f'<path d="M{x-4} {y-3}v-3a4 4 0 0 1 8 0v3" fill="none" stroke="{c}" stroke-width="1.6"/>'
            + r(x - 6, y - 3, 12, 10, c, None, 2))

def w11_access(h=176):
    b = frame(W, h)
    b += r(12, 14, 132, 60, BG, LINE, 10) + folder_icon(24, 30, INK2) + t(40, 40, 'MyVault', 12.5, INK2, 700)
    b += t(24, 60, 'สาธารณะ · ภายใน', 11, MUTE)
    b += r(12, 100, 132, 60, ACC_BG, ACC, 10, 1.5) + lock_icon(30, 124, ACC) + t(44, 128, 'งานลับ', 12.5, ACC, 700)
    b += t(24, 148, 'ข้อมูลลับ', 11, ACC)
    b += r(250, 58, 98, 54, WHITE, INK2, 10, 1.3) + t(299, 82, 'Claude', 13, INK, 700, 'middle') + t(299, 99, 'Cowork', 11, MUTE, 400, 'middle')
    b += cv_edge(248, 72, 148, 44, c=GREY)
    b += line(248, 100, 148, 130, ACC, 1.5, '5 4')
    b += f'<circle cx="198" cy="115" r="11" fill="{WHITE}" stroke="{ACC}" stroke-width="1.5"/>'
    b += line(193, 110, 203, 120, ACC, 1.8) + line(203, 110, 193, 120, ACC, 1.8)
    return svg(b, 'Vault งานลับ ไม่เชื่อมกับ AI', h=h)

FIGS['w11-vaults'] = row([
    figure(w11_manage(), 'สร้าง Vault ใหม่', 'Command palette → Open another vault → Create'),
    figure(w11_access(), 'Vault งานลับ ไม่เชื่อมกับ AI', 'Cowork เห็นเฉพาะ MyVault ส่วนงานลับไม่เคยเชื่อม'),
])

# ---------- บท 12 ----------
W12_GROUPS = [('รับเข้า', 14, 48, ['Inbox', 'Clippings']), ('ใช้ทุกวัน', 190, 48, ['Daily', 'Meetings']),
              ('ติดตาม', 14, 172, ['Projects', 'Market']), ('ผลงาน', 190, 172, ['AI', 'Writing'])]

def w12_map(focus, h=252):
    b = canvas_bg(h, 'แผนผัง Vault.canvas')
    gw, gh = 156, 66
    for name, x, y, cards in W12_GROUPS:
        b += cv_group(x, y, gw, gh, name, focus == 'groups')
        for i, c in enumerate(cards):
            b += cv_text(x + 8 + i * 74, y + 19, 66, 28, [c], size=11.5)
    on = focus == 'flow'
    b += cv_edge(92, 116, 92, 170, on=on, label='วันศุกร์')
    b += cv_edge(198, 116, 166, 170, on=on, label='งานต่อ')
    b += cv_edge(268, 116, 268, 170, on=on, label='AI สรุป')
    return svg(b, 'แผนผัง Vault', h=h)

FIGS['w12-map'] = row([
    figure(w12_map('groups'), 'จัดโฟลเดอร์เป็น 4 กลุ่ม', '1 โฟลเดอร์ = การ์ดข้อความ 1 ใบ แล้วใช้ Create group'),
    figure(w12_map('flow'), 'เส้นบอกเส้นทางของโน้ต', 'ป้ายบนเส้นบอกว่าโน้ตย้ายเมื่อไหร่ หรือเกิดจากอะไร'),
])

# ---------- แทรกลงไฟล์ ----------
ROOT = pathlib.Path(__file__).resolve().parent.parent / 'content/courses/obsidian'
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
