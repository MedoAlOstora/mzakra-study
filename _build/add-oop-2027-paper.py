#!/usr/bin/env python3
"""Add the OOP 2027 paper (24/12/2026, Kafrelsheikh National University) to البرمجة الكائنية.

Lives in subject.papers (الامتحانات السابقة), like the 2026 and 2025 papers:
60 MCQ, 10 true/false, one written C# question that only reveals a model answer.
"""
import json
import os
import sys

SITE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CONTENT = os.path.join(SITE, 'assets/js/content.js')
SUBJECT_ID = 'oop'
PAPER_ID = 'oop-2027'


def load(name):
    with open(os.path.join(SITE, '_build', name), encoding='utf-8') as f:
        return json.load(f)


def main():
    a = load('oop-2027-a.json')
    b = load('oop-2027-b.json')
    c = load('oop-2027-c.json')

    mcq = a + b
    if len(mcq) != 60:
        sys.exit('expected 60 mcq, got %d' % len(mcq))

    qs = []
    for q in mcq:
        if len(q['cEn']) != 4 or len(q['cAr']) != 4:
            sys.exit('q%s: need 4 choices' % q['no'])
        if not 0 <= q['correct'] < 4:
            sys.exit('q%s: bad correct index' % q['no'])
        item = {
            'key': '%s/%s/q%d' % (SUBJECT_ID, PAPER_ID, len(qs) + 1),
            'no': q['no'],
            'type': 'mcq',
            'question': {'ar': q['qAr'], 'en': q['qEn']},
            'marks': 1,
            'choices': {'ar': q['cAr'], 'en': q['cEn']},
            'correctIndex': q['correct'],
            'explanation': {'ar': q['expAr'], 'en': q['expEn']},
        }
        if q.get('code'):
            item['code'] = q['code']
        qs.append(item)

    for q in c['tf']:
        qs.append({
            'key': '%s/%s/q%d' % (SUBJECT_ID, PAPER_ID, len(qs) + 1),
            'no': q['no'],
            'type': 'tf',
            'question': {'ar': q['qAr'], 'en': q['qEn']},
            'marks': 1,
            'correct': bool(q['correct']),
            'explanation': {'ar': q['expAr'], 'en': q['expEn']},
        })

    e = c['essay']
    qs.append({
        'key': '%s/%s/q%d' % (SUBJECT_ID, PAPER_ID, len(qs) + 1),
        'no': e['no'],
        'type': 'essay',
        'question': {'ar': e['qAr'], 'en': e['qEn']},
        'modelAnswer': {'ar': e['modelAr'], 'en': e['modelEn']},
    })

    paper = {
        'id': PAPER_ID,
        'year': 2027,
        'tagAr': 'امتحان 2027',
        'tagEn': '2027 paper',
        'titleAr': 'امتحان البرمجة الكائنية — نهائي 24/12/2026',
        'titleEn': 'Object-Oriented Programming — Final Exam, 24/12/2026',
        'metaAr': 'كلية الحاسبات والمعلومات والذكاء الاصطناعي — جامعة كفر الشيخ · المادة: البرمجة الكائنية (OOP) · امتحان نهائي 24/12/2026',
        'metaEn': 'Kafrelsheikh National University · Faculty of Computers, Information and AI · Object Oriented Programming · Final Exam · 24/12/2026',
        'noteAr': 'الورقة صفحتين: سؤال 1 فيه 60 اختيار من متعدد، سؤال 2 فيه 10 عبارات صح أو خطأ، وسؤال 3 مقالي يكتب فيه الطالب برنامج C# كامل. الورقة مش بتطبع درجة لكل سؤال، فحطينا درجة واحدة لكل سؤال موضوعي (70 درجة للموضوعي) والسؤال المقالي بدون درجات — بيتعرض نموذج الإجابة بس. آخر سطر في سؤال 22 وسؤال 38 اتقطع في السكان، فخيار D مكتوب زي ما ظهر بالضبط وبعده نقاط. الإجابات مأخوذة من ملخصات المادة نفسها على الموقع.',
        'noteEn': 'The paper is 2 pages: Q1 has 60 multiple-choice items, Q2 has 10 true/false statements, and Q3 is a written question where the student writes a full C# program. The paper prints no per-question marks, so objective items carry one mark each (70 marks objective) and the written question carries none — it only reveals a model answer. The last printed line of Q22 and Q38 is cut off in the scan, so option D is written exactly as it appears followed by an ellipsis. Answers come from the subject summaries on this site.',
        'questions': qs,
    }

    src = open(CONTENT, encoding='utf-8').read()
    start, end = src.find('{'), src.rfind('}')
    doc = json.loads(src[start:end + 1])
    sub = [s for s in doc['subjects'] if s['id'] == SUBJECT_ID][0]

    papers = [p for p in sub.get('papers', []) if p['id'] != PAPER_ID]
    sub['papers'] = [paper] + papers

    out = 'window.MZ_CONTENT = ' + json.dumps(doc, ensure_ascii=False, separators=(',', ':')) + ';\n'
    open(CONTENT, 'w', encoding='utf-8').write(out)

    mcq_n = sum(1 for q in qs if q['type'] == 'mcq')
    tf_n = sum(1 for q in qs if q['type'] == 'tf')
    essay_n = sum(1 for q in qs if q['type'] == 'essay')
    marks = sum(q.get('marks', 0) for q in qs)
    print('%s: %d questions — mcq %d, true/false %d, written %d (no marks), objective marks %d, papers now %s'
          % (PAPER_ID, len(qs), mcq_n, tf_n, essay_n, marks, [p['id'] for p in sub['papers']]))


if __name__ == '__main__':
    main()
