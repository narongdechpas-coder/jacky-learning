"""สร้างภาพ SVG ประกอบบทเรียนคอร์ส Vibe Coder แล้วแทรกลงไฟล์ Markdown

ในไฟล์ .md ใส่ตัวบอกตำแหน่ง <!-- fig:ชื่อ --> ... <!-- /fig --> สคริปต์จะเขียนทับเนื้อหาระหว่างสองบรรทัดนี้
รันซ้ำได้: python3 scripts/figs_vibe_coder.py

กติกาภาพ (ตาม CLAUDE.md): หนึ่งภาพหนึ่ง Element · สีน้ำเงิน #2F6BFF ชี้ส่วนที่กำลังพูดถึง ที่เหลือเป็นสีเทา
ภาพแถวละ 2–3 ภาพกว้าง 240 หน่วย ภาพแถวละ 1 ภาพกว้าง 360 หน่วย ตัวอักษรเล็กสุด 11 หน่วย
"""
import re, pathlib, html

INK, INK2, MUTE, GREY, LINE, BG, WHITE = '#1B1F24', '#5F6773', '#A3AAB4', '#C9CED6', '#D5D9DF', '#F3F4F6', '#FFFFFF'
ACC, ACC_BG = '#2F6BFF', '#E6EEFF'
GOOD, BAD = '#1F9D6B', '#C81E1E'
MONO = 'ui-monospace, SFMono-Regular, Menlo, Consolas, monospace'


def esc(s):
    return html.escape(str(s), quote=False)


_N = [0]


def svg(body, title, w=240, h=200):
    """หัวลูกศรแยกสีน้ำเงินกับสีเทา ตั้งชื่อไม่ซ้ำกันทุกภาพ เพราะหน้าเดียวมีหลายภาพ"""
    _N[0] += 1
    k = f'vc{_N[0]}'
    mk = '<defs>' + ''.join(
        f'<marker id="{k}{n}" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse">'
        f'<path d="M0 0L10 5L0 10z" fill="{c}"/></marker>' for n, c in (('on', ACC), ('off', GREY))) + '</defs>'
    body = body.replace('url(#Aon)', f'url(#{k}on)').replace('url(#Aoff)', f'url(#{k}off)')
    return (f'<svg viewBox="0 0 {w} {h}" role="img" aria-label="{esc(title)}" xmlns="http://www.w3.org/2000/svg">'
            f'<title>{esc(title)}</title>{mk}{body}</svg>')


def r(x, y, w, h, fill=WHITE, stroke=None, rx=6, sw=1.2, dash=None):
    s = f' stroke="{stroke}" stroke-width="{sw}"' if stroke else ''
    d = f' stroke-dasharray="{dash}"' if dash else ''
    return f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" rx="{rx}" fill="{fill}"{s}{d}/>'


def t(x, y, s, size=12, c=INK, w=400, anchor='middle', mono=False):
    fam = f' font-family="{MONO}"' if mono else ''
    return (f'<text x="{x:.1f}" y="{y:.1f}" font-size="{size}" fill="{c}" font-weight="{w}" '
            f'text-anchor="{anchor}"{fam}>{esc(s)}</text>')


def arrow(x1, y1, x2, y2, on=False, dash=None, sw=None):
    c = ACC if on else GREY
    d = f' stroke-dasharray="{dash}"' if dash else ''
    return (f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="{c}" '
            f'stroke-width="{sw or (2.2 if on else 1.4)}"{d} marker-end="url(#A{'on' if on else 'off'})"/>')


def ln(x1, y1, x2, y2, on=False, sw=None):
    c = ACC if on else GREY
    return f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="{c}" stroke-width="{sw or (2.2 if on else 1.4)}"/>'


