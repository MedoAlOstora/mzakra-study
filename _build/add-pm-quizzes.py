#!/usr/bin/env python3
"""Insert the إدارة المشروعات lecture quizzes into content.js.

Reads _build/pm-quizzes-1-2.json and _build/pm-quizzes-3-4.json, which hold the
authored questions (Arabic + English, four choices, one correct index and an
explanation for each), and writes them into the project-management subject in
the shape the site's quiz player already uses.
"""
import glob
import json
import os
import sys

SITE = '/tmp/site'
CONTENT = os.path.join(SITE, 'assets/js/content.js')
SUBJECT_ID = 'project-management'


def load_specs():
    specs = {}
    for path in sorted(glob.glob(os.path.join(SITE, '_build/pm-quizzes-*.json'))):
        specs.update(json.load(open(path, encoding='utf-8')))
    return specs


def main():
    specs = load_specs()
    src = open(CONTENT, encoding='utf-8').read()
    start, end = src.find('{'), src.rfind('}')
    doc = json.loads(src[start:end + 1])

    sub = [s for s in doc['subjects'] if s['id'] == SUBJECT_ID][0]
    by_n = {L['n']: L for L in sub['lectures']}

    for n_str, spec in sorted(specs.items(), key=lambda kv: int(kv[0])):
        n = int(n_str)
        L = by_n.get(n)
        if L is None:
            sys.exit('lecture %d missing' % n)
        qs = []
        for i, q in enumerate(spec['questions'], 1):
            if len(q['cAr']) != 4 or len(q['cEn']) != 4:
                sys.exit('L%d q%d: needs four choices' % (n, i))
            if not 0 <= q['correct'] < 4:
                sys.exit('L%d q%d: correct index out of range' % (n, i))
            if not (q['qAr'] and q['qEn'] and q['expAr'] and q['expEn']):
                sys.exit('L%d q%d: missing a language' % (n, i))
            qs.append({
                'key': '%s/lecture-%d/q%d' % (SUBJECT_ID, n, i),
                'mode': 'mcq', 'type': 'mcq', 'marks': 1,
                'image': None, 'diagram': None,
                'question': {'ar': q['qAr'], 'en': q['qEn']},
                'choices': {'ar': q['cAr'], 'en': q['cEn']},
                'correctIndex': q['correct'],
                'explanation': {'ar': q['expAr'], 'en': q['expEn']},
            })
        L['quiz'] = {
            'key': '%s/lecture-%d' % (SUBJECT_ID, n),
            'titleAr': spec['titleAr'],
            'titleEn': spec['titleEn'],
            'totalMarks': len(qs),
            'questions': qs,
        }
        L['hasQuiz'] = True
        print('L%d quiz: %d questions, %d marks' % (n, len(qs), len(qs)))

    out = 'window.MZ_CONTENT = ' + json.dumps(doc, ensure_ascii=False, separators=(',', ':')) + ';\n'
    open(CONTENT, 'w', encoding='utf-8').write(out)
    print('quizzes in subject:', sum(1 for L in sub['lectures'] if L.get('quiz')))


if __name__ == '__main__':
    main()
