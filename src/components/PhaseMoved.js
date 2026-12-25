'use client';
// หน้า Phase เดิมยุบรวมกับหน้าคอร์สแล้ว ลิงก์เก่าพาไปตำแหน่ง Phase นั้นในหน้าคอร์ส
import { useEffect } from 'react';

export default function PhaseMoved({ to }) {
  useEffect(() => { location.replace(to); }, [to]);
  return <a href={to} className="btn-primary">ไปหน้าคอร์ส</a>;
}
