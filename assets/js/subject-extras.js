/* حاجتين زيادة في خانة الامتحانات: ورقة الميدتيرم كماهى، والامتحانات السابقة.

   الاثنين بيتقروا من content.js:
     subject.midterm = { path, name, pages, titleAr, titleEn, tagAr, tagEn }
     subject.papers  = [{ id, year, titleAr, titleEn, metaAr, metaEn, questions[] }]

   الورقة الأصلية بتتفتح زى ما هى (PDF) فى تاب جديد مع زرار تحميل. ورقة
   الامتحان السابق بتفتح صفحة paper.html بأسئلتها وزر «إظهار الإجابة»، وملهاش
   درجات ولا محاولات ولا لوحة متصدرين. كل ده زيادة فوق اللى بيرسمه site.js،
   من غير أى تعديل على الكود المضغوط بتاعه. */
(function () {
  'use strict';

  if (document.body.getAttribute('data-page') !== 'subject') return;

  var params = new URLSearchParams(location.search);
  var subjectId = params.get('subject');
  var C = window.MZ_CONTENT || { subjects: [] };
  var subject = null, i;
  for (i = 0; i < C.subjects.length; i++) {
    if (C.subjects[i].id === subjectId) subject = C.subjects[i];
  }
  if (!subject) return;

  var hasMidterm = !!subject.midterm;
  var papers = subject.papers || [];
  /* ورقة الميدتيرم مش ورقة سابقة: هى أقرب لكويز على المحاضرات اللى قبلها،
     فبتروح مع مجموعة الكويزات مش مع مجموعة الامتحانات السابقة. */
  function isMidtermPaper(p) {
    return /midterm|ميد/i.test(String(p.id) + ' ' + String(p.tagAr) + ' ' + String(p.titleAr));
  }
  var midtermPapers = papers.filter(isMidtermPaper);
  var pastPapers = papers.filter(function (p) { return !isMidtermPaper(p); });
  /* مفيش رجوع بدري هنا: subjects تانية عندها ميدتيرم (زى OOP) ومش عندها
     لا ورقة PDF ولا امتحانات سابقة، وبرضه محتاجة كارت الميدتيرم ياخد لونه. */

  function esc(t) {
    return String(t == null ? '' : t)
      .replace(/&/g, '&amp;').replace(/</g, '&lt;')
      .replace(/>/g, '&gt;').replace(/"/g, '&quot;');
  }
  function midtermCard(m) {
    var pages = m.pages ? '<span class="meta">' + String(m.pages) + ' صفحات</span>' : '';
    return '<article class="card" data-midterm>'
      + '<div class="card-top"><div class="card-tags"><span class="tag tag--summary">'
      + esc(m.tagAr || 'امتحان الميدتيرم') + '</span></div>' + pages + '</div>'
      + '<h3>' + esc(m.titleAr) + '</h3>'
      + (m.titleEn ? '<p class="name-en" dir="ltr">' + esc(m.titleEn) + '</p>' : '')
      + '<div class="card-foot">'
      + '<a class="btn btn--accent" href="' + esc(m.path) + '" target="_blank" rel="noopener">عرض الورقة</a> '
      + '<a class="btn" href="' + esc(m.path) + '" download="' + esc(m.name || '') + '">تحميل</a>'
      + '</div></article>';
  }

  function paperCard(p) {
    var n = (p.questions || []).length;
    /* ورقة الميدتيرم بلونها هى (الكهرمانى الموجود أصلاً لكروت الميدتيرم)،
       وأوراق السنين بلون الورق البنفسجى، عشان تفرق عنهم فى القايمة. */
    var midterm = /midterm/.test(String(p.id)) || p.tagAr === 'ميدتيرم';
    return '<article class="card ' + (midterm ? 'card--midterm' : 'card--paper') + '" data-paper="' + esc(p.id) + '">'
      + '<div class="card-top"><div class="card-tags"><span class="tag tag--summary">'
      + esc(p.tagAr || ('امتحان ' + p.year)) + '</span></div>'
      + '<span class="meta">' + String(n) + ' سؤال</span></div>'
      + '<h3>' + esc(p.titleAr) + '</h3>'
      + (p.titleEn ? '<p class="name-en" dir="ltr">' + esc(p.titleEn) + '</p>' : '')
      + '<div class="card-foot"><a class="btn btn--accent" href="paper.html?subject='
      + encodeURIComponent(subject.id) + '&paper=' + encodeURIComponent(p.id)
      + '">افتح الأسئلة</a></div></article>';
  }

  /* كارت ورقة الميدتيرم وهى رايحة مع الكويزات: نفس شكل كارت الكويز،
     بس بلون الميدتيرم وبنفس صفحة الأسئلة. */
  function midtermQuizCard(p) {
    var n = (p.questions || []).length;
    return '<article class="card card--midterm" data-paper-midterm="' + esc(p.id) + '">'
      + '<div class="card-top"><div class="card-tags"><span class="tag tag--quiz">كويز</span></div>'
      + '<span class="meta">' + String(n) + ' أسئلة</span></div>'
      + '<h3>' + esc(p.titleAr) + '</h3>'
      + (p.titleEn ? '<p class="name-en" dir="ltr">' + esc(p.titleEn) + '</p>' : '')
      + '<div class="card-foot"><a class="btn btn--accent" href="paper.html?subject='
      + encodeURIComponent(subject.id) + '&paper=' + encodeURIComponent(p.id)
      + '">افتح الأسئلة</a></div></article>';
  }

  var AR_DIGITS = '٠١٢٣٤٥٦٧٨٩';
  function digits(n) {
    return String(n).replace(/[0-9]/g, function (d) { return AR_DIGITS.charAt(Number(d)); });
  }
  /* عدّاد المجموعة بالعربى زى باقى الموقع: ورقة واحدة / ورقتان / ٣ ورقات /
     ١١ ورقة، وامتحان شامل واحد / امتحانان شاملان / ٥ امتحانات شاملة. */
  function paperCount(n) {
    if (n === 1) return 'ورقة واحدة';
    if (n === 2) return 'ورقتان';
    return digits(n) + (n <= 10 ? ' ورقات' : ' ورقة');
  }
  function examCount(n) {
    if (n === 1) return 'امتحان شامل واحد';
    if (n === 2) return 'امتحانان شاملان';
    return digits(n) + (n <= 10 ? ' امتحانات شاملة' : ' امتحانًا شاملًا');
  }
  /* ورقة ملهاش درجات، وامتحان سابق مسجّل ليه درجات ولوحة متصدرين: الشرح تحت
     عنوان المجموعة بيتغيّر لو الاتنين موجودين مع بعض. */
  var PAPERS_NOTE = 'أوراق الامتحانات السابقة زى ما هى: الأسئلة ومعاها زر إظهار الإجابة. '
    + 'مفيش درجات ولا محاولات ولا لوحة متصدرين.';
  var PAPERS_NOTE_MIXED = 'أوراق الامتحانات السابقة زى ما هى: الأسئلة ومعاها زر إظهار الإجابة. '
    + 'اللى عليها درجات بتتصحح وبتتحفظ نتيجتها فى لوحة المتصدرين، واللى ملهاش درجات مفيش عليها تسجيل.';

  function papersGroup() {
    if (!pastPapers.length) return '';
    return '<section class="group" data-papers><div class="group-head"><h2>امتحانات سابقة</h2>'
      + '<span class="count">' + paperCount(pastPapers.length) + '</span></div>'
      + '<div class="grid">' + pastPapers.map(paperCard).join('') + '</div></section>';
  }

  /* العدّاد جنب تبويب الامتحانات بيرسمه site.js من الكويزات والامتحانات الشاملة
     بس، فبنزوّد عليه ورقة الميدتيرم والامتحانات السابقة عشان الرقم يطابق الكروت. */
  function bumpExamsCount() {
    var el = document.querySelector('#tab-exams .tab-count');
    /* مادة عندها أوراق سابقة بس (من غير كويزات ولا امتحانات شاملة) مش بيترسم
       لتبويب الامتحانات عدّاد أصلاً، فبنعمله هنا عشان الرقم يبان. */
    if (!el) {
      var added0 = (hasMidterm ? 1 : 0) + pastPapers.length;
      var tab0 = document.getElementById('tab-exams');
      if (!added0 || !tab0) return;
      el = document.createElement('span');
      el.className = 'tab-count';
      tab0.appendChild(el);
      el.textContent = String(added0);
      el.setAttribute('data-bumped', '1');
      return;
    }
    var plain = String(el.textContent).replace(/[٠-٩]/g, function (d) {
      return String('٠١٢٣٤٥٦٧٨٩'.indexOf(d));
    });
    var base = parseInt(plain, 10);
    if (isNaN(base)) return;
    var added = (hasMidterm ? 1 : 0) + pastPapers.length;
    if (el.getAttribute('data-bumped') === '1') return;
    el.textContent = String(base + added);
    el.setAttribute('data-bumped', '1');
  }

  /* بطاقة الميدتيرم بتاخد لون وحدود مختلفة عن كويزات المحاضرات.
     site.js بيرسم كارت الميدتيرم زى أى كويز (امتحان شكله quiz)، فبنلاقى
     الكارت من اللينك بتاعه ونضيف عليه كلاس card--midterm. */
  function markMidterms() {
    var finals = subject.finals || [];
    finals.forEach(function (f) {
      var isMid = /mid|ميد/i.test(String(f.id) + ' ' + String(f.key) + ' ' + String(f.titleAr) + ' ' + String(f.titleEn));
      if (!isMid) return;
      /* الكارت بيوصّل لصفحة الامتحان بلينك مشفّر (exam%3D...)، فبنفك التشفير
         قبل ما نقارن بالـ id. */
      var links = document.querySelectorAll('#panel-exams a[href]');
      for (var i = 0; i < links.length; i++) {
        var href = links[i].getAttribute('href') || '';
        try { href = decodeURIComponent(href); } catch (e) {}
        if (href.indexOf('exam=' + f.id) < 0) continue;
        var card = links[i].closest('.card');
        if (card) card.classList.add('card--midterm');
      }
    });
  }

  /* كروت بنك الأسئلة ليها لون مختلف برضه، زى الميدتيرم والامتحانات السابقة. */
  function markBanks() {
    var finals = subject.finals || [];
    finals.forEach(function (f) {
      var isBank = /bank|بنك/i.test(String(f.id) + ' ' + String(f.key) + ' ' + String(f.titleAr) + ' ' + String(f.titleEn));
      if (!isBank) return;
      var links = document.querySelectorAll('#panel-exams a[href]');
      for (var i = 0; i < links.length; i++) {
        var href = links[i].getAttribute('href') || '';
        try { href = decodeURIComponent(href); } catch (e) {}
        if (href.indexOf('exam=' + f.id) < 0) continue;
        var card = links[i].closest('.card');
        if (card) card.classList.add('card--bank');
      }
    });
  }

  /* امتحانات سابقة مسجّلة كامتحانات عادية (ليها درجات ولوحة متصدرين) — زي
     امتحانى الكتابة التقنية ٢٠٢٥ و٢٠٢٦. بتاخد لون الأوراق السابقة نفسه
     (card--paper) عشان تتعرف من نظرة، وبتفضل امتحانات شغالة عادى. */
  function markPastExams() {
    var finals = subject.finals || [];
    finals.forEach(function (f) {
      if (!f.pastPaper) return;
      var links = document.querySelectorAll('#panel-exams a[href]');
      for (var i = 0; i < links.length; i++) {
        var href = links[i].getAttribute('href') || '';
        try { href = decodeURIComponent(href); } catch (e) {}
        if (href.indexOf('exam=' + f.id) < 0) continue;
        var card = links[i].closest('.card');
        if (card) {
          card.classList.add('card--paper');
          /* ورقة ليها وسم خاص بيها (امتحان ٢٠٢٦ / ٢٠٢٥) بتحتفظ بيه. */
          var tag = card.querySelector('.tag');
          if (tag && !f.tagAr) tag.textContent = 'امتحان سابق';
        }
      }
    });
  }

  /* وسم الكارت بيبقى من نص الورقة لو الورقة ليها tagAr: امتحانا إدارة أعمال
     السنة اتنين مش امتحانات شاملة، فبياخدوا وسم السنة بتاعتهم بدل الوسم
     العام اللى site.js بيحطه لكل امتحان نهائي. */
  function markTags() {
    var finals = subject.finals || [];
    finals.forEach(function (f) {
      if (!f.tagAr) return;
      var links = document.querySelectorAll('#panel-exams a[href]');
      for (var i = 0; i < links.length; i++) {
        var href = links[i].getAttribute('href') || '';
        try { href = decodeURIComponent(href); } catch (e) {}
        if (href.indexOf('exam=' + f.id) < 0) continue;
        var card = links[i].closest('.card');
        var tag = card && card.querySelector('.tag');
        if (tag) tag.textContent = f.tagAr;
      }
    });
  }

  /* امتحانات سابقة مسجّلة كامتحان (ليها مفتاح ودرجات ولوحة متصدرين) — زى
     امتحانى الكتابة التقنية ٢٠٢٥ و٢٠٢٦ — و Mohamed عايزها تظهر فى مجموعة
     «امتحانات سابقة»: بننقل كارت الامتحان زى ما هو، بنفس اللينك ونفس المفتاح،
     من مجموعة «امتحانات شاملة» للمجموعة التانية. مفيش أى حاجة بتتغير فى
     المحاولات ولا الدرجات، لأن الصفحة اللى بيفتحها الكارت هى هى.
     المادة اللى تفعّل ده عليها pastFinalsInPapers: true فى content.js. */
  function relocatePastFinals() {
    if (!subject.pastFinalsInPapers) return;
    var panel = document.getElementById('panel-exams');
    if (!panel) return;
    var finals = (subject.finals || []).filter(function (f) { return f.pastPaper; });
    if (!finals.length) return;

    var group = panel.querySelector('[data-papers]');
    var grid = group && group.querySelector('.grid');
    var moved = [];
    finals.forEach(function (f) {
      var links = panel.querySelectorAll('a[href]');
      for (var i = 0; i < links.length; i++) {
        var href = links[i].getAttribute('href') || '';
        try { href = decodeURIComponent(href); } catch (e) {}
        if (href.indexOf('exam=' + f.id) < 0) continue;
        var card = links[i].closest('.card');
        if (card && (!grid || !grid.contains(card))) {
          moved.push({ card: card, year: Number(f.year) || 0 });
        }
        break;
      }
    });
    if (!moved.length) return;

    if (!group) {
      panel.insertAdjacentHTML('beforeend', papersGroup());
      group = panel.querySelector('[data-papers]');
      grid = group && group.querySelector('.grid');
    }
    if (!grid) return;

    /* الترتيب فى المجموعة بالأحدث: كروت الأوراق سنة كتابها من paper.year،
       وكروت الامتحانات اللى اتنقلت سنة الامتحان نفسها. بنعيد ترتيب الكل عشان
       «٢٠٢٧ أهلية» تطلع فوق ٢٠٢٦ و٢٠٢٥ مش تحتهم. */
    var items = [];
    Array.prototype.forEach.call(grid.children, function (el) {
      if (!el.classList || !el.classList.contains('card')) return;
      var pid = el.getAttribute('data-paper'), yr = 0, k;
      if (pid) {
        for (k = 0; k < papers.length; k++) if (papers[k].id === pid) yr = Number(papers[k].year) || 0;
      }
      items.push({ el: el, year: yr });
    });
    moved.forEach(function (m) { items.push({ el: m.card, year: m.year }); });
    items.sort(function (a, b) { return b.year - a.year; });
    items.forEach(function (it) { grid.appendChild(it.el); });

    var count = group.querySelector('.count');
    if (count) count.textContent = paperCount(grid.querySelectorAll('.card').length);

    /* مجموعة «امتحانات شاملة» بقت ناقصة بعدد الكروت اللى اتنقلت. */
    var comp = null;
    Array.prototype.forEach.call(panel.querySelectorAll('section.group'), function (sec) {
      var h = sec.querySelector('h2');
      if (h && String(h.textContent).replace(/\s+/g, ' ').indexOf('امتحانات شاملة') >= 0) comp = sec;
    });
    if (!comp) return;
    var badge = comp.querySelector('.count');
    if (badge) badge.textContent = examCount(comp.querySelectorAll('.grid .card').length);
  }

  /* بنوك الأسئلة اللى مسجّلة scope: quiz بتظهر فى مجموعة الكويزات. المادة اللى
     عليها banksInFinals: true (OOP) بتتنقل كروتها لمجموعة «امتحانات شاملة»
     زى ما هى: نفس الكارت ونفس اللينك ونفس المحتوى، من غير أى تغيير غير مكانه. */
  function moveBanksToFinals() {
    if (!subject.banksInFinals) return;
    var panel = document.getElementById('panel-exams');
    if (!panel) return;
    var comp = null;
    Array.prototype.forEach.call(panel.querySelectorAll('section.group'), function (sec) {
      var h = sec.querySelector('h2');
      if (h && String(h.textContent).replace(/\s+/g, ' ').indexOf('امتحانات شاملة') >= 0) comp = sec;
    });
    if (!comp) return;
    var grid = comp.querySelector('.grid');
    if (!grid) return;
    var moved = 0;
    (subject.finals || []).forEach(function (f) {
      if (f.scope !== 'quiz') return;
      if (!/bank|بنك/i.test(String(f.id) + ' ' + String(f.titleAr) + ' ' + String(f.titleEn))) return;
      var links = panel.querySelectorAll('a[href]');
      for (var i = 0; i < links.length; i++) {
        var href = links[i].getAttribute('href') || '';
        try { href = decodeURIComponent(href); } catch (e) {}
        if (href.indexOf('exam=' + f.id) < 0) continue;
        var card = links[i].closest('.card');
        if (card && !grid.contains(card)) { grid.appendChild(card); moved++; }
        break;
      }
    });
    if (!moved) return;
    var badge = comp.querySelector('.count');
    if (badge) badge.textContent = examCount(grid.querySelectorAll('.card').length);
  }

  /* السطر اللى فوق التابات بيحسب الملخصات من المحاضرات بس، والامتحانات من
     الكويزات والامتحانات الشاملة بس، فماكانش بيطابق كروت التابات: كارت
     «الملخص الشامل» وكروت hideInList مالهمش عد، والميدتيرم والأوراق السابقة
     كمان. هنا بنعيد كتابة السطر من نفس اللى الكروت بتعرضه، وبنظبط عدّاد
     تاب الملخصات على عدد كروته. */
  var FORMS = {
    exam: ['امتحان واحد', 'امتحانان', 'امتحانات', 'امتحانًا'],
    paper: ['امتحان سابق واحد', 'امتحانان سابقان', 'امتحانات سابقة', 'امتحانًا سابقًا']
  };
  function phr(n, key) {
    var f = FORMS[key];
    if (n === 1) return f[0];
    if (n === 2) return f[1];
    if (n >= 3 && n <= 10) return n + ' ' + f[2];
    return n + ' ' + f[3];
  }
  function syncCounts() {
    var sumPanel = document.getElementById('panel-summaries');
    var sumCards = sumPanel ? sumPanel.querySelectorAll('.card').length : 0;
    if (sumCards) {
      var badge = document.querySelector('#tab-summaries .tab-count');
      var tab = document.getElementById('tab-summaries');
      if (!badge && tab) {
        badge = document.createElement('span');
        badge.className = 'tab-count';
        tab.appendChild(badge);
      }
      if (badge && String(badge.textContent) !== String(sumCards)) badge.textContent = String(sumCards);
    }

    var sub = document.getElementById('sub');
    if (!sub) return;
    var lectures = (subject.lectures || []).filter(function (l) { return l.file; }).length
      || subject.lectureCount || 0;
    var quizzes = (subject.lectures || []).filter(function (l) { return l.quiz; }).length
      + (subject.finals || []).filter(function (f) { return f.scope === 'quiz'; }).length;
    var finals = (subject.finals || []).filter(function (f) { return f.scope !== 'quiz' && !f.pastPaper; }).length;
    /* امتحانات سابقة مسجّلة كامتحانات بدرجات (إدارة أعمال ٢٠٢٥ و٢٠٢٦، الكتابة
       التقنية) بتتحسب مع الأوراق السابقة زى ما كارت المادة بيحسبها. */
    var pastFinals = (subject.finals || []).filter(function (f) { return f.scope !== 'quiz' && f.pastPaper; }).length;
    var paperCards = papers.length + pastFinals;
    var essays = window.MZPractice ? window.MZPractice.count(subject.id) : 0;

    var parts = [subject.book ? 'كتاب المادة' : lectures + ' محاضرات'];
    parts.push(sumCards ? sumCards + ' ملخصات' : 'لا ملخصات بعد');
    if (quizzes) parts.push(quizzes + ' كويزات');
    if (finals) parts.push(phr(finals, 'exam'));
    if (hasMidterm) parts.push('ورقة الميدتيرم');
    if (paperCards) parts.push(phr(paperCards, 'paper'));
    if (essays) parts.push(essays + ' أسئلة مقالية');
    var text = parts.join(' · ');
    if (sub.textContent !== text) sub.textContent = text;
  }

  var tries = 0;
  (function place() {
    var panel = document.getElementById('panel-exams');
    if (!panel) {
      if (tries++ < 40) setTimeout(place, 75);
      return;
    }
    if (hasMidterm && !panel.querySelector('[data-midterm]')) {
      var groups = panel.querySelectorAll('section.group');
      var grid = groups.length ? groups[0].querySelector('.grid') : null;
      if (grid) grid.insertAdjacentHTML('beforeend', midtermCard(subject.midterm));
    }
    if (midtermPapers.length && !panel.querySelector('[data-paper-midterm]')) {
      var mgroups = panel.querySelectorAll('section.group');
      var mgrid = mgroups.length ? mgroups[0].querySelector('.grid') : null;
      if (mgrid) mgrid.insertAdjacentHTML('beforeend', midtermPapers.map(midtermQuizCard).join(''));
    }
    if (pastPapers.length && !panel.querySelector('[data-papers]')) {
      panel.insertAdjacentHTML('beforeend', papersGroup());
    }
    bumpExamsCount();
    markMidterms();
    markBanks();
    markPastExams();
    markTags();
    moveBanksToFinals();
    relocatePastFinals();
    /* كروت الملخصات بيتأخروا لحظة (full-summary.js بيضيف كارت الملخص الشامل
       بعد الرسم)، فبنعيد المزامنة كام مرة لحد ما الكروت تستقر. */
    [0, 120, 350, 700, 1200].forEach(function (d) {
      setTimeout(function () { moveBanksToFinals(); relocatePastFinals(); syncCounts(); }, d);
    });
  })();
})();
