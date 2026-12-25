'use client';
// รายชื่อคอร์สในหน้าค้นหา พร้อมความคืบหน้าของแต่ละคอร์ส
import Link from 'next/link';
import { useProgress } from '@/lib/progress';
import { tintVars } from '@/lib/tints';

export default function CourseCards({ courses }) {
  const { done } = useProgress();
  return (
    <ul className="cf-cards">
      {courses.map((c, i) => {
        const n = c.ids.filter((k) => done[k]).length;
        return (
          <li key={c.slug}>
            <Link href={`/courses/${c.slug}/`} style={tintVars(i)}>
              {/* eslint-disable-next-line @next/next/no-img-element */}
              <span className="cf-cards__pic">{c.art ? <img src={c.art} alt="" /> : c.icon}</span>
              <b>{c.name}</b>
              <span>{c.sub}</span>
              <small>{n === 0 ? `${c.ids.length} บท ประมาณ ${c.hours} ชม.` : n === c.ids.length ? 'เรียนจบครบแล้ว' : `เรียนจบแล้ว ${n} จาก ${c.ids.length} บท`}</small>
            </Link>
          </li>
        );
      })}
    </ul>
  );
}
