// ตัวช่วยกลางของ Mockup แบบมีแผงปรับค่า
// - ใส่ #ชื่อ ท้ายลิงก์ เพื่อแสดงชิ้นเดียว (ไม่ใส่ = แสดงทุกชิ้น)
// - บอกความสูงให้หน้าบทเรียนปรับกรอบให้พอดี ทุกครั้งที่ขนาดเนื้อหาเปลี่ยน
(function () {
  function mode() {
    var id = new URLSearchParams(location.search).get('show') || location.hash.slice(1), sec = id && document.getElementById(id);
    document.body.classList.toggle('one', !!sec);
    Array.prototype.forEach.call(document.querySelectorAll('.demo'), function (d) { d.classList.toggle('show', d === sec); });
    send();
  }
  var last = 0;
  function send() {
    if (window.parent === window) return;
    requestAnimationFrame(function () {
      var h = Math.ceil(document.body.getBoundingClientRect().height);
      if (h === last) return;
      last = h;
      window.parent.postMessage({ type: 'demo-height', id: location.hash.slice(1), h: h }, '*');
    });
  }
  window.demoSend = send;
  addEventListener('message', function (e) { if (e.data && e.data.type === 'demo-ping') { last = 0; send(); } });
  // ระบายสีโค้ดแบบง่าย: คำสำคัญ ข้อความในเครื่องหมายคำพูด และคอมเมนต์
  window.paintCode = function (pre, lines) {
    pre.innerHTML = lines.map(function (l, i) {
      var t = l.replace(/&/g, '&amp;').replace(/</g, '&lt;');
      t = t.replace(/(\/\/.*)$/, '<span class="c">$1</span>')
           .replace(/("[^"]*"|'[^']*')/g, '<span class="s">$1</span>')
           .replace(/\b(const|let|function|return|if|else|import|from|git)\b/g, '<span class="k">$1</span>');
      return '<span class="ln" data-l="' + i + '">' + (t || ' ') + '</span>';
    }).join('');
  };
  window.lightLines = function (pre, nums) {
    Array.prototype.forEach.call(pre.querySelectorAll('.ln'), function (el) { el.classList.toggle('on', nums.indexOf(+el.dataset.l) > -1); });
  };
  // กดอะไรก็ได้ในชิ้นนั้นแล้วคำแนะนำหายไป
  document.addEventListener('click', function (e) { var d = e.target.closest('.demo'); if (d && e.target.closest('button, input, select, [data-act]')) d.classList.add('used'); });
  document.addEventListener('input', function (e) { var d = e.target.closest('.demo'); if (d) d.classList.add('used'); });
  addEventListener('hashchange', mode);
  addEventListener('resize', send);
  if (window.ResizeObserver) new ResizeObserver(send).observe(document.body);
  if (document.fonts) document.fonts.ready.then(send);
  document.addEventListener('DOMContentLoaded', mode);
})();
