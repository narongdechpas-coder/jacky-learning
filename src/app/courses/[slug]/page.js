// หน้าคอร์ส: รวมทุก Phase และทุกบทไว้หน้าเดียว
import { notFound } from 'next/navigation';
import SiteFooter from '@/components/SiteFooter';
import CourseView from '@/components/CourseView';
import { getAllCourses, getCourse, weekLabel, fmtHours, lessonKey } from '@/lib/content';
import { withBase } from '@/lib/basePath';
import { cutout } from '@/lib/illustration';
import { tintVars } from '@/lib/tints';

export function generateStaticParams() {
  return getAllCourses().map((c) => ({ slug: c.slug }));
}

export async function generateMetadata({ params }) {
  const { slug } = await params;
  const c = getCourse(slug);
  return { title: c?.title, description: c?.description };
}

export default async function CoursePage({ params }) {
  const { slug } = await params;
  const course = getCourse(slug);
  if (!course) notFound();
  return (
    <div className="ls" style={tintVars(getAllCourses().findIndex((c) => c.slug === slug))}>
      <CourseView
        title={course.title}
        sub={course.subheading || course.description.split(' — ')[0]}
        hours={fmtHours(course.stats.hours)}
        art={cutout(`course-${slug}`)}
        phases={course.phases.map((p) => ({
          id: p.id,
          title: p.title,
          hours: fmtHours(p.hours),
          weeks: p.weeks.map((w) => ({
            id: lessonKey(slug, p.id, w.id),
            href: `/courses/${slug}/phase/${p.id}/week/${w.id}/`,
            label: weekLabel(w),
            title: w.title,
            hours: fmtHours(w.hours),
            scene: withBase(w.scene),
            draft: Boolean(w.draft),
          })),
        }))}
      />
      <SiteFooter line={course.footer} />
    </div>
  );
}
