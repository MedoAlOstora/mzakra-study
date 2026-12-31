#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""The original printed paper as a download on the 2027 past exams.

Mohamed asked (31 Dec) for a download button for the original paper on the
2027 past exams, and for the files on a paper to be ordered with the original
first. The papers sit in his Drive; they are copied into assets/papers and
linked from content.js:

  * technical-writing / tw-2027   (past paper page: paper.html)
  * oop / oop-2027                (registered exam: exam.html, has a board)
  * discrete-structure / ds-2027  (already carried both files — kept, order
                                   checked so the original stays first)

Exam pages render subject.finals entries in site.js; paper pages render
subject.papers entries in paper.js. Both read the same `files` array.
"""
import json
import os

SITE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CONTENT = os.path.join(SITE, 'assets/js/content.js')

PAPER_FILE = {'ar': 'الورقة كما طُبعت', 'en': 'The paper as printed'}

WANTED = {
    ('technical-writing', 'papers', 'tw-2027'): 'assets/papers/tw-2027.pdf',
    ('oop', 'finals', 'oop-2027'): 'assets/papers/oop-2027.pdf',
}


def main():
    src = open(CONTENT, encoding='utf-8').read()
    doc = json.loads(src[src.find('{'):src.rfind('}') + 1])

    for (subject_id, group, paper_id), path in WANTED.items():
        sub = [s for s in doc['subjects'] if s['id'] == subject_id][0]
        paper = [p for p in (sub.get(group) or []) if p.get('id') == paper_id][0]
        files = [f for f in (paper.get('files') or []) if f.get('path') != path]
        files.insert(0, dict(PAPER_FILE, path=path))
        paper['files'] = files
        print(subject_id, paper_id, '->', [f['path'] for f in files])

    # A paper keeps its original first even if a solution file was added first.
    def rank(f):
        blob = (f.get('path', '') + ' ' + f.get('ar', '') + ' ' + f.get('en', '')).lower()
        return 1 if ('solution' in blob or 'حل' in blob) else 0

    for sub in doc['subjects']:
        for group in ('papers', 'finals'):
            for paper in (sub.get(group) or []):
                files = paper.get('files') or []
                if len(files) < 2:
                    continue
                files.sort(key=rank)
                print('ordered', paper['id'], '->', [f['path'] for f in files])

    open(CONTENT, 'w', encoding='utf-8').write(
        'window.MZ_CONTENT = ' + json.dumps(doc, ensure_ascii=False, separators=(',', ':')) + ';\n')


if __name__ == '__main__':
    main()
