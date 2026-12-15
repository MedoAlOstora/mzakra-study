/* «تقدمى» — محاولات الامتحانات السابقة داخل نفس جدول الامتحانات.

   الأوراق السابقة مش مسجلة على الباك إند (وملهاش لوحة متصدرين)، فمحاولاتها
   بتتحفظ على الجهاز فى mzakra-papers. الجزء ده بيضيف صفوفها جوه جدول
   «تقدّمى فى كل امتحان» نفسه — مفيش جدول تانى ولا قسم منفصل — وبيعلّم كل
   صف بوسم «ورقة سابقة» زى ما الكويزات متعلّمة. */
(function () {
  'use strict';

  if (document.body.getAttribute('data-page') !== 'progress') return;

  var LS = 'mzakra-papers';
  var STOP_AFTER_MS = 45000;
  var startedAt = Date.now();

  function read() {
    try { return JSON.parse(localStorage.getItem(LS) || '[]'); } catch (e) { return []; }
  }
  function ar(n) {
    return String(n).replace(/[0-9]/g, function (d) { return '٠١٢٣٤٥٦٧٨٩'[d]; });
  }
  function esc(t) {
    return String(t == null ? '' : t)
      .replace(/&/g, '&amp;').replace(/</g, '&lt;')
      .replace(/>/g, '&gt;').replace(/"/g, '&quot;');
  }
  function when(ts) {
    var mins = Math.round((Date.now() - ts) / 60000);
    if (mins < 1) return 'الآن';
    if (mins < 60) return 'قبل ' + ar(mins) + ' دقيقة';
    var hrs = Math.round(mins / 60);
    if (hrs < 24) return 'قبل ' + ar(hrs) + ' ساعة';
    var days = Math.round(hrs / 24);
    if (days === 1) return 'أمس';
    if (days < 30) return 'قبل ' + ar(days) + ' يوم';
    return new Date(ts).toLocaleDateString('ar-EG');
  }

  /* صف واحد لكل ورقة: أفضل درجة، آخر درجة، عدد المحاولات، آخر محاولة. */
  function rowsHtml(rows) {
    var byKey = {}, order = [];
    rows.forEach(function (r) {
      if (!byKey[r.key]) {
        byKey[r.key] = { rec: r, best: r.score, bestTotal: r.total, n: 0, last: r.at, lastScore: r.score };
        order.push(r.key);
      }
      var e = byKey[r.key];
      e.n++;
      if (r.score > e.best) { e.best = r.score; e.bestTotal = r.total; }
      if (r.at > e.last) { e.last = r.at; e.lastScore = r.score; }
    });

    return order.map(function (k) {
      var e = byKey[k], rec = e.rec;
      return '<tr data-paper-row="1">'
        + '<td><span class="row-title">' + esc(rec.titleAr)
        + ' <span class="tag tag--paper">ورقة سابقة</span></span>'
        + '<span class="row-sub">' + esc(rec.subjectNameAr || '') + '</span>'
        + (rec.titleEn ? '<span class="row-sub name-en" dir="ltr">' + esc(rec.titleEn) + '</span>' : '')
        + '</td>'
        + '<td class="num">' + ar(e.best) + ' / ' + ar(e.bestTotal) + '</td>'
        + '<td class="num">' + ar(e.lastScore) + '</td>'
        + '<td class="num">' + ar(e.n) + '</td>'
        + '<td class="num">—</td>'
        + '<td>' + esc(when(e.last)) + '</td>'
        + '<td class="row-actions"><a class="link-more" href="paper.html?subject='
        + encodeURIComponent(rec.subjectId) + '&paper=' + encodeURIComponent(rec.paperId)
        + '">افتح الورقة</a></td></tr>';
    }).join('');
  }

  var HEAD = '<thead><tr><th>الامتحان</th><th class="num">أفضل درجة</th>'
    + '<th class="num">آخر درجة</th><th class="num">المحاولات</th>'
    + '<th class="num">وقت أفضل درجة</th><th>آخر محاولة</th><th></th></tr></thead>';

  /* جدول الامتحانات الحقيقى (مش الهيكل اللى بيبان وقت التحميل). */
  function examTable(root) {
    var tables = root.querySelectorAll('table.table');
    for (var i = 0; i < tables.length; i++) {
      var t = tables[i];
      if (t.className.indexOf('sk-table') >= 0) continue;
      if (t.hasAttribute('data-papers-table')) continue;
      var head = t.querySelector('thead tr');
      if (head && head.children.length === 7 && head.textContent.indexOf('الامتحان') >= 0) return t;
    }
    return null;
  }

  function clear(root) {
    var old = root.querySelectorAll('tr[data-paper-row], [data-papers-table]');
    for (var i = 0; i < old.length; i++) old[i].parentNode.removeChild(old[i]);
  }

  /* عدد الامتحانات جانب العنوان: بنزوّد عليه عدد الأوراق اللى ضفناها. */
  function bumpCount(root, papers) {
    var heads = root.querySelectorAll('.section-head');
    for (var i = 0; i < heads.length; i++) {
      var h = heads[i].querySelector('h2');
      if (!h || h.textContent.indexOf('تقدّمى فى كل امتحان') < 0) continue;
      var c = heads[i].querySelector('.count');
      if (!c) return;
      if (!c.hasAttribute('data-papers-base')) c.setAttribute('data-papers-base', c.textContent);
      var base = c.getAttribute('data-papers-base').replace(/[٠-٩]/g, function (d) {
        return String('٠١٢٣٤٥٦٧٨٩'.indexOf(d));
      });
      var n = parseInt(base, 10);
      if (isNaN(n)) return;
      c.textContent = window.MZ && window.MZ.count
        ? window.MZ.count(n + papers, 'exam')
        : ar(n + papers) + ' امتحان';
      return;
    }
  }

  function paint() {
    var root = document.getElementById('progress-root') || document.getElementById('main');
    if (!root) return;
    clear(root);
    var rows = read();
    if (!rows.length) return;
    var body = rowsHtml(rows);
    var papers = body.split('data-paper-row').length - 1;

    var table = examTable(root);
    if (table) {
      var tb = table.querySelector('tbody');
      if (!tb) return;
      tb.insertAdjacentHTML('beforeend', body);
      bumpCount(root, papers);
      return;
    }

    // مفيش جدول امتحانات: إما لسه بيتحمّل (ساعتها بنستنى)، أو مفيش محاولات
    // مسجلة/مسجلش دخول — ساعتها بنعرض الأوراق لوحدها بنفس شكل الجدول.
    if (root.querySelector('.sk-table') || root.querySelector('.sk-line')) return;
    var anchor = root.querySelector('.empty');
    if (!anchor) return;
    anchor.insertAdjacentHTML('afterend',
      '<div class="table-wrap" data-papers-table="1" style="margin-top:18px">'
      + '<div class="table-scroll"><table class="table">' + HEAD
      + '<tbody>' + body + '</tbody></table></div></div>');
  }

  var mo = null;
  var rootEl = null;
  var pending = false;

  function safePaint() {
    if (Date.now() - startedAt > STOP_AFTER_MS) {
      if (mo) { mo.disconnect(); mo = null; }
      return;
    }
    if (mo) mo.disconnect();
    try { paint(); } catch (e) {}
    if (mo && rootEl) mo.observe(rootEl, { childList: true, subtree: true });
  }

  function schedule() {
    if (pending) return;
    pending = true;
    setTimeout(function () { pending = false; safePaint(); }, 60);
  }

  function start() {
    rootEl = document.getElementById('progress-root') || document.getElementById('main');
    if (!rootEl) { setTimeout(start, 100); return; }
    if (window.MutationObserver) {
      mo = new MutationObserver(schedule);
      mo.observe(rootEl, { childList: true, subtree: true });
    }
    safePaint();
  }

  // بيتنادى تانى لو الصفحة أعادت الرسم بعد ما التحميل خلص.
  window.MZPaperProgress = { paint: safePaint };

  start();
})();
