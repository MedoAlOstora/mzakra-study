# -*- coding: utf-8 -*-
"""RETIRED 23 Dec 2026: the IS essay questions now live in assets/js/practice-questions.js
(the same essay section the other subjects use), not as a standalone exam. This script is
kept only as the record of how the 35 questions were assembled.

Publish the Information Systems essay-question bank.

Every question is an essay: no marks, no answer box, the model answer behind
«عرض الحل» on the exam page and open on the review page.

Two sources:
  * the printed essay questions from the three IS papers already on the site
    (the 2026 midterm, the 2026 final and the 2025 final), kept exactly as
    printed with their own model answers;
  * questions written for this bank to cover the syllabus topics those papers
    never asked (lectures 3-8 in particular), with answers taken from the
    lecture material.

The bank is ordered by the syllabus: lecture 1 to lecture 8, and the three
systems-development questions from the 2025 paper last, because that topic is
not in the current seven lectures.
"""
import io
import json
import os

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, 'is-essay-bank')
CONTENT = os.path.join(os.path.dirname(HERE), 'assets/js/content.js')

EXAM_ID = 'essay-bank'
EXAM_KEY = 'information-systems/essay-bank'
TITLE_AR = 'أساسيات نظم المعلومات — بنك الأسئلة المقالية'
TITLE_EN = 'Information Systems — Essay Question Bank'
SCOPE = 'bank'

L1 = ('محاضرة ١ — مقدمة ومكونات نظم المعلومات', 'Lecture 1 — Introduction and components of IS')
L2 = ('محاضرة ٢ — نظم المعلومات في المنظمات', 'Lecture 2 — Information systems in organisations')
L3 = ('محاضرة ٣ — قيمة المعلومات وجودتها', 'Lecture 3 — The value and quality of information')
L4 = ('محاضرة ٤ — الميزة التنافسية وسلاسل القيمة والعولمة', 'Lecture 4 — Competitive advantage, value chains and globalisation')
L5 = ('محاضرة ٥ — تقييم الاستثمارات في نظم المعلومات', 'Lecture 5 — Valuing and evaluating IS investments')
L6 = ('محاضرة ٦ — الأعمال الإلكترونية وتطبيقات المؤسسات', 'Lecture 6 — E-business and enterprise applications')
L8 = ('محاضرة ٨ — أمن نظم المعلومات', 'Lecture 8 — Security of information systems')

# (source, topic). source is ('paper', paper_id, question_key) or ('own', item_id).
ORDER = [
    (('paper', 'paper-midterm-2026', 'information-systems/paper-midterm-2026/q1'), L1),
    (('paper', 'paper-2026', 'information-systems/paper-2026/q21'), L1),
    (('paper', 'paper-2026', 'information-systems/paper-2026/q22'), L1),
    (('paper', 'paper-2026', 'information-systems/paper-2026/q24'), L1),
    (('own', 'l1-is-vs-it'), L1),
    (('own', 'l1-digital-transformation'), L1),

    (('paper', 'paper-midterm-2026', 'information-systems/paper-midterm-2026/q2'), L2),
    (('paper', 'paper-2026', 'information-systems/paper-2026/q23'), L2),
    (('paper', 'paper-2025', 'information-systems/paper-2025/q16'), L2),
    (('own', 'l2-org-change'), L2),
    (('own', 'l2-eis-flow'), L2),
    (('own', 'l2-is-department'), L2),

    (('paper', 'paper-2025', 'information-systems/paper-2025/q15'), L3),
    (('own', 'l3-costs-lifecycle'), L3),
    (('own', 'l3-info-value'), L3),
    (('own', 'l3-quality-dims'), L3),
    (('own', 'l3-quality-cost-gigo'), L3),

    (('paper', 'paper-midterm-2026', 'information-systems/paper-midterm-2026/q3'), L4),
    (('own', 'l4-competitive-strategies'), L4),
    (('own', 'l4-porter'), L4),
    (('own', 'l4-value-chain'), L4),
    (('own', 'l4-globalization'), L4),

    (('own', 'l5-why-evaluate-tco'), L5),
    (('own', 'l5-tangible-intangible'), L5),
    (('own', 'l5-financial-methods'), L5),
    (('own', 'l5-multi-criteria'), L5),
    (('own', 'l5-innovation'), L5),

    (('own', 'l6-ebusiness-models'), L6),
    (('own', 'l6-intranet-extranet'), L6),
    (('own', 'l6-egov'), L6),

    (('own', 'l8-why-vulnerable'), L8),
    (('own', 'l8-threats-malware'), L8),
    (('own', 'l8-target-managerial'), L8),
    (('own', 'l8-controls'), L8),
    (('own', 'l8-framework-usability-cloud-law'), L8),
]


