'use client';
// ท้ายบทเรียน: กดว่าเรียนจบ แล้ววงแก้วรอบภาพคอร์สเติมขึ้นหนึ่งช่อง (1 ช่อง = 1 บท)
import Link from 'next/link';
import { useEffect, useRef } from 'react';
import { useProgress, setDone, setLast } from '@/lib/progress';

const R = 92, C = 2 * Math.PI * R;

export default function LessonDone({ slug, id, label, all, next, art }) {
  const { done } = useProgress();
  const isDone = Boolean(done[id]);
  const count = all.filter((k) => done[k]).length;
  const complete = count === all.length;
  const artRef = useRef(null);
  const seg = C / all.length;
  const gap = Math.min(5, seg * 0.25);

  useEffect(() => { setLast(slug); }, [slug]);

  const finish = () => {
    setDone(id, true);
    if (!matchMedia('(prefers-reduced-motion: reduce)').matches) {
      artRef.current?.animate(
        [{ transform: 'none' }, { transform: 'translateY(-16px) rotateY(180deg) scale(1.08)', offset: 0.45 }, { transform: 'rotateY(360deg)' }],
        { duration: 1000, easing: 'cubic-bezier(.3,.8,.3,1)' },
      );
    }
  };

  return (
    <section className="ldone" aria-label="ความคืบหน้าของคอร์ส">
      <div className="ldone__ring">
        <svg viewBox="0 0 200 200" aria-hidden="true">
          {all.map((k, i) => (
            <circle key={k} cx="100" cy="100" r={R} className={done[k] ? 'is-done' : k === id ? 'is-here' : ''}
              strokeDasharray={`${seg - gap} ${C - seg + gap}`} transform={`rotate(${-90 + (i * 360) / all.length} 100 100)`} />
          ))}
        </svg>
        {/* eslint-disable-next-line @next/next/no-img-element */}
        {art && <img ref={artRef} src={art} alt="" />}
      </div>
      <div className="ldone__text">
        <p className="ldone__count" aria-live="polite">
          {complete ? 'เรียนจบครบทุกบทแล้ว' : `เรียนจบแล้ว ${count} จาก ${all.length} บท`}
        </p>
        <div className="ldone__actions">
          {!isDone && <button type="button" className="gx-btn" onClick={finish}>จบ{/^[A-Z]/.test(label) ? ' ' : ''}{label} แล้ว</button>}
          {isDone && (next && !complete
            ? <Link className="gx-btn" href={next.href}>ไป{/^[A-Z]/.test(next.label) ? ' ' : ''}{next.label}</Link>
            : <Link className="gx-btn" href="/">เลือกคอร์สต่อไป</Link>)}
          {isDone && <button type="button" className="ldone__undo" onClick={() => setDone(id, false)}>ยังเรียนไม่จบ</button>}
        </div>
      </div>
    </section>
  );
}
