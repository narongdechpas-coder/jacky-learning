// หน้าบทเรียนรายสัปดาห์
import { notFound } from 'next/navigation';
import SiteFooter from '@/components/SiteFooter';
import LessonView from '@/components/LessonView';
import ChartTypesDemo from '@/components/ChartTypesDemo';
import { getAllCourses, getCourse, getPhase, getWeek, getFlatWeeks, weekLabel, fmtHours, lessonKey } from '@/lib/content';
import { withBase } from '@/lib/basePath';
import { cutout } from '@/lib/illustration';
import { lessonParts } from '@/lib/lessonParts';
import { tintVars } from '@/lib/tints';

// คอมโพเนนต์ Interactive ที่เรียกใช้ได้จาก frontmatter: interactive: "<ชื่อ>"
const INTERACTIVE = { 'chart-types-demo': ChartTypesDemo };

export function generateStaticParams() {
  return getAllCourses().flatMap((c) => c.phases.flatMap((p) => p.weeks.map((w) => ({ slug: c.slug, phase: String(p.id), week: String(w.id) }))));
}

export async function generateMetadata({ params }) {
  const { slug, phase, week } = await params;
  const c = getCourse(slug);
  if (!c) return {};
  const w = getWeek(slug, phase, week);
  return { title: `${weekLabel(w)}: ${w.title} — ${c.shortTitle}` };
}

export default async function WeekPage({ params }) {
  const { slug, phase, week } = await params;
  const course = getCourse(slug);
  const p = course && getPhase(course, phase);
  if (!p || !p.weeks.find((w) => String(w.id) === String(week))) notFound();
  const w = getWeek(slug, phase, week);
  const flat = getFlatWeeks(course);
  const idx = flat.findIndex((x) => String(x.phaseId) === String(p.id) && String(x.id) === String(w.id));
  const Interactive = w.interactive ? INTERACTIVE[w.interactive] : null;

  const key = lessonKey(slug, p.id, w.id);
  const link = (x) => x && { href: `/courses/${slug}/phase/${x.phaseId}/week/${x.id}/`, label: weekLabel(x), title: x.title };
  return (
    <div className="ls" style={tintVars(getAllCourses().findIndex((c) => c.slug === slug))}>
      <LessonView
        slug={slug}
        id={key}
        draft={Boolean(w.draft)}
        course={course.shortTitle}
        label={weekLabel(w)}
        title={w.title}
        hours={fmtHours(w.hours)}
        art={cutout(`course-${slug}`)}
        parts={lessonParts(w.content)}
        files={[
          ...(w.downloads || []).map((d) => ({ name: d.file, label: d.label, href: withBase(`/courses/${slug}/downloads/${d.file}`), save: true })),
          ...(w.examples || []).map((d) => ({ name: d.file, label: d.label, href: withBase(`/courses/${slug}/examples/${d.file}`) })),
        ]}
        phases={course.phases.map((x) => ({ id: x.id, title: x.title, weeks: x.weeks.map((y) => ({ id: lessonKey(slug, x.id, y.id), draft: Boolean(y.draft), ...link({ ...y, phaseId: x.id }) })) }))}
        prev={link(flat[idx - 1]) || null}
        next={link(flat[idx + 1]) || null}
      >
        {Interactive && <Interactive />}
      </LessonView>
      <SiteFooter line={course.footer} />
    </div>
  );
}
