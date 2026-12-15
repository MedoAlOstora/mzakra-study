#!/usr/bin/env python3
"""Add the OOP 2026 and 2025 papers to البرمجة الكائنية.

They live in subject.papers, not in subject.finals, so the backend never sees
them: no leaderboard, no attempt, nothing to rank. Multiple-choice questions
carry marks and are graded on the page; the written questions only reveal a
model answer. A question may carry `code` (the paper's listing transcribed as
text, shown in a code block) or `image` (a diagram redrawn for the site), shown
right under the question text.
"""
import json
import os
import sys

SITE = '/tmp/site'
CONTENT = os.path.join(SITE, 'assets/js/content.js')
SUBJECT_ID = 'oop'


def main():
    spec = json.load(open(os.path.join(SITE, '_build/oop-papers.json'), encoding='utf-8'))

    src = open(CONTENT, encoding='utf-8').read()
    start, end = src.find('{'), src.rfind('}')
    doc = json.loads(src[start:end + 1])
    sub = [s for s in doc['subjects'] if s['id'] == SUBJECT_ID][0]

    papers = []
    for p in spec['papers']:
        qs = []
        for i, q in enumerate(p['questions'], 1):
            ty = q['type']
            item = {
                'key': '%s/%s/q%d' % (SUBJECT_ID, p['id'], i),
                'no': q['no'],
                'type': ty,
                'question': {'ar': q['qAr'], 'en': q['qEn']},
            }
            if q.get('image'):
                img = q['image']
                if not os.path.exists(os.path.join(SITE, img)):
                    sys.exit('%s %s: missing image %s' % (p['id'], q['no'], img))
                item['image'] = img
            if q.get('code'):
                item['code'] = q['code']
            if ty == 'mcq':
                item['marks'] = q['marks']
                item['choices'] = {'ar': q['cAr'], 'en': q['cEn']}
                item['correctIndex'] = q['correct']
                item['explanation'] = {'ar': q['expAr'], 'en': q['expEn']}
                if not 0 <= q['correct'] < len(q['cAr']):
                    sys.exit('%s %s: bad correct index' % (p['id'], q['no']))
                if len(q['cAr']) != len(q['cEn']):
                    sys.exit('%s %s: choice count differs ar/en' % (p['id'], q['no']))
            elif ty == 'tf':
                item['marks'] = q['marks']
                item['correct'] = bool(q['correct'])
                item['explanation'] = {'ar': q['expAr'], 'en': q['expEn']}
            else:
                if q.get('sols'):
                    item['solutions'] = [
                        {'label': {'ar': x['labelAr'], 'en': x['labelEn']},
                         'text': {'ar': x['aAr'], 'en': x['aEn']}}
                        for x in q['sols']
                    ]
                else:
                    item['modelAnswer'] = {'ar': q['aAr'], 'en': q['aEn']}
            qs.append(item)

        papers.append({
            'id': p['id'],
            'year': p['year'],
            'tagAr': 'امتحان %s' % p['year'],
            'tagEn': '%s paper' % p['year'],
            'titleAr': p['titleAr'],
            'titleEn': p['titleEn'],
            'metaAr': p['metaAr'],
            'metaEn': p['metaEn'],
            'noteAr': p.get('noteAr', ''),
            'noteEn': p.get('noteEn', ''),
            'questions': qs,
        })
    sub['papers'] = papers

    out = 'window.MZ_CONTENT = ' + json.dumps(doc, ensure_ascii=False, separators=(',', ':')) + ';\n'
    open(CONTENT, 'w', encoding='utf-8').write(out)

    for p in papers:
        mcq = [q for q in p['questions'] if q['type'] == 'mcq']
        tf = [q for q in p['questions'] if q['type'] == 'tf']
        open_q = [q for q in p['questions'] if q['type'] in ('short', 'essay')]
        withimg = [q for q in p['questions'] if q.get('image')]
        marks = sum(q.get('marks', 0) for q in mcq + tf)
        print('%s: %d questions — mcq %d (%d marks), true/false %d (%d marks), written %d (no marks), images %d, objective total %d'
              % (p['id'], len(p['questions']), len(mcq), sum(q['marks'] for q in mcq),
                 len(tf), sum(q['marks'] for q in tf), len(open_q), len(withimg), marks))


if __name__ == '__main__':
    main()
