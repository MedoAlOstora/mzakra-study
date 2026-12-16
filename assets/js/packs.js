/* تجميعات أسئلة الامتحانات السابقة وحلها.

   حاجتين: كارت فى تاب الملخصات بلون مختلف (بنفسى)، وصفحة قراءة بتعرض الصفحات
   جوّه الموقع مع زرار تحميل — زى باقى الملخصات بالظبط. المحتوى كله جاى من
   content.js (subject.packs)، فمفيش حاجة مكتوبة بالإيد هنا. */
(function () {
  'use strict';

  var params = new URLSearchParams(location.search);
  var C = window.MZ_CONTENT || { subjects: [] };
  var subjectId = params.get('subject');
  var subject = null;
  for (var i = 0; i < C.subjects.length; i++) {
    if (C.subjects[i].id === subjectId) { subject = C.subjects[i]; break; }
  }
  if (!subject) return;
  var packs = subject.packs || [];
  if (!packs.length) return;
  var page = document.body ? document.body.getAttribute('data-page') : '';

  function esc(t) {
    return String(t == null ? '' : t).replace(/&/g, '&amp;').replace(/</g, '&lt;')
      .replace(/>/g, '&gt;').replace(/"/g, '&quot;');
  }
  function ar(n) {
    return String(n).replace(/[0-9]/g, function (d) { return '٠١٢٣٤٥٦٧٨٩'[d]; });
  }
  function packHref(p, lang) {
    return 'pack.html?subject=' + encodeURIComponent(subjectId)
      + '&pack=' + encodeURIComponent(p.id) + '&lang=' + lang;
  }

  /* ---------- 1. الكارت فى تاب الملخصات ---------- */
  function card(p) {
    var pages = (p.pagesAr || p.pagesEn || []).length;
    return '<article class="card card--pack">'
      + '<div class="card-top"><div class="card-tags"><span class="tag tag--pack">تجميعة</span></div>'
      + (pages ? '<span class="meta">' + ar(pages) + ' صفحة</span>' : '') + '</div>'
      + '<h3>' + esc(p.titleAr || '') + '</h3>'
      + (p.titleEn ? '<p class="name-en" dir="ltr">' + esc(p.titleEn) + '</p>' : '')
      + (p.subAr ? '<p>' + esc(p.subAr) + '</p>' : '')
      + '<div class="card-foot"><a class="btn btn--accent" href="' + packHref(p, 'ar') + '">عرض التجميعة</a>'
      + '<a class="btn" href="' + esc(p.pdfAr || '') + '" download="' + esc('Math3-past-questions-ar.pdf') + '">تحميل</a>'
      + '</div></article>';
  }

  if (page === 'subject') {
    var tries = 0;
    (function place() {
      var panel = document.getElementById('panel-summaries');
      if (!panel) {
        if (tries++ < 80) setTimeout(place, 75);
        return;
      }
      if (panel.querySelector('[data-packs]')) return;
      var wrap = document.createElement('section');
      wrap.className = 'group';
      wrap.setAttribute('data-packs', '');
      wrap.innerHTML = '<div class="group-head"><h2>' + esc(packs[0].groupAr || 'تجميعات') + '</h2>'
        + '<span class="count">' + ar(packs.length) + '</span></div>'
        + '<div class="grid">' + packs.map(card).join('') + '</div>';
      var full = panel.querySelector('[data-full-summary]');
      if (full) full.parentNode.insertBefore(wrap, full.nextSibling);
      else panel.appendChild(wrap);
    })();
    return;
  }

  /* ---------- 2. صفحة القراءة ---------- */
  if (page !== 'pack') return;

  var root = document.getElementById('reader-root');
  if (!root) return;
  var pack = null;
  var want = params.get('pack');
  for (var k = 0; k < packs.length; k++) if (packs[k].id === want) pack = packs[k];
  if (!pack) {
    root.innerHTML = '<p class="meta">التجميعة دى مش موجودة على الموقع.</p>';
    return;
  }

  var crumb = document.getElementById('crumb-subject');
  if (crumb) {
    crumb.innerHTML = '<a href="index.html">المواد</a><span aria-hidden="true">/</span>'
      + '<a href="subject.html?subject=' + encodeURIComponent(subject.id) + '&tab=summaries">'
      + esc(subject.nameAr || '') + '</a>';
  }

  var lang = params.get('lang') === 'en' ? 'en' : 'ar';

  function paint() {
    var en = lang === 'en';
    var pages = (en ? pack.pagesEn : pack.pagesAr) || [];
    var pdf = en ? pack.pdfEn : pack.pdfAr;
    var title = en ? (pack.titleEn || '') : (pack.titleAr || '');
    var other = en ? (pack.titleAr || '') : (pack.titleEn || '');
    document.title = title + ' — مذاكرة';
    document.documentElement.setAttribute('dir', en ? 'ltr' : 'rtl');
    document.documentElement.setAttribute('lang', lang);

    root.innerHTML = '<div class="reader-head"><div>'
      + '<span class="tag tag--pack">تجميعة</span>'
      + '<h1>' + esc(title) + '</h1>'
      + (other ? '<p class="name-en"' + (en ? ' dir="rtl"' : ' dir="ltr"') + '>' + esc(other) + '</p>' : '')
      + '<p class="reader-meta">' + esc(subject.nameAr || '') + ' · ' + ar(pages.length) + ' صفحة</p>'
      + '</div><div class="reader-actions">'
      + '<button class="btn" type="button" id="pack-lang">' + (en ? 'العربية' : 'English') + '</button>'
      + (pdf ? '<a class="btn btn--accent" id="pack-download" href="' + esc(pdf) + '" download="'
        + esc('Math3-past-questions-' + (en ? 'en' : 'ar') + '.pdf') + '">تحميل PDF</a>' : '')
      + '</div></div>'
      + '<div class="sum-pdf">' + pages.map(function (src, n) {
        return '<figure class="sum-pdf-page"><img src="' + esc(src) + '" alt="' + esc(title + ' — ' + (n + 1)) + '"'
          + (n > 1 ? ' loading="lazy"' : '') + '></figure>';
      }).join('') + '</div>';

    var btn = document.getElementById('pack-lang');
    if (btn) {
      btn.addEventListener('click', function () {
        lang = lang === 'en' ? 'ar' : 'en';
        try {
          history.replaceState(null, '', packHref(pack, lang));
        } catch (e) {}
        paint();
      });
    }
  }

  paint();
})();
