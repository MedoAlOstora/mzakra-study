#!/usr/bin/env python3
"""Add the Technical Writing 2026 and 2025 final exams to content.js.

Both papers are published as normal comprehensive exams (scope final), so the
backend registers them and the leaderboard opens for them.

2026: Q1 [1]-[80] multiple choice at 0.5 mark, then Q2 the written short note
      at 20 marks -> 60, the printed total.
2025: Q1 [1]-[50] multiple choice at 1 mark, then the True/False sheet [1]-[20]
      at 0.5 mark -> 60, the printed total.
"""
import json
import os
import sys

SITE = '/tmp/site'
CONTENT = os.path.join(SITE, 'assets/js/content.js')
SUBJECT_ID = 'technical-writing'


def load(*names):
    out = []
    for n in names:
        out += json.load(open(os.path.join(SITE, '_build', n), encoding='utf-8'))
    return out


def mcq(raw, final_id, marks, tf=False):
    qs = []
    for i, q in enumerate(raw, 1):
        if tf:
            choices_ar = ['صح', 'غلط']
            choices_en = ['True', 'False']
            k = q['k']
        else:
            choices_ar = q['opts_ar']
            choices_en = q['opts_en']
            k = q['k']
        if len(choices_en) != len(choices_ar):
            sys.exit('%s q%d: choice count mismatch' % (final_id, q['n']))
        if not 0 <= k < len(choices_en):
            sys.exit('%s q%d: bad correct index' % (final_id, q['n']))
        for key in ('en', 'ar', 'ex_en', 'ex_ar'):
            if not q.get(key):
                sys.exit('%s q%d: missing %s' % (final_id, q['n'], key))
        qs.append({
            'id': '%s-%s-q%d' % (SUBJECT_ID, final_id, q['n']),
            'key': '%s/%s/q%d' % (SUBJECT_ID, final_id, q['n']),
            'no': q['n'],
            'mode': 'mcq', 'type': 'mcq', 'marks': marks,
            'image': None, 'diagram': None,
            'question': {'ar': q['ar'], 'en': q['en']},
            'choices': {'ar': choices_ar, 'en': choices_en},
            'correctIndex': k,
            'explanation': {'ar': q['ex_ar'], 'en': q['ex_en']},
        })
    return qs


def main():
    t26 = load('tw26/p1.json', 'tw26/p2.json', 'tw26/p3.json', 'tw26/p4.json',
               'tw26/p5.json', 'tw26/p6.json')
    t25 = load('tw25/p1.json', 'tw25/p2.json', 'tw25/p3.json', 'tw25/p4.json')
    tf25 = load('tw25/tf.json')
    if [q['n'] for q in t26] != list(range(1, 81)):
        sys.exit('2026: expected printed numbers 1-80 in order')
    if [q['n'] for q in t25] != list(range(1, 51)):
        sys.exit('2025: expected printed numbers 1-50 in order')
    if [q['n'] for q in tf25] != list(range(1, 21)):
        sys.exit('2025 T/F: expected printed numbers 1-20 in order')

    q26 = mcq(t26, 'final-03', 0.5)
    q26.append({
        'id': '%s-final-03-q81' % SUBJECT_ID,
        'key': '%s/final-03/q81' % SUBJECT_ID,
        'no': 'Q2',
        'mode': 'essay', 'type': 'essay', 'marks': 20,
        'topic': {'ar': 'الـ C\'s الأربعة فى الكتابة التقنية', 'en': 'The Four C\'s of technical writing'},
        'question': {
            'ar': 'اكتب ملاحظة قصيرة عن: \"Discuss the Four C\'s of Technical Writing\".',
            'en': 'Write short note on: "Discuss the Four C\'s of Technical Writing".',
        },
        'modelAnswer': {
            'ar': 'الـ C\'s الأربعة هى الوضوح (Clarity) والإيجاز (Conciseness) والاتساق (Consistency) والصحة (Correctness). '
                  'الوضوح معناه إن المحتوى يتفهم بسهولة بلغة بسيطة ومألوفة ومبنى للمعلوم. '
                  'الإيجاز معناه أقل عدد كلمات من غير ما يضيع المعنى وشيل التفاصيل اللى مش لازمة. '
                  'الاتساق معناه توحّد المصطلحات والأسلوب والتنسيق على مدار المستند. '
                  'الصحة معناها معلومات دقيقة ومحدّثة وخالية من الأخطاء، وبتتأكد بالتدقيق والمراجعة واختبار التعليمات. '
                  'والأربعة مع بعض بيطلعوا مستند عالى الجودة وسهل القراءة وممكن الاعتماد عليه.',
            'en': 'The Four C\'s are clarity, conciseness, consistency and correctness. '
                  'Clarity means the content is easily understood: simple, familiar language and the active voice. '
                  'Conciseness means the fewest words that keep the meaning, with unnecessary detail removed. '
                  'Consistency means uniform terminology, style and formatting throughout the document. '
                  'Correctness means accurate, up-to-date, error-free information, checked by proofreading, peer review and testing the instructions. '
                  'Together they produce documentation that is high-quality, readable and reliable.',
        },
    })

    q25 = mcq(t25, 'final-04', 1) + mcq(tf25, 'final-04', 0.5, tf=True)
    # printed numbers restart at 1 on the True/False sheet, so give those items
    # their own key tail to keep keys unique.
    for i, q in enumerate(q25, 1):
        q['key'] = '%s/final-04/q%d' % (SUBJECT_ID, i)
        q['id'] = '%s-final-04-q%d' % (SUBJECT_ID, i)

    src = open(CONTENT, encoding='utf-8').read()
    start, end = src.find('{'), src.rfind('}')
    doc = json.loads(src[start:end + 1])
    sub = [s for s in doc['subjects'] if s['id'] == SUBJECT_ID][0]
    existing = [f['id'] for f in sub.get('finals', [])]
    if 'final-03' in existing or 'final-04' in existing:
        sys.exit('finals already present: %s' % existing)

    sub.setdefault('finals', []).append({
        'id': 'final-03',
        'key': '%s/final-03' % SUBJECT_ID,
        'titleAr': 'الكتابة التقنية — امتحان ٢٠٢٦',
        'titleEn': 'Technical Writing — 2026 Final Exam',
        'totalMarks': sum(q['marks'] for q in q26),
        'questions': q26,
    })
    sub['finals'].append({
        'id': 'final-04',
        'key': '%s/final-04' % SUBJECT_ID,
        'titleAr': 'الكتابة التقنية — امتحان ٢٠٢٥',
        'titleEn': 'Technical Writing — 2025 Final Exam',
        'totalMarks': sum(q['marks'] for q in q25),
        'questions': q25,
    })

    out = 'window.MZ_CONTENT = ' + json.dumps(doc, ensure_ascii=False, separators=(',', ':')) + ';\n'
    open(CONTENT, 'w', encoding='utf-8').write(out)
    print('2026: %d questions, %s marks' % (len(q26), sum(q['marks'] for q in q26)))
    print('2025: %d questions, %s marks' % (len(q25), sum(q['marks'] for q in q25)))


if __name__ == '__main__':
    main()
