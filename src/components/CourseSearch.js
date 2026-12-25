'use client';
// ช่องค้นหาบทเรียน: ผลลัพธ์เรียงเป็นชั้น คอร์ส → Phase → บท → หัวข้อในบท (ไม่ได้ค้นในเนื้อความ)
// children = สิ่งที่แสดงตอนยังไม่ได้พิมพ์คำค้น
import { useEffect, useState } from 'react';
import Link from 'next/link';

const PER_COURSE = 4;
const low = (s) => s.toLowerCase();

// ระบายคำที่ตรงกับคำค้น
function Mark({ text, words }) {
  const esc = words.map((w) => w.replace(/[.*+?^${}()|[\]\\]/g, '\\$&'));
  return text.split(new RegExp(`(${esc.join('|')})`, 'gi')).map((t, i) => (i % 2 ? <mark key={i}>{t}</mark> : t));
}

// คำค้นหลายคำกระจายอยู่คนละชั้นได้ เช่น "obsidian template" แต่ชั้นที่แสดงต้องมีอย่างน้อย 1 คำ
function find(tree, words) {
  const hit = (own, above = '') => { const o = low(own), all = `${low(above)} ${o}`; return words.every((w) => all.includes(w)) && words.some((w) => o.includes(w)); };
  return tree.map((c) => {
    const phases = c.phases.map((p) => {
      const above = `${c.name} ${p.title}`;
      const lessons = p.lessons.map((l) => {
        const own = hit(`${l.label} ${l.title}`, above);
        const heads = l.heads.filter(([, t]) => hit(t, `${above} ${l.label} ${l.title}`));
        return own || heads.length ? { ...l, heads, rank: own ? 0 : 1 } : null;
      }).filter(Boolean);
      const named = hit(`Phase ${p.id} ${p.title}`, c.name);
      return named || lessons.length ? { ...p, lessons, named, total: p.lessons.length } : null;
    }).filter(Boolean);
    const named = hit(c.name);
    const all = phases.flatMap((p) => p.lessons);
    if (!named && !phases.length) return null;
    return { ...c, phases, all, named, total: c.phases.reduce((s, p) => s + p.lessons.length, 0), rank: named ? 0 : Math.min(2, ...all.map((l) => l.rank)) };
  }).filter(Boolean).sort((a, b) => a.rank - b.rank || b.all.length - a.all.length);
}

function Course({ c, words }) {
  const [open, setOpen] = useState(false);
  const show = new Set(open ? c.all : [...c.all].sort((a, b) => a.rank - b.rank).slice(0, PER_COURSE));
  const rest = c.all.length - show.size;
  return (
    <section className="cf-g">
      <h2>
        <Link href={c.href}>
          {/* eslint-disable-next-line @next/next/no-img-element */}
          {c.art && <img src={c.art} alt="" />}
          <span><Mark text={c.name} words={words} />{c.named && <small>ดูทั้งคอร์ส {c.total} บท</small>}</span>
        </Link>
      </h2>
      {c.phases.filter((p) => p.named || p.lessons.some((l) => show.has(l))).map((p) => (
        <div key={p.id} className="cf-p">
          <h3><Link href={`${c.href}#phase-${p.id}`}><span>Phase {p.id}</span> <Mark text={p.title} words={words} />{p.lessons.length === 0 && <small>ดูทั้ง Phase {p.total} บท</small>}</Link></h3>
          <ul>
            {p.lessons.filter((l) => show.has(l)).map((l) => (
              <li key={l.href}>
                <Link href={l.href} className="cf-l">
                  {/* eslint-disable-next-line @next/next/no-img-element */}
                  <img className={l.pic ? '' : 'is-art'} src={l.pic || c.art} alt="" loading="lazy" width="1280" height="720" />
                  <span><small><Mark text={l.label} words={words} /></small><b><Mark text={l.title} words={words} /></b></span>
                </Link>
                {l.heads.length > 0 && (
                  <ul className="cf-h" aria-label="หัวข้อในบทที่ตรงกับคำค้น">
                    {l.heads.map(([id, t], i) => <li key={i}><Link href={`${l.href}#${id}`}><Mark text={t} words={words} /></Link></li>)}
                  </ul>
                )}
              </li>
            ))}
          </ul>
        </div>
      ))}
      {rest > 0 && <button type="button" className="cf-more" onClick={() => setOpen(true)}>ดูอีก {rest} บทในคอร์สนี้</button>}
    </section>
  );
}

export default function CourseSearch({ tree, keepInUrl, children }) {
  const [q, setQ] = useState('');
  // กดย้อนกลับจากบทเรียนแล้วคำค้นยังอยู่
  useEffect(() => { if (keepInUrl) setQ(new URLSearchParams(location.search).get('q') || ''); }, [keepInUrl]);
  const change = (v) => {
    setQ(v);
    if (keepInUrl) history.replaceState(history.state, '', location.pathname + (v.trim() ? `?q=${encodeURIComponent(v.trim())}` : ''));
  };
  const words = low(q).split(/\s+/).filter(Boolean);
  const groups = words.length ? find(tree, words) : [];
  const n = groups.reduce((s, c) => s + c.all.length, 0);

  return (
    <div className="cf">
      <label className="cf-box">
        <svg viewBox="0 0 24 24" aria-hidden="true"><circle cx="11" cy="11" r="7" fill="none" stroke="currentColor" strokeWidth="2.2" /><path d="m20 20-4-4" stroke="currentColor" strokeWidth="2.2" strokeLinecap="round" /></svg>
        <input type="search" value={q} onChange={(e) => change(e.target.value)} placeholder="เช่น Pivot, Terminal, Deploy" aria-label="ค้นหาบทเรียน" />
      </label>
      {words.length === 0 ? children : (
        <div className="cf-results">
          <p role="status">{!groups.length ? `ไม่พบบทที่มีคำว่า "${q.trim()}" ลองใช้คำที่สั้นลง` : n ? `พบ ${n} บท ใน ${groups.filter((c) => c.all.length).length} คอร์ส` : 'ตรงกับชื่อคอร์สหรือ Phase ต่อไปนี้'}</p>
          {groups.map((c) => <Course key={`${c.href}${words.join(' ')}`} c={c} words={words} />)}
        </div>
      )}
    </div>
  );
}
