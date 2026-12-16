#!/usr/bin/env python3
"""Publish the two Business Administration past papers as scored exams.

Source: his Drive, «2 year frist term final → إدارة أعمال → old finals & midterm &
oral & practical Exams»: 2026.pdf (exam 2025/2026) and 2025.pdf (exam 2024/2025).
Each is four printed pages, 60 marks, two hours, examiner Dr. Alaa Allakany:
2026 runs eighty multiple-choice items then forty true/false; 2025 runs the
true/false block first. Both use the same bank, so the items are written once
and assembled in each paper's own order.

True/false items are published as two-choice questions (صح / غلط) because the
site's exam engine scores multiple choice only. Every item carries 0.5 marks so
each paper totals the 60 marks printed on it.
"""
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
SITE = '/tmp/site'
CONTENT = os.path.join(SITE, 'assets/js/content.js')
SUBJECT = 'business-administration'
MARK = 0.5

import bank_mcq_a as A  # noqa: E402
import bank_mcq_b as B  # noqa: E402
import bank_tf as T  # noqa: E402

MCQ = {}
for item in A.MCQ_A + B.MCQ_B:
    MCQ[item[0]] = item
TF = {item[0]: item for item in T.TF}

# 2025 prints the true/false block first, then the multiple-choice items in this order.
MCQ_2025 = ('M11 M12 M13 M14 M15 M16 M17 M18 M19 M20 M21 M22 M23 M24 M25 '
            'M1 M2 M3 M4 M5 M6 M7 M8 M9 M10 M26 M27 M28 M29 M30 M31 M32 M33 M34 M35 '
            'M36 M37 M38 M39 M40 M41 M42 M43 M44 M45 M46 M47 M48 M49 M50 M51 M52 M53 M54 M55 '
            'M56 M57 M58 M59 M60 M61 M62 M63 M64 M65 M66 M67 M68 M69 M70 M71 M72 M73 M74 M75 '
            'M76 M77 M78 M79 M80').split()
TF_2026 = ['T%d' % n for n in range(41, 51)] + ['T%d' % n for n in range(11, 41)]
TF_2025 = ['T%d' % n for n in range(1, 41)]


def mcq_item(key, mid):
    item = MCQ[mid]
    _, qen, qar, cen, car, correct, expen, expar = item
    return {
        'key': key, 'mode': 'mcq', 'type': 'mcq', 'marks': MARK,
        'image': None, 'diagram': None,
        'question': {'ar': qar, 'en': qen},
        'choices': {'ar': car, 'en': cen},
        'correctIndex': correct,
        'explanation': {'ar': expar, 'en': expen},
        'id': key.replace('/', '-'),
    }


def tf_item(key, tid):
    item = TF[tid]
    _, sen, sar, answer, expen, expar = item
    return {
        'key': key, 'mode': 'mcq', 'type': 'mcq', 'marks': MARK,
        'image': None, 'diagram': None,
        'question': {'ar': sar, 'en': sen},
        'choices': {'ar': ['صح', 'غلط'], 'en': ['True', 'False']},
        'correctIndex': 0 if answer else 1,
        'explanation': {'ar': expar, 'en': expen},
        'id': key.replace('/', '-'),
    }


def build(paper_id, mcqs, tfs, title_ar, title_en):
    qs = []
    for n, mid in enumerate(mcqs, 1):
        qs.append(mcq_item('%s/%s/q%d' % (SUBJECT, paper_id, n), mid))
    for mid in tfs:
        qs.append(tf_item('%s/%s/q%d' % (SUBJECT, paper_id, len(qs) + 1), mid))
    assert len(qs) == 120, len(qs)
    return {
        'id': paper_id,
        'key': '%s/%s' % (SUBJECT, paper_id),
        'scope': 'final',
        'titleAr': title_ar,
        'titleEn': title_en,
        'totalMarks': round(len(qs) * MARK),
        'questions': qs,
    }


def main():
    src = open(CONTENT, encoding='utf-8').read()
    i = src.find('window.MZ_CONTENT = ')
    j = src.find(';\n', i)
    doc = json.loads(src[i + len('window.MZ_CONTENT = '):j].rstrip().rstrip(';'))
    sub = [s for s in doc['subjects'] if s['id'] == SUBJECT][0]

    p2026 = build('paper-2026', ['M%d' % n for n in range(1, 81)], TF_2026,
                  'امتحان إدارة أعمال ٢٠٢٦',
                  'Business Administration — Exam 2026 (2025/2026)')
    p2025 = build('paper-2025', MCQ_2025, TF_2025,
                  'امتحان إدارة أعمال ٢٠٢٥',
                  'Business Administration — Exam 2025 (2024/2025)')

    p2026['pastPaper'] = True
    p2025['pastPaper'] = True
    p2026['tagAr'] = 'امتحان ٢٠٢٦'
    p2025['tagAr'] = 'امتحان ٢٠٢٥'
    keep = [f for f in sub.get('finals', []) if f['id'] not in ('paper-2026', 'paper-2025')]
    sub['finals'] = keep + [p2026, p2025]

    out = src[:i] + 'window.MZ_CONTENT = ' + json.dumps(doc, ensure_ascii=False, separators=(',', ':')) + src[j:]
    open(CONTENT, 'w', encoding='utf-8').write(out)
    for p in (p2026, p2025):
        print('%s: %d questions, %s marks' % (p['key'], len(p['questions']), p['totalMarks']))
        json.dump(p, open(os.path.join(HERE, p['id'] + '.json'), 'w', encoding='utf-8'),
                  ensure_ascii=False, indent=1)


if __name__ == '__main__':
    main()