def node(x, y, w, h, label, on=False, sub=None, size=12):
    b = r(x, y, w, h, ACC_BG if on else WHITE, ACC if on else GREY, sw=2 if on else 1.2)
    cy = y + h / 2 + (size * 0.36 if not sub else -2)
    b += t(x + w / 2, cy, label, size, ACC if on else INK, 700 if on else 600)
    if sub:
        b += t(x + w / 2, cy + 14, sub, 11, ACC if on else INK2)
    return b


def figure(svgcode, cap, sub):
    return f'<figure class="fig">{svgcode}<figcaption><b>{cap}</b><span>{sub}</span></figcaption></figure>'


def row(figs, n):
    # แถว 3 ภาพมีตัวอักษรในภาพ บนมือถือให้เรียงทีละภาพ (fig-row--m1) ไม่งั้นตัวหนังสือเล็กเกินอ่าน
    m1 = ' fig-row--m1' if n == 3 else ''
    return f'<div class="fig-row fig-row--{n}{m1}">' + ''.join(figs) + '</div>'


FIGS = {}

# ---------- บท 8 API ----------
def w8(focus):
    b = r(0, 0, 240, 200, BG, rx=10)
    b += node(12, 20, 70, 44, 'เรา', sub='Browser')
    b += node(158, 20, 70, 44, 'Server', sub='เก็บข้อมูล')
    b += node(85, 82, 70, 36, 'API', on=True)
    req = focus == 'req'
    b += arrow(82, 48, 92, 82, on=req)
    b += arrow(148, 82, 160, 64, on=req)
    if req:
        b += r(36, 134, 168, 46, WHITE, ACC, sw=1.6)
        b += t(120, 153, 'Request', 11, INK2)
        b += t(120, 170, 'GET /users/1', 12.5, ACC, 700, mono=True)
    else:
        b = r(0, 0, 240, 200, BG, rx=10)
        b += node(12, 20, 70, 44, 'เรา', sub='Browser')
        b += node(158, 20, 70, 44, 'Server', sub='เก็บข้อมูล')
        b += node(85, 82, 70, 36, 'API', on=True)
        b += arrow(170, 64, 150, 86, on=True)
        b += arrow(90, 86, 70, 64, on=True)
        b += r(36, 128, 168, 60, WHITE, ACC, sw=1.6)
        b += t(120, 145, 'Response (JSON)', 11, INK2)
        b += t(120, 162, '{ "id": 1,', 12, ACC, 700, mono=True)
        b += t(120, 178, '"name": "สมชาย" }', 12, ACC, 700, mono=True)
    return svg(b, 'API ' + focus)

FIGS['w8-api'] = row([
    figure(w8('req'), 'Request: เราสั่งผ่าน API', 'บอกว่าขออะไร เช่น ขอ User ID 1 แล้ว API ไปบอก Server'),
    figure(w8('res'), 'Response: API ส่งข้อมูลกลับ', 'Server ตอบเป็น JSON ผ่าน API กลับมาถึงหน้าเว็บของเรา'),
], 2)

# ---------- บท 9 ความสัมพันธ์ข้อมูล ----------
def ent(x, y, label, on=False, w=64, h=30):
    return node(x, y, w, h, label, on=on, size=11.5)

def w9(kind):
    b = r(0, 0, 240, 200, BG, rx=10)
    if kind == 'one':
        b += ent(24, 85, 'User')
        b += ent(152, 85, 'Profile')
        b += ln(88, 100, 152, 100, on=True)
        b += t(98, 92, '1', 12, ACC, 700) + t(142, 92, '1', 12, ACC, 700)
        b += t(120, 150, '1 คน มี 1 โปรไฟล์', 12, INK2)
    elif kind == 'many':
        b += ent(18, 85, 'User')
        for i, y in enumerate((30, 85, 140)):
            b += ent(158, y, 'Post', w=64)
            b += ln(82, 100, 158, y + 15, on=True)
        b += t(92, 92, '1', 12, ACC, 700)
        b += t(146, 190, 'หลาย', 11, ACC, 700)
    else:
        for i, (y, n) in enumerate(((40, 'Student'), (130, 'Student'))):
            b += ent(8, y, n, w=62)
        for i, (y, n) in enumerate(((40, 'Course'), (130, 'Course'))):
            b += ent(170, y, n, w=62)
        b += node(84, 78, 72, 44, 'Student', on=True, sub='Course', size=11)
        for y in (55, 145):
            b += ln(70, y, 84, 100, on=False)
            b += ln(156, 100, 170, y, on=False)
        b += t(120, 145, 'ตารางเชื่อมกลาง', 11, ACC, 700)
    return svg(b, 'ความสัมพันธ์ ' + kind)

