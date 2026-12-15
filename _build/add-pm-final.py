#!/usr/bin/env python3
"""Insert the إدارة المشروعات comprehensive exam into content.js.

Two authored files hold the 50 questions in order:
  _build/pm-final-1.json  (questions 1-25)
  _build/pm-final-2.json  (questions 26-50)
"""
import json
import os
import sys

SITE = '/tmp/site'
CONTENT = os.path.join(SITE, 'assets/js/content.js')
SUBJECT_ID = 'project-management'
FINAL_ID = 'final-01'


def main():
    p1 = json.load(open(os.path.join(SITE, '_build/pm-final-1.json'), encoding='utf-8'))
    p2 = json.load(open(os.path.join(SITE, '_build/pm-final-2.json'), encoding='utf-8'))
    raw = p1['questions'] + p2['questions']
    if len(raw) != 50:
        sys.exit('expected 50 questions, got %d' % len(raw))

    src = open(CONTENT, encoding='utf-8').read()
    start, end = src.find('{'), src.rfind('}')
    doc = json.loads(src[start:end + 1])
    sub = [s for s in doc['subjects'] if s['id'] == SUBJECT_ID][0]

    qs = []
    for i, q in enumerate(raw, 1):
        if len(q['cAr']) != 4 or len(q['cEn']) != 4:
            sys.exit('q%d: needs four choices' % i)
        if not 0 <= q['correct'] < 4:
            sys.exit('q%d: bad correct index' % i)
        for k in ('qAr', 'qEn', 'expAr', 'expEn'):
            if not q.get(k):
                sys.exit('q%d: missing %s' % (i, k))
        qs.append({
            'key': '%s/%s/q%d' % (SUBJECT_ID, FINAL_ID, i),
            'mode': 'mcq', 'type': 'mcq', 'marks': 1,
            'image': None, 'diagram': None,
            'question': {'ar': q['qAr'], 'en': q['qEn']},
            'choices': {'ar': q['cAr'], 'en': q['cEn']},
            'correctIndex': q['correct'],
            'explanation': {'ar': q['expAr'], 'en': q['expEn']},
            'id': '%s-%s-q%d' % (SUBJECT_ID, FINAL_ID, i),
        })

    sub['finals'] = [{
        'id': FINAL_ID,
        'key': '%s/%s' % (SUBJECT_ID, FINAL_ID),
        'titleAr': p1['titleAr'],
        'titleEn': p1['titleEn'],
        'totalMarks': len(qs),
        'questions': qs,
    }]

    out = 'window.MZ_CONTENT = ' + json.dumps(doc, ensure_ascii=False, separators=(',', ':')) + ';\n'
    open(CONTENT, 'w', encoding='utf-8').write(out)
    print('comprehensive exam: %d questions, %d marks, key %s'
          % (len(qs), len(qs), sub['finals'][0]['key']))


if __name__ == '__main__':
    main()
