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
function prepare({ spot = [], overlay = null, frame = false, css = '', step = null, js = '', keepUi = false, cursor = null }) {
  const st = document.createElement('style');
  st.textContent = `*{transition:none!important;animation:none!important}${keepUi ? '' : '#ui,'}#help{display:none!important}
    .spot-on{z-index:50!important;outline:6px solid ${'#E8622C'};outline-offset:10px;border-radius:4px}
    .spot-rel{position:relative}
    #spot-dim{position:absolute;inset:0;background:rgba(245,246,248,.8);z-index:40}
    .ov{position:absolute;z-index:60;pointer-events:none}` + css;
  document.head.appendChild(st);
  document.querySelectorAll('[data-step]').forEach((el) => el.classList.toggle('shown', step === null || +el.dataset.step <= step));
  document.querySelectorAll('.slide').forEach((s) => s.classList.add('hl-on'));
  // ไฟล์ที่ไม่ได้แบ่งเป็นสไลด์ ใช้หน้าที่เปิดอยู่ (.view) หรือทั้งหน้า
  const slide = document.querySelector('.slide.on') || document.querySelector('.slide')
    || document.querySelector('.view:not([hidden])') || document.getElementById('stage') || document.body;
  if (spot.length) {
    const dim = document.createElement('div'); dim.id = 'spot-dim'; slide.appendChild(dim);
    spot.forEach((sel) => slide.querySelectorAll(sel).forEach((el) => {
      if (getComputedStyle(el).position === 'static') el.classList.add('spot-rel');
      el.classList.add('spot-on');
    }));
  }
  const stage = document.getElementById('stage');
  const add = (style) => { if (!stage) return; const d = document.createElement('div'); d.className = 'ov'; d.style.cssText = style; stage.appendChild(d); };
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
  if (js) new Function('slide', 'stage', js)(slide, stage);
  // ลูกศรเมาส์จำลอง (ภาพหน้าจอปกติไม่ติดลูกศรมาด้วย) · touch = วงกลมแทนนิ้วแตะ
  if (cursor) {
    const c = document.createElement('div');
    c.style.cssText = `position:fixed;left:${cursor.x}px;top:${cursor.y}px;z-index:99;pointer-events:none`;
    c.innerHTML = cursor.touch
      ? '<div style="width:56px;height:56px;margin:-28px 0 0 -28px;border-radius:50%;background:rgba(232,98,44,.35);border:4px solid #E8622C"></div>'
      : '<svg width="34" height="48" viewBox="0 0 17 24"><path d="M1 1 L1 19 L5.5 15 L8.5 22 L11.5 20.6 L8.6 14 L14.5 14 Z" fill="#1B1F24" stroke="#fff" stroke-width="1.4" stroke-linejoin="round"/></svg>';
    document.body.appendChild(c);
  }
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
S['w1-ghost-h'] = { montage: [1, 2, 3, 4, 5, 6, 7, 8].map((p) => ({ k: `_ghost-${p}` })), cols: 4 };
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


// ---------- สัปดาห์ 3 ขึ้นไป ----------
// ภาพหน้าเต็มของ deck ใช้ซ้ำได้หลายบท (deck-0 คือปก)
for (let p = 0; p <= 8; p++) one(`deck-${p}`, p);

// สัปดาห์ 3: ปรับกราฟ 6 ขั้น (กดปุ่ม "ขั้นต่อไป" ตามจำนวนครั้ง แล้วถ่ายเฉพาะกรอบสไลด์)
[0, 1, 2, 3, 4, 6].forEach((n) => one(`w3-mk-${n}`, '', { file: 'drivana-chart-makeover.html', viewport: [1312, 900], clicks: ['#next', n], clip: '.holder' }));

// สัปดาห์ 4: ส่วนประกอบของไฟล์ (โค้ดจริงจาก drivana-deck.html)
S['w4-p-style'] = { code: { from: /^  :root\{/, lines: 8 } };
S['w4-p-stage'] = { code: { from: /เวที 1920×1080/, lines: 4 }, code2: { from: /^  function fit\(\)/, lines: 8 } };
S['w4-p-slides'] = { code: { from: /<!-- 1 สิ่งที่ขอ -->/, lines: 11 } };
S['w4-p-script'] = { code: { from: /^  function go\(i\)/, lines: 1 }, code2: { from: /^  document.addEventListener\('keydown'/, lines: 7 } };
// สัปดาห์ 4: deck เดียวกันบนจอ 3 ขนาด (ช่องที่เหลือเป็นแถบมืด)
one('w4-s-laptop', 2, { viewport: [1440, 900] });
one('w4-s-wide', 2, { viewport: [2100, 900] });
one('w4-s-phone', 2, { viewport: [390, 844], scale: 2, pad: true });
// สัปดาห์ 4: ทำ 3 รอบ (ภาพย่อ 9 หน้า · blank = ยังไม่ได้ทำ · dim = ทำไปแล้วรอบก่อน)
const nine = (mode) => [0, 1, 2, 3, 4, 5, 6, 7, 8].map((p) => ({ k: `deck-${p}`, mode: mode(p) }));
S['w4-r-1'] = { montage: nine((p) => (p <= 2 ? '' : 'blank')), cols: 3 };
S['w4-r-2'] = { montage: nine((p) => (p <= 2 ? 'dim' : '')), cols: 3 };
S['w4-r-3'] = { montage: nine(() => 'check'), cols: 3 };

// สัปดาห์ 5: Motion ที่ดี (ถ่ายทีละจังหวะ แล้ววางเรียงกัน)
[1, 2, 3].forEach((n) => one(`_build-${n}`, 8, { step: n }));
S['w5-g-build'] = { montage: [1, 2, 3].map((n) => ({ k: `_build-${n}` })), cols: 3 };
const growAt = (f) => `slide.querySelectorAll('.grow').forEach(function(g){g.style.transform='scaleY(${f})'});`;
one('_grow-0', 2, { step: 0 });
one('_grow-1', 2, { js: growAt(0.5) });
one('_grow-2', 2);
S['w5-g-grow'] = { montage: [0, 1, 2].map((n) => ({ k: `_grow-${n}` })), cols: 3 };
[0, 1].forEach((n) => one(`_keep-${n}`, 5, { step: n, spot: ['.big'] }));
S['w5-g-keep'] = { montage: [0, 1].map((n) => ({ k: `_keep-${n}` })), cols: 2 };
// สัปดาห์ 5: Motion ที่ไม่ควรใช้ (deck จริงที่ใส่ Motion ผิดๆ ลงไปโดยตั้งใจ)
const bounce = [
  'translate(-420px,-150px) rotate(-28deg) scale(.7)',
  'translate(140px,-90px) rotate(12deg) scale(1.25)',
  'none',
];
bounce.forEach((t, n) => one(`_bounce-${n}`, 4, { js: `var e=slide.querySelector('.hb.hl');e.style.transform='${t}';e.style.position='relative';e.style.zIndex=5;` }));
S['w5-b-bounce'] = { montage: [0, 1, 2].map((n) => ({ k: `_bounce-${n}` })), cols: 3 };
const allAt = (f) => `slide.querySelectorAll('.q,.h,.hb,h3,.src,.pg').forEach(function(e,i){e.style.opacity=${f};e.style.transform='translate(${(1 - f) * 120}px,${(1 - f) * 60}px) rotate(${(1 - f) * 6}deg)'});`;
[0.25, 0.6, 1].forEach((f, n) => one(`_all-${n}`, 3, { js: allAt(f) }));
S['w5-b-all'] = { montage: [0, 1, 2].map((n) => ({ k: `_all-${n}` })), cols: 3 };
['0.00', '0.87', '1.98'].forEach((v, n) => one(`_count-${n}`, 5, { step: 0, js: `slide.querySelector('.big').firstChild.textContent='+${v}';` }));
S['w5-b-count'] = { montage: [0, 1, 2].map((n) => ({ k: `_count-${n}` })), cols: 3 };


// สัปดาห์ 6: ภาพจากเครื่องมือสร้างภาพ (ไฟล์ภาพอยู่ที่ scripts/assets/interactive-presentation/)
// วางภาพลงใน deck จริง ตัวหนังสือทุกตัวเป็น HTML ไม่อยู่ในภาพ (ยกเว้นภาพตัวอย่างที่ไม่ดี)
const IMG = (n) => 'file://' + path.join(ROOT, 'scripts/assets/interactive-presentation', `w6-${n}.webp`);
const coverWith = (n, { shade = true, hideText = false } = {}) => `
  var a=slide.querySelector('.cover-art'), i=document.createElement('img');
  i.src='${IMG(n)}'; i.className='cover-art'; i.alt='';
  i.style.cssText='left:0;width:1920px;height:1080px;object-fit:cover'; a.replaceWith(i);
  slide.querySelector('.art-note').textContent='ภาพประกอบสร้างด้วย AI';
  ${shade ? '' : "slide.querySelector('.cover-shade').style.display='none';"}
  ${hideText ? "slide.querySelectorAll('.cover-k,.cover-h,.cover-s,.art-note').forEach(function(e){e.style.display='none'});" : ''}`;
one('w6-u-cover', 0, { js: coverWith('cover') });
one('w6-u-section', 1, { js: `slide.innerHTML='<img alt="" src="${IMG('section')}" style="position:absolute;inset:0;width:1920px;height:1080px;object-fit:cover">'
  + '<div style="position:absolute;inset:0;background:rgba(27,31,36,.62)"></div>'
  + '<p style="position:absolute;left:120px;top:400px;font:600 30px/1.4 var(--body);color:#F3C9B4">ส่วนที่ 2</p>'
  + '<h2 style="position:absolute;left:120px;top:450px;width:1500px;font:700 76px/1.25 var(--head);color:#fff">ทำไมไม่เพิ่มงบ EV<br>ตามที่ฝ่ายขายเสนอ</h2>'
  + '<p class="src" style="color:#D5DAE1">ภาพประกอบสร้างด้วย AI</p>';` });
one('w6-u-concept', 3, { js: `var c=slide.querySelector('.content'); c.className='content';
  c.innerHTML='<div style="position:absolute;left:0;top:20px;width:760px"><p class="t">โซน EV 2 คัน พร้อมจุดชาร์จ 2 จุด อยู่มุมขวาของโชว์รูม</p><p class="t" style="margin-top:24px">รถเดิม 3 คันและห้องรับรองอยู่ที่เดิม</p></div>'
  + '<img alt="" src="${IMG('concept')}" style="position:absolute;left:880px;top:0;width:800px;height:600px;object-fit:contain">';
  slide.querySelector('.q').textContent='โชว์รูม 3 หลังปรับจะหน้าตาแบบไหน';
  slide.querySelector('.h').innerHTML='ปรับแค่มุมเดียวเป็นโซน EV<br>พื้นที่ส่วนอื่นใช้เหมือนเดิม';
  slide.querySelector('.src').textContent='ภาพแนวคิดสร้างด้วย AI ไม่ใช่แบบก่อสร้างจริง';` });
one('w6-u-data', 2, { js: `slide.querySelector('.content').innerHTML='<img alt="" src="${IMG('bad-data')}" style="position:absolute;left:0;top:0;width:1066px;height:600px;object-fit:cover">';` });
one('w6-c-space', 0, { js: coverWith('cover', { shade: false, hideText: true }) + `
  var d=document.createElement('div'); d.style.cssText='position:absolute;left:40px;top:40px;width:800px;height:1000px;box-sizing:border-box;border:6px dashed #E8622C;border-radius:12px;z-index:5'; slide.appendChild(d);` });
one('w6-c-shade', 0, { js: coverWith('section') });
one('w6-c-text', 0, { js: coverWith('bad-text', { shade: false }) });
one('w6-c-busy', 0, { js: coverWith('bad-busy') });

// ---------- Phase 3–4 (ไฟล์ตัวอย่างแบบโต้ตอบ) ----------
const NOFOCUS = ':focus{outline:none!important}';
// ชี้เมาส์ไว้ที่กลางชิ้นแล้วคืนตำแหน่งให้วาดลูกศร
const hoverAt = (sel, dx = 0.5) => async (p) => {
  const b = await p.locator(sel).first().boundingBox();
  const x = b.x + b.width * dx, y = b.y + b.height / 2;
  await p.mouse.move(x - 40, y - 40); await p.mouse.move(x, y, { steps: 4 });
  return { x, y };
};
// สัปดาห์ 7: Tooltip · Drill-down · ทางกลับ
const EXP = 'drivana-explore.html';
one('w7-p-tip', '', { file: EXP, viewport: [1280, 720], scale: 1.25, act: hoverAt('.row.ev', 0.3), css: NOFOCUS });
one('w7-p-drill', 'ev', { file: EXP, css: NOFOCUS });
one('w7-p-back', 'ev', { file: EXP, css: NOFOCUS, spot: ['#back'] });
// สัปดาห์ 7: เมาส์กับมือถือ
// เมาส์: ขยายเฉพาะมุมที่ชี้ ให้เห็นลูกศรกับ Tooltip ชัด
one('w7-i-mouse', '', { file: EXP, viewport: [1280, 720], scale: 2, css: NOFOCUS,
  act: async (p) => { const c = await hoverAt('.row.ev', 0.3)(p); return { ...c, crop: [Math.round(c.x - 400), Math.round(c.y - 220), 560, 315] }; } });
one('w7-i-touch', '', { file: EXP, viewport: [844, 390], scale: 2, touch: true, css: NOFOCUS,
  act: async (p) => { const b = await p.locator('.row.ev').boundingBox(); const x = b.x + b.width * 0.3, y = b.y + b.height / 2; await p.tap('.row.ev', { position: { x: b.width * 0.3, y: b.height / 2 } }); return { x, y, touch: true }; } });

// สัปดาห์ 8: ช่องเลื่อน What-if
const WI = 'drivana-whatif.html';
const slide = (v) => async (p) => { await p.$eval('#move', (e, v) => { e.value = v; e.dispatchEvent(new Event('input', { bubbles: true })); }, v); };
one('w8-s-value', '', { file: WI, spot: ['#move-v'] });
one('w8-s-mark', '', { file: WI, act: slide(3.6), spot: ['#move', '#move-t'] });
one('w8-s-warn', '', { file: WI, act: slide(3.2), spot: ['#move-v', '#warn'] });
// สัปดาห์ 8: อธิบายทีละขั้น (กด "ขั้นถัดไป")
[1, 3, 5].forEach((n) => one(`w8-e-${n}`, 'explain', { file: WI, clicks: ['#nextStep', n], css: NOFOCUS }));

// สัปดาห์ 9: Dashboard (หน้ายาว ถ่ายทั้งหน้า)
const DB = 'drivana-dashboard.html', DBV = [1600, 1169];
one('w9-filter', '', { file: DB, viewport: DBV, spot: ['.filters'] });
one('w9-kpi', '', { file: DB, viewport: DBV, spot: ['.kpis'] });
one('w9-insight', '', { file: DB, viewport: DBV, spot: ['#insight'] });
one('w9-cross', '', { file: DB, viewport: DBV, spot: ['section.card:has(#c-month)', 'section.card:has(#c-show)'], css: NOFOCUS + '#tip{display:none!important}',
  act: async (p) => { await p.click('#c-show .sbar >> nth=2'); const b = await p.locator('#c-show .sbar >> nth=2').boundingBox(); await p.mouse.move(0, 0); return { x: b.x + b.width * 0.4, y: b.y + b.height / 2 }; } });

// Workshop C: โชว์รูม 3
const SR = 'drivana-showroom3.html';
one('wc-preset', 'zone', { file: SR, spot: ['.presets'] });
['zone', 'half', 'full'].forEach((h) => one(`_pb-${h}`, h, { file: SR, spot: ['#pb', '#big'] }));
S['wc-payback'] = { montage: ['zone', 'half', 'full'].map((h) => ({ k: `_pb-${h}` })), cols: 3 };
one('wc-need', 'half', { file: SR, spot: ['#need'] });

// สัปดาห์ 10: จอหลายขนาด
one('w10-s-proj', 2, { viewport: [1024, 768] });
one('w10-s-wide', 2, { viewport: [2100, 900] });
one('w10-s-cut', 2, { viewport: [2100, 900], js: "stage.style.transform='scale(' + (2100 / 1920) + ')';" });
one('w10-s-phone', 2, { viewport: [844, 390], scale: 2 });
// สัปดาห์ 10: สีตัวอักษร และกรอบ Focus (ตัดเฉพาะมุมที่พูดถึง ขยาย 2 เท่า)
const FIN = 'drivana-deck-final.html';
one('w10-a-lo', 2, { scale: 2, crop: [0, 630, 480, 270], js: "slide.querySelectorAll('.src,.pg,.q').forEach(function(e){e.style.color='#C9CED6'});" });
one('w10-a-hi', 2, { scale: 2, crop: [0, 630, 480, 270] });
const focusNext = async (p) => { await p.keyboard.press('Tab'); await p.focus('#next'); };
one('w10-a-noring', 2, { file: FIN, scale: 2, crop: [1180, 760, 420, 140], keepUi: true, act: focusNext, css: '#ui button:focus-visible{outline:none!important}' });
one('w10-a-ring', 2, { file: FIN, scale: 2, crop: [1180, 760, 420, 140], keepUi: true, act: focusNext });

// สัปดาห์ 11: ส่งงาน
one('w11-offline', 0, { file: FIN, offline: true });
S['_pdf'] = { pdf: FIN };
S['w11-pdf'] = { montage: [0, 1, 2, 3, 4, 5, 6, 7, 8, 9].map((i) => ({ k: `_pdf-${i}` })), cols: 4 };
one('w11-present', 'presenter', { file: FIN, viewport: [1600, 900], keepUi: true });
S['w11-source'] = { code: { from: /<!-- 5 ตัวเลขใหญ่/, lines: 4 }, file: FIN, wrap: true, hl: /class="notes"/ };

// ---------- ฟอนต์ ----------
// ไฟล์ตัวอย่างโหลด Prompt (หัวสไลด์) และ Sarabun (เนื้อหา) จาก Google Fonts เอง (กติกาใน CLAUDE.md)
// สคริปต์โหลดซ้ำอีกรอบแล้วรอจนครบ ถ้าฟอนต์ไม่มา จะหยุดแทนที่จะถ่ายภาพเป็นฟอนต์สำรอง
const MONO = 'https://fonts.googleapis.com/css2?family=IBM+Plex+Mono:wght@400&family=Sarabun:wght@400&display=block';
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

async function embeddedFonts() {
  await Promise.all(['700 62px Prompt', '400 30px Sarabun'].map((f) => document.fonts.load(f, 'ขอย้ายงบ 2.4')));
  await document.fonts.ready;
  const miss = ['700 62px Prompt', '400 30px Sarabun'].filter((f) => !document.fonts.check(f, 'ก'));
  if (miss.length) throw new Error('ฟอนต์ที่ฝังไว้ไม่ครบ: ' + miss.join(', '));
}

// ---------- ถ่าย ----------
const isRaw = (n) => n.startsWith('_') || n.startsWith('deck-');
const deps = (k) => (S[k].montage || []).map((c) => (c.k.startsWith('_pdf-') ? '_pdf' : c.k));
(async () => {
  fs.mkdirSync(OUT, { recursive: true });
  const want = process.argv.slice(2);
  const need = new Set();
  for (const k of Object.keys(S)) if (!want.length || want.includes(k)) { need.add(k); deps(k).forEach((d) => need.add(d)); }
  const b = await chromium.launch();
  const raw = {};
  for (const [name, s] of Object.entries(S)) {
    if (s.montage || !need.has(name)) continue;
    if (s.code) { raw[name] = await codeShot(b, s); await save(name, raw[name]); continue; }
    if (s.pdf) { await pdfPages(b, s, raw); continue; }
    const [w, h] = s.opt.viewport || [VW, VH];
    const p = await b.newPage({ viewport: { width: w, height: h }, deviceScaleFactor: s.opt.scale || 1, hasTouch: !!s.opt.touch });
    // offline: ตัดเน็ตทุกอย่างที่ไม่ใช่ไฟล์ในเครื่อง ถ้าไฟล์พึ่งอะไรจากเน็ต ภาพจะเพี้ยนให้เห็น
    if (s.opt.offline) await p.route(/^https?:/, (r) => r.abort());
    await p.goto('file://' + path.join(EX, s.file) + (s.page !== '' ? '#' + s.page : ''));
    // deck-final ฝังฟอนต์ในไฟล์ (และกันโหลดจากเน็ต) จึงรอฟอนต์ที่ฝังไว้ แล้วตรวจว่าครบ
    if (s.opt.offline || s.file === 'drivana-deck-final.html') await p.evaluate(embeddedFonts);
    else await p.evaluate(loadFonts, FONTS);
    if (s.opt.clicks) for (let i = 0; i < s.opt.clicks[1]; i++) await p.click(s.opt.clicks[0]);
    // act: ทำอะไรกับหน้าก่อนถ่าย (ชี้ แตะ กด) คืนค่าตำแหน่งลูกศรจำลองได้
    const cursor = s.opt.act ? await s.opt.act(p) : null;
    const crop = (cursor && cursor.crop) || s.opt.crop;
    await p.waitForTimeout(250);
    await p.evaluate(prepare, { ...s.opt, act: undefined, cursor: cursor || null });
    await p.evaluate(() => Promise.all([...document.images].map((i) => i.decode().catch(() => {}))));
    await p.waitForTimeout(100);
    raw[name] = s.opt.clip ? await p.locator(s.opt.clip).screenshot()
      : await p.screenshot(crop ? { clip: { x: crop[0], y: crop[1], width: crop[2], height: crop[3] } } : {});
    // ภาพแนวตั้ง (มือถือ) วางกลางกรอบ 16:9 ให้สูงเท่าภาพอื่นในแถวเดียวกัน
    if (s.opt.pad) {
      const phone = await sharp(raw[name]).resize({ height: VH - 80 }).toBuffer();
      raw[name] = await sharp({ create: { width: VW, height: VH, channels: 3, background: '#E4E7EC' } })
        .composite([{ input: phone, gravity: 'center' }]).png().toBuffer();
    }
    await p.close();
    if (!name.startsWith('_') && (!want.length || want.includes(name) || !isRaw(name))) await save(name, raw[name]);
  }
  for (const [name, s] of Object.entries(S)) {
    if (s.montage && need.has(name)) await save(name, await montage(s, raw));
  }
  await b.close();
})();

// รวมหลายภาพเป็นแผ่นเดียว (ไม่มีตัวหนังสือในแผ่น คำอธิบายอยู่ในคำบรรยายใต้ภาพ)
async function montage(s, raw) {
  const tw = 640, th = 360, gap = 24, cols = s.cols, rows = Math.ceil(s.montage.length / cols);
  const W = cols * tw + (cols + 1) * gap, H = rows * th + (rows + 1) * gap;
  const svgBuf = (body) => Buffer.from(`<svg xmlns="http://www.w3.org/2000/svg" width="${tw}" height="${th}">${body}</svg>`);
  const parts = [];
  for (const [i, c] of s.montage.entries()) {
    const left = gap + (i % cols) * (tw + gap), top = gap + Math.floor(i / cols) * (th + gap);
    if (c.mode === 'blank') {
      parts.push({ input: svgBuf(`<rect x="3" y="3" width="${tw - 6}" height="${th - 6}" rx="10" fill="#F5F6F8" stroke="#B9C0CA" stroke-width="4" stroke-dasharray="16 12"/>`), left, top });
      continue;
    }
    parts.push({ input: await sharp(raw[c.k]).resize(tw, th).toBuffer(), left, top });
    if (c.mode === 'dim') parts.push({ input: svgBuf(`<rect width="${tw}" height="${th}" fill="#E4E7EC" fill-opacity=".72"/>`), left, top });
    if (c.mode === 'check') parts.push({ input: svgBuf(`<circle cx="${tw - 52}" cy="52" r="34" fill="#1F9D6B"/><path d="M${tw - 70} 52 l12 12 l24 -26" fill="none" stroke="#fff" stroke-width="8" stroke-linecap="round" stroke-linejoin="round"/>`), left, top });
  }
  return sharp({ create: { width: W, height: H, channels: 3, background: '#E4E7EC' } }).composite(parts).png().toBuffer();
}

// โค้ดจริงจาก drivana-deck.html จัดหน้าแบบหน้าต่างโค้ดสีมืด
async function codeShot(b, s) {
  const src = fs.readFileSync(path.join(EX, s.file || DECK), 'utf8').split('\n');
  const cut = (c) => { const i = src.findIndex((l) => c.from.test(l)); if (i < 0) throw new Error('หาโค้ดไม่เจอ: ' + c.from); return src.slice(i, i + c.lines); };
  let lines = cut(s.code);
  if (s.code2) lines = lines.concat(['', '  …', ''], cut(s.code2));
  const esc = (t) => t.replace(/&/g, '&amp;').replace(/</g, '&lt;');
  const body = lines.map((l) => {
    let t = esc(l);
    t = t.replace(/(\/\*.*?\*\/|\/\/.*$|&lt;!--.*?--&gt;)/g, '<i>$1</i>');
    return `<div${s.hl && s.hl.test(l) ? ' class="hl"' : ''}>${t || '&nbsp;'}</div>`;
  }).join('');
  const p = await b.newPage({ viewport: { width: VW, height: VH } });
  await p.setContent(`<html><head><link rel="stylesheet" href="${MONO}"><style>
    body{margin:0;width:${VW}px;height:${VH}px;background:#1E232A;display:flex;align-items:center;justify-content:center}
    pre{margin:0;font:400 34px/1.5 "IBM Plex Mono","Sarabun",monospace;color:#E9ECF0;white-space:pre}
    i{font-style:normal;color:#9AA3AE}
    .hl{background:rgba(232,98,44,.28);box-shadow:-16px 0 0 rgba(232,98,44,.28),16px 0 0 rgba(232,98,44,.28);border-left:0}
    ${s.wrap ? `pre{white-space:pre-wrap;width:${VW - 200}px}` : ''}
  </style></head><body><pre>${body}</pre></body></html>`);
  await p.evaluate(loadFonts, FONTS);
  await p.evaluate(() => document.fonts.load('400 34px "IBM Plex Mono"', 'abc'));
  // ย่อตัวอักษรจนโค้ดทั้งก้อนพอดีหน้า (ไม่เกิน 34 px เพื่อให้อ่านได้ตอนภาพย่อ)
  await p.evaluate(([w, h]) => {
    const pre = document.querySelector('pre');
    let f = 34;
    while (f > 16 && (pre.scrollWidth > w - 128 || pre.scrollHeight > h - 80)) { f -= 1; pre.style.fontSize = f + 'px'; }
  }, [VW, VH]);
  const buf = await p.screenshot();
  await p.close();
  return buf;
}

// ส่งออก PDF: ใช้ CSS ตอนพิมพ์ของไฟล์จริง หน้าละ 1920×1080 แล้วตัดเป็นหน้าวางเรียงกัน
async function pdfPages(b, s, raw) {
  const p = await b.newPage({ viewport: { width: 1920, height: 1080 } });
  await p.goto('file://' + path.join(EX, s.pdf));
  await p.evaluate(embeddedFonts);
  await p.emulateMedia({ media: 'print' });
  await p.waitForTimeout(300);
  const full = await p.screenshot({ fullPage: true });
  const { height } = await sharp(full).metadata();
  const n = Math.round(height / 1080);
  for (let i = 0; i < n; i++) raw[`_pdf-${i}`] = await sharp(full).extract({ left: 0, top: i * 1080, width: 1920, height: 1080 }).png().toBuffer();
  console.log('pdf pages', n, height);
  await p.close();
}

async function save(name, buf) {
  const f = path.join(OUT, name + '.webp');
  await sharp(buf).webp({ quality: 78, effort: 6 }).toFile(f);
  console.log(name, Math.round(fs.statSync(f).size / 1024) + ' KB');
}