def load_content():
    raw = io.open(CONTENT, encoding='utf-8').read()
    return raw, json.loads(raw[raw.find('{'):raw.rfind('}') + 1])


def save_content(raw, doc):
    head = raw[:raw.find('{')]
    tail = raw[raw.rfind('}') + 1:]
    io.open(CONTENT, 'w', encoding='utf-8').write(
        head + json.dumps(doc, ensure_ascii=False, separators=(',', ':')) + tail)


def build():
    raise SystemExit('retired: the IS essay questions live in assets/js/practice-questions.js now')
    own = {}
    for name in ('a.json', 'b.json'):
        for item in json.load(io.open(os.path.join(SRC, name), encoding='utf-8')):
            assert item['id'] not in own, item['id']
            own[item['id']] = item

    raw, doc = load_content()
    sub = [s for s in doc['subjects'] if s['id'] == 'information-systems'][0]
    papers = {p['id']: p for p in sub.get('papers', [])}

    questions = []
    used_own = set()
    used_paper = set()
    for n, (source, topic) in enumerate(ORDER, 1):
        if source[0] == 'paper':
            _, pid, qkey = source
            paper = papers[pid]
            q = [x for x in paper['questions'] if x['key'] == qkey]
            assert len(q) == 1, qkey
            q = q[0]
            assert q.get('type') == 'essay', qkey
            assert q.get('modelAnswer') and q['modelAnswer'].get('ar'), qkey
            entry = {
                'id': 'q%d' % n,
                'key': '%s/q%d' % (EXAM_KEY, n),
                'mode': 'essay',
                'type': 'essay',
                'marks': 0,
                'topic': {'ar': topic[0], 'en': topic[1]},
                'source': {'paper': pid, 'question': qkey},
                'question': {'ar': q['question']['ar'], 'en': q['question'].get('en', '')},
                'image': None,
                'diagram': None,
                'modelAnswer': {'ar': q['modelAnswer']['ar'], 'en': q['modelAnswer'].get('en', '')},
            }
            used_paper.add(qkey)
        else:
            item = own[source[1]]
            used_own.add(source[1])
            entry = {
                'id': 'q%d' % n,
                'key': '%s/q%d' % (EXAM_KEY, n),
                'mode': 'essay',
                'type': 'essay',
                'marks': 0,
                'topic': {'ar': item['topicAr'], 'en': item['topicEn']},
                'source': {'written': True},
                'question': {'ar': item['qAr'], 'en': item['qEn']},
                'image': None,
                'diagram': None,
                'modelAnswer': {'ar': item['aAr'], 'en': item['aEn']},
            }
        questions.append(entry)

    missing = set(own) - used_own
    assert not missing, missing

    exam = {
        'id': EXAM_ID,
        'key': EXAM_KEY,
        'titleAr': TITLE_AR,
        'titleEn': TITLE_EN,
        'scope': SCOPE,
        'totalMarks': 0,
        'questions': questions,
    }

    finals = sub.setdefault('finals', [])
    finals[:] = [f for f in finals if f.get('id') != EXAM_ID]
    finals.append(exam)
    save_content(raw, doc)

    print('published %s: %d essay questions, 0 marks' % (EXAM_KEY, len(questions)))
    print('  from papers: %d, written for the bank: %d' % (len(used_paper), len(used_own)))


if __name__ == '__main__':
    build()
