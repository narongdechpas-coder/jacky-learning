'use client';
// เมนู Hamburger มุมขวาบน: รวมลิงก์รองไว้ที่เดียว (E-Book อยู่ในนี้)
import Link from 'next/link';
import { useEffect, useRef, useState } from 'react';

const ITEMS = [['/', 'หน้าแรก'], ['/courses/', 'ค้นหาบทเรียน'], ['/ebooks/', 'E-Book']];

export default function SiteMenu() {
  const [open, setOpen] = useState(false);
  const root = useRef(null), btn = useRef(null);
  useEffect(() => {
    if (!open) return undefined;
    const out = (e) => { if (!root.current?.contains(e.target)) setOpen(false); };
    const esc = (e) => { if (e.key === 'Escape') { setOpen(false); btn.current?.focus(); } };
    document.addEventListener('pointerdown', out);
    document.addEventListener('focusin', out);
    document.addEventListener('keydown', esc);
    return () => { document.removeEventListener('pointerdown', out); document.removeEventListener('focusin', out); document.removeEventListener('keydown', esc); };
  }, [open]);
  return (
    <div ref={root} className="smenu">
      <button ref={btn} type="button" className="smenu__btn" aria-label={open ? 'ปิดเมนู' : 'เปิดเมนู'} aria-expanded={open} onClick={() => setOpen(!open)}><span /><span /></button>
      {open && <nav className="smenu__panel" aria-label="เมนู">{ITEMS.map(([href, t]) => <Link key={href} href={href} onClick={() => setOpen(false)}>{t}</Link>)}</nav>}
    </div>
  );
}
