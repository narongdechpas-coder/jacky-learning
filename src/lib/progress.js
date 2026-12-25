// ความคืบหน้าของผู้เรียน เก็บใน localStorage ของเบราว์เซอร์นั้น (เปลี่ยนเครื่องหรือล้างข้อมูลแล้วหาย)
import { useSyncExternalStore } from 'react';

const KEY = 'jlh-progress-v1';
const EMPTY = { done: {}, last: null };
let cache = null;
const subs = new Set();

function parse(raw) {
  try {
    const v = JSON.parse(raw);
    return v && typeof v.done === 'object' && v.done ? { done: v.done, last: v.last || null } : EMPTY;
  } catch { return EMPTY; }
}
function read() {
  if (!cache) {
    try { cache = parse(localStorage.getItem(KEY)); } catch { cache = EMPTY; }
  }
  return cache;
}
function write(next) {
  cache = next;
  try { localStorage.setItem(KEY, JSON.stringify(next)); } catch { /* โหมดส่วนตัว: ใช้ได้เฉพาะรอบนี้ */ }
  subs.forEach((f) => f());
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
