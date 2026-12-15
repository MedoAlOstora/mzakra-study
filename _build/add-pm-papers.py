#!/usr/bin/env python3
"""Add the midterm paper (as it is) and the 2025/2026 papers to إدارة المشروعات.

  midterm  → assets/pdfs/pm-midterm.pdf, shown as-is from the quizzes group
  papers   → _build/pm-papers.json, rendered by paper.html with a show-answer
             button per question, no marks, no attempts, no leaderboard
"""
import json
import os
import shutil
import subprocess
import sys

SITE = '/tmp/site'
CONTENT = os.path.join(SITE, 'assets/js/content.js')
SUBJECT_ID = 'project-management'
MIDTERM_SRC = '/downloads/medterm.pdf'
MIDTERM_REL = 'assets/pdfs/pm-midterm.pdf'


def main():
    src_pdf = os.path.join(SITE, MIDTERM_REL)
    os.makedirs(os.path.dirname(src_pdf), exist_ok=True)
    shutil.copyfile(MIDTERM_SRC, src_pdf)
    pages = 0
    for line in subprocess.check_output(['pdfinfo', src_pdf], text=True).splitlines():
        if line.startswith('Pages:'):
            pages = int(line.split()[1])

    spec = json.load(open(os.path.join(SITE, '_build/pm-papers.json'), encoding='utf-8'))

    src = open(CONTENT, encoding='utf-8').read()
    start, end = src.find('{'), src.rfind('}')
    doc = json.loads(src[start:end + 1])
    sub = [s for s in doc['subjects'] if s['id'] == SUBJECT_ID][0]

    sub['midterm'] = {
        'path': MIDTERM_REL,
        'name': 'medterm.pdf',
        'bytes': os.path.getsize(src_pdf),
        'pages': pages,
        'tagAr': 'امتحان الميدتيرم',
        'tagEn': 'Midterm',
        'titleAr': 'امتحان الميدتيرم — إدارة المشروعات',
        'titleEn': 'Project Management — Midterm',
        'noteAr': 'الورقة الأصلية زى ما هى، بدون تعديل.',
    }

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

    print('midterm: %s, %d pages, %d bytes' % (MIDTERM_REL, pages, os.path.getsize(src_pdf)))
    for p in papers:
        print('paper %s: %d questions' % (p['id'], len(p['questions'])))


if __name__ == '__main__':
    main()
