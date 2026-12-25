// แบ่งเนื้อหาบทเรียนเป็นช่วงจากชื่อหัวข้อ โดยไม่แก้ไฟล์ .md
//   learn = เข้าใจ · do = ลงมือทำ · check = ตรวจงาน · more = พับไว้ท้ายบท · time/goal = ย้ายไปหัวบท
// หัวข้อที่ไม่รู้จักจะอยู่ช่วงเดียวกับหัวข้อก่อนหน้า
const RULES = [
  [/เวลาโดยประมาณ/, 'time'],
  [/ทำได้เมื่อจบ/, 'goal'],
  [/^[^\p{L}]*(Workshop|โจทย์|Final Project Options)|Workflow — วิธีคิด/u, 'do'], // ขึ้นต้นด้วยคำเหล่านี้ = งานที่ต้องทำ ถึงชื่อจะมีคำอื่นปน
  [/วิดีโอประกอบ|Further Reading|อยากรู้เพิ่ม|Glossary/, 'more'],
  [/Acceptance Criteria|Common Error|เฉลย|เกณฑ์ให้คะแนน|Summary/, 'check'],
  [/Workshop|Prompt สำเร็จรูป|Image Assets|ต้องเตรียม/, 'do'],
  [/Jacky ขออธิบาย|Quick Win|เนื้อหาหลัก|ทำไมเรื่องนี้สำคัญ/, 'learn'],
];
const AC_LINE = /^\*\*[^*]*Acceptance Criteria[^*]*\*\*\s*$/;

export const plainTitle = (t) => t.replace(/[\p{Extended_Pictographic}\u{FE0F}\u{200D}\u{20E3}]/gu, '').replace(/\*\*|`/g, '').trim();
// กล่องหมายเหตุที่มีหลายป้ายต่อกันในบรรทัดเดียว (🏷️ … ⏱️ … 📋 …) ให้ขึ้นบรรทัดใหม่ทุกป้าย
export const splitLabels = (s) => s.replace(/^> .*$/gm, (l) => l.replace(/ (?=(🏷️|⏱️|📋) )/gu, (m, _, at) => (at > 1 ? '\\\n> ' : m)));
const trimRule = (s) => s.replace(/^(\s*---\s*\n)+/, '').replace(/(\n\s*---\s*)+$/, '').trim();

// ตัดเป็นหัวข้อ ข้ามบรรทัดที่อยู่ในกล่องโค้ด (# ในโค้ดไม่ใช่หัวข้อ)
export function splitSections(md) {
  const out = [{ raw: '', lines: [] }];
  let fence = null;
  for (const line of md.split('\n')) {
    const f = line.match(/^\s*(`{3,}|~{3,})/);
    if (f && !fence) fence = f[1];
    else if (f && line.trim().startsWith(fence) && /^\s*[`~]+\s*$/.test(line)) fence = null;
    const h = !fence && !f && line.match(/^(##|###) (.+)$/);
    if (h) out.push({ raw: h[2].trim(), h2: h[1] === '##', lines: [] });
    else if (!fence && AC_LINE.test(line)) out.push({ raw: 'Acceptance Criteria', lines: [] });
    else out[out.length - 1].lines.push(line);
  }
  return out;
}

export function lessonParts(md) {
  const parts = { time: '', goal: '', learn: [], do: [], check: [], more: [] };
  let cur = 'learn';
  splitSections(md).forEach((s, i) => {
    const body = trimRule(s.lines.join('\n'));
    const weekTitle = s.h2 && /^\p{Extended_Pictographic}*\u{FE0F}?\s*(สัปดาห์ที่|Workshop [A-Z])/u.test(s.raw);
    if (weekTitle || !s.raw) { // ชื่อบทซ้ำกับหัวหน้าเว็บ เก็บเฉพาะเนื้อหาใต้ชื่อ
      if (body) parts.learn.push({ id: `s${i}`, title: '', body });
      return;
    }
    const hit = RULES.find(([re]) => re.test(s.raw))?.[1];
    if (hit === 'time' || hit === 'goal') { parts[hit] += (parts[hit] ? '\n\n' : '') + body; return; }
    if (hit) cur = hit;
    const kind = /Acceptance Criteria/.test(s.raw) ? 'criteria' : /Common Error/.test(s.raw) ? 'errors' : /ก่อนอ่าน|ตัวเลือก [A-Z] —/.test(s.raw) ? 'answer' : undefined;
    parts[cur].push({ id: `s${i}`, title: plainTitle(s.raw), body, kind });
  });
  return parts;
}

// อ่านตารางแรกใน body → { head, rows, before, after } ไม่มีตารางคืน null
export function readTable(body) {
  const L = body.split('\n');
  const i = L.findIndex((l, k) => /^\s*\|/.test(l) && /^\s*\|[\s:|-]+$/.test(L[k + 1] || ''));
  if (i < 0) return null;
  let j = i + 2;
  while (j < L.length && /^\s*\|/.test(L[j])) j += 1;
  const cells = (l) => l.trim().replace(/^\|/, '').replace(/(?<!\\)\|$/, '').split(/(?<!\\)\|/).map((c) => c.trim().replace(/\\\|/g, '|'));
  return { head: cells(L[i]), rows: L.slice(i + 2, j).map(cells), before: trimRule(L.slice(0, i).join('\n')), after: trimRule(L.slice(j).join('\n')) };
}
