/* امتحان سابق — ورقة أسئلة بإجاباتها.

   تُقرأ من subject.papers في content.js. كل ورقة فيها قايمة أسئلة، وكل سؤال
   نوعه واحد من:
     mcq   اختيار من متعدد: بياخد درجة، وبيتصحح لما تضغط «صحّح الامتحان»
     tf    صح/غلط: بياخد درجة، وبيتصحح بنفس الزرار
     short سؤال قصير: زر «عرض الحل» ومفيش درجات
     essay سؤال مقالى: زر «عرض الحل» ومفيش درجات

   الدرجات على الأسئلة اللى بتتصحح آليًا بس. الورقة مش امتحان على الموقع:
   مفيش محاولة بتتسجل، ومفيش نتيجة بتروح للباك إند، ومفيش لوحة متصدرين.

   الأسئلة بتفتح بالإنجليزى زى باقى بنك المقال، مع زر عائم «العربية». */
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

  /* الأوراق السابقة مش بتتسجل خلاص: مفيش محاولات ولا سجل، ومفيش صفوف ليها
     فى «تقدمى». اللى كان محفوظ على الجهاز من قبل بيتشال هنا مرة واحدة. */
  try { localStorage.removeItem('mzakra-papers'); } catch (e) {}

  var lang = 'en';
  var answers = {};
  var openSols = {};
  var graded = false;
  var lastResult = null;

  function esc(t) {
    return String(t == null ? '' : t)
      .replace(/&/g, '&amp;').replace(/</g, '&lt;')
      .replace(/>/g, '&gt;').replace(/"/g, '&quot;');
  }
  /* نص السؤال والإجابة بيتكتب باللاتيك زى باقى الموقع، فبيمر على نفس المنسّق
     (MZFormat) بدل ما يطلع خام. لو المنسّق مش محمّل بيرجع للنص العادى. */
  function fmt(t) {
    if (window.MZFormat && window.MZFormat.prose) return window.MZFormat.prose(t);
    return esc(t);
  }
  function fmtInline(t) {
    if (window.MZFormat && window.MZFormat.inline) return window.MZFormat.inline(t);
    return esc(t);
  }
  function pick(pair) {
    if (!pair) return '';
    return pair[lang] || pair.ar || pair.en || '';
  }
  function t(en, arText) {
    return lang === 'en' ? en : arText;
  }
  /* الإجابة ممكن تكون واحدة (modelAnswer) أو إجابتين موسومتين (solutions):
     مختصرة وموسّعة، وكل واحدة بعنوانها. والكود جوه أي إجابة لو محصور بين
     ``` بيتعرض فى بلوك كود زى باقى الموقع بدل نص عادى. */
  function answerText(text) {
    var parts = String(text == null ? '' : text).split('```');
    var out = '', i, chunk;
    for (i = 0; i < parts.length; i++) {
      chunk = parts[i];
      if (i % 2 === 1) {
        chunk = chunk.replace(/^[A-Za-z0-9+#]*\n/, '').replace(/\s+$/, '');
        if (chunk) out += '<pre class="paper-code" dir="ltr">' + esc(chunk) + '</pre>';
      } else if (chunk.trim()) {
        out += '<div class="sol-text">' + fmt(chunk) + '</div>';
      }
    }
    return out;
  }
  function answerBody(q) {
    var list = q.solutions;
    if (!list || !list.length) return answerText(pick(q.modelAnswer));
    var out = '', i;
    for (i = 0; i < list.length; i++) {
      out += '<div class="sol-part">'
        + '<div class="sol-label">' + esc(pick(list[i].label)) + '</div>'
        + answerText(pick(list[i].text)) + '</div>';
    }
    return out;
  }
  function typeOf(q) {
    if (q.type) return q.type;
    return q.choices ? 'mcq' : 'essay';
  }
  var MARK_RE = /[\[\(]\s*([٠-٩0-9]+)\s*(?:درجة|درجات|درجه|mark|marks)\s*[\]\)]/;
  function printedMark(q) {
    var qq = q.question || {};
    var m = String(qq[lang] || '').match(MARK_RE) || String(qq.ar || '').match(MARK_RE)
      || String(qq.en || '').match(MARK_RE);
    return m ? m[1] : '';
  }
  function scored(q) {
    var ty = typeOf(q);
    return ty === 'mcq' || ty === 'tf';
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

  var qs = paper.questions || [];
  var objective = qs.filter(scored);
  var objectiveMarks = objective.reduce(function (n, q) { return n + (Number(q.marks) || 0); }, 0);
  /* ورقة ممكن تتنشر من غير إجابات نموذجية (زى ورقة مطبوعة مش فيها حلول).
     ساعتها مفيش زر «عرض الحل» خالص بدل ما يفتح صندوق فاضى. */
  function hasAnswer(q) {
    if (q.solutions && q.solutions.length) return true;
    return !!(q.modelAnswer && (q.modelAnswer.ar || q.modelAnswer.en));
  }
  var anyAnswer = qs.some(hasAnswer);

  function head() {
    /* الوصلة بتتحكى على اللى فى الورقة فعلًا: ورقة مقالية بس متكلمش عن
       «صحّح الامتحان»، وورقة اختيارى بس متكلمش عن «عرض الحل». */
    var hasObjective = objective.length > 0;
    var hasWritten = qs.some(function (q) { return !scored(q); });
    var tail = lang === 'en'
      ? ' This is a past paper, not a site exam: nothing is recorded and there is no leaderboard.'
      : ' دى ورقة امتحان سابقة مش امتحان على الموقع: مفيش حاجة بتتسجل ومفيش لوحة متصدرين.';
    var lead = '';
    if (hasObjective) {
      lead += lang === 'en'
        ? 'Answer the multiple-choice and true/false questions, then press «Check answers».'
        : 'جاوب أسئلة الاختيار وصح/غلط وبعدين اضغط «صحّح الامتحان».';
    }
    if (hasWritten) {
      if (lead) lead += ' ';
      lead += !anyAnswer
        ? (lang === 'en'
          ? 'The written questions are not graded here, and this paper prints no model answers.'
          : 'الأسئلة المكتوبة مش بتتصحح على الموقع، والورقة دى مش مطبوعة بإجابات نموذجية.')
        : (lang === 'en'
          ? 'The written questions are not graded here: press «Show answer» to read the model answer.'
          : 'الأسئلة المكتوبة مش بتتصحح على الموقع: اضغط «عرض الحل» تشوف الإجابة النموذجية.');
    }
    var intro = lead ? lead + tail : tail.trim();

    var scoreLine = objective.length
      ? '<p class="meta" id="paper-score">' + t('Marks on the auto-graded questions: ', 'درجات الأسئلة اللى بتتصحح آليًا: ')
        + objectiveMarks + ' ' + t('marks', 'درجة') + ' · ' + objective.length + ' ' + t('questions', 'سؤال')
        + '</p>'
      : '';

    /* الورقة الأصلية وحلها لو موجودين: زرار تحميل لكل ملف.
       الترتيب على طول: الورقة الأصلية الأول وبعدها الحل، واتجاه السطر بيتبع
       لغة الصفحة عشان «الأول» يبقى الأول فعلاً فى العين مش فى الـDOM بس. */
    var filesLine = (paper.files && paper.files.length)
      ? '<div class="paper-files" dir="' + (lang === 'en' ? 'ltr' : 'rtl') + '">'
        + paper.files.map(function (f) {
          /* الورقة الأصلية هى الزرار الواضح (أخضر بعرض السطر)، وأى ملف تانى
             (زى الحل) بيبقى زرار عادى تحته. */
          var primary = !!f.primary;
          /* ورقة عليها أكتر من ملف: الزرارين جنب بعض، فالورقة الأصلية بتاخد
             اللون بس من غير ما تاخد السطر كله. */
          var cls = primary ? ' btn--accent' + (paper.inlineFiles ? '' : ' btn--block') : '';
          return '<a class="btn' + cls
            + '" href="' + esc(f.path) + '" download>'
            + (primary && window.MZ && MZ.icons && MZ.icons.download ? MZ.icons.download : '')
            + esc(pick({ ar: f.ar, en: f.en })) + '</a>';
        }).join('') + '</div>'
      : '';

    return '<section class="group"><div class="group-head"><h2>'
      + t('Questions', 'الأسئلة') + '</h2><span class="count">' + qs.length + ' '
      + t('questions', 'سؤال') + '</span></div>'
      + (paper.noteAr || paper.noteEn
        ? '<p class="group-sub" dir="auto">' + esc(pick({ ar: paper.noteAr, en: paper.noteEn })) + '</p>'
        : '')
      + '<p class="group-sub" dir="' + (lang === 'en' ? 'ltr' : 'rtl') + '">' + intro + '</p>'
      + scoreLine + filesLine;
  }

  function choiceList(q, idx) {
    var ch = q.choices || { ar: [], en: [] };
    var arr = (lang === 'en' ? ch.en : ch.ar) || ch.ar || [];
    var name = 'q' + idx;
    var cdir = lang === 'en' ? 'ltr' : 'rtl';
    var html = '<div class="paper-choices">';
    arr.forEach(function (c, ci) {
      html += '<label class="paper-choice" data-ci="' + ci + '" dir="' + cdir + '">'
        + '<input type="radio" name="' + name + '" value="' + ci + '"'
        + (answers[idx] === ci ? ' checked' : '') + '>'
        + '<span>' + fmtInline(c) + '</span></label>';
    });
    return html + '</div>';
  }

  function tfList(idx) {
    var opts = lang === 'en' ? ['True', 'False'] : ['صح', 'غلط'];
    var tdir = lang === 'en' ? 'ltr' : 'rtl';
    var html = '<div class="paper-choices">';
    opts.forEach(function (c, ci) {
      var v = ci === 0 ? 'true' : 'false';
      html += '<label class="paper-choice" data-ci="' + ci + '" dir="' + tdir + '">'
        + '<input type="radio" name="q' + idx + '" value="' + v + '"'
        + (answers[idx] === v ? ' checked' : '') + '>'
        + '<span>' + fmtInline(c) + '</span></label>';
    });
    return html + '</div>';
  }

  function body() {
    var html = head();
    qs.forEach(function (q, n) {
      var ty = typeOf(q);
      var id = 'q' + (n + 1);
      var label = (lang === 'en' ? 'Question ' : 'سؤال ') + (q.no || (n + 1));
      var dir = lang === 'en' ? 'ltr' : 'rtl';
      /* الورقة المطبوعة ساعات بتطبع درجة السؤال جوه نصه، زى «[٢٠ درجة]».
         بنعرضها زى ما هى مطبوعة، ومن غير ما نعدّها على الموقع. */
      var printed = printedMark(q);
      var mdir = lang === 'en' ? 'ltr' : 'rtl';
      function markWord(v) { return String(v) === '1' ? t('mark', 'درجة') : t('marks', 'درجة'); }
      var marksTxt = scored(q)
        ? '<span class="meta" dir="' + mdir + '">' + (Number(q.marks) || 0) + ' ' + markWord(Number(q.marks) || 0) + '</span>'
        : (printed ? '<span class="meta" dir="' + mdir + '">' + printed + ' ' + markWord(printed) + '</span>' : '');

      html += '<article class="panel' + (scored(q) ? ' paper-q--scored' : ' paper-q--open')
        + '" style="margin-bottom:12px" data-q="' + n + '">'
        + '<div class="card-top"><div class="card-tags"><span class="tag tag--summary">'
        + esc(label) + '</span></div>' + marksTxt + '</div>'
        + '<div class="paper-q" dir="' + dir + '" style="margin:8px 0 12px;line-height:1.8">' + fmt(pick(q.question)) + '</div>';

      /* السؤال ممكن يكون معاه صورة من الورقة المطبوعة: كود أو رسم أو جدول. */
      if (q.image) {
        html += '<figure class="paper-figure"><img src="' + esc(q.image) + '" alt="' + esc(label)
          + '" loading="lazy"></figure>';
      }
      if (q.code) {
        html += '<pre class="paper-code" dir="ltr">' + esc(q.code) + '</pre>';
      }

      if (ty === 'mcq') html += choiceList(q, n);
      else if (ty === 'tf') html += tfList(n);

      if (scored(q)) {
        html += '<p class="paper-feedback" id="fb-' + n + '" hidden style="margin:10px 0 0"></p>';
        if (q.explanation) {
          html += '<div id="ex-' + n + '" hidden style="margin-top:10px;line-height:1.9" dir="' + dir + '">'
            + fmt(pick(q.explanation)) + '</div>';
        }
      } else if (hasAnswer(q)) {
        html += '<button class="btn btn--accent" type="button" data-sol="' + id
          + '" aria-expanded="false">' + t('Show answer', 'عرض الحل') + '</button>'
          + '<div id="sol-' + id + '" hidden style="margin-top:14px;padding:14px 16px;'
          + 'border-radius:12px;background:rgba(127,127,127,.10);line-height:1.9;white-space:pre-wrap" dir="'
          + dir + '">' + answerBody(q) + '</div>';
      }

      html += '</article>';
    });

    html += '<div id="paper-submitted" hidden style="margin:16px 0 10px"></div>';
    if (objective.length) {
      html += '<div id="paper-actions" style="display:flex;gap:10px;flex-wrap:wrap;margin:18px 0 8px">'
        + '<button class="btn btn--accent" type="button" id="paper-grade">'
        + t('Submit paper', 'تسليم الورقة') + '</button>'
        + '<button class="btn" type="button" id="paper-reset">'
        + t('Start over', 'من الأول') + '</button></div>'
        + '';
    }

    return html + '</section>';
  }

  /* save=false بيتنادى لما نبدّل اللغة بعد التسليم: بنعيد رسم النتيجة من غير
     ما نحفظ محاولة تانية. */
  function grade(save) {
    graded = true;
    var got = 0, right = 0;
    qs.forEach(function (q, n) {
      if (!scored(q)) return;
      var fb = document.getElementById('fb-' + n);
      var ex = document.getElementById('ex-' + n);
      var card = document.querySelector('[data-q="' + n + '"]');
      var ok = false;
      if (typeOf(q) === 'mcq') ok = answers[n] === q.correctIndex;
      else ok = String(answers[n]) === String(q.correct);
      if (ok) { got += Number(q.marks) || 0; right++; }
      if (card) {
        card.classList.toggle('is-right', ok);
        card.classList.toggle('is-wrong', !ok);
      }
      if (fb) {
        fb.hidden = false;
        fb.textContent = ok
          ? t('Correct.', 'إجابة صحيحة.')
          : (answers[n] == null ? t('Not answered.', 'مش مجاوب.') : t('Wrong.', 'إجابة غلط.'));
        fb.style.color = ok ? '#6ee7a8' : '#f08a8a';
      }
      if (ex) ex.hidden = false;
    });
    lastResult = { got: got, right: right };
    // بعد التسليم الكارت هو اللى بيمسك الأدوات، فبنخفى شريط التسليم/البدء من جديد
    // فوقه عشان مايبقاش فيه زرارين بيعملوا نفس الحاجة.
    var acts = document.getElementById('paper-actions');
    if (acts) acts.hidden = true;
    var box = document.getElementById('paper-submitted');
    if (box) {
      box.hidden = false;
      box.innerHTML = '<div class="card paper-result" dir="' + (lang === 'en' ? 'ltr' : 'rtl') + '" style="border-color:#2f7d5b">'
        + '<p class="meta" style="margin:0 0 4px">' + t('Submitted', 'تم التسليم') + '</p>'
        + '<div style="display:flex;align-items:baseline;gap:10px;flex-wrap:wrap">'
        + '<span style="font-size:34px;font-weight:700;line-height:1.1">' + got + ' / ' + objectiveMarks + '</span>'
        + '<span class="meta">' + t('marks', 'درجة') + '</span></div>'
        + '<p class="meta" style="margin:6px 0 14px">' + right + ' / ' + objective.length + ' '
        + t('answers correct', 'إجابة صحيحة') + '</p>'
        + '<div style="display:flex;gap:8px;flex-wrap:wrap">'
        + '<a class="btn btn--accent" href="subject.html?subject=' + encodeURIComponent(subjectId)
        + '&tab=exams">' + t('Back to the subject', 'رجوع للمادة') + '</a>'
        + '<a class="btn" href="progress.html">' + t('My progress', 'تقدمى') + '</a>'
        + '<button class="btn" type="button" id="paper-again">' + t('Try again', 'من الأول') + '</button>'
        + '</div></div>';
    }
    var gradeBtn = document.getElementById('paper-grade');
    if (gradeBtn) gradeBtn.hidden = true;
  }

  function reset() {
    answers = {};
    openSols = {};
    graded = false;
    lastResult = null;
    paint();
  }

  function paint() {
    root.innerHTML = body();
    var btn = document.getElementById('paper-lang');
    if (btn) btn.textContent = lang === 'en' ? 'العربية' : 'English';
    /* ترجمة الصفحة بتعيد رسمها، فالإجابة اللى كانت مفتوحة بتفضل مفتوحة
       وتترجم مع باقى الصفحة بدل ما تتقفل من نفسها. */
    for (var k in openSols) {
      if (!openSols[k]) continue;
      var box = document.getElementById('sol-' + k);
      var tg = document.querySelector('[data-sol="' + k + '"]');
      if (box) box.removeAttribute('hidden');
      if (tg) {
        tg.textContent = t('Hide answer', 'إخفاء الحل');
        tg.setAttribute('aria-expanded', 'true');
      }
    }
  }

  document.addEventListener('change', function (e) {
    var inp = e.target;
    if (!inp || inp.type !== 'radio') return;
    var card = inp.closest('[data-q]');
    if (!card) return;
    var n = Number(card.getAttribute('data-q'));
    answers[n] = typeOf(qs[n]) === 'tf' ? inp.value : Number(inp.value);
    if (graded) grade();
  });

  document.addEventListener('click', function (e) {
    var tgt = e.target;
    if (!tgt || !tgt.closest) return;
    var toggle = tgt.closest('[data-sol]');
    if (toggle) {
      var box = document.getElementById('sol-' + toggle.getAttribute('data-sol'));
      if (!box) return;
      var open = !box.hasAttribute('hidden');
      openSols[toggle.getAttribute('data-sol')] = !open;
      if (open) {
        box.setAttribute('hidden', '');
        toggle.textContent = t('Show answer', 'عرض الحل');
        toggle.setAttribute('aria-expanded', 'false');
      } else {
        box.removeAttribute('hidden');
        toggle.textContent = t('Hide answer', 'إخفاء الحل');
        toggle.setAttribute('aria-expanded', 'true');
      }
      return;
    }
    if (tgt.closest('#paper-grade')) { grade(); return; }
    if (tgt.closest('#paper-reset') || tgt.closest('#paper-again')) { reset(); return; }
    if (tgt.closest('#paper-lang')) {
      lang = lang === 'en' ? 'ar' : 'en';
      paint();
      // لو الورقة متسلّمة، بنعرض النتيجة تانى بلغة تانية بدل ما تختفى.
      if (graded && lastResult) grade(false);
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
