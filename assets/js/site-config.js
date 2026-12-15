/* مذاكرة — مفتاح واحد لإخفاء المواد من الموقع كله.
   Add a subject id here and it disappears from every list, count, link and exam chip.
   Remove the id and it comes back exactly as it was; the content files stay untouched. */
(function () {
  var HIDDEN = [];
  var C = window.MZ_CONTENT;
  if (!C || !C.subjects) return;
  C.__hiddenSubjects = C.__hiddenSubjects || [];
  var shown = [];
  for (var i = 0; i < C.subjects.length; i++) {
    var s = C.subjects[i];
    if (HIDDEN.indexOf(s.id) >= 0) C.__hiddenSubjects.push(s);
    else shown.push(s);
  }
  C.subjects = shown;
})();

/* شريط التحديث — مفتاح واحد.
   on: false يخفى الشريط من كل الصفحات مرة واحدة، والنص يبقى كما هو.
   الشريط إشعار فقط: لا يمنع أى صفحة ولا أى زر. */
window.MZ_MAINTENANCE = {
  on: false,
  text: 'الموقع بيتحدّث دلوقتي. بعض الحاجات ممكن تتغيّر أو تتعطّل شوية لحد ما نخلّص.'
};

/* الامتحانات تبقى للأسئلة اللى تتصحح آليًا بس.
   أى امتحان شامل ما فيهوش ولا سؤال اختيار من متعدد ولا سؤال حقول يتشال من
   الموقع كله: من العدادات، ومن كروت المادة، ومن قوائم الامتحانات. أسئلته
   المقالية بتظهر فى «أسئلة مقالية» بدل كده. */
(function () {
  var C = window.MZ_CONTENT;
  if (!C || !C.subjects) return;
  function gradable(q) { return q && (q.mode === 'mcq' || q.mode === 'fields'); }
  C.subjects.forEach(function (s) {
    s.finals = (s.finals || []).filter(function (f) {
      return (f.questions || []).some(gradable);
    });
  });
})();
