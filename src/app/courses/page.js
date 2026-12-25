// หน้าค้นหาบทเรียน: ช่องค้นหาเป็นหลัก ยังไม่ค้นแสดงคอร์สทั้งหมด
import SiteHeader from '@/components/SiteHeader';
import SiteFooter from '@/components/SiteFooter';
import CourseSearch from '@/components/CourseSearch';
import CourseCards from '@/components/CourseCards';
import { getAllCourses, getFlatWeeks, fmtHours, lessonKey } from '@/lib/content';
import { cutout } from '@/lib/illustration';
import { searchTree } from '@/lib/searchIndex';

export const metadata = { title: 'ค้นหาบทเรียน' };

export default function CoursesPage() {
  const courses = getAllCourses().map((c) => ({
    slug: c.slug,
    icon: c.icon,
    name: c.shortTitle,
    sub: c.subheading || c.description.split(' — ')[0],
    hours: fmtHours(c.stats.hours),
    art: cutout(`course-${c.slug}`),
    ids: getFlatWeeks(c).filter((w) => !w.draft).map((w) => lessonKey(c.slug, w.phaseId, w.id)),
  }));
  return (
    <div className="ls">
      <SiteHeader />
      <main className="cf-main">
        <h1>อยากเรียนเรื่องอะไร</h1>
        <p className="cf-main__sub">ค้นได้จากชื่อบทและหัวข้อในบท {courses.reduce((s, c) => s + c.ids.length, 0)} บท {courses.length} คอร์ส</p>
        <CourseSearch tree={searchTree()} keepInUrl>
          <h2>คอร์สทั้งหมด</h2>
          <CourseCards courses={courses} />
        </CourseSearch>
      </main>
      <SiteFooter />
    </div>
  );
}
