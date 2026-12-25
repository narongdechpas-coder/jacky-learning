'use client';
// หน้าแรก: วงล้อคอร์สแก้ว 3D ลากหมุน กดลูกศร หรือกดชื่อคอร์สได้
import Link from 'next/link';
import { useCallback, useEffect, useRef, useState } from 'react';
import SiteMenu from '@/components/SiteMenu';
import { useProgress } from '@/lib/progress';

// สีพื้น 3 จุดของแต่ละคอร์ส (เรียงตาม order ถ้าคอร์สเกินจะวนสีซ้ำ)
const TINT = [
  ['#cfe0ff', '#e9d8ff', '#d5f3ff'], ['#d2f5ea', '#d3e6ff', '#e4fbd9'], ['#ffe1ec', '#dfe4ff', '#ffeed6'], ['#d6dcff', '#f3d6ff', '#cfeeff'],
  ['#cdeaff', '#d9f6ec', '#e3dcff'], ['#ffe9cf', '#d6ecff', '#d9f7e2'], ['#e0d9ff', '#cde6ff', '#ffdfee'], ['#eed6ff', '#dad9ff', '#ffdcf2'],
];
const mod = (a, n) => ((a % n) + n) % n;
const Arrow = ({ d }) => <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="2.4" strokeLinecap="round" strokeLinejoin="round" aria-hidden="true"><path d={d} /></svg>;

