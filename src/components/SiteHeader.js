import Link from 'next/link';
import SiteMenu from '@/components/SiteMenu';

// แถบบนของหน้าค้นหา E-Book และ 404 (หน้าแรก หน้าคอร์ส และหน้าบทเรียนมีแถบบนของตัวเอง)
export default function SiteHeader() {
  return (
    <header className="sh">
      <Link href="/">Jacky Learning Hub</Link>
      <SiteMenu />
    </header>
  );
}
