#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Render code fragments inside exam questions and options as code.

Mohamed spotted that C# snippets inside multiple-choice stems and options were
plain prose (Q22 of the OOP 2027 paper: «: this("Unknown", 0)»). The site
already has the formatter: backticks in a question or a choice become an inline
<code class="inline-code"> block, and a fenced block becomes the code figure
with line numbers and colours.

This wraps the fragments in backticks. Dry run by default:
    python3 _build/wrap-code-in-questions.py --dry
Apply:
    python3 _build/wrap-code-in-questions.py
"""
import json
import os
import re
import sys

SITE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CONTENT = os.path.join(SITE, 'assets/js/content.js')

TYPE = (r'(?:int|string|double|bool|decimal|char|float|long|short|byte|object|var'
        r'|void|[A-Z][A-Za-z0-9_]*)')
MOD = r'(?:public|private|protected|internal|static|abstract|sealed|virtual|override|readonly|const)'

# أجزاء كود C# حقيقية بس. أى حاجة فيها مسافة قبل القوس () مش كود (زى «System (DSS)»)،
# وأى نص فيه رياضيات LaTeX بيتساب زى ما هو.
SNIPPET = re.compile(
    r'(?:'
    r'class\s+\w+\s*(?::\s*[\w,\s]+)?\s*\{[^{}]*\}'
    r'|:\s*(?:this|base)\s*\([^)]*\)'
    r'|' + TYPE + r'\s+[A-Za-z_]\w*\s*=\s*[^;=]+;'
    r'|new\s+[A-Za-z_]\w*\s*\([^)]*\)\s*;?'
    r'|' + MOD + r'\s+[^;{}]*?(?:\{[^{}]*\}|;[^\s])'
    r'|[A-Za-z_][\w\.]*\([^()]*\)\s*;'
    r'|[A-Za-z_][\w\.]*\(\)'
    r')'
)
MATH = re.compile(r'\\\(|\\\)|\$|\\dfrac|\\frac|\\mathbb')
SIGNAL = re.compile(r'[{};]|=>|\([^)]*\)')


def wrap(text):
    s = str(text or '')
    if not s or '`' in s or MATH.search(s):
        return s
    words = len(s.split())
    out, pos = [], 0
    for m in SNIPPET.finditer(s):
        frag = m.group(0)
        if m.start() < pos:
            continue
        if len(frag.strip()) < 3 or not SIGNAL.search(frag):
            continue
        # فى جملة طويلة (سؤال مقالى مثلاً) منلفّش نداء دالة عابر؛ بس تعريف واضح
        if words > 12 and not re.search(r'[{}]|=|new\s', frag):
            continue
        out.append(s[pos:m.start()])
        out.append('`' + frag.strip() + '`')
        pos = m.end()
    out.append(s[pos:])
    return ''.join(out)


def walk(node, hits):
    pair = node.get('question')
    if isinstance(pair, dict):
        for lang in ('ar', 'en'):
            if pair.get(lang):
                new = wrap(pair[lang])
                if new != pair[lang]:
                    hits.append((pair[lang], new))
                    pair[lang] = new
    choices = node.get('choices')
    if isinstance(choices, dict):
        for lang in ('ar', 'en'):
            arr = choices.get(lang) or []
            for i, c in enumerate(arr):
                new = wrap(c)
                if new != c:
                    hits.append((c, new))
                    arr[i] = new


def main():
    dry = '--dry' in sys.argv
    src = open(CONTENT, encoding='utf-8').read()
    doc = json.loads(src[src.find('{'):src.rfind('}') + 1])
    total = 0
    for sub in doc['subjects']:
        for ex in (sub.get('finals') or []) + (sub.get('papers') or []):
            hits = []
            for q in ex.get('questions') or []:
                walk(q, hits)
            if hits:
                total += len(hits)
                print('%-22s %-16s %3d fragments' % (sub['id'], ex['id'], len(hits)))
                if dry:
                    for old, new in hits[:2]:
                        print('    -', old[:70].replace('\n', ' '))
                        print('      ->', new[:95].replace('\n', ' '))
    print('total fragments:', total, '(dry run, nothing written)' if dry else '(written)')
    if dry:
        return
    out = 'window.MZ_CONTENT = ' + json.dumps(doc, ensure_ascii=False, separators=(',', ':')) + ';\n'
    open(CONTENT, 'w', encoding='utf-8').write(out)


if __name__ == '__main__':
    main()