FIGS['w9-rel'] = row([
    figure(w9('one'), 'One-to-One', 'เส้นเดียวจับคู่ 1 ต่อ 1 เช่น User กับ Profile'),
    figure(w9('many'), 'One-to-Many', 'User 1 คนแตกเส้นไปหลาย Post ใช้บ่อยที่สุด'),
    figure(w9('mm'), 'Many-to-Many', 'มีตารางกลาง StudentCourse จับคู่ทั้งสองฝั่ง'),
], 3)

# ---------- บท 14 Full Stack ----------
def w14(focus):
    b = r(0, 0, 240, 220, BG, rx=10)
    hi = {'auth': {'b', 'auth'}, 'db': {'db'}, 'api': {'sl', 'ex'}}[focus]
    b += node(10, 14, 92, 38, 'ผู้ใช้', on=False, sub='Browser', size=11.5)
    b += node(10, 92, 92, 38, 'React App', size=11.5)
    b += node(140, 14, 90, 38, 'Auth', on='auth' in hi, sub='Login', size=11.5)
    b += node(140, 80, 90, 38, 'Database', on='db' in hi, sub='เก็บข้อมูล', size=11.5)
    b += node(140, 146, 90, 30, 'Serverless', on='sl' in hi, size=11.5)
    b += node(10, 176, 92, 34, 'External API', on='ex' in hi, size=11.5)
    b += arrow(56, 52, 56, 92)
    b += arrow(102, 104, 140, 38, on=focus == 'auth')
    b += arrow(102, 111, 140, 99, on=focus == 'db')
    b += arrow(102, 120, 140, 158, on=focus == 'api')
    b += arrow(160, 176, 102, 193, on=focus == 'api')
    if focus == 'api':
        b += t(200, 198, 'ซ่อน API Key', 11, ACC, 700)
    return svg(b, 'Full Stack ' + focus, h=220)

FIGS['w14-arch'] = row([
    figure(w14('auth'), 'Login ผ่าน Auth', 'React ส่งอีเมลและรหัสผ่านไป Auth แล้วได้ JWT Token กลับมา'),
    figure(w14('db'), 'ดึงข้อมูลจาก Database', 'ใช้ Token ที่ได้ ขอข้อมูลจาก Firestore หรือ PostgreSQL'),
    figure(w14('api'), 'เรียก External API ผ่าน Serverless', 'Serverless ถือ API Key ไว้ฝั่ง Server ผู้ใช้มองไม่เห็น'),
], 3)

# ---------- บท 18 Webhook ----------
def w18(kind):
    b = r(0, 0, 240, 200, BG, rx=10)
    b += node(14, 20, 72, 40, 'แอปเรา')
    b += node(154, 20, 72, 40, 'Server', sub='ที่มีข้อมูล', size=12)
    b += ln(50, 60, 50, 192) + ln(190, 60, 190, 192)
    if kind == 'poll':
        # ถาม 3 รอบ ได้คำตอบว่ายังไม่มีทุกรอบ ป้ายใส่แค่รอบแรกกับรอบสุดท้ายเพื่อไม่ให้ทับกัน
        for i, y in enumerate((84, 120, 156)):
            b += arrow(50, y, 188, y, on=True)
            b += arrow(190, y + 12, 52, y + 12, dash='3 3')
        b += t(120, 78, 'มีอะไรใหม่ไหม?', 11, ACC, 600)
        b += t(120, 186, 'ยังไม่มี', 11, INK2)
    else:
        b += r(160, 92, 60, 22, WHITE, GREY, rx=11) + t(190, 107, 'มีออเดอร์', 11, INK2)
        b += arrow(190, 128, 52, 128, on=True)
        b += t(120, 122, 'แจ้งทันที', 11.5, ACC, 700)
        b += t(120, 160, 'ไม่ต้องถามซ้ำ', 11, INK2)
    return svg(b, 'Webhook ' + kind)

