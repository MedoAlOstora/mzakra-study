/* Muse's summary PDFs, published as they are.

   When a lecture carries summaryPdf (the PDF plus its rendered page images),
   the summary page shows every page inline as an image, in order, so the whole
   summary is readable without downloading. The download button opens the same
   PDF. The language toggle swaps between the Arabic and English PDFs.

   Nothing here rewrites or re-typesets the summary: the pages are Muse's own
   pages, rendered by the browser. If a lecture has no summaryPdf the page is
   left exactly as the site rendered it. */
(function () {
  'use strict';

  var params = new URLSearchParams(location.search);
  if (params.get('kind') !== 'summary') return;

  var C = window.MZ_CONTENT || { subjects: [] };
  var subjectId = params.get('subject');
  var n = parseInt(params.get('lecture'), 10);
  var subject = null;
  for (var i = 0; i < (C.subjects || []).length; i++) {
    if (C.subjects[i].id === subjectId) { subject = C.subjects[i]; break; }
  }
  if (!subject) return;
  var lecture = null;
  for (var j = 0; j < (subject.lectures || []).length; j++) {
    if (subject.lectures[j].n === n) { lecture = subject.lectures[j]; break; }
  }
  var spec = lecture && lecture.summaryPdf;
  if (!spec || !spec.pagesAr || !spec.pagesAr.length) return;

  var lang = params.get('lang') === 'en' ? 'en' : 'ar';

  var style = document.createElement('style');
  style.setAttribute('data-sum-pdf', '');
  style.appendChild(document.createTextNode(
    '.sum-pdf{display:flex;flex-direction:column;gap:14px}'
    + '.sum-pdf-page{margin:0;border:1px solid var(--border);border-radius:12px;overflow:hidden;background:#fff}'
    + '.sum-pdf-page img{display:block;width:100%;height:auto}'
    + '.sum-pdf-note{margin:0 0 12px;color:var(--secondary);font-size:13px}'
  ));
  document.head.appendChild(style);

  function pages(l) { return l === 'en' ? spec.pagesEn : spec.pagesAr; }
  function pdf(l) { return l === 'en' ? spec.en : spec.ar; }

  function paint() {
    var body = document.getElementById('sum-body');
    if (!body) return false;
    body.className = 'reader sum-pdf';
    var list = pages(lang) || [];
    body.innerHTML = list.map(function (src, i) {
      return '<figure class="sum-pdf-page"><img src="' + src + '" alt="'
        + (lang === 'en' ? 'Page ' : 'صفحة ') + (i + 1) + '" loading="lazy" decoding="async"></figure>';
    }).join('');
    var dl = document.getElementById('sum-download');
    if (dl) dl.innerHTML = 'تحميل الملخص';
        var tog = document.getElementById('sum-lang');
    if (tog) {
      tog.textContent = lang === 'en' ? 'العربية' : 'English';
      tog.setAttribute('aria-label', lang === 'en' ? 'Switch the summary to Arabic' : 'تبديل لغة الملخص إلى الإنجليزية');
    }
    return true;
  }

  var tries = 0;
  (function wait() {
    if (!paint() && tries++ < 80) setTimeout(wait, 75);
  })();

  /* Take the toggle and the download button over before site.js sees them,
     because site.js would re-render the block version. */
  document.addEventListener('click', function (e) {
    var t = e.target;
    if (!t || !t.closest) return;
    if (t.closest('#sum-lang')) {
      e.preventDefault();
      e.stopPropagation();
      lang = lang === 'en' ? 'ar' : 'en';
      paint();
      return;
    }
    if (t.closest('#sum-download')) {
      e.preventDefault();
      e.stopPropagation();
      askLanguage();
    }
  }, true);

  /* التحميل بيسأل الأول: عربى ولا إنجليزى، وبعدها ينزل الملف على طول
     بدل ما يفتحه فى تاب جديدة. */
  function fileName(l) {
    var label = l === 'en' ? 'English' : 'عربي';
    return (subject.nameAr || 'ملخص') + ' — محاضرة ' + n + ' — ملخص ' + label + '.pdf';
  }
  function grab(l) {
    var a = document.createElement('a');
    a.href = pdf(l);
    a.setAttribute('download', fileName(l));
    a.setAttribute('rel', 'noopener');
    a.style.display = 'none';
    document.body.appendChild(a);
    a.click();
    setTimeout(function () { a.remove(); }, 0);
  }
  function askLanguage() {
    if (document.querySelector('[data-sum-dl]')) return;
    var box = document.createElement('div');
    box.className = 'dialog-backdrop';
    box.setAttribute('data-sum-dl', '');
    box.innerHTML = '<div class="dialog" role="dialog" aria-modal="true" aria-labelledby="sum-dl-title">'
      + '<h2 id="sum-dl-title">بأى نسخة تحمّل الملخص؟</h2>'
      + '<p>ينزل ملف PDF على طول، من غير ما يفتح فى تاب جديدة.</p>'
      + '<div class="dialog-actions dialog-actions--stack">'
      + '<button class="btn btn--accent" type="button" id="sum-dl-ar">النسخة العربية</button>'
      + '<button class="btn" type="button" id="sum-dl-en">English version</button>'
      + '<button class="btn btn--ghost" type="button" id="sum-dl-no">إلغاء</button>'
      + '</div></div>';
    document.body.appendChild(box);
    function close() { box.remove(); }
    box.addEventListener('click', function (ev) { if (ev.target === box) close(); });
    document.getElementById('sum-dl-no').addEventListener('click', close);
    document.getElementById('sum-dl-ar').addEventListener('click', function () { close(); grab('ar'); });
    document.getElementById('sum-dl-en').addEventListener('click', function () { close(); grab('en'); });
  }
})();
