/* امتحان سابق — ورقة أسئلة مقالية بإجاباتها النموذجية.

   تُقرأ الورقة من subject.papers في content.js: العنوان بالعربى والإنجليزى،
   وبيانات الورقة الأصلية، وقايمة أسئلة كل واحد فيها question{ar,en} و
   modelAnswer{ar,en}.

   الأسئلة بتفتح بالإنجليزى زى باقى بنك المقال، مع زر عائم «العربية» بيقلب
   الصفحة كلها. كل سؤال فيه زر «إظهار الإجابة» بيظهر الحل النموذجى ويخفيه.
   الورقة مش امتحان على الموقع: مفيش درجات ولا محاولات ولا لوحة متصدرين. */
(function () {
  'use strict';

  var params = new URLSearchParams(location.search);
  var subjectId = params.get('subject');
  var paperId = params.get('paper');
  var C = window.MZ_CONTENT || { subjects: [] };

  var subject = null, paper = null, i;
  for (i = 0; i < C.subjects.length; i++) {
    if (C.subjects[i].id === subjectId) subject = C.subjects[i];
  }
  if (subject) {
    var list = subject.papers || [];
    for (i = 0; i < list.length; i++) if (list[i].id === paperId) paper = list[i];
  }

  var root = document.getElementById('paper-root');
  if (!root) return;
  if (!paper) {
    root.innerHTML = '<p class="meta">الورقة دى مش موجودة على الموقع.</p>';
    return;
  }

  var lang = 'en';

  function esc(t) {
    return String(t == null ? '' : t)
      .replace(/&/g, '&amp;').replace(/</g, '&lt;')
      .replace(/>/g, '&gt;').replace(/"/g, '&quot;');
  }
  function pick(pair) {
    if (!pair) return '';
    return pair[lang] || pair.ar || pair.en || '';
  }
  function String(n) {
    return String(n).replace(/[0-9]/g, function (d) { return '٠١٢٣٤٥٦٧٨٩'[d]; });
  }

  document.title = pick({ ar: paper.titleAr, en: paper.titleEn }) + ' — مذاكرة';
  var tAr = document.getElementById('paper-title');
  var tEn = document.getElementById('paper-title-en');
  var meta = document.getElementById('paper-meta');
  if (tAr) tAr.textContent = paper.titleAr;
  if (tEn) tEn.textContent = paper.titleEn;
  if (meta) meta.textContent = pick({ ar: paper.metaAr, en: paper.metaEn });

  var crumb = document.getElementById('crumb-paper');
  if (crumb && subject) {
    crumb.innerHTML = '<a href="index.html">المواد</a><span aria-hidden="true">/</span>'
      + '<a href="subject.html?subject=' + encodeURIComponent(subject.id) + '&tab=exams">'
      + esc(subject.nameAr) + '</a>';
  }

  function body() {
    var qs = paper.questions || [];
    var head = lang === 'en'
      ? '<p class="group-sub">Read the question, try it yourself, then press «Show answer». '
        + 'This is a past paper, not a site exam: no marks, no attempt and no leaderboard.</p>'
      : '<p class="group-sub">اقرأ السؤال وحاول تحله بنفسك، وبعدين اضغط «إظهار الإجابة». '
        + 'دى ورقة امتحان سابقة مش امتحان على الموقع: مفيش درجات ولا محاولة ولا لوحة متصدرين.</p>';

    var html = '<section class="group"><div class="group-head"><h2>'
      + (lang === 'en' ? 'Questions and answers' : 'الأسئلة والإجابات')
      + '</h2><span class="count">' + (lang === 'en' ? qs.length + ' questions' : String(qs.length) + ' سؤال')
      + '</span></div>' + head;

    qs.forEach(function (q, n) {
      var id = 'q' + (n + 1);
      var label = (lang === 'en' ? 'Question ' : 'سؤال ') + q.no;
      var dir = lang === 'en' ? 'ltr' : 'rtl';
      html += '<article class="panel" style="margin-bottom:12px">'
        + '<div class="card-top"><div class="card-tags"><span class="tag tag--summary">'
        + esc(label) + '</span></div></div>'
        + '<p dir="' + dir + '" style="margin:8px 0 14px;line-height:1.8">'
        + esc(pick(q.question)) + '</p>'
        + '<button class="btn btn--accent" type="button" data-sol="' + id
        + '" aria-expanded="false">' + (lang === 'en' ? 'Show answer' : 'إظهار الإجابة') + '</button>'
        + '<div id="sol-' + id + '" hidden style="margin-top:14px;padding:14px 16px;'
        + 'border-radius:12px;background:rgba(127,127,127,.10);line-height:1.9;white-space:pre-wrap" dir="'
        + dir + '">' + esc(pick(q.modelAnswer)) + '</div>'
        + '</article>';
    });

    return html + '</section>';
  }

  function paint() {
    root.innerHTML = body();
    var btn = document.getElementById('paper-lang');
    if (btn) btn.textContent = lang === 'en' ? 'العربية' : 'English';
  }

  document.addEventListener('click', function (e) {
    var t = e.target;
    if (!t || !t.closest) return;
    var toggle = t.closest('[data-sol]');
    if (toggle) {
      var box = document.getElementById('sol-' + toggle.getAttribute('data-sol'));
      if (!box) return;
      var open = !box.hasAttribute('hidden');
      if (open) {
        box.setAttribute('hidden', '');
        toggle.textContent = lang === 'en' ? 'Show answer' : 'إظهار الإجابة';
        toggle.setAttribute('aria-expanded', 'false');
      } else {
        box.removeAttribute('hidden');
        toggle.textContent = lang === 'en' ? 'Hide answer' : 'إخفاء الإجابة';
        toggle.setAttribute('aria-expanded', 'true');
      }
      return;
    }
    if (t.closest('#paper-lang')) {
      lang = lang === 'en' ? 'ar' : 'en';
      paint();
    }
  });

  var langBtn = document.getElementById('paper-lang');
  if (!langBtn) {
    langBtn = document.createElement('button');
    langBtn.id = 'paper-lang';
    langBtn.type = 'button';
    langBtn.className = 'btn lang-float';
    document.body.appendChild(langBtn);
    document.body.classList.add('has-lang-float');
  }

  paint();
})();
