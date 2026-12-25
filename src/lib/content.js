// อ่านเนื้อหาคอร์สและ E-Book จากโฟลเดอร์ content/ (ทำงานตอน build เท่านั้น)
import fs from 'fs';
import path from 'path';
import matter from 'gray-matter';

const CONTENT = path.join(process.cwd(), 'content');
const COURSES_DIR = path.join(CONTENT, 'courses');

// ---------- ป้ายเรียกสัปดาห์ (ใช้ทั้งเว็บให้ตรงกัน) ----------
export function weekLabel(w) {
  if (w.isWorkshop) return `Workshop ${w.workshopLetter}`;
  return `สัปดาห์ ${w.weekLabel || w.id}`;
}
// จำนวนสัปดาห์ที่หน้านี้ครอบคลุม (เช่น 21–22 = 2)
function weekSpan(w) {
  if (!w.weekLabel) return 1;
  const m = String(w.weekLabel).match(/(\d+)\D+(\d+)/);
  return m ? Number(m[2]) - Number(m[1]) + 1 : 1;
}

function readWeek(slug, phaseId, weekId) {
  const file = path.join(COURSES_DIR, slug, `phase-${phaseId}`, `week-${weekId}.md`);
  const { data, content } = matter(fs.readFileSync(file, 'utf8'));
  // ภาพฉากประจำบท (Low Poly) ใช้เป็นภาพย่อของบทในหน้าแรก
  const scene = content.match(/class="scene-fig"><img src="([^"]+)"/)?.[1] || null;
  return { id: weekId, ...data, scene, content };
}

export function getCourse(slug) {
  const file = path.join(COURSES_DIR, slug, 'course.json');
  if (!fs.existsSync(file)) return null;
  const course = JSON.parse(fs.readFileSync(file, 'utf8'));
  course.phases = course.phases.map((p) => {
    const weeks = p.weeks.map((w) => {
      const { content, ...rest } = readWeek(slug, p.id, w.id);
      return rest;
    });
    const hours = weeks.reduce((s, w) => s + (w.hours || 0), 0);
    return { ...p, weeks, hours };
  });
  // นับเฉพาะบทที่เขียนเสร็จแล้ว บทที่มี draft: true (กำลังเขียน) แยกไว้ใน drafts
  const all = course.phases.flatMap((p) => p.weeks);
  const done = all.filter((w) => !w.draft);
  course.stats = {
    phases: course.phases.length,
    weeks: done.filter((w) => !w.isWorkshop).reduce((s, w) => s + weekSpan(w), 0),
    workshops: done.filter((w) => w.isWorkshop).length,
    hours: done.reduce((s, w) => s + (w.hours || 0), 0),
    drafts: all.filter((w) => w.draft && !w.isWorkshop).reduce((s, w) => s + weekSpan(w), 0),
    draftWorkshops: all.filter((w) => w.draft && w.isWorkshop).length,
  };
  return course;
}

// ป้ายสรุปคอร์ส เช่น "4 Phase · 3 สัปดาห์ + 1 Workshop · กำลังเขียนอีก 9 สัปดาห์ + 3 Workshop"
export function courseTagline({ phases, weeks, workshops, drafts, draftWorkshops }) {
  const plus = (n) => (n ? ` + ${n} Workshop` : '');
  const pending = drafts || draftWorkshops
    ? ` · กำลังเขียนอีก ${[drafts && `${drafts} สัปดาห์`, draftWorkshops && `${draftWorkshops} Workshop`].filter(Boolean).join(' + ')}`
    : '';
  return `${phases} Phase · ${weeks} สัปดาห์${plus(workshops)}${pending}`;
}

// จำนวนบทใน Phase เช่น "3 สัปดาห์ + 1 Workshop" หรือ "3 Workshop"
export function phaseCount(p) {
  const workshops = p.weeks.filter((w) => w.isWorkshop).length;
  const weeks = p.weeks.length - workshops;
  return [weeks && `${weeks} สัปดาห์`, workshops && `${workshops} Workshop`].filter(Boolean).join(' + ');
}

export function getAllCourses() {
  return fs.readdirSync(COURSES_DIR)
    .filter((d) => fs.existsSync(path.join(COURSES_DIR, d, 'course.json')))
    .map(getCourse)
    .sort((a, b) => a.order - b.order);
}

export function getPhase(course, phaseId) {
  return course.phases.find((p) => String(p.id) === String(phaseId)) || null;
}

// รายการสัปดาห์ทั้งคอร์สเรียงต่อกัน ใช้ทำปุ่มก่อนหน้า/ถัดไป
export function getFlatWeeks(course) {
  return course.phases.flatMap((p) => p.weeks.map((w) => ({ ...w, phaseId: p.id })));
}

export function getWeek(slug, phaseId, weekId) {
  return readWeek(slug, phaseId, weekId);
}

export function getEbooks() {
  const file = path.join(CONTENT, 'ebooks.json');
  if (!fs.existsSync(file)) return [];
  return JSON.parse(fs.readFileSync(file, 'utf8'));
}

// รหัสของบทที่ใช้จำความคืบหน้า (ห้ามเปลี่ยนรูปแบบ ไม่งั้นความคืบหน้าเดิมของผู้เรียนหาย)
export const lessonKey = (slug, phase, week) => `${slug}/${phase}/${week}`;

export const fmtHours = (h) => (Number.isInteger(h) ? String(h) : h.toFixed(1));
