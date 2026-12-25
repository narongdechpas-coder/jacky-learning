'use client';
// ตัวแสดงเนื้อหาบทเรียนจาก Markdown — สไตล์ทุก element ยึดตามคอร์ส Data Analysis & Viz
import { useEffect, useRef, useState } from 'react';
import ReactMarkdown from 'react-markdown';
import remarkGfm from 'remark-gfm';
import rehypeRaw from 'rehype-raw';
import { withBase } from '@/lib/basePath';

// กติกากล่องใน Markdown (ใช้ทุกคอร์ส):
//   ```prompt claude|chatgpt|gemini|claude-code → Prompt ที่นำไปวางใน AI ภายนอก (มี Logo + ชื่อ AI + Copy)
//   ```terminal / ```git                        → คำสั่งที่พิมพ์ใน Terminal (มี Copy)
//   ```code <ป้าย>                              → โค้ดที่นำไปวางในไฟล์หรือโปรแกรม (มี Copy)
//   ```obsidian <ป้าย>                          → ข้อความที่นำไปวางใน Obsidian (มี Logo Obsidian + Copy)
//   ``` (ไม่ใส่อะไร)                             → ข้อความธรรมดา เช่น ตัวอย่าง เฉลย แบบฟอร์ม (ไม่มี Copy)
const AI = {
  claude: { name: 'Claude', logo: 'claude' },
  chatgpt: { name: 'ChatGPT', logo: 'chatgpt' },
  gemini: { name: 'Gemini', logo: 'gemini' },
  'claude-code': { name: 'Claude Code', logo: 'claude' },
};

function useCopy(ref) {
  const [copied, setCopied] = useState(false);
  async function copy() {
    try {
      await navigator.clipboard.writeText(ref.current?.innerText ?? '');
      setCopied(true);
      setTimeout(() => setCopied(false), 2000);
    } catch { /* clipboard ไม่พร้อมใช้งาน */ }
  }
  return [copied, copy];
}

function CopyButton({ copied, onClick, label }) {
  return (
    <button type="button" onClick={onClick} aria-label={label} className={`box-copy${copied ? ' is-done' : ''}`}>
      {copied ? '✓ คัดลอกแล้ว' : '⧉ Copy'}
    </button>
  );
}

// Prompt สำหรับวางใน AI ภายนอก
function PromptBox({ ai, children }) {
  const ref = useRef(null);
  const [copied, copy] = useCopy(ref);
  const a = AI[ai] ?? AI.claude;
  return (
    <div className={`prompt-box prompt-box--${a.logo}`}>
      <div className="prompt-box__bar">
        {/* eslint-disable-next-line @next/next/no-img-element */}
        <img className="box-logo" src={withBase(`/logos/${a.logo}.png`)} alt="" width={22} height={22} />
        <span className="prompt-box__label">Prompt · วางใน <b>{a.name}</b></span>
        <CopyButton copied={copied} onClick={copy} label={`คัดลอก Prompt ไปวางใน ${a.name}`} />
      </div>
      <pre ref={ref} className="prompt-box__body">{children}</pre>
    </div>
  );
}

// โค้ด คำสั่ง Terminal หรือข้อความที่นำไปวางใน Obsidian
function CodeWindow({ kind, label, children }) {
  const ref = useRef(null);
  const [copied, copy] = useCopy(ref);
  const isTerm = kind === 'terminal' || kind === 'git';
  const isObsidian = kind === 'obsidian';
  const isFile = /\.\w+$/.test(label);
  const logo = kind === 'git' ? 'github' : isTerm ? 'terminal' : isObsidian ? 'obsidian' : null;
  const text = kind === 'git' ? 'Terminal · Git'
    : isTerm ? 'Terminal'
    : isObsidian ? <>{label ? `${isFile ? `ไฟล์ ${label}` : label} · ` : ''}<span className="box-dest">วางใน <b>Obsidian</b></span></>
    : (isFile ? `ไฟล์ ${label}` : `โค้ด ${label || ''}`.trim());
  const copyLabel = isObsidian ? 'คัดลอกข้อความไปวางใน Obsidian' : `คัดลอก${isTerm ? 'คำสั่ง' : 'โค้ด'}`;
  return (
    <div className={`code-win${isObsidian ? ' code-win--obsidian' : ''}`}>
      <div className="code-win__bar">
        {logo
          // eslint-disable-next-line @next/next/no-img-element
          ? <img className="box-logo box-logo--chip" src={withBase(`/logos/${logo}.png`)} alt="" width={22} height={22} />
          : <span className="box-logo box-logo--chip box-logo--code" aria-hidden="true">{'</>'}</span>}
        <span className="code-win__label">{text}</span>
        <CopyButton copied={copied} onClick={copy} label={copyLabel} />
      </div>
      <div className="code-win__body">
        <pre ref={ref}>{children}</pre>
      </div>
    </div>
  );
}

// ข้อความธรรมดา: ตัวอย่าง เฉลย แบบฟอร์ม โครงสร้าง (ไม่มีปุ่ม Copy)
function TextBox({ children }) {
  return <pre className="text-box">{children}</pre>;
}

