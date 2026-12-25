'use client';
// หน้าบทเรียนแบบใหม่: แถบบนติดจอ + 3 ช่วง (เข้าใจ → ลงมือทำ → ตรวจงาน) + ท้ายบท
import Link from 'next/link';
import { memo, useEffect, useRef, useState } from 'react';
import Markdown, { InlineMd } from '@/components/Markdown';
import LessonDone from '@/components/LessonDone';
import SiteMenu from '@/components/SiteMenu';
import { useProgress, setCheck, getPos, setPos } from '@/lib/progress';
import { readTable, splitLabels } from '@/lib/lessonParts';

const Md = memo(Markdown);
const PARTS = [
  ['learn', 'เข้าใจ', 'อ่านให้เห็นภาพก่อน ยังไม่ต้องทำตาม'],
  ['do', 'ลงมือทำ', 'เปิดโปรแกรมไว้ข้างๆ แล้วทำตามทีละขั้น'],
  ['check', 'ตรวจงาน', 'ติ๊กข้อที่ทำได้แล้ว ข้อไหนยังไม่ผ่านให้กลับไปแก้'],
];
const calm = () => matchMedia('(prefers-reduced-motion: reduce)').matches;
const go = (sel) => document.querySelector(sel)?.scrollIntoView({ behavior: calm() ? 'auto' : 'smooth', block: 'start' });
const Icon = ({ d }) => <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="2.2" strokeLinecap="round" strokeLinejoin="round" aria-hidden="true"><path d={d} /></svg>;

// ข้อตรวจงานที่ติ๊กได้ อ่านจากตาราง "เกณฑ์ | ผ่าน | ไม่ผ่าน"
function Criteria({ id, body }) {
  const on = useProgress().checks[id] || [];
  const t = readTable(body);
  if (!t) return <Md content={body} />;
  const n = t.rows.filter((r) => on.includes(r[0])).length;
  return (
    <>
      {t.before && <Md content={t.before} />}
      <p className="ls-count" aria-live="polite">{n === t.rows.length ? 'ผ่านครบทุกข้อแล้ว' : `ผ่านแล้ว ${n} จาก ${t.rows.length} ข้อ`}</p>
      <ul className="ls-checks">
        {t.rows.map((r) => (
          <li key={r[0]}>
            <label>
              <input type="checkbox" checked={on.includes(r[0])} onChange={(e) => setCheck(id, r[0], e.target.checked)} />
              <span className="ls-box"><Icon d="M5 12.5l4.5 4.5L19 7.5" /></span>
              <span className="ls-checks__text">
                <b><InlineMd>{r[0]}</InlineMd></b>
                {r.slice(1).map((c, i) => c && <small key={t.head[i + 1]}>{/ไม่ผ่าน/.test(t.head[i + 1]) ? 'ยังไม่ผ่านถ้า: ' : /ผ่าน/.test(t.head[i + 1]) ? 'ผ่านเมื่อ: ' : `${t.head[i + 1]}: `}<InlineMd>{c}</InlineMd></small>)}
              </span>
            </label>
          </li>
        ))}
      </ul>
      {t.after && <Md content={t.after} />}
    </>
  );
}

// ข้อผิดพลาดที่เจอบ่อย พับไว้ กดเปิดเฉพาะข้อที่เจอ
const Errors = memo(function Errors({ body }) {
  const t = readTable(body);
  if (!t) return <Md content={body} />;
  return (
    <>
      {t.before && <Md content={t.before} />}
      <div className="ls-errors">
        {t.rows.map((r) => (
          <details key={r[0]}>
            <summary><span><InlineMd>{r[0]}</InlineMd></span><Icon d="M6 9l6 6 6-6" /></summary>
            <dl>{r.slice(1).map((c, i) => c && <div key={t.head[i + 1]}><dt>{t.head[i + 1]}</dt><dd><InlineMd>{c}</InlineMd></dd></div>)}</dl>
          </details>
        ))}
      </div>
      {t.after && <Md content={t.after} />}
    </>
  );
});

function Section({ s, id }) {
  return (
    <section id={s.id} className="ls-sec" data-sec={s.title || undefined}>
      {s.title && s.kind !== 'answer' && <h3>{s.title}</h3>}
      {s.kind === 'criteria' ? <Criteria id={id} body={s.body} /> : s.kind === 'errors' ? <Errors body={s.body} /> : s.kind === 'answer'
        ? <details className="ls-more"><summary><span>{s.title}</span><Icon d="M6 9l6 6 6-6" /></summary><div className="ls-more__in"><Md content={s.body} /></div></details> : <Md content={splitLabels(s.body)} />}
    </section>
  );
}

