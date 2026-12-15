/* Print-ready version of the whole-subject summary.
   Same layout as the lecture summary print page, driven by subject.fullSummary. */
(function () {
  'use strict';
  var fmt = window.MZFormat;
  var esc = fmt.esc;
  var C = window.MZ_CONTENT || { subjects: [] };
  var params = new URLSearchParams(location.search);
  var subjectId = params.get('subject');
  var lang = params.get('lang') === 'en' ? 'en' : 'ar';
  var en = lang === 'en';
  var root = document.getElementById('print-root');

  var subject = null;
  for (var i = 0; i < (C.subjects || []).length; i++) {
    if (C.subjects[i].id === subjectId) { subject = C.subjects[i]; break; }
  }
  var full = subject && subject.fullSummary;

  if (!full) {
    root.innerHTML = '<p>الملخص الشامل غير موجود.</p>';
    return;
  }

  var dir = en ? 'ltr' : 'rtl';
  document.documentElement.setAttribute('dir', dir);
  document.documentElement.setAttribute('lang', lang);
  document.title = (en ? full.titleEn : full.titleAr) || 'ملخص شامل';

  var sections = full.sections || 0;
  var tables = full.tableCount || 0;
  var meta = esc(en ? subject.nameEn : subject.nameAr) + ' · '
    + (en ? 'whole subject' : 'المادة كلها') + ' · '
    + (en ? sections + ' sections' : sections + ' أقسام')
    + (tables ? (en ? ' · ' + tables + ' tables' : ' · ' + tables + ' جداول') : '');

  root.innerHTML = '<header class="pr-head"><div class="pr-brand">'
    + '<span class="pr-mark" aria-hidden="true">ذ</span>'
    + '<span class="pr-brand-name">مذاكرة</span></div>'
    + '<div class="pr-meta">' + meta + '</div></header>'
    + '<h1 class="pr-title">' + esc(en ? full.titleEn : full.titleAr) + '</h1>'
    + '<p class="pr-sub">' + (en ? 'Lectures 1, 2, 3, 4, 5, 6 and 8'
      : 'المحاضرات ١، ٢، ٣، ٤، ٥، ٦، ٨') + '</p>'
    + '<div class="pr-body" dir="' + dir + '">'
    + fmt.renderBlockSet(full.blocks, lang) + '</div>';

  if (params.get('noprint') !== '1') {
    if (document.fonts && document.fonts.ready) {
      document.fonts.ready.then(function () { setTimeout(function () { window.print(); }, 350); });
    } else {
      setTimeout(function () { window.print(); }, 350);
    }
  }
})();
