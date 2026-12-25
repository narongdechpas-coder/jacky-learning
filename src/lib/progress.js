// ความคืบหน้าของผู้เรียน เก็บใน localStorage ของเบราว์เซอร์นั้น (เปลี่ยนเครื่องหรือล้างข้อมูลแล้วหาย)
import { useSyncExternalStore } from 'react';

const KEY = 'jlh-progress-v1';
const EMPTY = { done: {}, last: null, checks: {}, pos: {} };
let cache = null;
const subs = new Set();

function parse(raw) {
  try {
    const v = JSON.parse(raw);
    return v && typeof v.done === 'object' && v.done ? { done: v.done, last: v.last || null, checks: v.checks || {}, pos: v.pos || {} } : EMPTY;
  } catch { return EMPTY; }
}
function read() {
  if (!cache) {
    try { cache = parse(localStorage.getItem(KEY)); } catch { cache = EMPTY; }
  }
  return cache;
}
function write(next, quiet) {
  cache = next;
  try { localStorage.setItem(KEY, JSON.stringify(next)); } catch { /* โหมดส่วนตัว: ใช้ได้เฉพาะรอบนี้ */ }
  if (!quiet) subs.forEach((f) => f());
}
function subscribe(f) {
  const onStorage = (e) => { if (e.key === KEY || e.key === null) { cache = null; f(); } };
  subs.add(f);
  window.addEventListener('storage', onStorage);
  return () => { subs.delete(f); window.removeEventListener('storage', onStorage); };
}

export function useProgress() { return useSyncExternalStore(subscribe, read, () => EMPTY); }

export function setDone(id, on) {
  const done = { ...read().done };
  if (on) done[id] = Date.now(); else delete done[id];
  write({ ...read(), done });
}
// จำคอร์สล่าสุดที่เปิดอ่าน เพื่อให้หน้าแรกเปิดมาเจอคอร์สนั้น
export function setLast(slug) { if (read().last !== slug) write({ ...read(), last: slug }); }

// ข้อตรวจงานที่ติ๊กไว้ เก็บเป็นข้อความของข้อ (แก้ลำดับข้อในบทแล้วเครื่องหมายไม่เลื่อน)
export function setCheck(id, item, on) {
  const s = read();
  const set = new Set(s.checks[id] || []);
  if (on) set.add(item); else set.delete(item);
  write({ ...s, checks: { ...s.checks, [id]: [...set] } });
}
// หัวข้อที่อ่านถึงล่าสุด (ไม่แจ้งให้หน้าเว็บวาดใหม่ เพราะบันทึกถี่ระหว่างเลื่อน)
export const getPos = (id) => read().pos[id] || null;
export const setPos = (id, sec) => { const s = read(); if (s.pos[id] !== sec) write({ ...s, pos: { ...s.pos, [id]: sec } }, true); };
