// สีพื้น 3 จุดของแต่ละคอร์ส (เรียงตาม order ถ้าคอร์สเกินจะวนสีซ้ำ)
export const TINT = [
  ['#cfe0ff', '#e9d8ff', '#d5f3ff'], ['#d2f5ea', '#d3e6ff', '#e4fbd9'], ['#ffe1ec', '#dfe4ff', '#ffeed6'], ['#d6dcff', '#f3d6ff', '#cfeeff'],
  ['#cdeaff', '#d9f6ec', '#e3dcff'], ['#ffe9cf', '#d6ecff', '#d9f7e2'], ['#e0d9ff', '#cde6ff', '#ffdfee'], ['#eed6ff', '#dad9ff', '#ffdcf2'],
];
export const tintVars = (i) => {
  const t = TINT[((i % TINT.length) + TINT.length) % TINT.length];
  return { '--gx-a': t[0], '--gx-b': t[1], '--gx-c': t[2] };
};
