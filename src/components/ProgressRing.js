// วงความคืบหน้ารอบภาพแก้วของคอร์ส: 1 ช่อง = 1 บท
const R = 92, C = 2 * Math.PI * R;

export default function ProgressRing({ ids, done, here, art, artRef, className = '' }) {
  const seg = C / ids.length;
  const gap = Math.min(5, seg * 0.25);
  return (
    <div className={`ldone__ring ${className}`}>
      <svg viewBox="0 0 200 200" aria-hidden="true">
        {ids.map((k, i) => (
          <circle key={k} cx="100" cy="100" r={R} className={done[k] ? 'is-done' : k === here ? 'is-here' : ''}
            strokeDasharray={`${seg - gap} ${C - seg + gap}`} transform={`rotate(${-90 + (i * 360) / ids.length} 100 100)`} />
        ))}
      </svg>
      {/* eslint-disable-next-line @next/next/no-img-element */}
      {art && <img ref={artRef} src={art} alt="" />}
    </div>
  );
}