// ส่งค่าหลังชื่อภาษา (เช่น "claude", "src/app.js") ไปเป็น attribute เพราะ rehype-raw ทิ้ง data.meta
function remarkCodeMeta() {
  const walk = (n) => {
    if (n.type === 'code' && n.meta) {
      n.data = n.data || {};
      n.data.hProperties = { ...(n.data.hProperties || {}), 'data-meta': n.meta };
    }
    (n.children || []).forEach(walk);
  };
  return walk;
}

function Pre({ node, children }) {
  const code = node?.children?.[0];
  const cls = (code?.properties?.className ?? [])[0] ?? '';
  const kind = String(cls).replace(/^language-/, '');
  const meta = String(code?.properties?.dataMeta ?? code?.data?.meta ?? '').trim();
  if (kind === 'prompt') return <PromptBox ai={meta}>{children}</PromptBox>;
  if (kind === 'terminal' || kind === 'git' || kind === 'code' || kind === 'obsidian') return <CodeWindow kind={kind} label={meta}>{children}</CodeWindow>;
  return <TextBox>{children}</TextBox>;
}

// ตาราง: คอลัมน์ "ผ่าน" เป็นสีเขียว / "ไม่ผ่าน" เป็นสีแดงอัตโนมัติ
function Table({ children }) {
  const ref = useRef(null);
  useEffect(() => {
    const t = ref.current;
    if (!t) return;
    Array.from(t.querySelectorAll('thead th')).forEach((th, i) => {
      const label = th.textContent ?? '';
      const col = i + 1;
      const cls = label.includes('ไม่ผ่าน') ? 'is-fail' : label.includes('ผ่าน') ? 'is-pass' : null;
      if (!cls) return;
      t.querySelectorAll(`tbody tr td:nth-child(${col})`).forEach((td) => td.classList.add(cls));
    });
    // ช่องที่เป็นตัวเลขล้วน (เช่น +1,924,660 · 36.22% · 80 px) ห้ามตัดกลางตัวบนมือถือ
    t.querySelectorAll('tbody td').forEach((td) => {
      if (/^[−+\-–]?\s*[\d,.]+\s*(%|บาท|px)?$/.test((td.textContent ?? '').trim())) td.classList.add('is-num');
    });
  }, []);
  return (
    <div className="md-table">
      <div className="md-table__scroll">
        <table ref={ref}>{children}</table>
      </div>
    </div>
  );
}

const isYoutube = (href) => !!href && (href.includes('youtube.com') || href.includes('youtu.be'));