// ปุ่มเดียวบนแถบบน เปิดรายชื่อบททั้งคอร์ส
function LessonList({ id, label, title, phases }) {
  const { done } = useProgress();
  const [open, setOpen] = useState(false);
  const root = useRef(null), btn = useRef(null), panel = useRef(null);
  useEffect(() => {
    if (!open) return undefined;
    const p = panel.current, me = p.querySelector('[aria-current]');
    if (me) p.scrollTop = me.offsetTop - p.clientHeight / 2;
    const out = (e) => { if (!root.current?.contains(e.target)) setOpen(false); };
    const esc = (e) => { if (e.key === 'Escape') { setOpen(false); btn.current?.focus(); } };
    document.addEventListener('pointerdown', out);
    document.addEventListener('focusin', out);
    document.addEventListener('keydown', esc);
    return () => { document.removeEventListener('pointerdown', out); document.removeEventListener('focusin', out); document.removeEventListener('keydown', esc); };
  }, [open]);
  return (
    <div ref={root} className="ls-list">
      <button ref={btn} type="button" className="ls-list__btn" aria-expanded={open} aria-label={`รายชื่อบททั้งคอร์ส ตอนนี้อยู่ ${label}`} onClick={() => setOpen(!open)}>
        <b>{label}</b><span>{title}</span><Icon d="M6 9l6 6 6-6" />
      </button>
      {open && (
        <nav ref={panel} className="ls-list__panel" aria-label="บททั้งคอร์ส">
          {phases.map((p) => (
            <div key={p.id}>
              <p>{p.title}</p>
              {p.weeks.map((w) => (
                <Link key={w.id} href={w.href} aria-current={w.id === id ? 'page' : undefined} onClick={() => setOpen(false)}>
                  <span className={`ls-dot${done[w.id] ? ' is-done' : ''}`}>{done[w.id] && <Icon d="M5 12.5l4.5 4.5L19 7.5" />}</span>
                  <span>{w.title}<small>{w.label}{w.draft ? ' กำลังเขียน' : done[w.id] ? ' เรียนจบแล้ว' : ''}</small></span>
                </Link>
              ))}
            </div>
          ))}
        </nav>
      )}
    </div>
  );
}