def w18_flow():
    W, H = 360, 170
    b = r(0, 0, W, H, BG, rx=10)
    b += node(12, 65, 76, 40, 'แอปเรา', sub='มีออเดอร์', size=12)
    b += node(128, 60, 92, 50, 'Webhook URL', on=True, sub='Scenario', size=12)
    for i, (y, s) in enumerate(((16, 'บันทึกลงชีต'), (65, 'แจ้งเตือนแชท'), (114, 'ส่งอีเมล'))):
        b += node(258, y, 90, 40, s, size=11.5)
        b += arrow(220, 85, 258, y + 20)
    b += arrow(88, 85, 128, 85, on=True)
    b += t(108, 78, 'POST', 11, ACC, 700, mono=True)
    return svg(b, 'Webhook flow', w=W, h=H)

FIGS['w18-poll'] = row([
    figure(w18('poll'), 'Polling', 'แอปถาม Server ทุก 1 นาที ส่วนใหญ่ได้คำตอบว่ายังไม่มี'),
    figure(w18('hook'), 'Webhook', 'Server ส่งข้อมูลมาเองครั้งเดียว ตอนที่มีเหตุการณ์ใหม่'),
], 2)
FIGS['w18-flow'] = row([
    figure(w18_flow(), 'Webhook รับแล้วส่งต่อ', 'แอปส่ง POST ไปที่ Webhook URL ครั้งเดียว Scenario ส่งต่อให้ทุกช่องทาง'),
], 1)

# ---------- บท 20 Git Branch ----------
LANES = (('main', 40), ('dev', 100), ('feature', 160))

def w20(step):
    b = r(0, 0, 240, 200, BG, rx=10)
    for name, y in LANES:
        b += t(10, y + 4, name, 11, INK2, 600, 'start', mono=True)
    # main และ dev วิ่งตลอด
    b += ln(70, 40, 230, 40) + ln(70, 100, 230, 100)
    b += ln(82, 40, 94, 100)  # dev แตกจาก main ตอนต้น
    dots = [(80, 40), (100, 100)]
    on1, on2, on3 = step == 1, step == 2, step == 3
    # feature branch: แตกจาก dev ที่ x=110 มี 3 commit แล้ว merge กลับที่ x=196
    b += ln(110, 100, 124, 160, on=on1) + ln(124, 160, 178, 160, on=on1)
    b += arrow(180, 160, 194, 104, on=on2)
    b += arrow(200, 100, 212, 44, on=on3)
    for x in (128, 150, 172):
        b += f'<circle cx="{x}" cy="160" r="6" fill="{ACC if on1 else WHITE}" stroke="{ACC if on1 else GREY}" stroke-width="1.6"/>'
    for x, y in dots + [(196, 100)]:
        c = ACC if (on2 and x == 196) else WHITE
        b += f'<circle cx="{x}" cy="{y}" r="6" fill="{c}" stroke="{ACC if (on2 and x == 196) else GREY}" stroke-width="1.6"/>'
    b += f'<circle cx="214" cy="40" r="6" fill="{ACC if on3 else WHITE}" stroke="{ACC if on3 else GREY}" stroke-width="1.6"/>'
    if on1:
        b += t(150, 186, '3 Commit', 11, ACC, 700)
    if on2:
        b += t(150, 132, 'merge', 11, ACC, 700, mono=True)
    if on3:
        b += t(170, 70, 'merge', 11, ACC, 700, mono=True) + t(214, 24, 'Deploy', 11, ACC, 700)
    return svg(b, 'Git branch ' + str(step))