// สไตล์ของแต่ละ element อยู่ใน .prose ที่ globals.css
const components = {
  pre: Pre,
  code: ({ className, children, node, ...rest }) => (className || String(children).includes('\n'))
    ? <code className="code-block" {...rest}>{children}</code>
    : <code className="code-inline" {...rest}>{children}</code>,
  table: ({ children }) => <Table>{children}</Table>,
  tr: ({ children }) => <tr className="md-tr">{children}</tr>,
  a: ({ href, children }) => (
    <a href={withBase(href)} target="_blank" rel="noopener noreferrer">
      {isYoutube(href) && '🎬 '}{children}
    </a>
  ),
  // Mockup ที่กดเล่นได้ (ไฟล์ HTML ใน public/courses/<slug>/demos/) ฝังในบทด้วย <figure class="demo"><iframe …>
  // ส่งชื่อชิ้นเป็น ?show= แทน # เพราะ # ทำให้เบราว์เซอร์เลื่อนหน้าบทเรียนลงไปหากรอบเองตอนเปิดบท
  iframe: ({ src, title, className, loading }) => (
    <iframe src={withBase(typeof src === 'string' ? src.replace(/^(\/courses\/[^#?]*\/demos\/[^#?]+)#(.+)$/, '$1?show=$2') : '')} title={title || 'ตัวอย่างที่กดลองได้'} className={className} loading={loading || 'lazy'} />
  ),
  img: ({ src, alt }) => {
    const s = typeof src === 'string' ? src : '';
    if (s.includes('img.youtube.com')) {
      return <span className="md-video">🎬 <span>{alt || 'วิดีโอประกอบ'}</span></span>;
    }
    // eslint-disable-next-line @next/next/no-img-element
    return <img src={withBase(s)} alt={alt ?? ''} loading="lazy" />;
  },
};

// ภาพประกอบที่คลิกขยายได้ (ใช้ทุกคอร์ส): ภาพ SVG / ภาพหน้าจอใน .fig และภาพฉากใน .scene-fig
const ZOOM = '.fig, .scene-fig';

// ขนาดภาพใน Popup: ใหญ่กว่าที่เห็นในหน้าอย่างน้อย 1.5 เท่า (ภาพที่ละเอียดกว่านั้นขยายได้ถึงขนาดจริง) แต่ไม่เกินจอ
function fitWidth(fig) {
  if (typeof window === 'undefined') return undefined;
  const ratio = fig.h / fig.w;
  const want = Math.max(fig.w * 1.5, fig.natural || 0);
  return Math.round(Math.min(want, window.innerWidth - 32, (window.innerHeight - 150) / ratio));
}

function Lightbox({ fig, onClose }) {
  const closeRef = useRef(null);
  const [width, setWidth] = useState(() => fitWidth(fig));
  useEffect(() => {
    const re = () => setWidth(fitWidth(fig));
    window.addEventListener('resize', re);
    return () => window.removeEventListener('resize', re);
  }, [fig]);
  useEffect(() => {
    const back = document.activeElement;
    const key = (e) => { if (e.key === 'Escape') onClose(); };
    document.addEventListener('keydown', key);
    const ov = document.body.style.overflow;
    document.body.style.overflow = 'hidden';
    closeRef.current?.focus();
    return () => {
      document.removeEventListener('keydown', key);
      document.body.style.overflow = ov;
      back?.focus?.();
    };
  }, [onClose]);
  return (
    <div className="lightbox" role="dialog" aria-modal="true" aria-label={fig.title} onClick={onClose}>
      <button ref={closeRef} type="button" className="lightbox-close" aria-label="ปิดภาพ" onClick={onClose}><svg width="18" height="18" viewBox="0 0 18 18" aria-hidden="true"><path d="M3 3l12 12M15 3L3 15" stroke="currentColor" strokeWidth="2.4" strokeLinecap="round" /></svg></button>
      <figure className="lightbox-fig" onClick={(e) => e.stopPropagation()}>
        <div className="lightbox-media" style={{ width }} dangerouslySetInnerHTML={{ __html: fig.media }} />
        {fig.caption && <figcaption dangerouslySetInnerHTML={{ __html: fig.caption }} />}
        <p className="lightbox-hint">หมุนจอเป็นแนวนอน หรือใช้สองนิ้วถ่างเพื่อขยาย</p>
      </figure>
    </div>
  );
}

// ข้อความสั้นบรรทัดเดียว เช่น ช่องในตาราง (ไม่ครอบ <p>)
export function InlineMd({ children }) {
  return <ReactMarkdown remarkPlugins={[remarkGfm]} rehypePlugins={[rehypeRaw]} components={{ ...components, p: ({ children: c }) => <>{c}</> }}>{children}</ReactMarkdown>;
}

export default function Markdown({ content }) {
  const ref = useRef(null);
  const [fig, setFig] = useState(null);

  // ให้ภาพกดด้วยคีย์บอร์ดได้ด้วย (Tab ไปที่ภาพ แล้วกด Enter)
  useEffect(() => {
    ref.current?.querySelectorAll(ZOOM).forEach((f) => {
      if (!f.querySelector('img, svg')) return;
      f.tabIndex = 0;
      f.setAttribute('role', 'button');
      f.setAttribute('aria-label', 'ขยายภาพ: ' + (f.querySelector('figcaption b')?.textContent || 'ภาพประกอบ'));
    });
  }, [content]);

  // Mockup แบบ demo-frame--auto ส่งความสูงของตัวเองมา ให้กรอบสูงพอดีไม่ต้องเลื่อนในกรอบ
  useEffect(() => {
    const onMsg = (e) => {
      if (!e.data || e.data.type !== 'demo-height') return;
      ref.current?.querySelectorAll('iframe.demo-frame--auto').forEach((f) => {
        if (f.contentWindow === e.source && e.data.h > 0) f.style.height = `${Math.min(e.data.h, 2000) + 2}px`; // +2 = เส้นขอบบนล่างของกรอบ
      });
    };
    window.addEventListener('message', onMsg);
    // กรอบที่โหลดเสร็จก่อนหน้านี้ส่งความสูงมาก่อนมีตัวรับ ขอให้ส่งใหม่อีกรอบ
    ref.current?.querySelectorAll('iframe.demo-frame--auto').forEach((f) => f.contentWindow?.postMessage({ type: 'demo-ping' }, '*'));
    return () => window.removeEventListener('message', onMsg);
  }, []);

  const open = (f) => {
    const m = f.querySelector('img, svg');
    if (!m) return;
    const box = m.getBoundingClientRect();
    const media = m.cloneNode(true);
    media.removeAttribute('loading');
    setFig({
      media: media.outerHTML,
      w: box.width || 1,
      h: box.height || 1,
      natural: m.tagName === 'IMG' ? m.naturalWidth : 0,
      caption: f.querySelector('figcaption')?.innerHTML || '',
      title: f.querySelector('figcaption b')?.textContent || 'ภาพประกอบ',
    });
  };
  const onClick = (e) => { const f = e.target.closest?.(ZOOM); if (f) open(f); };
  const onKey = (e) => {
    if (e.key !== 'Enter' && e.key !== ' ') return;
    const f = e.target.matches?.(ZOOM) ? e.target : null;
    if (f) { e.preventDefault(); open(f); }
  };

  return (
    <div className="prose" ref={ref} onClick={onClick} onKeyDown={onKey}>
      <ReactMarkdown remarkPlugins={[remarkGfm, remarkCodeMeta]} rehypePlugins={[rehypeRaw]} components={components}>
        {content}
      </ReactMarkdown>
      {fig && <Lightbox fig={fig} onClose={() => setFig(null)} />}
    </div>
  );
}
