// รายการบทสำหรับช่องค้นหา รวมชื่อหัวข้อในบท (ทำงานตอน build เท่านั้น)
import { getAllCourses, getWeek, weekLabel } from '@/lib/content';
import { plainTitle } from '@/lib/lessonParts';
import { withBase } from '@/lib/basePath';

// หัวข้อที่มีเหมือนกันทุกบท ไม่ช่วยให้ค้นเจอ
const COMMON = /เวลาโดยประมาณ|ทำได้เมื่อจบ|Jacky ขออธิบาย|Quick Win|ทำไมเรื่องนี้สำคัญ|Prompt สำเร็จรูป|Acceptance Criteria|Common Error|Further Reading|วิดีโอประกอบ|อยากรู้เพิ่ม|^สัปดาห์ที่|^โจทย์$|^เคส$|Image Assets|เกณฑ์ให้คะแนน|เฉลยตัวอย่าง|Workshop นี้ฝึกอะไร/;

function headings(md) {
  const text = md.replace(/^(`{3,})[\s\S]*?^\1/gm, '');
  return [...text.matchAll(/^#{2,4} (.+)$/gm)].map((m) => plainTitle(m[1]).replace(/^เนื้อหาหลัก:\s*/, '')).filter((t) => t && !COMMON.test(t));
}

export function searchItems() {
  return getAllCourses().flatMap((c) => c.phases.flatMap((p) => p.weeks.filter((w) => !w.draft).map((w) => ({
    course: c.shortTitle,
    phase: p.title,
    label: weekLabel(w),
    title: w.title,
    heads: headings(getWeek(c.slug, p.id, w.id).content),
    pic: withBase(w.scene),
    href: `/courses/${c.slug}/phase/${p.id}/week/${w.id}/`,
  }))));
}
