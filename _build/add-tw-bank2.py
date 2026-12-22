# -*- coding: utf-8 -*-
"""Publish Technical Writing — Question Bank 2.

Source: «Question Bank 2.pdf» (Drive, 22 Dec 2026), transcribed as printed:
181 multiple choice, 30 true/false, 15 written questions with their model
answers. English and Arabic for every question, choice and answer.
Written questions carry no marks; their model answer is shown instead.
"""
import io
import json
import os
import re

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, 'tw-bank2')
CONTENT = os.path.join(os.path.dirname(HERE), 'assets/js/content.js')

EXAM_ID = 'bank-02'
EXAM_KEY = 'technical-writing/bank-02'
TITLE_AR = 'الكتابة التقنية — بنك الأسئلة ٢'
TITLE_EN = 'Technical Writing — Question Bank 2'
MCQ_MARK = 1
TF_MARK = 0.5


TOPIC_OF = {1: 'tw-basics', 2: 'tw-basics', 3: 'tw-tools', 4: 'tw-cc', 5: 'tw-cc',
            6: 'tw-report', 7: 'tw-report', 8: 'tw-research', 9: 'tw-cite',
            10: 'tw-journal', 11: 'tw-journal', 12: 'tw-plag', 13: 'tw-plag',
            14: 'tw-proposal', 15: 'tw-thesis'}

TOPIC_AR = {'tw-basics': 'أساسيات الكتابة التقنية وأنواع المستندات', 'tw-tools': 'أدوات الكتابة التقنية',
            'tw-cc': "الـ C's الأربعة والوضوح", 'tw-report': 'التقرير التقني',
            'tw-research': 'الورقة البحثية', 'tw-cite': 'أنماط الاستشهاد',
            'tw-journal': 'مراجعة الدوريات واختيارها', 'tw-plag': 'الانتحال والاقتباس وإعادة الصياغة',
            'tw-proposal': 'مقترح البحث', 'tw-thesis': 'الرسالة والتقرير النهائي'}

TOPIC_EN = {'tw-basics': 'Technical writing basics and document types', 'tw-tools': 'Tools of technical writing',
            'tw-cc': "The four C's and clarity", 'tw-report': 'The technical report',
            'tw-research': 'The research paper', 'tw-cite': 'Citation styles',
            'tw-journal': 'Journal review and selection', 'tw-plag': 'Plagiarism, quoting and paraphrasing',
            'tw-proposal': 'The research proposal', 'tw-thesis': 'Thesis and final report'}


def tidy(text):
    """Numbered items: "1)" becomes "1.", and a wrapped item is joined onto one
    line, because a line break inside an item restarts the list at 1."""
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


def load_json(name):
    return json.load(io.open(os.path.join(SRC, name), encoding='utf-8'))


def load_content():
    raw = io.open(CONTENT, encoding='utf-8').read()
    return raw, json.loads(raw[raw.find('{'):raw.rfind('}') + 1])


def save_content(raw, doc):
    head = raw[:raw.find('{')]
    tail = raw[raw.rfind('}') + 1:]
    io.open(CONTENT, 'w', encoding='utf-8').write(
        head + json.dumps(doc, ensure_ascii=False, separators=(',', ':')) + tail)


def build():
    mcq_en, tf_en, wr_en = load_json('mcq-en.json'), load_json('tf-en.json'), load_json('written-en.json')
    mcq_ar, tf_ar, wr_ar = load_json('mcq-ar.json'), load_json('tf-ar.json'), load_json('written-ar.json')
    assert len(mcq_en) == 181 and len(tf_en) == 30 and len(wr_en) == 15

    questions = []
    for item in mcq_en:
        n = str(item['n'])
        ar = mcq_ar[n]
        letters = ['A', 'B', 'C', 'D']
        choices_en = [item['opts'][L] for L in letters]
        choices_ar = [ar['opts'][L] for L in letters]
        ci = letters.index(item['ans'])
        questions.append({
            'id': 'q%d' % item['n'],
            'key': '%s/q%d' % (EXAM_KEY, item['n']),
            'mode': 'mcq',
            'type': 'mcq',
            'marks': MCQ_MARK,
            'question': {'en': item['q'], 'ar': ar['q']},
            'image': None,
            'diagram': None,
            'choices': {'en': choices_en, 'ar': choices_ar},
            'correctIndex': ci,
            'explanation': {'en': 'Correct answer: ' + choices_en[ci] + '.',
                            'ar': 'الإجابة الصحيحة: ' + choices_ar[ci] + '.'},
        })

    for item in tf_en:
        n = str(item['n'])
        ar = tf_ar[n]
        ci = 0 if item['ans'] == 'True' else 1
        questions.append({
            'id': 'q%d' % (181 + item['n']),
            'key': '%s/q%d' % (EXAM_KEY, 181 + item['n']),
            'mode': 'mcq',
            'type': 'mcq',
            'marks': TF_MARK,
            'question': {'en': item['q'], 'ar': ar['q']},
            'image': None,
            'diagram': None,
            'choices': {'en': ['True', 'False'], 'ar': ['صح', 'غلط']},
            'correctIndex': ci,
            'explanation': {'en': 'The printed answer is ' + item['ans'] + '.',
                            'ar': 'الإجابة المطبوعة: ' + ('صح' if ci == 0 else 'غلط') + '.'},
        })

    # Part III: the fifteen written questions sit inside the exam exactly as the
    # 2026 paper does it - the question is there, it cannot be answered, it
    # carries no marks, and the answer is behind a reveal.
    for item in wr_en:
        n = str(item['n'])
        ar = wr_ar[n]
        questions.append({
            'id': 'w%d' % item['n'],
            'key': '%s/w%d' % (EXAM_KEY, item['n']),
            'mode': 'essay',
            'type': 'essay',
            'marks': 0,
            'topic': {'ar': TOPIC_AR[TOPIC_OF[item['n']]], 'en': TOPIC_EN[TOPIC_OF[item['n']]]},
            'question': {'en': tidy(item['q']), 'ar': tidy(ar['q'])},
            'image': None,
            'diagram': None,
            'modelAnswer': {'en': tidy(item['a']), 'ar': tidy(ar['a'])},
        })

    total = sum(q['marks'] for q in questions)
    exam = {
        'id': EXAM_ID,
        'key': EXAM_KEY,
        'titleAr': TITLE_AR,
        'titleEn': TITLE_EN,
        'totalMarks': total,
        'questions': questions,
    }

    raw, doc = load_content()
    tw = [s for s in doc['subjects'] if s['id'] == 'technical-writing'][0]
    finals = tw.setdefault('finals', [])
    finals[:] = [f for f in finals if f.get('id') != EXAM_ID]
    pos = next((i for i, f in enumerate(finals) if f.get('pastPaper')), len(finals))
    finals.insert(pos, exam)
    save_content(raw, doc)

    print('published %s: %d questions (%d mcq, %d true/false, %d written), total %s marks'
          % (EXAM_KEY, len(questions), len(mcq_en), len(tf_en), len(wr_en), total))


if __name__ == '__main__':
    build()
