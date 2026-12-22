# -*- coding: utf-8 -*-
"""Keep Question Bank 2's written questions out of the essay bank.

They now sit inside the bank itself (Part III), the way the 2026 paper does it,
so nothing is duplicated in «أسئلة مقالية»: this script removes the
technical-writing entries and their topic labels from practice-questions.js.
"""
import io
import json
import os
import re

HERE = os.path.dirname(os.path.abspath(__file__))
FILE = os.path.join(os.path.dirname(HERE), 'assets/js/practice-questions.js')


def main():
    raw = io.open(FILE, encoding='utf-8').read()
    m = re.search(r'var DATA = (\{.*?\});\n', raw, re.S)
    data = json.loads(m.group(1))
    removed = len(data.pop('technical-writing', []) or [])
    body = json.dumps(data, ensure_ascii=False, separators=(',', ':'))
    raw = raw[:m.start(1)] + body + raw[m.end(1):]

    tm = re.search(r'(TOPICS = \[)(.*?)(\n  \])', raw, re.S)
    kept = '\n'.join(l for l in tm.group(2).split('\n') if "id: 'tw-" not in l).rstrip()
    raw = raw[:tm.start(2)] + kept + raw[tm.end(2):]

    io.open(FILE, 'w', encoding='utf-8').write(raw)
    print('essay bank: removed %d technical-writing entries' % removed)


if __name__ == '__main__':
    main()