export default function LessonView({ slug, id, draft, course, label, title, hours, art, parts, files, phases, prev, next, children }) {
  const root = useRef(null), bar = useRef(null);
  const [active, setActive] = useState('');
  const [resume, setResume] = useState(null);
  const shown = PARTS.filter(([k]) => parts[k].length || (k === 'learn' && children));

  useEffect(() => {
    const el = root.current, b = bar.current;
    const partEls = [...el.querySelectorAll('.ls-part')], secs = [...el.querySelectorAll('[data-sec]')];

    // มีจุดที่อ่านค้างไว้ และหัวข้อนั้นยังอยู่ → เสนอให้ไปต่อ
    const saved = getPos(id), at = secs.findIndex((s) => s.dataset.sec === saved);
    if (at > 0 && !location.hash) setResume({ sel: `#${secs[at].id}`, title: saved });

    let raf = 0, lastY = scrollY, moved = false;
    const update = () => {
      raf = 0;
      const line = innerHeight * 0.4;
      let cur = '';
      partEls.forEach((p) => {
        const r = p.getBoundingClientRect();
        if (r.top <= line) cur = p.dataset.part;
        const f = Math.max(0, Math.min(1, (line - r.top) / r.height));
        b.style.setProperty(`--p-${p.dataset.part}`, f.toFixed(3));
      });
      setActive(cur);
      // มือถือ: เลื่อนลงซ่อนแถวชื่อบท เลื่อนขึ้นแสดงใหม่
      const y = scrollY;
      if (Math.abs(y - lastY) > 6) { b.classList.toggle('is-tight', y > lastY && y > 160); lastY = y; }
      if (moved) {
        let s = null;
        for (const x of secs) if (x.getBoundingClientRect().top <= line) s = x;
        if (s) setPos(id, s.dataset.sec);
        if (y > innerHeight * 1.5) setResume(null);
      }
    };
    const onScroll = () => { moved = true; if (!raf) raf = requestAnimationFrame(update); };
    update();
    window.addEventListener('scroll', onScroll, { passive: true });
    window.addEventListener('resize', onScroll);

    // ชื่อช่วงเลื่อนเข้ามาครั้งเดียวตอนถึงช่วงนั้น
    const io = new IntersectionObserver((es) => es.forEach((e) => {
      if (!e.isIntersecting) return;
      io.unobserve(e.target);
      if (!calm()) [...e.target.children].forEach((c, i) => c.animate([{ transform: 'translateY(28px)', opacity: 0 }, { transform: 'none', opacity: 1 }], { duration: 560, delay: i * 90, easing: 'cubic-bezier(.2,.9,.2,1)', fill: 'backwards' }));
    }), { rootMargin: '0px 0px -12% 0px' });
    el.querySelectorAll('.ls-part__head').forEach((h) => io.observe(h));
    return () => { cancelAnimationFrame(raf); io.disconnect(); window.removeEventListener('scroll', onScroll); window.removeEventListener('resize', onScroll); };
  }, [id]);

  return (
    <div ref={root}>
      <header ref={bar} className="ls-bar">
        <div className="ls-bar__row">
          <Link href={`/courses/${slug}/#phase-${id.split('/')[1]}`} className="ls-back" aria-label={`กลับไปหน้าคอร์ส ${course}`}><Icon d="M15 5l-7 7 7 7" /><span>{course}</span></Link>
          <LessonList id={id} label={label} title={title} phases={phases} />
          <SiteMenu />
        </div>
        <nav className="ls-tabs" aria-label="ช่วงของบท">
          {shown.map(([k, name]) => (
            <a key={k} href={`#part-${k}`} aria-current={active === k ? 'true' : undefined} style={{ '--p': `var(--p-${k}, 0)` }}
              onClick={(e) => { e.preventDefault(); go(`#part-${k}`); }}>{name}</a>
          ))}
        </nav>
      </header>

      <main>
        <header className="ls-head">
          <div className="ls-head__in">
            <div>
              <h1>{title}</h1>
              <p className="ls-head__time">{label} ใช้เวลา {hours} ชม.</p>
              {parts.time && <div className="ls-head__note"><InlineMd>{parts.time}</InlineMd></div>}
            </div>
            {/* eslint-disable-next-line @next/next/no-img-element */}
            {art && <img src={art} alt="" />}
          </div>
          {parts.goal && <div className="ls-head__goal"><h2>จบบทนี้แล้วทำได้</h2><Md content={parts.goal} /></div>}
          {files.length > 0 && (
            <ul className="ls-files">
              {files.map((f) => <li key={f.name}><a href={f.href} {...(f.save ? { download: f.name } : { target: '_blank', rel: 'noopener' })}><b>{f.label}</b><small>{f.name}</small><span>{f.save ? 'ดาวน์โหลด' : 'เปิดดู'}</span></a></li>)}
            </ul>
          )}
        </header>

        {shown.map(([k, name, hint]) => (
          <section key={k} id={`part-${k}`} data-part={k} className={`ls-part ls-part--${k}`} aria-labelledby={`h-${k}`}>
            <div className="ls-col">
              <div className="ls-part__head"><h2 id={`h-${k}`}>{name}</h2><p>{hint}</p></div>
              {parts[k].map((s) => <Section key={s.id} s={s} id={id} />)}
              {k === 'learn' && children}
            </div>
          </section>
        ))}

        <div className="ls-col ls-end">
          {parts.more.length > 0 && (
            <details className="ls-more">
              <summary><span>ดูและอ่านเพิ่ม<small>ข้ามได้ ไม่กระทบบทถัดไป</small></span><Icon d="M6 9l6 6 6-6" /></summary>
              {parts.more.map((s) => <section key={s.id} className="ls-sec"><h3>{s.title}</h3><Md content={s.body} /></section>)}
            </details>
          )}
          {!draft && <LessonDone slug={slug} id={id} label={label} all={phases.flatMap((p) => p.weeks).filter((w) => !w.draft).map((w) => w.id)} next={next} art={art} />}
          <nav className="ls-near" aria-label="บทก่อนหน้าและถัดไป">
            {prev ? <Link href={prev.href}><small>บทก่อนหน้า</small>{prev.title}</Link> : <span />}
            {next && <Link href={next.href}><small>บทถัดไป</small>{next.title}</Link>}
          </nav>
        </div>
      </main>

      {resume && (
        <div className="ls-resume">
          <button type="button" onClick={() => { go(resume.sel); setResume(null); }}><small>อ่านต่อจากเดิม</small>{resume.title}</button>
          <button type="button" aria-label="ปิด" onClick={() => setResume(null)}><Icon d="M6 6l12 12M18 6L6 18" /></button>
        </div>
      )}
    </div>
  );
}
