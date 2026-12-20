// ถ่ายภาพหน้าจอจริงจากไฟล์ตัวอย่าง DRIVANA ใช้ประกอบบทเรียนคอร์ส Interactive Presentation
//
// สคริปต์เปิดไฟล์ตัวอย่างตรงจากโฟลเดอร์ public ไม่ต้องเปิดเว็บเซิร์ฟเวอร์
// รัน: NODE_PATH=$(npm root -g) node scripts/shots_interactive_presentation.js [ชื่อภาพ ...]
// ต้องมี playwright และ sharp (ติดตั้งแบบ global หรือในโปรเจกต์ก็ได้)
// ผลลัพธ์: public/courses/interactive-presentation/shots/<ชื่อ>.webp
// แก้ไฟล์ตัวอย่างเมื่อไหร่ ให้รันใหม่ ภาพจะตรงกับไฟล์เสมอ
const path = require('path');
const fs = require('fs');
const { chromium } = require('playwright');
const sharp = require('sharp');

const ROOT = path.resolve(__dirname, '..');
const EX = path.join(ROOT, 'public/courses/interactive-presentation/examples');
const OUT = path.join(ROOT, 'public/courses/interactive-presentation/shots');
const VW = 1600, VH = 900;                 // ขนาดภาพ 16:9 (เวที 1920×1080 ย่อ 0.833 เท่า)
const ACC = '#E8622C';

// ---------- สิ่งที่ใส่ลงไปในหน้าก่อนถ่าย ----------
// show: โชว์ทุกชิ้นที่ปกติต้องกดก่อนถึงโผล่ · spot: ทำให้ส่วนอื่นจาง แล้วตีกรอบส่วนที่พูดถึง
// overlay: วาดเส้นช่วยดูบนเวที (safe = ขอบปลอดภัย, cols = Grid 12 คอลัมน์, area = พื้นที่เนื้อหา)
function prepare({ spot = [], overlay = null, frame = false, css = '' }) {
  const st = document.createElement('style');
  st.textContent = `*{transition:none!important;animation:none!important}#ui,#help{display:none!important}
    .spot-on{z-index:50!important;outline:6px solid ${'#E8622C'};outline-offset:10px;border-radius:4px}
    .spot-rel{position:relative}
    #spot-dim{position:absolute;inset:0;background:rgba(245,246,248,.8);z-index:40}
    .ov{position:absolute;z-index:60;pointer-events:none}` + css;
  document.head.appendChild(st);
  document.querySelectorAll('[data-step]').forEach((el) => el.classList.add('shown'));
  document.querySelectorAll('.slide').forEach((s) => s.classList.add('hl-on'));
  const slide = document.querySelector('.slide.on') || document.querySelector('.slide');
  if (spot.length) {
    const dim = document.createElement('div'); dim.id = 'spot-dim'; slide.appendChild(dim);
    spot.forEach((sel) => slide.querySelectorAll(sel).forEach((el) => {
      if (getComputedStyle(el).position === 'static') el.classList.add('spot-rel');
      el.classList.add('spot-on');
    }));
  }
  const stage = document.getElementById('stage');
  const add = (style) => { const d = document.createElement('div'); d.className = 'ov'; d.style.cssText = style; stage.appendChild(d); };
  const dash = `border:4px dashed ${'#E8622C'}`;
  if (overlay === 'safe') {
    add('left:0;top:0;width:1920px;height:96px;background:rgba(232,98,44,.14)');
    add('left:0;bottom:0;width:1920px;height:96px;background:rgba(232,98,44,.14)');
    add('left:0;top:96px;width:120px;height:888px;background:rgba(232,98,44,.14)');
    add('right:0;top:96px;width:120px;height:888px;background:rgba(232,98,44,.14)');
    add(`left:120px;top:96px;width:1680px;height:888px;${dash}`);
  }
  if (overlay === 'cols') {
    const col = (1680 - 11 * 32) / 12;
    for (let i = 0; i < 12; i++) add(`left:${120 + i * (col + 32)}px;top:0;width:${col}px;height:1080px;background:rgba(66,133,244,.16)`);
  }
  if (overlay === 'area') add(`left:120px;top:96px;width:1680px;height:888px;background:rgba(232,98,44,.10);${dash}`);
  if (frame) add(`left:0;top:0;width:1920px;height:1080px;box-sizing:border-box;border:12px solid ${'#E8622C'}`);
}

// ---------- รายการภาพ ----------
// file + page (เลขหน้าใน hash) หรือ montage (รวมหลายภาพเป็นแผ่นเดียว)
const DECK = 'drivana-deck.html';
const S = {};
const one = (name, page, opt = {}) => { S[name] = { file: opt.file || DECK, page, opt }; };

// สัปดาห์ 1: ส่วนประกอบของหน้า (หน้า 2 กราฟ + ข้อสรุป)
one('w1-q', 2, { spot: ['.q'] });
one('w1-h', 2, { spot: ['.h'] });
one('w1-e', 2, { spot: ['.content'] });
one('w1-s', 2, { spot: ['.src'] });
// สัปดาห์ 1: อ่านแนวนอน (หัวสไลด์ 8 หน้า) และอ่านแนวตั้ง (หัวสไลด์ → หลักฐาน)
for (let p = 1; p <= 8; p++) one(`_ghost-${p}`, p, { spot: ['.h'] });
S['w1-ghost-h'] = { montage: [1, 2, 3, 4, 5, 6, 7, 8].map((p) => `_ghost-${p}`), cols: 4 };
one('w1-ghost-v', 4, { spot: ['.h', '.content'] });

