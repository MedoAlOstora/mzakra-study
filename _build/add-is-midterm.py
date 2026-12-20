#!/usr/bin/env python3
"""The Information Systems midterm paper, as printed, in the subject's exams tab.

Source: his Drive, the IS exams folder, «medterm is.pdf» (one page, scanned).
Printed heading: «Information  system Fundamentals Midterm Exam — 8 Nov 2026».
Three questions, each printed as two parts (a) and (b); the paper prints no
model answers, so nothing is invented here: the questions carry no answer and
paper.js shows no «عرض الحل» button for a question without one.

Formatting fix only: where the scan runs (a) and (b) together in one block, each
part now sits in its own paragraph. Not a word of the questions is changed.
"""
import json
import sys

CONTENT = '/tmp/site/assets/js/content.js'
SUBJECT = 'information-systems'
PAPER_ID = 'paper-midterm-2026'

Q = [
    {
        'no': '1',
        'en': ('(a) Define a system and explain the input-process-output-feedback cycle and the system '
               'boundary. Then distinguish between data, information, knowledge and wisdom (DIKW) with an '
               'example.\n\n'
               '(b) What is the automation boundary, and what are the four scopes of information systems?'),
        'ar': ('(أ) عرّف النظام واشرح دورة المدخلات والمعالجة والمخرجات والتغذية الراجعة وحدود النظام. '
               'وبعدها فرّق بين البيانات والمعلومات والمعرفة والحكمة (DIKW) مع مثال.\n\n'
               '(ب) إيه هو حد الأتمتة (automation boundary)، وإيه هى نطاقات نظم المعلومات الأربعة؟'),
    },
    {
        'no': '2',
        'en': ('(a) Describe the four levels of management and compare them in time horizon, decision type '
               'and information needed.\n\n'
               '(b) Explain the four types of MIS report, and the difference between batch processing and '
               'online transaction processing, with an example of each.'),
        'ar': ('(أ) اوصف مستويات الإدارة الأربعة وقارن بينها من حيث المدى الزمنى ونوع القرار والمعلومات '
               'المطلوبة.\n\n'
               '(ب) اشرح أنواع تقارير MIS الأربعة، والفرق بين المعالجة بالدفعات (batch processing) '
               'والمعالجة الفورية (online transaction processing)، مع مثال لكل واحدة.'),
    },
    {
        'no': '3',
        'en': ('(a) Explain value networks, platforms and network effects, and switching costs, with an '
               'example of each.\n\n'
               '(b) What does aligning IS strategy with business strategy mean, and what are the steps for '
               'developing an IS strategy?'),
        'ar': ('(أ) اشرح شبكات القيمة (value networks)، والمنصات وتأثيرات الشبكة (network effects)، وتكاليف '
               'التحويل (switching costs)، مع مثال لكل واحدة.\n\n'
               '(ب) إيه معنى مواءمة استراتيجية نظم المعلومات مع استراتيجية العمل، وإيه خطوات تطوير '
               'استراتيجية نظم المعلومات؟'),
    },
]


# الإجابات النموذجية فى ملف لوحده (is_midterm_answers.py): مكتوبة من مادة المادة
# نفسها (المحاضرات ١–٤)، مش من الورقة المطبوعة.
from is_midterm_answers import ANS  # noqa: E402


def main():
    src = open(CONTENT, encoding='utf-8').read()
    head = src[:src.find('{')]
    tail = src[src.rfind('}') + 1:]
    doc = json.loads(src[src.find('{'):src.rfind('}') + 1])
    sub = [s for s in doc['subjects'] if s['id'] == SUBJECT][0]

    qs = []
    for i, item in enumerate(Q, 1):
        # كل سؤال فى الورقة جزئين (أ) و(ب)، وكل جزء ليه إجابته: نقطتين فى ANS لكل سؤال.
        a_ar, a_en = ANS[(i - 1) * 2]
        b_ar, b_en = ANS[(i - 1) * 2 + 1]
        qs.append({
            'key': '%s/%s/q%d' % (SUBJECT, PAPER_ID, i),
            'no': item['no'],
            'type': 'essay',
            'question': {'ar': item['ar'], 'en': item['en']},
            'modelAnswer': {
                # كل جزء فى ملف الإجابات بيبدأ بعنوانه (أ) أو (ب)، فمفيش داعى نضيفه تانى هنا.
                'ar': a_ar + '\n\n' + b_ar,
                'en': a_en + '\n\n' + b_en,
            },
        })
    paper = {
        'id': PAPER_ID,
        'year': 2026,
        'tagAr': 'ميدتيرم',
        'tagEn': 'Midterm',
        'titleAr': 'امتحان الميدتيرم — أساسيات نظم المعلومات',
        'titleEn': 'Information system Fundamentals Midterm Exam — 8 Nov 2026',
        'metaAr': 'الورقة الأصلية: ميدتيرم — ٨ نوفمبر ٢٠٢٦ — صفحة واحدة، ٣ أسئلة، كل سؤال جزئين (أ) و(ب).',
        'metaEn': 'The printed paper: midterm, 8 Nov 2026, one page, three questions with parts (a) and (b).',
        'questions': qs,
    }
    sub['papers'] = [p for p in (sub.get('papers') or []) if p.get('id') != PAPER_ID]
    # الترتيب: الأحدث الأول، يعنى الميدتيرم قبل امتحانات السنين
    sub['papers'].insert(0, paper)
    print('papers now:', [(p['id'], p.get('year')) for p in sub['papers']])

    out = head + json.dumps(doc, ensure_ascii=False, separators=(',', ':')) + tail
    open(CONTENT, 'w', encoding='utf-8').write(out)
    print('content.js written', len(out), 'bytes')


if __name__ == '__main__':
    main()
