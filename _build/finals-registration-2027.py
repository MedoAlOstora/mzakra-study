#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Put the two 2027 papers where Mohamed wants them (Dec 28, 2026).

1) OOP 2027 is a registered exam (key oop/oop-2027, scope final, 70 marks,
   leaderboard) shown in the «امتحانات سابقة» group: pastPaper: true plus
   pastFinalsInPapers on the subject, which subject-extras.js uses to move its
   card down. Mohamed named it «٢٠٢٧ أهلية».

   Earlier note:
   subject.finals gets an entry with key 'oop/oop-2027' and scope 'final'.
   Same 71 questions, 70 objective marks, the written C# question stays
   reveal-only. The true/false statements become two-choice questions
   (صح/غلط) so the exam page scores them and groups them under «صح / غلط»,
   exactly like the true/false blocks in the other subjects' finals.

   Nothing in the Apps Script has to change for the leaderboard: the backend
   builds its exam list from content.js, and a finals entry with scope
   'final' is on the board by itself.

2) Technical Writing gets pastFinalsInPapers: true. Its 2026 and 2025 exams
   are registered finals (keys, marks, leaderboard) that Mohamed wants shown
   in the «امتحانات سابقة» group; subject-extras.js moves their cards there
   without touching the keys, so the recorded attempts stay.

Run: python3 _build/finals-registration-2027.py
"""
import json
import os
import sys

SITE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CONTENT = os.path.join(SITE, 'assets/js/content.js')
OOP = 'oop'
TW = 'technical-writing'
PAPER_ID = 'oop-2027'
EXAM_KEY = 'oop/oop-2027'


def convert(paper):
    qs = []
    for i, q in enumerate(paper['questions'], 1):
        kind = q.get('type')
        if kind == 'mcq':
            item = {
                'id': 'q%d' % i,
                'key': q['key'],
                'no': q['no'],
                'mode': 'mcq',
                'type': 'mcq',
                'marks': 1,
                'question': q['question'],
                'image': q.get('image'),
                'diagram': q.get('diagram'),
                'choices': q['choices'],
                'correctIndex': q['correctIndex'],
                'explanation': q.get('explanation'),
            }
        elif kind == 'tf':
            item = {
                'id': 'q%d' % i,
                'key': q['key'],
                'no': q['no'],
                'mode': 'mcq',
                'type': 'mcq',
                'marks': 1,
                'question': q['question'],
                'image': None,
                'diagram': None,
                'choices': {'ar': ['صح', 'غلط'], 'en': ['True', 'False']},
                'correctIndex': 0 if q.get('correct') else 1,
                'explanation': q.get('explanation'),
            }
        elif kind == 'essay':
            item = {
                'id': 'q%d' % i,
                'key': q['key'],
                'no': q['no'],
                'mode': 'essay',
                'type': 'essay',
                'marks': 0,
                'question': q['question'],
                'image': None,
                'diagram': None,
                'modelAnswer': q['modelAnswer'],
            }
        else:
            sys.exit('unknown question type %r on %s' % (kind, q.get('key')))
        qs.append(item)
    return qs


def main():
    src = open(CONTENT, encoding='utf-8').read()
    start, end = src.find('{'), src.rfind('}')
    doc = json.loads(src[start:end + 1])

    oop = [s for s in doc['subjects'] if s['id'] == OOP][0]
    tw = [s for s in doc['subjects'] if s['id'] == TW][0]

    paper = [p for p in oop.get('papers', []) if p['id'] == PAPER_ID]
    if paper:
        paper = paper[0]
        qs = convert(paper)
    else:
        # already converted: keep the exam as it is, just report
        qs = [f for f in oop['finals'] if f['id'] == PAPER_ID][0]['questions']

    total = sum(q['marks'] for q in qs)
    exam = {
        'id': PAPER_ID,
        'key': EXAM_KEY,
        'scope': 'final',
        'year': 2027,
        'pastPaper': True,
        'tagAr': '٢٠٢٧ أهلية',
        'tagEn': '2027 qualifying',
        'titleAr': 'امتحان البرمجة الكائنية — ٢٠٢٧ أهلية',
        'titleEn': 'Object-Oriented Programming — 2027 Qualifying Exam',
        'totalMarks': total,
        'questions': qs,
    }
    oop['finals'] = [exam] + [f for f in oop['finals'] if f['id'] != PAPER_ID]
    oop['papers'] = [p for p in oop.get('papers', []) if p['id'] != PAPER_ID]
    if not oop['papers']:
        oop.pop('papers', None)

    # ورقة الكتابة التقنية ٢٠٢٧ بنفس تسمية OOP: «٢٠٢٧ أهلية».
    for paper in tw.get('papers', []):
        if paper['id'] == 'tw-2027':
            paper['titleAr'] = 'امتحان الكتابة التقنية — ٢٠٢٧ أهلية'
            paper['titleEn'] = 'Technical Writing — 2027 Qualifying Exam'
            paper['tagAr'] = '٢٠٢٧ أهلية'
            paper['tagEn'] = '2027 qualifying'

    # بنكا الأسئلة بتوع OOP بيقعدوا فى «امتحانات شاملة»: عرض بس، من غير أى
    # تغيير فى الـ scope أو الدرجات أو المحتوى.
    oop['banksInFinals'] = True
    oop['pastFinalsInPapers'] = True
    tw['pastFinalsInPapers'] = True
    # سنين الأوراق اللى بقت امتحانات: بترتب كروتها فى مجموعة الامتحانات السابقة
    # (الأحدث الأول)، لأن ترتيب finals مش بالضرورة ترتيب السنين.
    for f in tw['finals']:
        if f['id'] == 'final-03':
            f['year'] = 2026
        elif f['id'] == 'final-04':
            f['year'] = 2025

    out = 'window.MZ_CONTENT = ' + json.dumps(doc, ensure_ascii=False, separators=(',', ':')) + ';\n'
    open(CONTENT, 'w', encoding='utf-8').write(out)

    print('oop/%s: %d questions, %d marks — finals now %s, papers now %s'
          % (PAPER_ID, len(qs), total,
             [(f['id'], f.get('scope')) for f in oop['finals']],
             [p['id'] for p in oop.get('papers', [])]))
    print('technical-writing: pastFinalsInPapers = True, papers = %s, pastPaper finals = %s'
          % ([p['id'] for p in tw.get('papers', [])],
             [f['id'] for f in tw['finals'] if f.get('pastPaper')]))


if __name__ == '__main__':
    main()