// สัปดาห์ 2: Grid (หน้า 3)
one('w2-safe', 3, { overlay: 'safe' });
one('w2-cols', 3, { overlay: 'cols' });
one('w2-area', 3, { overlay: 'area' });
// สัปดาห์ 2: Layout 5 แบบ
one('w2-l-ask', 1);
one('w2-l-big', 5);
one('w2-l-chart', 2);
one('w2-l-two', 3);
one('w2-l-steps', 8);
// สัปดาห์ 2: ขนาดตัวอักษร (หน้า 5 ตัวเลขใหญ่)
one('w2-t-q', 5, { spot: ['.q'] });
one('w2-t-h', 5, { spot: ['.h'] });
one('w2-t-n', 5, { spot: ['.big'] });
one('w2-t-b', 5, { spot: ['.bigdesc', '.mini'] });
one('w2-t-s', 5, { spot: ['.src'] });
// สัปดาห์ 2: สี 6 บทบาท
one('w2-c-bg', 4, { frame: true });
one('w2-c-ink', 4, { spot: ['.h', '.side .t'] });
one('w2-c-ink2', 4, { spot: ['.q', '.lbl', '.src', '.pg'] });
one('w2-c-data', 4, { spot: ['.hb:not(.hl) .track'] });
one('w2-c-acc', 4, { spot: ['.hb.hl', '.side .acc'] });
one('w2-c-gb', 7, { spot: ['.box.go', '.box.stop'] });
// สัปดาห์ 2: หน้า 3 ทั้งหน้าบน Grid
one('w2-wire-p3', 3, { overlay: 'cols' });

// ---------- ฟอนต์ ----------
// ไฟล์ตัวอย่างเรียกฟอนต์ Prompt (หัวสไลด์) และ Sarabun (เนื้อหา) ที่ติดตั้งในเครื่อง
// เครื่องที่ถ่ายภาพอาจไม่มี จึงโหลดจาก Google Fonts ก่อนถ่าย ไม่งั้นภาพจะเป็นฟอนต์สำรอง ไม่ตรงกับที่ผู้เรียนเห็น
const FONTS = 'https://fonts.googleapis.com/css2?family=Prompt:wght@600;700&family=Sarabun:wght@400;600;700&display=block';
async function loadFonts(href) {
  const l = document.createElement('link'); l.rel = 'stylesheet'; l.href = href;
  await new Promise((ok, bad) => { l.onload = ok; l.onerror = () => bad(new Error('โหลดฟอนต์ไม่ได้')); document.head.appendChild(l); });
  await Promise.all(['700 62px Prompt', '600 32px Prompt', '400 30px Sarabun', '600 30px Sarabun', '700 30px Sarabun']
    .map((f) => document.fonts.load(f, 'ขอย้ายงบ 2.4')));
  await document.fonts.ready;
  const miss = ['700 62px Prompt', '400 30px Sarabun'].filter((f) => !document.fonts.check(f, 'ก'));
  if (miss.length) throw new Error('ฟอนต์ไม่ครบ: ' + miss.join(', '));
}

// ---------- ถ่าย ----------
(async () => {
  fs.mkdirSync(OUT, { recursive: true });
  const want = process.argv.slice(2);
  const pick = (n) => !want.length || want.includes(n) || (n.startsWith('_') && Object.entries(S).some(([k, v]) => v.montage && v.montage.includes(n) && (!want.length || want.includes(k))));
  const b = await chromium.launch();
  const p = await b.newPage({ viewport: { width: VW, height: VH } });
  const raw = {};
  for (const [name, s] of Object.entries(S)) {
    if (s.montage || !pick(name)) continue;
    await p.goto('file://' + path.join(EX, s.file) + '?shot=' + name + '#' + s.page);
    await p.evaluate(loadFonts, FONTS);
    await p.waitForTimeout(150);
    await p.evaluate(prepare, s.opt);
    await p.waitForTimeout(100);
    raw[name] = await p.screenshot();
    if (!name.startsWith('_')) await save(name, raw[name]);
  }
  for (const [name, s] of Object.entries(S)) {
    if (!s.montage || !pick(name)) continue;
    const tw = 640, th = 360, gap = 24, cols = s.cols, rows = Math.ceil(s.montage.length / cols);
    const W = cols * tw + (cols + 1) * gap, H = rows * th + (rows + 1) * gap;
    const parts = await Promise.all(s.montage.map(async (k, i) => ({
      input: await sharp(raw[k]).resize(tw, th).toBuffer(),
      left: gap + (i % cols) * (tw + gap), top: gap + Math.floor(i / cols) * (th + gap),
    })));
    const img = await sharp({ create: { width: W, height: H, channels: 3, background: '#E4E7EC' } }).composite(parts).png().toBuffer();
    await save(name, img);
  }
  await b.close();
})();

async function save(name, buf) {
  const f = path.join(OUT, name + '.webp');
  await sharp(buf).webp({ quality: 78, effort: 6 }).toFile(f);
  console.log(name, Math.round(fs.statSync(f).size / 1024) + ' KB');
}
