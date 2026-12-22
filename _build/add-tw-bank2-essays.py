# -*- coding: utf-8 -*-
"""Put Question Bank 2's fifteen written questions into the Technical Writing
essay bank (assets/js/practice-questions.js): question, model answer, no marks.

They are not in the scored exam because the server keeps any attempt that
contains an essay out of the leaderboard until it is marked, and these carry no
marks to mark.
"""
import io
import json
import os
import re

HERE = os.path.dirname(os.path.abspath(__file__))
SITE = os.path.dirname(HERE)
SRC = os.path.join(HERE, 'tw-bank2')
FILE = os.path.join(SITE, 'assets/js/practice-questions.js')

TOPICS = [
    {'id': 'tw-basics', 'ar': 'أساسيات الكتابة التقنية وأنواع المستندات', 'en': 'Technical writing basics and document types'},
    {'id': 'tw-tools', 'ar': 'أدوات الكتابة التقنية', 'en': 'Tools of technical writing'},
    {'id': 'tw-cc', 'ar': 'الـ C\'s الأربعة والوضوح', 'en': 'The four C\'s and clarity'},
    {'id': 'tw-report', 'ar': 'التقرير التقني', 'en': 'The technical report'},
    {'id': 'tw-research', 'ar': 'الورقة البحثية', 'en': 'The research paper'},
    {'id': 'tw-cite', 'ar': 'أنماط الاستشهاد', 'en': 'Citation styles'},
    {'id': 'tw-journal', 'ar': 'مراجعة الدوريات واختيارها', 'en': 'Journal review and selection'},
    {'id': 'tw-plag', 'ar': 'الانتحال والاقتباس وإعادة الصياغة', 'en': 'Plagiarism, quoting and paraphrasing'},
    {'id': 'tw-proposal', 'ar': 'مقترح البحث', 'en': 'The research proposal'},
    {'id': 'tw-thesis', 'ar': 'الرسالة والتقرير النهائي', 'en': 'Thesis and final report'},
]

TOPIC_OF = {1: 'tw-basics', 2: 'tw-basics', 3: 'tw-tools', 4: 'tw-cc', 5: 'tw-cc',
            6: 'tw-report', 7: 'tw-report', 8: 'tw-research', 9: 'tw-cite',
            10: 'tw-journal', 11: 'tw-journal', 12: 'tw-plag', 13: 'tw-plag',
            14: 'tw-proposal', 15: 'tw-thesis'}


def main():
    en = json.load(io.open(os.path.join(SRC, 'written-en.json'), encoding='utf-8'))
    ar = json.load(io.open(os.path.join(SRC, 'written-ar.json'), encoding='utf-8'))
    assert len(en) == 15 and len(ar) == 15

    def tidy(text):
        # "1) …" lines become "1. …" so the site renders them as a numbered list,
        # and a wrapped list item is joined onto one line: a line break inside an
        # item ends the list and restarts the numbering at 1.
        text = re.sub(r'(?m)^[ \t]*(\d{1,2})\)[ \t]*', r'\1. ', text)
        out = []
        in_item = False
        for line in text.split('\n'):
            if re.match(r'^\d{1,2}\. ', line):
                in_item = True
                out.append(line.rstrip())
            elif in_item and line.strip() and not re.match(r'^[-*#>]|^```', line):
                out[-1] = out[-1].rstrip() + ' ' + line.strip()
            else:
                in_item = False
                out.append(line)
        return '\n'.join(out)

    items = []
    for q in en:
        a = ar[str(q['n'])]
        items.append({
            'key': 'technical-writing/essay/%d' % q['n'],
            'mode': 'essay',
            'marks': 0,
            'topic': TOPIC_OF[q['n']],
            'question': {'ar': tidy(a['q']), 'en': tidy(q['q'])},
            'modelAnswer': {'ar': tidy(a['a']), 'en': tidy(q['a'])},
        })

    raw = io.open(FILE, encoding='utf-8').read()
    m = re.search(r'var DATA = (\{.*?\});\n', raw, re.S)
    data = json.loads(m.group(1))
    data['technical-writing'] = items
    body = json.dumps(data, ensure_ascii=False, separators=(',', ':'))
    raw = raw[:m.start(1)] + body + raw[m.end(1):]

    # topic labels: replace any previous technical-writing topic block
    tm = re.search(r'(TOPICS = \[)(.*?)(\n  \])', raw, re.S)
    existing = tm.group(2)
    kept = '\n'.join(l for l in existing.split('\n') if "id: 'tw-" not in l)
    add = '\n'.join("    { id: '%s', ar: '%s', en: '%s' }," % (t['id'], t['ar'].replace("'", "\\'"), t['en'].replace("'", "\\'"))
                    for t in TOPICS)
    kept = kept.rstrip()
    if not kept.endswith(','):
        kept += ','
    raw = raw[:tm.start(2)] + kept + '\n' + add + raw[tm.end(2):]

    io.open(FILE, 'w', encoding='utf-8').write(raw)
    print('essay bank: %d technical-writing questions, %d topics' % (len(items), len(TOPICS)))


if __name__ == '__main__':
    main()
