#!/usr/bin/env python3
"""Turn the إدارة المشروعات midterm into a playable quiz-style exam.

The paper's 15 MCQs are authored in _build/pm-midterm.json with the English
wording exactly as it appears on the paper, plus an Arabic translation and an
explanation for each. They land in subject.finals with scope 'quiz', which is
how the site already renders the OOP midterm: a card in the quizzes group,
marks attached, playable and graded like any other quiz.
"""
import json
import os
import sys

SITE = '/tmp/site'
CONTENT = os.path.join(SITE, 'assets/js/content.js')
SUBJECT_ID = 'project-management'
MID_ID = 'midterm-01'


def main():
    spec = json.load(open(os.path.join(SITE, '_build/pm-midterm.json'), encoding='utf-8'))

    src = open(CONTENT, encoding='utf-8').read()
    start, end = src.find('{'), src.rfind('}')
    doc = json.loads(src[start:end + 1])
    sub = [s for s in doc['subjects'] if s['id'] == SUBJECT_ID][0]

    qs = []
    for i, q in enumerate(spec['questions'], 1):
        if len(q['cAr']) != 4 or len(q['cEn']) != 4:
            sys.exit('q%d: needs four choices' % i)
        if not 0 <= q['correct'] < 4:
            sys.exit('q%d: bad correct index' % i)
        qs.append({
            'key': '%s/%s/q%d' % (SUBJECT_ID, MID_ID, i),
            'mode': 'mcq', 'type': 'mcq', 'marks': 1,
            'image': None, 'diagram': None,
            'question': {'ar': q['qAr'], 'en': q['qEn']},
            'choices': {'ar': q['cAr'], 'en': q['cEn']},
            'correctIndex': q['correct'],
            'explanation': {'ar': q['expAr'], 'en': q['expEn']},
            'id': '%s-%s-q%d' % (SUBJECT_ID, MID_ID, i),
        })

    final = {
        'id': MID_ID,
        'key': '%s/%s' % (SUBJECT_ID, MID_ID),
        'scope': 'quiz',
        'titleAr': spec['titleAr'],
        'titleEn': spec['titleEn'],
        'totalMarks': len(qs),
        'questions': qs,
    }
    finals = [f for f in sub.get('finals', []) if f['id'] != MID_ID]
    sub['finals'] = [final] + finals
    sub.pop('midterm', None)

    out = 'window.MZ_CONTENT = ' + json.dumps(doc, ensure_ascii=False, separators=(',', ':')) + ';\n'
    open(CONTENT, 'w', encoding='utf-8').write(out)

    print('midterm: %d questions, %d marks, key %s' % (len(qs), len(qs), final['key']))
    print('finals now:', ', '.join('%s(%s,%dq)' % (f['id'], f.get('scope', 'final'), len(f['questions'])) for f in sub['finals']))


if __name__ == '__main__':
    main()