export default function GlassHome({ courses }) {
  const N = courses.length;
  const [cur, setCur] = useState(0);
  const { done, last } = useProgress();
  const hero = useRef(null), ring = useRef(null), title = useRef(null), dock = useRef(null), eng = useRef(null);

  // ---------- เครื่องยนต์ของวงล้อ: สปริง + แรงเหวี่ยง ----------
  useEffect(() => {
    const el = hero.current, obs = [...ring.current.children];
    const calm = matchMedia('(prefers-reduced-motion: reduce)');
    const s = { pos: 0, tgt: 0, vel: 0, drag: null, moved: 0, px: 0, py: 0, tx: 0, ty: 0, raf: 0, prev: 0, seen: true, cur: 0, W: 0, H: 0 };
    eng.current = s;
    const small = () => s.W < 760;
    const measure = () => {
      s.W = el.clientWidth; s.H = el.clientHeight;
      el.style.setProperty('--gx-size', `${small() ? Math.min(s.W * 0.62, s.H * 0.36) : Math.min(s.H * 0.5 - 40, 390)}px`);
    };
    const draw = (now) => {
      // ตอนหยุดนิ่งเห็นเฉพาะคอร์สที่เลือก คอร์สข้างๆ โผล่มาเฉพาะระหว่างหมุน
      const gapX = small() ? s.W * 0.8 : Math.min(s.W * 0.36, 460);
      obs.forEach((o, i) => {
        let d = mod(i - s.pos, N); if (d > N / 2) d -= N;
        const near = Math.max(0, 1 - Math.abs(d)), show = Math.min(1, Math.max(0, near * 1.6 - 0.3));
        o.style.visibility = show ? 'visible' : 'hidden';
        if (!show) return;
        const bob = calm.matches ? 0 : Math.sin(now / 1300) * 5 * near;
        o.style.transform = `translate(${(d * gapX).toFixed(1)}px,${(bob - s.py * 10).toFixed(1)}px) scale(${(0.55 + 0.45 * near).toFixed(3)}) perspective(900px) rotateY(${(s.px * 16 - d * 55).toFixed(1)}deg) rotateX(${(-s.py * 12).toFixed(1)}deg)`;
        o.style.opacity = show.toFixed(2);
      });
    };
    const tick = (now) => {
      s.raf = 0;
      let dt = Math.min(0.05, (now - s.prev) / 1000); s.prev = now;
      if (!s.drag) {
        if (calm.matches) { s.pos = s.tgt; s.vel = 0; } else {
          for (; dt > 0; dt -= 0.008) { const h = Math.min(dt, 0.008); s.vel += ((s.tgt - s.pos) * 95 - s.vel * 15) * h; s.pos += s.vel * h; }
        }
      }
      s.px += (s.tx - s.px) * 0.08; s.py += (s.ty - s.py) * 0.08;
      draw(now);
      const k = mod(Math.round(s.drag ? s.pos : s.tgt), N);
      if (k !== s.cur) { s.cur = k; setCur(k); }
      if ((s.seen && !calm.matches) || s.drag) s.raf = requestAnimationFrame(tick);
    };
    s.wake = () => { if (!s.raf) { s.prev = performance.now(); s.raf = requestAnimationFrame(tick); } };
    // หมุนทางที่ใกล้ที่สุดไปคอร์ส k
    s.to = (k) => { const base = Math.round(s.pos); let d = mod(k - mod(base, N), N); if (d > N / 2) d -= N; s.tgt = base + d; s.wake(); };

    const px = () => (small() ? 220 : 340);
    const down = (e) => {
      s.moved = 0;
      if (e.button || e.target.closest('.gx-info, .gx-dock, .gx-bar, .gx-arrow')) return;
      s.drag = { x: e.clientX, p: s.pos, t: performance.now(), lx: e.clientX, v: 0 }; s.wake();
    };
    const move = (e) => {
      if (e.pointerType === 'mouse') { s.tx = e.clientX / s.W - 0.5; s.ty = e.clientY / s.H - 0.5; }
      const d = s.drag; if (!d) return;
      const n = performance.now();
      s.moved = Math.max(s.moved, Math.abs(e.clientX - d.x));
      d.v = 0.7 * d.v + (0.3 * (e.clientX - d.lx)) / Math.max(1, n - d.t); d.lx = e.clientX; d.t = n;
      s.pos = d.p - (e.clientX - d.x) / px();
    };
    const up = () => {
      if (!s.drag) return;
      const v = performance.now() - s.drag.t > 90 ? 0 : (-s.drag.v * 1000) / px();
      s.drag = null; s.vel = v * 0.6; s.tgt = Math.round(s.pos + Math.max(-2.4, Math.min(2.4, v * 0.22))); s.wake();
    };
    const resize = () => { measure(); s.wake(); };
    const io = new IntersectionObserver(([e]) => { s.seen = e.isIntersecting; if (s.seen) s.wake(); });
    io.observe(el);
    el.addEventListener('pointerdown', down);
    window.addEventListener('pointermove', move);
    window.addEventListener('pointerup', up);
    window.addEventListener('pointercancel', up);
    window.addEventListener('resize', resize);
    measure();

    // เปิดมาเจอคอร์สล่าสุดที่เรียน แล้วหมุนเข้าที่ครั้งเดียว
    let start = 0;
    try { start = Math.max(0, courses.findIndex((c) => c.slug === JSON.parse(localStorage.getItem('jlh-progress-v1'))?.last)); } catch { /* ไม่มีข้อมูลเดิม */ }
    s.tgt = start; s.pos = calm.matches ? start : start - 1.4; s.cur = start; setCur(start);
    ring.current.style.opacity = 1;
    s.wake();
    return () => {
      cancelAnimationFrame(s.raf); s.raf = 1; io.disconnect();
      el.removeEventListener('pointerdown', down);
      window.removeEventListener('pointermove', move);
      window.removeEventListener('pointerup', up);
      window.removeEventListener('pointercancel', up);
      window.removeEventListener('resize', resize);
    };
  }, [N, courses]);

  // ชื่อคอร์สพุ่งเข้าจากทิศที่วงล้อหมุน + เลื่อนแถบชื่อให้เห็นคอร์สปัจจุบัน
  useEffect(() => {
    const v = eng.current?.vel || 0;
    if (!matchMedia('(prefers-reduced-motion: reduce)').matches) {
      title.current?.animate(
        [{ transform: `translateX(${v < 0 ? -48 : 48}px)`, opacity: 0 }, { transform: 'none', opacity: 1 }],
        { duration: 520, easing: 'cubic-bezier(.2,.9,.2,1)' },
      );
    }
    const d = dock.current, b = d?.children[cur];
    if (b) d.scrollTo({ left: b.offsetLeft - (d.clientWidth - b.offsetWidth) / 2, behavior: 'smooth' });
  }, [cur]);

  const step = useCallback((d) => { const s = eng.current; s.tgt = Math.round(s.tgt) + d; s.wake(); }, []);
  const onKey = (e) => { if (e.key === 'ArrowRight') step(1); else if (e.key === 'ArrowLeft') step(-1); };

  const c = courses[cur], tint = TINT[cur % TINT.length];
  const lessons = c.phases.flatMap((p) => p.weeks).filter((w) => !w.draft);
  const n = lessons.filter((w) => done[w.id]).length;
  const next = lessons.find((w) => !done[w.id]) || lessons[0];

  return (
    <>
      <section ref={hero} className="gx-hero" style={{ '--gx-a': tint[0], '--gx-b': tint[1], '--gx-c': tint[2] }} onKeyDown={onKey} aria-label="เลือกคอร์ส">
        <header className="gx-bar">
          <h1>Jacky Learning Hub</h1>
          <SiteMenu />
        </header>
        <div ref={title} className="gx-title" aria-live="polite">
          <p>{c.name}</p>
          <p className="gx-sub">{c.sub}</p>
        </div>
        <div ref={ring} className="gx-ring">
          {courses.map((x, i) => (
            <button key={x.slug} type="button" className="gx-ob" tabIndex={-1} aria-hidden="true" onClick={() => { if (eng.current.moved <= 6) eng.current.to(i); }}>
              {/* eslint-disable-next-line @next/next/no-img-element */}
              {x.art ? <img src={x.art} alt="" draggable="false" /> : <span className="gx-ob__icon">{x.icon}</span>}
            </button>
          ))}
        </div>
        <button type="button" className="gx-arrow gx-arrow--prev" onClick={() => step(-1)} aria-label="คอร์สก่อนหน้า"><Arrow d="M15 5l-7 7 7 7" /></button>
        <button type="button" className="gx-arrow gx-arrow--next" onClick={() => step(1)} aria-label="คอร์สถัดไป"><Arrow d="M9 5l7 7-7 7" /></button>
        <div className="gx-info">
          {next && <Link href={next.href} className="gx-btn">{n === 0 ? 'เริ่มเรียน ' : n === lessons.length ? 'ทบทวน ' : 'เรียนต่อ '}{next.label}</Link>}
          <p>{n === 0 ? `${lessons.length} บท ประมาณ ${c.hours} ชม.` : n === lessons.length ? 'เรียนจบครบทุกบทแล้ว' : `เรียนจบแล้ว ${n} จาก ${lessons.length} บท`}</p>
        </div>
        <nav ref={dock} className="gx-dock" aria-label="คอร์สทั้งหมด">
          {courses.map((x, i) => <button key={x.slug} type="button" aria-current={i === cur ? 'true' : undefined} onClick={() => eng.current.to(i)}>{x.name}</button>)}
        </nav>
      </section>

      <section className="gx-in">
        <div className="gx-in__head">
          <h2>ข้างใน {c.title}</h2>
          <Link href={`/courses/${c.slug}/`}>ดูภาพรวมคอร์ส</Link>
        </div>
        {c.phases.map((p) => (
          <section key={`${c.slug}-${p.id}`} className="gx-ph">
            <h3>{p.title}<small>Phase {p.id}</small></h3>
            <ul>
              {p.weeks.map((w) => (
                <li key={w.id}>
                  <Link href={w.href}>
                    {/* eslint-disable-next-line @next/next/no-img-element */}
                    <img className={w.scene ? '' : 'is-art'} src={w.scene || c.art} alt="" loading="lazy" width="1280" height="720" />
                    <b>{w.title}</b>
                    <small>{w.label}{w.draft ? ' กำลังเขียน' : done[w.id] ? ' เรียนจบแล้ว' : ` ใช้เวลา ${w.hours} ชม.`}</small>
                  </Link>
                </li>
              ))}
            </ul>
          </section>
        ))}
      </section>
    </>
  );
}