FIGS['w20-branch'] = row([
    figure(w20(1), 'ขั้น 1–2: แตก Branch แล้ว Commit', 'สร้าง feature/add-cart จาก dev แล้ว Commit บ่อยๆ'),
    figure(w20(2), 'ขั้น 3: Merge เข้า dev', 'Feature เสร็จแล้วรวมกลับเข้า dev'),
    figure(w20(3), 'ขั้น 4: Merge dev เข้า main', 'พร้อม Release ก็รวมเข้า main แล้ว Vercel Deploy เอง'),
], 3)

# ---------- บท 24 Portfolio ----------
SECS = ('hero', 'about', 'projects', 'case', 'contact')

def w24(focus):
    W = 160
    b = r(0, 0, W, 260, BG, rx=10)
    b += r(10, 10, 140, 240, WHITE, LINE, rx=6)
    y = {'hero': 18, 'about': 70, 'projects': 108, 'case': 168, 'contact': 206}
    hgt = {'hero': 46, 'about': 32, 'projects': 54, 'case': 32, 'contact': 38}
    on = lambda k: k == focus
    for k in SECS:
        b += r(16, y[k], 128, hgt[k], ACC_BG if on(k) else BG, ACC if on(k) else None, rx=4, sw=1.8)
    c = lambda k, strong=False: (ACC if on(k) else (GREY if strong else LINE))
    # hero: หัวข้อใหญ่ + 2 ปุ่ม
    b += r(24, 24, 80, 8, c('hero', True), rx=3) + r(24, 37, 60, 5, c('hero'), rx=2)
    b += r(24, 48, 34, 10, c('hero', True), rx=5) + r(62, 48, 34, 10, WHITE, c('hero', True), rx=5)
    # about: รูป + บรรทัด
    b += f'<circle cx="34" cy="86" r="10" fill="{c("about", True)}"/>' + r(50, 78, 80, 5, c('about'), rx=2) + r(50, 88, 60, 5, c('about'), rx=2)
    # projects: การ์ด 3 ใบ
    for i in range(3):
        b += r(22 + i * 41, 114, 36, 42, WHITE, c('projects', True), rx=3) + r(25 + i * 41, 117, 30, 18, c('projects'), rx=2)
    # case study: ปัญหา → ทางแก้ → ผล
    for i in range(3):
        b += r(24 + i * 40, 176, 30, 16, c('case', True), rx=3)
        if i < 2:
            b += ln(55 + i * 40, 184, 63 + i * 40, 184, on=on('case'))
    # contact: ช่องกรอก + ปุ่ม
    b += r(24, 212, 112, 8, WHITE, c('contact', True), rx=2) + r(24, 224, 112, 8, WHITE, c('contact', True), rx=2) + r(100, 234, 36, 6, c('contact', True), rx=3)
    return svg(b, 'Portfolio ' + focus, w=W, h=260)

FIGS['w24-portfolio'] = row([
    figure(w24('hero'), '1. Hero', 'ชื่อ บทบาท และปุ่มดูผลงาน'),
    figure(w24('about'), '2. About', 'เรื่องสั้นๆ กับ Skills'),
    figure(w24('projects'), '3. Projects', 'การ์ดผลงาน เรียงชิ้นที่ดีที่สุดก่อน'),
    figure(w24('case'), '4. Case Study', 'Problem → Solution → Result'),
    figure(w24('contact'), '5. Contact', 'อีเมล ลิงก์ และฟอร์มติดต่อ'),
], 5)

# ---------- แทรกลงไฟล์ ----------
ROOT = pathlib.Path(__file__).resolve().parent.parent / 'content/courses/vibe-coder'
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
