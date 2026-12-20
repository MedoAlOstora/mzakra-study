#!/usr/bin/env python3
"""Essay answers: number only what is a real enumeration.

A numbered run of lines stays numbered when the items are a labelled list
(a short name, then a colon, then the explanation) or short item names.
When the run is really prose that happened to be numbered line by line, the
numbers are dropped and each sentence becomes its own paragraph.

Text is never reworded: only the line numbering and the blank lines between
paragraphs change. The IS midterm has its own generator and is skipped here.
"""
import json
import re
import sys

CONTENT = '/tmp/site/assets/js/content.js'

TARGETS = {
    ('information-systems', 'paper-2026'),
    ('information-systems', 'paper-2025'),
    ('project-management', 'paper-2026'),
    ('project-management', 'paper-2025'),
}

NUM = re.compile(r'^\s*\d+[.)]\s+(.*)$')


def keep_list(run):
    if len(run) < 2:
        return False
    labelled = 0
    for item in run:
        head = ' '.join(item.split()[:4])
        if ':' in head:
            labelled += 1
    avg = sum(len(i.split()) for i in run) / float(len(run))
    return (labelled >= 0.5 * len(run)) or avg <= 10


def refmt(text):
    lines = text.split('\n')
    out = []
    i = 0
    changed = False
    while i < len(lines):
        m = NUM.match(lines[i])
        if not m:
            out.append(lines[i])
            i += 1
            continue
        run = []
        while i < len(lines):
            mm = NUM.match(lines[i])
            if not mm:
                break
            run.append(mm.group(1).strip())
            i += 1
        if keep_list(run):
            for n, item in enumerate(run, 1):
                out.append('%d. %s' % (n, item))
        else:
            changed = True
            for item in run:
                out.append(item)
                out.append('')
    res = re.sub(r'\n{3,}', '\n\n', '\n'.join(out)).strip()
    return res, changed



def denumber(text):
    """Drop every leading line number, keep each sentence its own paragraph."""
    lines = text.split('\n')
    out = []
    for line in lines:
        m = NUM.match(line)
        if m:
            out.append(m.group(1).strip())
            out.append('')
        else:
            out.append(line)
    return re.sub(r'\n{3,}', '\n\n', '\n'.join(out)).strip()


def numbered_count(text):
    return sum(1 for line in text.split('\n') if NUM.match(line))


def align_pair(pair):
    """Arabic and English must look the same: if one is numbered and the other
    is not, drop the numbers from both."""
    if not pair:
        return 0
    ar, en = pair.get('ar'), pair.get('en')
    if not ar or not en:
        return 0
    if numbered_count(ar) == numbered_count(en):
        return 0
    pair['ar'] = denumber(ar)
    pair['en'] = denumber(en)
    return 1


def main():
    src = open(CONTENT, encoding='utf-8').read()
    head = src[:src.find('{')]
    tail = src[src.rfind('}') + 1:]
    doc = json.loads(src[src.find('{'):src.rfind('}') + 1])
    report = []
    for sub in doc['subjects']:
        for paper in (sub.get('papers') or []):
            if (sub['id'], paper['id']) not in TARGETS:
                continue
            n_changed = 0
            for q in paper.get('questions') or []:
                ma = q.get('modelAnswer')
                if ma:
                    for lang in ('ar', 'en'):
                        if ma.get(lang):
                            new, ch = refmt(ma[lang])
                            if ch:
                                ma[lang] = new
                                n_changed += 1
                for sol in q.get('solutions') or []:
                    txt = sol.get('text') or {}
                    for lang in ('ar', 'en'):
                        if txt.get(lang):
                            new, ch = refmt(txt[lang])
                            if ch:
                                txt[lang] = new
                                n_changed += 1
            for q in paper.get('questions') or []:
                n_changed += align_pair(q.get('modelAnswer'))
                for sol in q.get('solutions') or []:
                    n_changed += align_pair(sol.get('text'))
            report.append((sub['id'], paper['id'], n_changed))
    out = head + json.dumps(doc, ensure_ascii=False, separators=(',', ':')) + tail
    open(CONTENT, 'w', encoding='utf-8').write(out)
    for r in report:
        print('%-24s %-12s answers de-numbered: %d' % r)
    print('content.js written', len(out), 'bytes')


if __name__ == '__main__':
    main()
