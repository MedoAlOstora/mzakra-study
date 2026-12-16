/* تجميعات أسئلة الامتحانات السابقة وحلها.

   بتشتغل زى الملخص بالظبط: كارت فى تاب الملخصات (بلون بنفسجى عشان تبان لوحدها)،
   وصفحة بتعرض كل الصفحات جوّه الموقع، وزرار بيبدّل بين النسخة العربية
   والإنجليزية فى نفس المكان، وزرار تحميل بيسأل الأول ينزّل أنهى نسخة.

   المحتوى كله جاى من content.js (subject.packs) — مفيش حاجة مكتوبة بالإيد هنا. */
(function () {
  'use strict';

  var params = new URLSearchParams(location.search);
  var C = window.MZ_CONTENT || { subjects: [] };
  var subjectId = params.get('subject');
  var subject = null;
  for (var i = 0; i < (C.subjects || []).length; i++) {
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
      + '<div class="card-foot"><a class="btn btn--accent" href="' + packHref(p, 'ar') + '">عرض التجميعة</a></div>'
      + '</article>';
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

  /* ---------- 2. صفحة القراءة: نفس شكل صفحة الملخص ---------- */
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

  function pagesOf(l) { return (l === 'en' ? pack.pagesEn : pack.pagesAr) || []; }
  function pdfOf(l) { return l === 'en' ? pack.pdfEn : pack.pdfAr; }

  document.body.classList.add('has-lang-float');

  root.innerHTML = '<div class="reader-head"><div>'
    + '<span class="tag tag--pack">تجميعة</span>'
    + '<h1 id="pack-title"></h1>'
    + '<p class="name-en" dir="ltr" id="pack-sub"></p>'
    + '<p class="reader-meta" id="pack-meta"></p>'
    + '</div><div class="reader-actions">'
    + '<button class="btn lang-float" type="button" id="sum-lang" aria-label="تبديل لغة التجميعة">English</button>'
    + '<button class="btn btn--accent" type="button" id="sum-download">تحميل التجميعة</button>'
    + '</div></div><article class="reader sum-pdf" id="sum-body"></article>';

  var style = document.createElement('style');
  style.setAttribute('data-sum-pdf', '');
  style.appendChild(document.createTextNode(
    '.sum-pdf{display:flex;flex-direction:column;gap:14px}'
    + '.sum-pdf-page{margin:0;border:1px solid var(--border);border-radius:12px;overflow:hidden;background:#fff}'
    + '.sum-pdf-page img{display:block;width:100%;height:auto}'));
  document.head.appendChild(style);

  function paint() {
    var en = lang === 'en';
    var body = document.getElementById('sum-body');
    var list = pagesOf(lang);
    if (body) {
      body.innerHTML = list.map(function (src, i) {
        return '<figure class="sum-pdf-page"><img src="' + esc(src) + '" alt="'
          + (en ? 'Page ' : 'صفحة ') + ar(i + 1) + '"' + (i > 1 ? ' loading="lazy"' : '') + ' decoding="async"></figure>';
      }).join('');
    }
    var title = document.getElementById('pack-title');
    if (title) title.textContent = en ? (pack.titleEn || '') : (pack.titleAr || '');
    var sub = document.getElementById('pack-sub');
    if (sub) {
      sub.textContent = en ? (pack.titleAr || '') : (pack.titleEn || '');
      sub.setAttribute('dir', en ? 'rtl' : 'ltr');
      sub.className = en ? 'reader-meta' : 'name-en';
    }
    var meta = document.getElementById('pack-meta');
    if (meta) meta.textContent = (subject.nameAr || '') + ' · ' + ar(list.length) + ' صفحة';
    var tog = document.getElementById('sum-lang');
    if (tog) {
      tog.textContent = en ? 'العربية' : 'English';
      tog.setAttribute('aria-label', en ? 'Switch the pack to Arabic' : 'تبديل لغة التجميعة إلى الإنجليزية');
    }
    document.title = (en ? (pack.titleEn || '') : (pack.titleAr || '')) + ' — مذاكرة';
  }
  paint();

  /* نفس زراير الملخص: التبديل فى المكان، والتحميل بيسأل الأول. */
  document.addEventListener('click', function (e) {
    var t = e.target;
    if (!t || !t.closest) return;
    if (t.closest('#sum-lang')) {
      e.preventDefault();
      lang = lang === 'en' ? 'ar' : 'en';
      try { history.replaceState(null, '', packHref(pack, lang)); } catch (ignore) {}
      paint();
      return;
    }
    if (t.closest('#sum-download')) {
      e.preventDefault();
      askLanguage();
    }
  }, true);

  function fileName(l) {
    var label = l === 'en' ? 'English' : 'عربي';
    return (subject.nameAr || 'رياضيات') + ' — ' + (pack.titleAr || 'تجميعة') + ' — ' + label + '.pdf';
  }
  function grab(l) {
    var src = pdfOf(l);
    if (!src) return;
    var a = document.createElement('a');
    a.href = src;
    a.setAttribute('download', fileName(l));
    a.setAttribute('rel', 'noopener');
    a.style.display = 'none';
    document.body.appendChild(a);
    a.click();
    setTimeout(function () { a.remove(); }, 0);
  }
  function askLanguage() {
    if (document.querySelector('[data-pack-dl]')) return;
    var box = document.createElement('div');
    box.className = 'dialog-backdrop';
    box.setAttribute('data-pack-dl', '');
    box.innerHTML = '<div class="dialog" role="dialog" aria-modal="true" aria-labelledby="pack-dl-title">'
      + '<h2 id="pack-dl-title">بأى نسخة تحمّل التجميعة؟</h2>'
      + '<p>ينزل ملف PDF على طول، من غير ما يفتح فى تاب جديدة.</p>'
      + '<div class="dialog-actions dialog-actions--stack">'
      + '<button class="btn btn--accent" type="button" id="pack-dl-ar">النسخة العربية</button>'
      + '<button class="btn" type="button" id="pack-dl-en">English version</button>'
      + '<button class="btn btn--ghost" type="button" id="pack-dl-no">إلغاء</button>'
      + '</div></div>';
    document.body.appendChild(box);
    function close() { box.remove(); }
    box.addEventListener('click', function (ev) { if (ev.target === box) close(); });
    document.getElementById('pack-dl-no').addEventListener('click', close);
    document.getElementById('pack-dl-ar').addEventListener('click', function () { close(); grab('ar'); });
    document.getElementById('pack-dl-en').addEventListener('click', function () { close(); grab('en'); });
  }
})();
