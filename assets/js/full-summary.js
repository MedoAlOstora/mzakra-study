/* The whole-subject summary, in one place.

   Two jobs, both driven by the content file (subject.fullSummary):
   1. On the subject page, add one entry for it at the top of the summaries tab,
      outside the per-lecture cards so the lecture list stays one card per lecture.
   2. On full-summary.html, render the whole summary inline, every section in
      order, with the language toggle and the download button the lecture
      summaries already have.

   Nothing here touches lectures, quizzes or exams. If a subject has no
   fullSummary the page shows a plain "not written yet" state and the subject
   page gets no extra entry. */
(function () {
  'use strict';

  var params = new URLSearchParams(location.search);
  var subjectId = params.get('subject');
  var C = window.MZ_CONTENT;
  if (!C || !C.subjects) return;

  var subject = null;
  for (var i = 0; i < C.subjects.length; i++) {
    if (C.subjects[i].id === subjectId) { subject = C.subjects[i]; break; }
  }
  if (!subject) return;

  var page = document.body ? document.body.getAttribute('data-page') : '';
  var full = subject.fullSummary;
  var nameAr = subject.nameAr || '';
  var nameEn = subject.nameEn || '';

  function esc(t) {
    return String(t == null ? '' : t).replace(/&/g, '&amp;').replace(/</g, '&lt;')
      .replace(/>/g, '&gt;').replace(/"/g, '&quot;');
  }
  function ar(n) {
    return String(n).replace(/[0-9]/g, function (d) { return '٠١٢٣٤٥٦٧٨٩'[d]; });
  }
  function href(sub, lang) {
    return 'full-summary.html?subject=' + encodeURIComponent(sub.id) + (lang === 'en' ? '&lang=en' : '');
  }

  /* اللغة بتتبدل جوه المحتوى بس: الصفحة نفسها (الهيدر والفوتر) بتفضل زى ما هى،
     فمفيش انعكاس للموقع كله لما حد يدوس English. */
  function setContentDir(el, l) {
    if (!el) return;
    el.setAttribute('dir', l === 'en' ? 'ltr' : 'rtl');
    el.setAttribute('lang', l);
  }

  /* Summaries that belong with the whole-subject one rather than in the
     numbered list: a lecture entry flagged hideInList (the doctor's summary in
     إدارة أعمال). They keep their own reader page and sit in this grid. */
  function extraCards(sub) {
    var list = (sub.lectures || []).filter(function (l) { return l.hasSummary && l.hideInList; });
    return list.map(function (l) {
      var pdf = l.summaryPdf && l.summaryPdf.pagesAr ? l.summaryPdf.pagesAr.length : 0;
      var tag = l.tagAr || 'ملخص';
      var titleAr = (l.summary && l.summary.titleAr) || l.titleAr || '';
      var titleEn = (l.summary && l.summary.titleEn) || l.titleEn || '';
      return '<article class="card">'
        + '<div class="card-top"><div class="card-tags"><span class="tag tag--summary">' + esc(tag) + '</span></div>'
        + (pdf ? '<span class="meta">' + ar(pdf) + ' صفحات</span>' : '') + '</div>'
        + '<h3>' + esc(titleAr) + '</h3>'
        + (titleEn ? '<p class="name-en" dir="ltr">' + esc(titleEn) + '</p>' : '')
        + '<p>' + esc(nameAr) + ' — ملخص منفصل للمادة.</p>'
        + '<div class="card-foot"><a class="btn btn--accent" href="lecture.html?subject='
        + encodeURIComponent(sub.id) + '&lecture=' + encodeURIComponent(l.n) + '&kind=summary">عرض الملخص</a></div>'
        + '</article>';
    }).join('');
  }

  /* The one-line description under the card. A maths summary is definitions,
     comparisons and formulas; a writing summary is concepts, rules and
     examples. Kept per subject so the line fits the subject it sits on. */
  var CAPTIONS = {
    'math-3': 'ملخص واحد للمادة كلها: تعريفات ومقارنات وصيغ في مكان واحد.',
    'technical-writing': 'ملخص واحد للمادة كلها: مفاهيم الكتابة وقواعدها وأمثلتها في مكان واحد.',
    'information-systems': 'ملخص واحد للمادة كلها: تعريفات ومقارنات في مكان واحد.'
  };
  function captionFor(sub) {
    return CAPTIONS[sub.id] || 'ملخص واحد للمادة كلها: المحاضرات كلها في مكان واحد.';
  }

  /* ---------- 1. entry on the subject page ---------- */
  if (page === 'subject') {
    if (!full) return;
    var tries = 0;
    (function place() {
      var panel = document.getElementById('panel-summaries');
      if (!panel) {
        if (tries++ < 60) setTimeout(place, 75);
        return;
      }
      if (panel.querySelector('[data-full-summary]')) return;
      var pdfMeta = subject.fullSummaryPdf && subject.fullSummaryPdf.pagesAr ? subject.fullSummaryPdf.pagesAr.length : 0;
      var sections = pdfMeta || full.sections || 0;
      var wrap = document.createElement('section');
      wrap.className = 'group';
      wrap.setAttribute('data-full-summary', '');
      wrap.innerHTML = '<div class="group-head"><h2>الملخص الشامل</h2>'
        + '<span class="count">المادة كلها</span></div>'
        + '<p class="group-sub">' + esc(captionFor(subject)) + '</p>'
        + '<div class="grid"><article class="card card--accent">'
        + '<div class="card-top"><div class="card-tags"><span class="tag tag--summary">ملخص شامل</span></div>'
        + '<span class="meta">' + ar(sections) + (pdfMeta ? ' صفحات' : ' أقسام') + '</span></div>'
        + '<h3>' + esc(full.titleAr) + '</h3>'
        + '<p>' + esc(nameAr) + ' — كل المحاضرات في ملخص واحد.</p>'
        + '<div class="card-foot"><a class="btn btn--accent" href="' + href(subject) + '">عرض الملخص الشامل</a></div>'
        + '</article>' + extraCards(subject) + '</div>';
      panel.appendChild(wrap);   /* below the per-lecture cards, by his request */
    })();
    return;
  }

  /* ---------- 2. the reading page ---------- */
  if (page !== 'full-summary') return;

  var root = document.getElementById('reader-root');
  if (!root) return;
  var crumb = document.getElementById('crumb-subject');
  if (crumb) {
    crumb.innerHTML = '<a href="index.html">المواد</a><span aria-hidden="true">/</span>'
      + '<a href="subject.html?subject=' + encodeURIComponent(subject.id) + '">' + esc(nameAr) + '</a>';
  }

  if (!full) {
    document.title = 'الملخص الشامل — مذاكرة';
    root.innerHTML = '<div class="empty"><span class="empty-icon">i</span>'
      + '<h1>الملخص الشامل لم يُكتب بعد</h1><p>يظهر هنا بمجرد إضافته.</p></div>';
    return;
  }

  var pdfSpec = subject.fullSummaryPdf;
  if (pdfSpec && pdfSpec.pagesAr && pdfSpec.pagesAr.length) {
    var pstyle = document.createElement('style');
    pstyle.setAttribute('data-sum-pdf', '');
    pstyle.appendChild(document.createTextNode(
      '.sum-pdf{display:flex;flex-direction:column;gap:14px}'
      + '.sum-pdf-page{margin:0;border:1px solid var(--border);border-radius:12px;overflow:hidden;background:#fff}'
      + '.sum-pdf-page img{display:block;width:100%;height:auto}'));
    document.head.appendChild(pstyle);
    var plang = params.get('lang') === 'en' ? 'en' : 'ar';
    var paintPdf = function () {
      var en = plang === 'en';
      setContentDir(root, plang);
      var t = en ? full.titleEn : full.titleAr;
      document.title = t + ' — مذاكرة';
      var list = en ? pdfSpec.pagesEn : pdfSpec.pagesAr;
      root.innerHTML = '<div class="reader-head"><div>'
        + '<span class="tag tag--summary">ملخص شامل</span>'
        + '<h1 dir="auto">' + esc(t) + '</h1>'
        + '<p class="reader-meta">' + esc(en ? nameEn : nameAr) + '</p></div>'
        + '<div class="reader-actions">'
        + '<button class="btn lang-float" type="button" id="full-lang">' + (en ? 'العربية' : 'English') + '</button>'
        + '<button class="btn btn--accent" type="button" id="full-download">تحميل الملخص</button></div></div>'
        + '<article class="reader sum-pdf">'
        + list.map(function (src, i) {
            return '<figure class="sum-pdf-page"><img src="' + src + '" alt="'
              + (en ? 'Page ' : 'صفحة ') + (i + 1) + '" loading="lazy"></figure>';
          }).join('')
        + '</article>';
      document.getElementById('full-lang').addEventListener('click', function () {
        plang = plang === 'ar' ? 'en' : 'ar';
        paintPdf();
      });
      document.getElementById('full-download').addEventListener('click', askLanguage);
    };

    /* التحميل بيسأل: عربى ولا إنجليزى، وبعدها الملف ينزل على طول. */
    function grab(l) {
      var a = document.createElement('a');
      a.href = l === 'en' ? pdfSpec.en : pdfSpec.ar;
      a.setAttribute('download', (nameAr || 'ملخص') + ' — الملخص الشامل '
        + (l === 'en' ? 'English' : 'عربي') + '.pdf');
      a.setAttribute('rel', 'noopener');
      a.style.display = 'none';
      document.body.appendChild(a);
      a.click();
      setTimeout(function () { a.remove(); }, 0);
    }
    function askLanguage() {
      if (document.querySelector('[data-full-dl]')) return;
      var box = document.createElement('div');
      box.className = 'dialog-backdrop';
      box.setAttribute('data-full-dl', '');
      box.innerHTML = '<div class="dialog" role="dialog" aria-modal="true" aria-labelledby="full-dl-title">'
        + '<h2 id="full-dl-title">بأى نسخة تحمّل الملخص الشامل؟</h2>'
        + '<p>ينزل ملف PDF على طول، من غير ما يفتح فى تاب جديدة.</p>'
        + '<div class="dialog-actions dialog-actions--stack">'
        + '<button class="btn btn--accent" type="button" id="full-dl-ar">النسخة العربية</button>'
        + '<button class="btn" type="button" id="full-dl-en">English version</button>'
        + '<button class="btn btn--ghost" type="button" id="full-dl-no">إلغاء</button>'
        + '</div></div>';
      document.body.appendChild(box);
      function close() { box.remove(); }
      box.addEventListener('click', function (ev) { if (ev.target === box) close(); });
      document.getElementById('full-dl-no').addEventListener('click', close);
      document.getElementById('full-dl-ar').addEventListener('click', function () { close(); grab('ar'); });
      document.getElementById('full-dl-en').addEventListener('click', function () { close(); grab('en'); });
    }

    paintPdf();
    return;
  }

  var lang = params.get('lang') === 'en' ? 'en' : 'ar';

  /* التحميل بيسأل الأول: النسخة العربية ولا الإنجليزية، وبعدها يفتح صفحة
     الطباعة بتاعة اللغة اللى اختارها. */
  function openPrint(l) {
    var a = document.createElement('a');
    a.href = 'full-print.html?subject=' + encodeURIComponent(subject.id) + '&lang=' + l;
    a.target = '_blank';
    a.setAttribute('rel', 'noopener');
    a.style.display = 'none';
    document.body.appendChild(a);
    a.click();
    setTimeout(function () { a.remove(); }, 0);
  }
  function askPrintLanguage() {
    if (document.querySelector('[data-full-dl]')) return;
    var box = document.createElement('div');
    box.className = 'dialog-backdrop';
    box.setAttribute('data-full-dl', '');
    box.innerHTML = '<div class="dialog" role="dialog" aria-modal="true" aria-labelledby="full-dl-title">'
      + '<h2 id="full-dl-title">بأى نسخة تحمّل الملخص الشامل؟</h2>'
      + '<p>بتفتح صفحة الطباعة، وتقدر تحفظها PDF من هناك.</p>'
      + '<div class="dialog-actions dialog-actions--stack">'
      + '<button class="btn btn--accent" type="button" id="full-dl-ar">النسخة العربية</button>'
      + '<button class="btn" type="button" id="full-dl-en">English version</button>'
      + '<button class="btn btn--ghost" type="button" id="full-dl-no">إلغاء</button>'
      + '</div></div>';
    document.body.appendChild(box);
    function close() { box.remove(); }
    box.addEventListener('click', function (ev) { if (ev.target === box) close(); });
    document.getElementById('full-dl-no').addEventListener('click', close);
    document.getElementById('full-dl-ar').addEventListener('click', function () { close(); openPrint('ar'); });
    document.getElementById('full-dl-en').addEventListener('click', function () { close(); openPrint('en'); });
  }

  function paint() {
    var en = lang === 'en';
    setContentDir(root, lang);
    var title = en ? full.titleEn : full.titleAr;
    document.title = title + ' — مذاكرة';
    var sections = full.sections || 0;
    var tables = full.tableCount || 0;
    var meta = en
      ? esc(nameEn) + ' <span class="dot">·</span> ' + sections + ' sections'
        + (tables ? ' <span class="dot">·</span> ' + tables + ' tables' : '')
      : esc(nameAr) + ' <span class="dot">·</span> ' + ar(sections) + ' أقسام'
        + (tables ? ' <span class="dot">·</span> ' + ar(tables) + ' جداول' : '');
    root.innerHTML = '<div class="reader-head"><div>'
      + '<span class="tag tag--summary">ملخص شامل</span>'
      + '<h1 id="full-title" dir="auto">' + esc(title) + '</h1>'
      + '<p class="reader-meta">' + meta + '</p></div>'
      + '<div class="reader-actions">'
      + '<button class="btn lang-float" type="button" id="full-lang">' + (en ? 'العربية' : 'English') + '</button>'
      + '<button class="btn btn--accent" type="button" id="full-download">تحميل الملخص</button>'
      + '</div></div>'
      + '<article class="reader sum" id="full-body" dir="' + (en ? 'ltr' : 'rtl') + '" lang="' + lang + '">'
      + window.MZFormat.renderBlockSet(full.blocks, lang)
      + '</article>';
    document.getElementById('full-lang').addEventListener('click', function () {
      lang = lang === 'ar' ? 'en' : 'ar';
      paint();
      try {
        history.replaceState(null, '', href(subject, lang));
      } catch (e) { /* ignore */ }
    });
    document.getElementById('full-download').addEventListener('click', askPrintLanguage);
  }

  paint();
})();
