#!/usr/bin/env python3
"""Patch the Business Administration batch into content.js and practice-questions.js.

Idempotent: safe to re-run after new files appear in /tmp/basrc.
"""
import json, os, re, sys

SITE = '/tmp/site'
SRC = '/tmp/basrc'
CONTENT = SITE + '/assets/js/content.js'
PRACTICE = SITE + '/assets/js/practice-questions.js'
SUBJECT = 'business-administration'

# ---------- content.js ----------
raw = open(CONTENT, encoding='utf-8').read()
prefix = 'window.MZ_CONTENT = '
assert raw.startswith(prefix), raw[:40]
body = raw[len(prefix):].rstrip()
assert body.endswith(';'), body[-40:]
doc = json.loads(body[:-1])

sub = next((s for s in doc['subjects'] if s['id'] == SUBJECT), None)
if sub is None:
    sys.exit('subject %s not found' % SUBJECT)
by_n = {L['n']: L for L in sub['lectures']}

# lecture quizzes: unit -> lecture number that carries it
quiz_files = [(1, 'quiz-l1.json'), (2, 'quiz-l2.json'), (3, 'quiz-l345.json'),
              (6, 'quiz-l6.json'), (7, 'quiz-l7.json')]
for n, fname in quiz_files:
    path = os.path.join(SRC, fname)
    if not os.path.exists(path):
        continue
    q = json.load(open(path, encoding='utf-8'))
    for i, item in enumerate(q['questions'], 1):
        item['id'] = 'q%d' % i
    L = by_n.get(n)
    if L is None:
        sys.exit('lecture %d missing' % n)
    L['quiz'] = q
    L['hasQuiz'] = True

# comprehensive exam
exam_path = os.path.join(SRC, 'exam-final-01.json')
if os.path.exists(exam_path):
    exam = json.load(open(exam_path, encoding='utf-8'))
    for i, item in enumerate(exam['questions'], 1):
        item['id'] = 'q%d' % i
    finals = sub.setdefault('finals', [])
    finals = [f for f in finals if f.get('key') != exam['key']]
    finals.append(exam)
    sub['finals'] = finals

open(CONTENT, 'w', encoding='utf-8').write(
    prefix + json.dumps(doc, ensure_ascii=False, separators=(',', ':')) + ';\n')

# ---------- practice-questions.js ----------
praw = open(PRACTICE, encoding='utf-8').read()
m = re.search(r'var DATA = (\{.*?\});\n', praw, re.S)
if not m:
    sys.exit('DATA block not found')
data = json.loads(m.group(1))

essays_path = os.path.join(SRC, 'essays.json')
if os.path.exists(essays_path):
    essays = json.load(open(essays_path, encoding='utf-8'))
    data[SUBJECT] = essays
    print('essays: %d' % len(essays))

praw = praw[:m.start(1)] + json.dumps(data, ensure_ascii=False, separators=(',', ':')) + praw[m.end(1):]

# topics for the new subject, in reading order
TOPICS = [
    ('ba-business', 'أساسيات الأعمال والقيمة', 'Business basics and value'),
    ('ba-ideas', 'أنواع الأعمال ومصادر الأفكار', 'Business types and idea sources'),
    ('ba-market', 'بحث السوق والموقع', 'Market research and location'),
    ('ba-bmc', 'نموذج العمل (Business Model Canvas)', 'Business Model Canvas'),
    ('ba-funding', 'تمويل الشركات الناشئة', 'Startup funding'),
    ('ba-valuation', 'التقييم والملكية والتخفيف', 'Valuation, ownership and dilution'),
]
anchor = "    { id: 'z', ar: 'تحويل Z', en: 'The Z transform' }"
if anchor in praw:
    have = set(re.findall(r"\{ id: '([a-z0-9-]+)'", praw))
    add = ''.join(
        ",\n    { id: '%s', ar: '%s', en: '%s' }" % (i, a, e)
        for i, a, e in TOPICS if i not in have)
    if add:
        praw = praw.replace(anchor, anchor + add, 1)

open(PRACTICE, 'w', encoding='utf-8').write(praw)
print('content.js and practice-questions.js patched')
