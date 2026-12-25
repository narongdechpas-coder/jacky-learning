// หน้า Phase ยุบรวมกับหน้าคอร์สแล้ว เก็บที่อยู่เดิมไว้เพื่อให้ลิงก์เก่ายังใช้ได้
import { notFound } from 'next/navigation';
import SiteHeader from '@/components/SiteHeader';
import PhaseMoved from '@/components/PhaseMoved';
import { getAllCourses, getCourse, getPhase } from '@/lib/content';
import { withBase } from '@/lib/basePath';

export function generateStaticParams() {
  return getAllCourses().flatMap((c) => c.phases.map((p) => ({ slug: c.slug, phase: String(p.id) })));
}

export async function generateMetadata({ params }) {
  const { slug, phase } = await params;
  const c = getCourse(slug);
  const p = c && getPhase(c, phase);
  return { title: p ? `Phase ${p.id}: ${p.title} — ${c.shortTitle}` : undefined, robots: { index: false } };
}

export default async function PhasePage({ params }) {
  const { slug, phase } = await params;
  const course = getCourse(slug);
  const p = course && getPhase(course, phase);
  if (!p) notFound();
  return (
    <div className="page-shell">
      <SiteHeader />
      <main className="page-main">
        <h1 className="doc-title">{p.title}</h1>
        <p className="lead" style={{ margin: '0.75rem 0 1.5rem' }}>หน้านี้ย้ายไปรวมกับหน้าคอร์ส {course.shortTitle} แล้ว</p>
        <PhaseMoved to={withBase(`/courses/${slug}/#phase-${p.id}`)} />
      </main>
    </div>
  );
}
