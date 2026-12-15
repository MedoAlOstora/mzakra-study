/* «تقدمى» — إضافة الامتحانات السابقة.

   الأوراق السابقة مش مسجلة على الباك إند (وملهاش لوحة متصدرين)، فمحاولاتها
   بتتحفظ على الجهاز فى mzakra-papers. الجزء ده بيضيف جدول ليها تحت جدول
   الامتحانات العادى، بنفس الشكل، عشان تبقى جزء من «تقدمى» زى الباقى. */
(function () {
  'use strict';

  if (document.body.getAttribute('data-page') !== 'progress') return;

  var LS = 'mzakra-papers';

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

  function build(rows) {
    // الأفضل درجة لكل ورقة، مع عدد المحاولات وآخر محاولة
    var byKey = {}, order = [];
    rows.forEach(function (r) {
      if (!byKey[r.key]) { byKey[r.key] = { rec: r, best: r.score, bestTotal: r.total, n: 0, last: r.at }; order.push(r.key); }
      var e = byKey[r.key];
      e.n++;
      if (r.score > e.best) { e.best = r.score; e.bestTotal = r.total; }
      if (r.at > e.last) e.last = r.at;
    });

    var body = order.map(function (k) {
      var e = byKey[k];
      return '<tr><td><span class="row-title">' + esc(e.rec.titleAr) + '</span>'
        + '<span class="row-sub">' + esc(e.rec.subjectNameAr || '') + '</span>'
        + (e.rec.titleEn ? '<span class="row-sub name-en" dir="ltr">' + esc(e.rec.titleEn) + '</span>' : '')
        + '</td><td class="num">' + ar(e.best) + ' / ' + ar(e.bestTotal) + '</td>'
        + '<td class="num">' + ar(e.rec.score) + '</td>'
        + '<td class="num">' + ar(e.n) + '</td>'
        + '<td>' + esc(when(e.last)) + '</td>'
        + '<td class="row-actions"><a class="btn" href="paper.html?subject='
        + encodeURIComponent(e.rec.subjectId) + '&paper=' + encodeURIComponent(e.rec.paperId)
        + '">افتح الورقة</a></td></tr>';
    }).join('');

    return '<div class="section-head" style="margin-top:28px"><h2>تقدّمى فى الامتحانات السابقة</h2>'
      + '<span class="count">' + ar(order.length) + ' ورقة</span></div>'
      + '<p class="group-sub">الأوراق السابقة ملهاش لوحة متصدرين، فمحاولاتها محفوظة على الجهاز ده وبتظهر هنا بس.</p>'
      + '<div class="table-wrap"><div class="table-scroll"><table class="table"><thead><tr>'
      + '<th>الورقة</th><th class="num">أفضل درجة</th><th class="num">آخر درجة</th>'
      + '<th class="num">المحاولات</th><th>آخر محاولة</th><th></th></tr></thead><tbody>'
      + body + '</tbody></table></div></div>';
  }

  var tries = 0;
  (function place() {
    if (document.getElementById('papers-progress')) return;
    var root = document.getElementById('progress-root') || document.getElementById('main');
    if (!root) {
      if (tries++ < 200) setTimeout(place, 100);
      return;
    }
    var rows = read();
    if (!rows.length) return;
    // بنستنى لحد ما exam-ui يخلص رسم الجدول، وبعدها بنضيف تحت أى حال:
    // المحاولات دى محفوظة على الجهاز ومش محتاجة تسجيل دخول.
    if (!root.innerHTML && tries++ < 100) { setTimeout(place, 100); return; }
    var wrap = document.createElement('div');
    wrap.id = 'papers-progress';
    wrap.innerHTML = build(rows);
    root.appendChild(wrap);
  })();
})();
