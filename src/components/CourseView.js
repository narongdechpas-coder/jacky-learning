'use client';
// หน้าคอร์ส: หัวคอร์สพร้อมวงความคืบหน้า + ทุก Phase ในหน้าเดียว
import Link from 'next/link';
import { useEffect, useRef, useState } from 'react';
import ProgressRing from '@/components/ProgressRing';
import SiteMenu from '@/components/SiteMenu';
import { useProgress } from '@/lib/progress';

const calm = () => matchMedia('(prefers-reduced-motion: reduce)').matches;
const Icon = ({ d }) => <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="2.2" strokeLinecap="round" strokeLinejoin="round" aria-hidden="true"><path d={d} /></svg>;

export default function CourseView({ title, sub, hours, art, phases }) {
  const { done } = useProgress();
  const root = useRef(null);
  const [active, setActive] = useState('');
  const lessons = phases.flatMap((p) => p.weeks).filter((w) => !w.draft);
  const n = lessons.filter((w) => done[w.id]).length;
  const all = n === lessons.length;
  const next = lessons.find((w) => !done[w.id]) || lessons[0];

  useEffect(() => {
    const els = [...root.current.querySelectorAll('.cv-ph')];
    let raf = 0;
    const update = () => {
      raf = 0;
      let cur = '';
      els.forEach((e) => { if (e.getBoundingClientRect().top <= innerHeight * 0.4) cur = e.id; });
      setActive(cur);
    };
    const onScroll = () => { if (!raf) raf = requestAnimationFrame(update); };
    update();
    window.addEventListener('scroll', onScroll, { passive: true });
    return () => { cancelAnimationFrame(raf); window.removeEventListener('scroll', onScroll); };
  }, []);

  const jump = (e, id) => {
    e.preventDefault();
    document.getElementById(id).scrollIntoView({ behavior: calm() ? 'auto' : 'smooth' });
    history.replaceState(history.state, '', `#${id}`);
  };

  return (
    <div ref={root}>
      <header className="ls-bar cv-bar">
        <div className="ls-bar__row">
          <Link href="/courses/" className="ls-back cv-back"><Icon d="M15 5l-7 7 7 7" /><span>คอร์สทั้งหมด</span></Link>
          <SiteMenu />
        </div>
        <nav className="ls-tabs" aria-label="Phase ในคอร์สนี้">
          {phases.map((p) => {
            const ws = p.weeks.filter((w) => !w.draft), k = ws.filter((w) => done[w.id]).length;
            return (
              <a key={p.id} href={`#phase-${p.id}`} aria-current={active === `phase-${p.id}` ? 'true' : undefined} aria-label={`Phase ${p.id} ${p.title} เรียนจบแล้ว ${k} จาก ${ws.length} บท`}
                style={{ '--p': ws.length ? k / ws.length : 0 }} onClick={(e) => jump(e, `phase-${p.id}`)}><span><i>Phase </i>{p.id}</span></a>
            );
          })}
        </nav>
      </header>

      <main>
        <header className="cv-head">
          <div className="cv-head__in">
            <div>
              <h1>{title}</h1>
              <p className="cv-head__sub">{sub}</p>
              {next && <Link href={next.href} className="gx-btn">{n === 0 ? 'เริ่มเรียน ' : all ? 'ทบทวน ' : 'เรียนต่อ '}{next.label}</Link>}
              <p className="cv-head__count" aria-live="polite">{n === 0 ? `${lessons.length} บท ประมาณ ${hours} ชม.` : all ? 'เรียนจบครบทุกบทแล้ว' : `เรียนจบแล้ว ${n} จาก ${lessons.length} บท`}</p>
            </div>
            <ProgressRing ids={lessons.map((w) => w.id)} done={done} here={next?.id} art={art} className="cv-ring" />
          </div>
        </header>

        {phases.map((p) => {
          const ws = p.weeks.filter((w) => !w.draft), k = ws.filter((w) => done[w.id]).length;
          return (
            <section key={p.id} id={`phase-${p.id}`} className="cv-ph" aria-labelledby={`ph-${p.id}`}>
              <div className="cv-ph__head">
                <h2 id={`ph-${p.id}`}>{p.title}</h2>
                <p>Phase {p.id} ประมาณ {p.hours} ชม.</p>
                {k > 0 && <p className="cv-ph__done">{k === ws.length ? 'เรียนจบครบแล้ว' : `เรียนจบแล้ว ${k} จาก ${ws.length} บท`}</p>}
              </div>
              <ol>
                {p.weeks.map((w) => (
                  <li key={w.id}>
                    <Link href={w.href} className={`cv-row${!all && w.id === next?.id ? ' is-next' : ''}`}>
                      <span className="cv-row__pic">
                        {/* eslint-disable-next-line @next/next/no-img-element */}
                        <img className={w.scene ? '' : 'is-art'} src={w.scene || art} alt="" loading="lazy" width="1280" height="720" />
                        {done[w.id] && <span className="cv-row__tick"><Icon d="M5 12.5l4.5 4.5L19 7.5" /></span>}
                      </span>
                      <span className="cv-row__text">
                        <b>{w.title}</b>
                        <small>{w.label}{w.draft ? ' กำลังเขียน' : done[w.id] ? ' เรียนจบแล้ว' : ` ใช้เวลา ${w.hours} ชม.`}</small>
                      </span>
                    </Link>
                  </li>
                ))}
              </ol>
            </section>
          );
        })}
      </main>
    </div>
  );
}
