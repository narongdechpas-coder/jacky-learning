// หน้าแรก: วงล้อคอร์สแก้ว 3D + รายการบทของคอร์สที่เลือก
import SiteFooter from '@/components/SiteFooter';
import GlassHome from '@/components/GlassHome';
import { getAllCourses, weekLabel, fmtHours, lessonKey } from '@/lib/content';
import { cutout } from '@/lib/illustration';
import { withBase } from '@/lib/basePath';

export default function HomePage() {
  // ส่งให้เบราว์เซอร์เฉพาะข้อมูลที่หน้านี้ใช้
  const courses = getAllCourses().map((c) => ({
    slug: c.slug,
    icon: c.icon,
    name: c.shortTitle,
    title: c.title,
    sub: c.subheading || c.description.split(' — ')[0], // คำโปรยใต้ชื่อคอร์ส แก้ได้ที่ course.json
    hours: fmtHours(c.stats.hours),
    art: cutout(`course-${c.slug}`),
    phases: c.phases.map((p) => ({
      id: p.id,
      title: p.title,
      weeks: p.weeks.map((w) => ({
        id: lessonKey(c.slug, p.id, w.id),
        href: `/courses/${c.slug}/phase/${p.id}/week/${w.id}/`,
        label: weekLabel(w),
        title: w.title,
        hours: fmtHours(w.hours),
        scene: withBase(w.scene),
        draft: Boolean(w.draft),
      })),
    })),
  }));

  return (
    <div className="gx">
      <main>
        <GlassHome courses={courses} />
      </main>
      <SiteFooter line="Jacky Learning Hub" />
    </div>
  );
}
