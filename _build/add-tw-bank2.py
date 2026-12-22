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

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, 'tw-bank2')
CONTENT = os.path.join(os.path.dirname(HERE), 'assets/js/content.js')

EXAM_ID = 'bank-02'
EXAM_KEY = 'technical-writing/bank-02'
TITLE_AR = 'الكتابة التقنية — بنك الأسئلة ٢'
TITLE_EN = 'Technical Writing — Question Bank 2'
MCQ_MARK = 1
TF_MARK = 0.5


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

    # The fifteen written questions are not in the exam: the server holds any
    # attempt that contains an essay out of the leaderboard until it is marked,
    # and these carry no marks to mark. They live in the subject's essay bank
    # (_build/add-tw-bank2-essays.py), answers shown, no marks.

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

    print('published %s: %d questions (%d mcq, %d true/false), total %s marks'
          % (EXAM_KEY, len(questions), len(mcq_en), len(tf_en), total))


if __name__ == '__main__':
    build()
