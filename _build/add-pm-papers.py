#!/usr/bin/env python3
"""Add the 2025/2026 papers to إدارة المشروعات.

  papers → _build/pm-papers.json, rendered by paper.html with a show-answer
           button per question, no marks, no attempts, no leaderboard

The midterm PDF card was dropped from the site and its file deleted, so nothing
here copies or points at assets/pdfs/pm-midterm.pdf any more.
"""
import json
import os
import sys

SITE = '/tmp/site'
CONTENT = os.path.join(SITE, 'assets/js/content.js')
SUBJECT_ID = 'project-management'


def main():
    spec = json.load(open(os.path.join(SITE, '_build/pm-papers.json'), encoding='utf-8'))

    src = open(CONTENT, encoding='utf-8').read()
    start, end = src.find('{'), src.rfind('}')
    doc = json.loads(src[start:end + 1])
    sub = [s for s in doc['subjects'] if s['id'] == SUBJECT_ID][0]

    sub.pop('midterm', None)  # the midterm is a playable exam, not a PDF card

    papers = []
    for p in spec['papers']:
        qs = []
        for i, q in enumerate(p['questions'], 1):
            for k in ('qAr', 'qEn', 'aAr', 'aEn'):
                if not q.get(k):
                    sys.exit('%s q%s missing %s' % (p['id'], q['no'], k))
            qs.append({
                'key': '%s/%s/q%d' % (SUBJECT_ID, p['id'], i),
                'no': q['no'],
                'question': {'ar': q['qAr'], 'en': q['qEn']},
                'modelAnswer': {'ar': q['aAr'], 'en': q['aEn']},
            })
        papers.append({
            'id': p['id'],
            'year': p['year'],
            'tagAr': 'امتحان %s' % p['year'],
            'tagEn': '%s paper' % p['year'],
            'titleAr': p['titleAr'],
            'titleEn': p['titleEn'],
            'metaAr': p['metaAr'],
            'metaEn': p['metaEn'],
            'questions': qs,
        })
    sub['papers'] = papers

    out = 'window.MZ_CONTENT = ' + json.dumps(doc, ensure_ascii=False, separators=(',', ':')) + ';\n'
    open(CONTENT, 'w', encoding='utf-8').write(out)

    for p in papers:
        print('paper %s: %d questions' % (p['id'], len(p['questions'])))


if __name__ == '__main__':
    main()
