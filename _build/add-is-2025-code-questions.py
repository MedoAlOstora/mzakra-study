# -*- coding: utf-8 -*-
"""Add the three Python code-output questions (Q1 items 8-10) that the printed
IS 2025 paper carries and that were left out when the paper was first typed up.

The code boxes are pictures of the paper, not retyped code. Answers come from
Python itself (the subject material does not cover Python), never from the pen
marks on the scan.
"""
import json, os

HERE = os.path.dirname(os.path.abspath(__file__))
CONTENT = os.path.join(HERE, '..', 'assets', 'js', 'content.js')

QS = [
    {
        'key': 'information-systems/paper-2025/q1.8',
        'no': '1.8',
        'type': 'mcq',
        'question': {
            'ar': 'إيه اللي هيطبعه الكود ده؟ (بايثون)',
            'en': 'What will be the output of the following Python code?',
        },
        'marks': 2,
        'image': 'assets/papers/is-2025-q1-8.jpg',
        'choices': {
            'ar': ['1234567', '123456', 'Error', 'None of the above'],
            'en': ['1234567', '123456', 'Error', 'None of the above'],
        },
        'correctIndex': 1,
        'explanation': {
            'ar': '‏`0o7` قيمتها 7، فاللوب بتقف أول ما i توصل 7، وقبل كده بتطبع 1 2 3 4 5 6.',
            'en': '`0o7` is 7, so the loop stops when i reaches 7; before that it prints 1 2 3 4 5 6.',
        },
    },
    {
        'key': 'information-systems/paper-2025/q1.9',
        'no': '1.9',
        'type': 'mcq',
        'question': {
            'ar': 'إيه اللي هيطبعه البرنامج ده؟ (بايثون)',
            'en': 'What is the output of the following program?',
        },
        'marks': 2,
        'image': 'assets/papers/is-2025-q1-9.jpg',
        'choices': {
            'ar': ['Error', 'geeksforgeeks', 'geeks', 'None of the above'],
            'en': ['Error', 'geeksforgeeks', 'geeks', 'None of the above'],
        },
        'correctIndex': 0,
        'explanation': {
            'ar': '‏`range()` بتاخد عدد صحيح، و`my_string` نص، فالسطر بيدى TypeError قبل ما يطبع أى حاجة.',
            'en': '`range()` needs an integer and `my_string` is a string, so that line raises a TypeError before anything is printed.',
        },
    },
    {
        'key': 'information-systems/paper-2025/q1.10',
        'no': '1.10',
        'type': 'mcq',
        'question': {
            'ar': 'إيه اللي هيطبعه البرنامج ده؟ (بايثون)',
            'en': 'What is the output of the following program?',
        },
        'marks': 2,
        'image': 'assets/papers/is-2025-q1-10.jpg',
        'choices': {
            'ar': ['D C', 'E B', 'D B', 'E KeyError'],
            'en': ['D C', 'E B', 'D B', 'E KeyError'],
        },
        'correctIndex': 3,
        'explanation': {
            'ar': '‏`D[D[D[1][2]]]` توصلنا لـ D["D"] فطبع E، بعدها `D[1]["A"][2]` بيدى KeyError لأن {1:"A"} مفيش فيها مفتاح 2.',
            'en': '`D[D[D[1][2]]]` resolves to D["D"], which prints E; then `D[1]["A"][2]` raises KeyError because {1: "A"} has no key 2.',
        },
    },
]


def main():
    s = open(CONTENT, encoding='utf-8').read()
    doc = json.loads(s[len('window.MZ_CONTENT = '):].rstrip().rstrip(';'))
    paper = None
    for sub in doc['subjects']:
        if sub['id'] != 'information-systems':
            continue
        for p in sub.get('papers') or []:
            if p['id'] == 'paper-2025':
                paper = p
    if paper is None:
        raise SystemExit('IS 2025 paper not found')

    have = set(q['no'] for q in paper['questions'])
    qs = [q for q in paper['questions'] if q['no'] not in ('1.8', '1.9', '1.10')]
    # keep the paper's own order: Q1 items first, then Q2, then Q3
    new = []
    for q in qs:
        new.append(q)
        if q['no'] == '1.7':
            new.extend(QS)
    paper['questions'] = new

    paper['noteAr'] = ('السؤال الأول ١٠ أسئلة اختيار من متعدد (٢٠ درجة)، وفيه تلات أسئلة كود بايثون '
                       '(٨ و٩ و١٠) منقولين بصورة من الورقة زي ما هما. السؤال الثانى: حدد المستوى '
                       'التنظيمى اللى بيدعم كل موقف من المواقف اللى جاية (١٥ درجة).')
    paper['noteEn'] = ('Question 1 is ten multiple-choice questions (20 marks), three of them Python '
                       'code-output questions (8, 9 and 10) shown as pictures of the paper. Question 2: '
                       'state the level that can support each of the following situations (15 points).')

    out = 'window.MZ_CONTENT = ' + json.dumps(doc, ensure_ascii=False, separators=(',', ':')) + ';\n'
    open(CONTENT, 'w', encoding='utf-8').write(out)

    mcq = [q for q in paper['questions'] if q['type'] == 'mcq']
    print('%s: %d questions — mcq %d (%d marks), images %d, objective total %d'
          % (paper['id'], len(paper['questions']), len(mcq), sum(q['marks'] for q in mcq),
             len([q for q in paper['questions'] if q.get('image')]),
             sum(q.get('marks', 0) for q in paper['questions'] if q['type'] in ('mcq', 'tf'))))


if __name__ == '__main__':
    main()
