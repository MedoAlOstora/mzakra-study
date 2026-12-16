#!/usr/bin/env python3
"""Read each summary PDF's own printed heading and keep it as the title.

The heading is what the PDF itself prints after the running head, joined over the
lines it wraps on. The subtitle line that follows ("The basic definitions…",
"A concise general explanation…", "تعريفات…") marks the end of the heading.
"""
import json, os, re, subprocess

SITE = '/tmp/site'
STOP = ('the basic definitions', 'definitions, algorithm', 'a concise',
        'induction proof template', 'definitions, formulas',
        'التعريفات والقوانين', 'تعريفات وخطوات', 'تعريفات وصيغ',
        'قالب برهان', 'تعريفات', 'التمثيل')


def heading(path):
    txt = subprocess.run(['pdftotext', '-layout', path, '-'], capture_output=True, text=True).stdout
    lines = [l.strip() for l in txt.split('\n')]
    lines = [l for l in lines if l]
    out = []
    for l in lines[1:]:
        low = l.lower()
        if any(low.startswith(s) or s in low[:40] for s in STOP):
            break
        out.append(l)
        if len(out) >= 3:
            break
    return ' '.join(out).strip()


def main():
    res = {}
    for n in range(1, 8):
        item = {}
        for lang in ('ar', 'en'):
            p = os.path.join(SITE, 'assets/summaries/ds-l%d-%s.pdf' % (n, lang))
            item[lang] = heading(p)
        res[str(n)] = item
        print(n, '|', item['en'], '||', item['ar'])
    json.dump(res, open(os.path.join(SITE, '_build/ds-papers/titles.json'), 'w', encoding='utf-8'),
              ensure_ascii=False, indent=1)


if __name__ == '__main__':
    main()
