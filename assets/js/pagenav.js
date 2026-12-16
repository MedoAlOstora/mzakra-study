/* Page navigation for lecture, summary and exam pages.
   - a back arrow at the top of the content that returns to the page the
     visitor came from (same-site history), else to the subject page
   - previous / next at the bottom, inside the same subject and the same kind,
     in the order the subject page already lists them, each showing the title
     it leads to. First item has no previous link, last item no next link.
   Nothing here changes content, order or the header. */
(function () {
  'use strict';

  /* The pill builder lives above the guards so other pages (the result page,
     which has no subject in its address) can ask for the same pill. */
  function esc(t) {
    return String(t == null ? '' : t).replace(/[&<>"']/g, function (c) {
      return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c];
    });
  }

  var CSS = ''
    + '.nav-back{display:inline-flex;align-items:center;gap:6px;width:fit-content;margin:0 0 12px;padding:6px 12px 6px 10px;'
    + 'border:1px solid var(--border);border-radius:999px;background:var(--surface);color:var(--secondary);'
    + 'font:inherit;font-size:13px;line-height:1;text-decoration:none}'
    + '.nav-back:hover,.nav-back:focus-visible{color:var(--text);border-color:var(--accent-line)}'
    + '.nav-back svg{width:14px;height:14px;flex:0 0 auto}'
    + '.nav-back--exit{margin-inline:max(0px, calc((100% - var(--wrap,1200px)) / 2));color:var(--danger,#D14343);border-color:var(--danger,#D14343);background:transparent}'
    + '.nav-back--exit:hover,.nav-back--exit:focus-visible{background:rgba(209,67,67,.14);color:var(--danger,#D14343);border-color:var(--danger,#D14343)}'
    + '.pnav{position:fixed;left:0;right:0;bottom:0;top:auto;z-index:70;display:grid;'
    + 'grid-template-columns:1fr auto 1fr;align-items:center;gap:8px;'
    + 'padding:10px 14px calc(10px + env(safe-area-inset-bottom, 0px));background:var(--surface);'
    + 'border-top:1px solid var(--border)}'
    + '.pnav-prev{grid-column:1;justify-self:start}.pnav-quiz{grid-column:2;justify-self:center}'
    + '.pnav-next{grid-column:3;justify-self:end}'
    + '.pnav-link{min-width:88px;padding:11px 16px;border:1px solid var(--border);border-radius:12px;'
    + 'background:var(--raised);color:var(--text);font-size:14px;line-height:1.2;text-align:center;text-decoration:none}'
    + '.pnav-link:active{border-color:var(--accent-line)}'
    + '.pnav-end{border-style:dashed;color:var(--secondary);opacity:.72;pointer-events:none;font-size:12px;'
    + 'padding:11px 12px}'
    + '.pnav-quiz{padding:11px 14px;border-radius:12px;background:var(--accent);color:var(--on-accent);'
    + 'font-size:13px;line-height:1.2;text-align:center;text-decoration:none;white-space:nowrap}'
    + 'body.has-pnav{padding-bottom:calc(var(--pnav-h, 60px) + 16px)}'
    + 'body.has-pnav .lang-float{inset-block-end:calc(var(--pnav-h, 60px) + 22px + env(safe-area-inset-bottom, 0px));z-index:71;box-shadow:0 6px 18px rgba(0,0,0,.35)}'
    + '.sum-nav--top{margin:6px 0 18px}';

  function ensureCss() {
    if (document.querySelector('style[data-pagenav]')) return;
    var style = document.createElement('style');
    style.setAttribute('data-pagenav', '');
    style.appendChild(document.createTextNode(CSS));
    document.head.appendChild(style);
  }

  function pill(href, label, text) {
    var a = document.createElement('a');
    a.className = 'nav-back';
    a.href = href;
    a.setAttribute('aria-label', label);
    a.innerHTML = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" '
      + 'stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M9 5l7 7-7 7"/></svg>'
      + '<span>' + esc(text || 'رجوع') + '</span>';
    return a;
  }

  window.MZNav = {
    back: function (href, label, text) { ensureCss(); return pill(href, label, text); },
    css: ensureCss
  };

  var params = new URLSearchParams(location.search);
  var subjectId = params.get('subject');
  var kindParam = params.get('kind');
  var lectureParam = parseInt(params.get('lecture'), 10);
  var examId = params.get('exam');
  var C = window.MZ_CONTENT;
  if (!C || !C.subjects) return;

  var subject = null;
  for (var i = 0; i < C.subjects.length; i++) {
    if (C.subjects[i].id === subjectId) { subject = C.subjects[i]; break; }
  }
  /* The progress page has no subject, but it still carries the back pill. */
  var pageEarly = document.body && document.body.getAttribute('data-page');
  var isProgressPageEarly = pageEarly === 'progress';
  /* The exam runner keeps its attempt in the URL; if the page is refreshed
     before the subject is back in the URL the pill must still appear. */
  var isRunnerPageEarly = pageEarly === 'exam-run';
  var isPaperPageEarly = pageEarly === 'paper';
  if (!subject && !isProgressPageEarly && !isRunnerPageEarly) return;

  function clean(t) {
    return String(t == null ? '' : t)
      .replace(/\\\(([\s\S]*?)\\\)/g, '$1')
      .replace(/\\\[([\s\S]*?)\\\]/g, '$1')
      .replace(/[\s.,:;\u060C\u061B\u00B7\-\u2013\u2014]+$/, '');
  }
  function lectureHref(L, kind) {
    return 'lecture.html?subject=' + encodeURIComponent(subject.id) + '&lecture=' + L.n + '&kind=' + kind;
  }
  function lectureLabel(L) {
    return clean(L.hasSummary ? L.titleAr : 'المحاضرة ' + L.n);
  }

  var kind = '';
  var list = [];
  var index = -1;
  var current = null;

  if (examId) {
    kind = 'exam';
    (subject.finals || []).forEach(function (f) {
      list.push({
        key: f.id,
        label: clean(f.titleAr),
        href: 'exam.html?subject=' + encodeURIComponent(subject.id) + '&exam=' + encodeURIComponent(f.id)
      });
    });
    list.forEach(function (it, n) { if (it.key === examId) index = n; });
  } else if (kindParam === 'summary' || kindParam === 'lecture') {
    kind = kindParam;
    if (kind === 'summary') {
      /* Same order as the cards on the subject page: the numbered lecture
         summaries, then the comprehensive summary, then any flagged extra
         (the doctor's summary) last. */
      var numbered = [], extras = [];
      subject.lectures.forEach(function (L) {
        if (!L.hasSummary) return;
        if (L.hideInList) extras.push(L); else numbered.push(L);
      });
      numbered.forEach(function (L) {
        list.push({ key: L.n, label: lectureLabel(L), href: lectureHref(L, kind), lecture: L });
      });
      var hasFull = !!(subject.fullSummaryPdf && subject.fullSummaryPdf.pagesAr && subject.fullSummaryPdf.pagesAr.length);
      if (hasFull) {
        list.push({ key: 'full', label: 'الملخص الشامل', href: 'full-summary.html?subject=' + encodeURIComponent(subject.id) });
      }
      extras.forEach(function (L) {
        list.push({ key: L.n, label: lectureLabel(L), href: lectureHref(L, kind), lecture: L });
      });
    } else {
      subject.lectures.forEach(function (L) {
        if (L.file) list.push({ key: L.n, label: lectureLabel(L), href: lectureHref(L, kind), lecture: L });
      });
    }
    list.forEach(function (it, n) { if (it.key === lectureParam) { index = n; current = it.lecture; } });
  }
  var isRunnerPage = document.body && document.body.getAttribute('data-page') === 'exam-run';
  var isPaperPage = document.body && document.body.getAttribute('data-page') === 'paper';
  var isSubjectPage = document.body && document.body.getAttribute('data-page') === 'subject';
  var isFullSummaryPage = document.body && document.body.getAttribute('data-page') === 'full-summary';
  var isProgressPage = document.body && document.body.getAttribute('data-page') === 'progress';
  if (index < 0 && !isRunnerPage && !isSubjectPage && !isFullSummaryPage && !isProgressPage && !isPaperPage) return;

  var prev = index > 0 ? list[index - 1] : null;
  var next = index >= 0 && index < list.length - 1 ? list[index + 1] : null;
  var subjectHref = subject ? 'subject.html?subject=' + encodeURIComponent(subject.id) : 'index.html';
  var quizHref = '';
  if (kind === 'summary' && current && current.quiz) {
    quizHref = 'auth.html?next=' + encodeURIComponent('exam-run.html?subject=' + subject.id + '&exam=lecture-' + current.n);
  }

  var sameSiteRef = false;
  try {
    if (document.referrer) {
      var ref = new URL(document.referrer);
      sameSiteRef = ref.origin === location.origin && ref.href !== location.href;
    }
  } catch (e) { sameSiteRef = false; }


  ensureCss();


  /* Whole-subject summary page: one pill back to its subject page. */
  if (isFullSummaryPage) {
    var fullTries = 0;
    (function placeFullPill() {
      var host = document.getElementById('main');
      if (!host || !host.children.length) {
        if (fullTries++ < 60) setTimeout(placeFullPill, 75);
        return;
      }
      if (host.querySelector('.nav-back')) return;
      host.insertBefore(pill(subjectHref, 'رجوع إلى المادة'), host.firstChild);
      /* Previous goes back to the last numbered lecture summary, and the
         doctor's summary comes after this page, the same order as the cards on
         the subject page: lectures, then the comprehensive, then the doctor's. */
      var lastSum = null, docSum = null;
      (subject.lectures || []).forEach(function (L) {
        if (!L.hasSummary) return;
        if (L.hideInList) { if (!docSum) docSum = L; }
        else lastSum = L;
      });
      function sumHref(L) {
        return 'lecture.html?subject=' + encodeURIComponent(subject.id) + '&lecture=' + L.n + '&kind=summary';
      }
      var prevHref = lastSum ? sumHref(lastSum) : '';
      var nextHref = docSum ? sumHref(docSum) : '';
      var prevLink = prevHref ? '<a class="btn" href="' + esc(prevHref) + '">الملخص السابق ›</a>' : '';
      var nextLink = nextHref
        ? '<a class="btn" href="' + esc(nextHref) + '">‹ ' + esc(docSum.summary && docSum.summary.titleAr || docSum.titleAr || 'الملخص التالى') + '</a>'
        : '';
      if (!host.querySelector('.sum-nav--top')) {
        var ftop = document.createElement('nav');
        ftop.className = 'sum-nav sum-nav--top';
        ftop.setAttribute('aria-label', 'التنقل بين الملخصات');
        ftop.innerHTML = (prevLink || '<span class="sum-nav-gap"></span>')
          + '<span class="sum-nav-gap"></span>';
        var froot = document.getElementById('reader-root');
        if (froot) host.insertBefore(ftop, froot); else host.appendChild(ftop);
      }
      var fin = (subject.finals || [])[0];
      if (fin && !host.querySelector('.sum-nav:not(.sum-nav--top)')) {
        var fnav = document.createElement('nav');
        fnav.className = 'sum-nav';
        fnav.setAttribute('aria-label', 'الامتحان الشامل');
        fnav.innerHTML = (prevLink || '<span class="sum-nav-gap"></span>')
          + '<a class="btn btn--accent" href="auth.html?next='
          + esc(encodeURIComponent('exam-run.html?subject=' + subject.id + '&exam=' + fin.id))
          + '">اختبر نفسك</a>' + (nextLink || '<span class="sum-nav-gap"></span>');
        host.appendChild(fnav);
      }
    })();
    return;
  }

  /* Subject page: one pill back to the subjects list on the home page.
     It sits at the top of <main>, in normal flow, so it clears the sticky
     maintenance bar and header instead of overlapping them. */
  if (isSubjectPage) {
    var subjectTries = 0;
    (function placeSubjectPill() {
      var host = document.getElementById('main');
      if (!host || !host.children.length) {
        if (subjectTries++ < 60) setTimeout(placeSubjectPill, 75);
        return;
      }
      if (host.querySelector('.nav-back')) return;
      host.insertBefore(pill('index.html', 'رجوع إلى قائمة المواد'), host.firstChild);
    })();
    return;
  }

  /* Progress page: the same رجوع pill the other pages carry. It goes back to
     wherever he came from inside the site, and falls back to the subjects list. */
  if (isProgressPage) {
    var progressTries = 0;
    (function placeProgressPill() {
      var host = document.getElementById('main');
      if (!host || !host.children.length) {
        if (progressTries++ < 60) setTimeout(placeProgressPill, 75);
        return;
      }
      if (host.querySelector('.nav-back')) return;
      var a = pill('index.html', 'رجوع');
      a.addEventListener('click', function (ev) {
        if (ev.metaKey || ev.ctrlKey || ev.shiftKey || ev.altKey || ev.button) return;
        if (sameSiteRef) { ev.preventDefault(); history.back(); }
      });
      host.insertBefore(a, host.firstChild);
    })();
    return;
  }

  function backArrow() {
    if (isPaperPage && subject) {
      var back = pill('subject.html?subject=' + encodeURIComponent(subject.id) + '&tab=exams', 'رجوع إلى امتحانات المادة', 'رجوع');
      back.addEventListener('click', function (ev) {
        if (ev.metaKey || ev.ctrlKey || ev.shiftKey || ev.altKey || ev.button) return;
        if (sameSiteRef) { ev.preventDefault(); history.back(); }
      });
      return back;
    }
    /* من أول ما صفحة الامتحان تفتح (قبل البدء أو أثناءه) الزرار بيخرج من
       الامتحان، فبيبقى «خروج» وأحمر ومشدود لجوه مع بادنج الصفحة. */
    var page = document.body && document.body.getAttribute('data-page');
    var running = page === 'exam-run' || page === 'exam';
    var a = pill(subjectHref, running ? 'خروج من الامتحان' : 'رجوع', running ? 'خروج' : 'رجوع');
    if (running) a.className = 'nav-back nav-back--exit';
    a.addEventListener('click', function (ev) {
      if (ev.metaKey || ev.ctrlKey || ev.shiftKey || ev.altKey || ev.button) return;
      if (sameSiteRef) { ev.preventDefault(); history.back(); }
      else if (running && !subject && history.length > 1) { ev.preventDefault(); history.back(); }
    });
    return a;
  }

  var firstWord = kind === 'summary' ? 'أول ملخص' : kind === 'exam' ? 'أول امتحان' : 'أول محاضرة';
  var lastWord = kind === 'summary' ? 'آخر ملخص' : kind === 'exam' ? 'آخر امتحان' : 'آخر محاضرة';

  function bar(withQuiz) {
    var nav = document.createElement('nav');
    nav.className = 'pnav';
    nav.setAttribute('aria-label',
      kind === 'summary' ? 'التنقل بين الملخصات' : kind === 'exam' ? 'التنقل بين الامتحانات' : 'التنقل بين المحاضرات');
    var html = '';
    if (prev) html += '<a class="pnav-link pnav-prev" href="' + esc(prev.href) + '">السابق</a>';
    else html += '<span class="pnav-link pnav-prev pnav-end" aria-hidden="true">' + esc(firstWord) + '</span>';
    if (quizHref && withQuiz !== false) html += '<a class="pnav-quiz" href="' + esc(quizHref) + '">اختبر نفسك</a>';
    if (next) html += '<a class="pnav-link pnav-next" href="' + esc(next.href) + '">التالى</a>';
    else html += '<span class="pnav-link pnav-next pnav-end" aria-hidden="true">' + esc(lastWord) + '</span>';
    nav.innerHTML = html;
    return nav;
  }

  var tries = 0;
  var isRunner = isRunnerPage;

  function apply() {
    var main = document.getElementById('main');
    var root = document.getElementById('reader-root') || document.getElementById('exam-root')
      || document.getElementById('run-root') || document.getElementById('paper-root');
    if (!main || !root || !root.children.length) {
      if (tries++ < 60) setTimeout(apply, 75);
      return;
    }
    if (!main.querySelector('.nav-back')) main.insertBefore(backArrow(), main.firstChild);
    if (isRunner || isPaperPage) return;
    if (kind === 'summary') {
      /* Summary pages: the buttons sit in the page and scroll with it.
         Previous/next above the summary and again below it; the quiz link
         only below. Nothing overlays the content, so no bar padding. */
      if (main.querySelector('.sum-nav--top')) return;
      /* Above the summary: previous / next only, in the page flow.
         The row under the summary (with the quiz link) is rendered by the
         summary view itself. Both sit outside the container the renderers
         rewrite, so a language switch cannot wipe them. */
      var top = document.createElement('nav');
      top.className = 'sum-nav sum-nav--top';
      top.setAttribute('aria-label', 'التنقل بين الملخصات');
      var th = '';
      if (prev) th += '<a class="btn" href="' + esc(prev.href) + '">' + (prev.href.indexOf('full-summary') >= 0 ? 'الملخص الشامل ›' : 'الملخص السابق ›') + '</a>';
      else th += '<span class="sum-nav-gap"></span>';
      if (next) th += '<a class="btn" href="' + esc(next.href) + '">' + (next.href.indexOf('full-summary') >= 0 ? '‹ الملخص الشامل' : '‹ الملخص التالى') + '</a>';
      else if (subject && subject.fullSummaryPdf && subject.fullSummaryPdf.pagesAr && subject.fullSummaryPdf.pagesAr.length) {
        th += '<a class="btn" href="full-summary.html?subject=' + encodeURIComponent(subject.id) + '">‹ الملخص الشامل</a>';
      } else th += '<span class="sum-nav-gap"></span>';
      top.innerHTML = th;
      main.insertBefore(top, root);
      return;
    }
    if ((prev || next || quizHref) && !document.querySelector('.pnav')) {
      var nav = bar();
      document.body.appendChild(nav);
      document.body.classList.add('has-pnav');
      var h = Math.round(nav.getBoundingClientRect().height);
      if (h > 0) document.documentElement.style.setProperty('--pnav-h', h + 'px');
    }
  }

  if (document.readyState === 'loading') {
    document.addEventListener('DOMContentLoaded', function () { setTimeout(apply, 0); });
  } else {
    setTimeout(apply, 0);
  }
})();
