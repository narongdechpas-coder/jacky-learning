'use client';
// ช่องค้นหาบทเรียน: ค้นจากชื่อบท ชื่อหัวข้อในบท ชื่อ Phase และชื่อคอร์ส (ไม่ได้ค้นในเนื้อความ)
// children = สิ่งที่แสดงตอนยังไม่ได้พิมพ์คำค้น
import { useEffect, useState } from 'react';
import Link from 'next/link';

const MAX = 30;
const low = (s) => s.toLowerCase();

// ระบายคำที่ตรงกับคำค้น
function Mark({ text, words }) {
  const esc = words.map((w) => w.replace(/[.*+?^${}()|[\]\\]/g, '\\$&'));
  return text.split(new RegExp(`(${esc.join('|')})`, 'gi')).map((t, i) => (i % 2 ? <mark key={i}>{t}</mark> : t));
}

export default function CourseSearch({ items, keepInUrl, children }) {
  const [q, setQ] = useState('');
  // กดย้อนกลับจากบทเรียนแล้วคำค้นยังอยู่
  useEffect(() => { if (keepInUrl) setQ(new URLSearchParams(location.search).get('q') || ''); }, [keepInUrl]);
  const change = (v) => {
    setQ(v);
    if (keepInUrl) history.replaceState(history.state, '', location.pathname + (v.trim() ? `?q=${encodeURIComponent(v.trim())}` : ''));
  };

  const words = low(q).split(/\s+/).filter(Boolean);
  const has = (s) => words.every((w) => low(s).includes(w));
  // ชื่อบทตรงขึ้นก่อน ตามด้วยหัวข้อในบท แล้วค่อยเป็นชื่อ Phase หรือคอร์ส
  const hits = words.length === 0 ? [] : items.map((it) => {
    if (has(`${it.title} ${it.label}`)) return { it, rank: 0 };
    const head = it.heads.find(has);
    if (head) return { it, rank: 1, head };
    return has(`${it.course} ${it.phase} ${it.label} ${it.title}`) ? { it, rank: 2 } : null;
  }).filter(Boolean).sort((a, b) => a.rank - b.rank);

  return (
    <div className="cf">
      <label className="cf-box">
        <svg viewBox="0 0 24 24" aria-hidden="true"><circle cx="11" cy="11" r="7" fill="none" stroke="currentColor" strokeWidth="2.2" /><path d="m20 20-4-4" stroke="currentColor" strokeWidth="2.2" strokeLinecap="round" /></svg>
        <input type="search" value={q} onChange={(e) => change(e.target.value)} placeholder="เช่น Pivot, Terminal, Deploy" aria-label="ค้นหาบทเรียน" />
      </label>
      {words.length === 0 ? children : (
        <div className="cf-results">
          <p role="status">{hits.length === 0 ? `ไม่พบบทที่มีคำว่า "${q.trim()}" ลองใช้คำที่สั้นลง` : hits.length > MAX ? `พบ ${hits.length} บท แสดง ${MAX} บทแรก` : `พบ ${hits.length} บท`}</p>
          <ul>
            {hits.slice(0, MAX).map(({ it, head }) => (
              <li key={it.href}>
                <Link href={it.href}>
                  {/* eslint-disable-next-line @next/next/no-img-element */}
                  {it.pic && <img src={it.pic} alt="" loading="lazy" width="1280" height="720" />}
                  <span>
                    <b><Mark text={it.title} words={words} /></b>
                    {head && <span className="cf-results__head">มีหัวข้อ <Mark text={head} words={words} /></span>}
                    <small>{it.course} {it.label}</small>
                  </span>
                </Link>
              </li>
            ))}
          </ul>
        </div>
      )}
    </div>
  );
}
