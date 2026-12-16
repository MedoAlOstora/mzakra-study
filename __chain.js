const fs = require('fs');
const src = fs.readFileSync('/tmp/site/assets/js/content.js', 'utf8');
const json = src.slice(src.indexOf('=') + 1).trim().replace(/;\s*$/, '');
const doc = JSON.parse(json);
const subject = doc.subjects.find(s => s.id === 'business-administration');
console.log('lectures:', subject.lectures.map(L => ({ n: L.n, hasSummary: !!L.hasSummary, hide: !!L.hideInList, title: (L.summary && L.summary.titleAr) || L.titleAr })));

// replicate the new pagenav list
const numbered = [], extras = [];
subject.lectures.forEach(L => {
  if (!L.hasSummary) return;
  if (L.hideInList) extras.push(L); else numbered.push(L);
});
const list = [];
numbered.forEach(L => list.push({ key: L.n, href: 'lecture:' + L.n }));
const hasFull = !!(subject.fullSummaryPdf && subject.fullSummaryPdf.pagesAr && subject.fullSummaryPdf.pagesAr.length);
if (hasFull) list.push({ key: 'full', href: 'full-summary' });
extras.forEach(L => list.push({ key: L.n, href: 'lecture:' + L.n }));
console.log('chain:', list.map(x => x.href).join(' -> '));
for (const lp of [1, 2, 3, 6, 7, 8]) {
  const i = list.findIndex(x => x.key === lp);
  console.log('lecture', lp, 'index', i, 'prev', i > 0 ? list[i - 1].href : 'none', 'next', i >= 0 && i < list.length - 1 ? list[i + 1].href : 'none');
}
