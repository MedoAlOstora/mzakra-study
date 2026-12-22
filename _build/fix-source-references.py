# -*- coding: utf-8 -*-
"""Remove every reference to the source material from quiz and exam questions.

Two jobs:
1. Put the IS calculation items back on the material's own numbers (restoring the
   original option lists from the pre-rewrite copy), keeping standalone wording.
2. Reword every question in every subject that pointed at its source
   ("according to the summary", "in the lecture", "listed in the slides",
   «حسب الملخص», «في المحاضرة») so it stands on its own.

Question count, order, option lists and correctIndex are never touched (except
the five IS items whose option lists are restored to the originals, which keeps
the same correct answer at the same position).
"""
import io
import json
import re
import sys

CONTENT = 'assets/js/content.js'
BEFORE = '/tmp/content-before-quiz.js'


def load(path):
    raw = io.open(path, encoding='utf-8').read()
    start, end = raw.find('{'), raw.rfind('}')
    return json.loads(raw[start:end + 1])


def save(path, doc):
    raw = io.open(path, encoding='utf-8').read()
    head = raw[:raw.find('{')]
    tail = raw[raw.rfind('}') + 1:]
    io.open(path, 'w', encoding='utf-8').write(head + json.dumps(doc, ensure_ascii=False, separators=(',', ':')) + tail)


# --- 1. IS calculation items: material's own numbers, standalone wording -----
RESTORE = {
    ('information-systems', 3, 'q3'): {
        'q_en': "A demand forecast raises a company's profit from 100,000 EGP to 130,000 EGP. "
                "What is the value of that information?",
        'q_ar': 'توقع طلب رفع ربح الشركة من 100,000 جنيه لـ130,000 جنيه. إيه قيمة المعلومات دي؟',
    },
    ('information-systems', 5, 'q4'): {
        'q_en': 'An ordering portal costs 600,000 EGP and brings a net benefit of 250,000 EGP each year. '
                'What is the payback period?',
        'q_ar': 'بوابة طلبات تكلفتها 600,000 جنيه وبتجيب منفعة صافية 250,000 جنيه كل سنة. إيه فترة الاسترداد؟',
    },
    ('information-systems', 5, 'q5'): {
        'q_en': 'Over four years that system brings total benefits of 1,000,000 EGP and costs 600,000 EGP. '
                'What is the ROI?',
        'q_ar': 'على مدى أربع سنوات النظام ده بيجيب منافع إجمالية 1,000,000 جنيه وتكلفته 600,000 جنيه. إيه الـROI؟',
    },
    ('information-systems', 5, 'q7'): {
        'q_en': "At the firm's 20% discount rate the project's benefits are worth 647,184 EGP today, and the "
                'project costs 600,000 EGP. What is its NPV?',
        'q_ar': 'عند معدل خصم 20% منافع المشروع قيمتها النهارده 647,184 جنيه، وتكلفة المشروع 600,000 جنيه. '
                'إيه الـNPV؟',
    },
    ('information-systems', 5, 'q9'): {
        'q_en': 'Three options are scored in a weighted model out of 500: off-the-shelf 345, Odoo ERP 380, '
                'custom build 315. Which one wins?',
        'q_ar': 'تلات خيارات اتقيّموا بنموذج مرجح من 500: الجاهز 345، وOdoo ERP 380، والبناء المخصص 315. '
                'مين اللي كسب؟',
    },
}

# --- 2. Source references across every subject ------------------------------
# quiz: ('quiz', lecture, qid) ; exam: ('final', finalId, index)
EDITS = {
    ('information-systems', 'quiz', 3, 'q10'): {
        'q_en': 'Stock market prices are highly perishable information. How long do they stay useful?',
        'q_ar': 'أسعار البورصة معلومات سريعة التلف. بتفضل مفيدة لمدة قد إيه؟',
    },
    ('information-systems', 'final', 'final-01', 12): {
        'q_en': 'Why is a lasting competitive advantage rarely the software itself?',
        'q_ar': 'ليه الميزة التنافسية اللي بتدوم نادرًا ما تكون البرمجيات نفسها؟',
    },
    ('information-systems', 'final', 'final-01', 22): {
        'q_en': 'What separates an extranet from an intranet?',
        'q_ar': 'إيه اللي بيميّز الإكسترانت عن الإنترانت؟',
    },
    ('information-systems', 'final', 'final-01', 34): {
        'q_en': 'What are the six drivers of globalisation?',
        'q_ar': 'إيه محركات العولمة الستة؟',
    },
    ('information-systems', 'final', 'final-01', 36): {
        'q_en': 'What advantage does Egypt offer as an outsourcing destination?',
        'q_ar': 'إيه ميزة مصر كوجهة للإسناد الخارجي؟',
    },
    ('information-systems', 'final', 'final-01', 49): {
        'q_en': 'Seen through an IS lens, which three angles describe an organisation?',
        'q_ar': 'بعيون نظم المعلومات، إيه التلات جوانب اللي بتوصف المنظمة؟',
    },
    ('technical-writing', 'quiz', 1, 'q1'): {
        'q_en': 'What is technical writing?',
        'q_ar': 'إيه تعريف الكتابة التقنية؟',
    },
    ('technical-writing', 'quiz', 1, 'q2'): {
        'q_en': 'How many of the three characteristics must hold for writing to count as technical writing?',
        'q_ar': 'كام خاصية من التلاتة لازم تتحقق عشان النص يتحسب كتابة تقنية؟',
    },
    ('technical-writing', 'quiz', 1, 'q9'): {
        'q_en': 'What is notable about the numbering of the technical-writing tools?',
        'q_ar': 'إيه الملاحظة على ترقيم أدوات الكتابة التقنية؟',
    },
    ('technical-writing', 'quiz', 3, 'q1'): {
        'q_en': 'How many documentation usability heuristics are there?',
        'q_ar': 'كام قاعدة استرشادية (heuristic) لقابلية استخدام التوثيق؟',
    },
    ('technical-writing', 'quiz', 3, 'q7'): {
        'q_en': 'Which of these is an example of visual noise?',
        'q_ar': 'أي واحدة من دول مثال على الضوضاء البصرية؟',
    },
    ('technical-writing', 'quiz', 4, 'q4'): {
        'q_en': 'In a thesis report, where does the figure caption go and where does the table caption go?',
        'q_ar': 'في تقرير الرسالة، فين بيتكتب عنوان الشكل وفين بيتكتب عنوان الجدول؟',
    },
    ('technical-writing', 'quiz', 5, 'q10'): {
        'q_en': 'What slip is there in the heading of the quantitative-methods section?',
        'q_ar': 'إيه الغلطة اللي في عنوان قسم البحث الكمي؟',
    },
    ('technical-writing', 'final', 'final-01', 43): {
        'q_en': 'Where should figure and table captions be placed in a thesis report?',
        'q_ar': 'فين المفروض تتحط عناوين الـ figures والـ tables في تقرير الرسالة؟',
    },
    ('technical-writing', 'final', 'final-02', 1): {
        'q_en': 'Which of these is a characteristic of technical writing?',
        'q_ar': 'أي واحدة من دول خاصية من خصائص الكتابة التقنية؟',
    },
    ('technical-writing', 'final', 'final-02', 33): {
        'q_en': 'Which of the following is a word processor?',
        'q_ar': 'أي مما يلي معالج نصوص (word processor)؟',
    },
    ('technical-writing', 'final', 'final-02', 43): {
        'q_en': 'Graphs and flowcharts can be produced using:',
        'q_ar': 'الرسوم البيانية والمخططات الانسيابية ممكن تتنتج باستخدام:',
    },
    ('technical-writing', 'final', 'final-02', 51): {
        'q_en': 'Which of the following is NOT a type of technical document?',
        'q_ar': 'أيّ مما يلي ليس نوعًا من المستندات التقنية؟',
    },
    ('technical-writing', 'final', 'final-02', 84): {
        'q_en': 'Which of the following is NOT one of the mechanical rules of writing?',
        'q_ar': 'أي مما يلي ليس واحداً من القواعد الميكانيكية في الكتابة؟',
    },
    ('math-3', 'quiz', 1, 'q9'): {
        'q_en': 'What is the three-step order for solving any transform problem?',
        'q_ar': 'إيه ترتيب الخطوات الثلاثة لحل أي مسألة تحويل؟',
    },
    ('math-3', 'quiz', 4, 'q2'): {
        'q_en': 'What is the denominator of \\(a_{0}\\)?',
        'q_ar': 'إيه مقام \\(a_{0}\\)؟',
    },
    ('math-3', 'final', 'final-01', 12): {
        'q_en': 'In a Fourier series, what is the denominator of \\(a_{0}\\)?',
        'q_ar': 'في متسلسلة فورييه، إيه مقام المعامل \\(a_{0}\\)؟',
    },
    ('oop', 'quiz', 1, 'q2'): {
        'q_en': 'Which formula sums up the difference between the procedural and object-oriented approaches?',
        'q_ar': 'أي معادلة بتلخص الفرق بين الاتجاه الإجرائي والاتجاه الكائني (OOP)؟',
    },
    ('oop', 'quiz', 1, 'q3'): {
        'q_en': 'What is a class?',
        'q_ar': 'إيه تعريف الـ class؟',
    },
    ('oop', 'quiz', 1, 'q4'): {
        'q_en': 'What is the difference between an attribute and a method?',
        'q_ar': 'إيه الفرق بين الـ attribute والـ method؟',
    },
    ('oop', 'quiz', 1, 'q7'): {
        'q_en': 'Which of these lists the four OOP pillars in the right order?',
        'q_ar': 'أي ترتيب من دول لركائز OOP الأربعة هو الصح؟',
    },
    ('oop', 'quiz', 1, 'q10'): {
        'q_en': 'Which of these is a common C# mistake?',
        'q_ar': 'إيه من دول غلطة شائعة في C#؟',
    },
    ('oop', 'quiz', 2, 'q10'): {
        'q_en': 'A method parameter is printed as `double 1`. What is wrong with it?',
        'q_ar': 'باراميتر مكتوب كده `double 1`. إيه الغلط فيه؟',
    },
    ('oop', 'quiz', 3, 'q2'): {
        'q_en': 'What is encapsulation?',
        'q_ar': 'إيه تعريف الكبسلة (Encapsulation)؟',
    },
    ('oop', 'quiz', 3, 'q8'): {
        'q_en': 'What separates encapsulation from abstraction?',
        'q_ar': 'إيه الفرق بين الكبسلة والتجريد (abstraction)؟',
    },
    ('oop', 'quiz', 4, 'q7'): {
        'q_en': 'What does `new BankAccount("A300", "Sara", -1000)` produce?',
        'q_ar': '`new BankAccount("A300", "Sara", -1000)` ناتجها إيه؟',
    },
    ('oop', 'quiz', 5, 'q4'): {
        'q_en': 'What is association?',
        'q_ar': 'إيه تعريف الـ Association؟',
    },
    ('oop', 'quiz', 7, 'q6'): {
        'q_en': 'What is an interface?',
        'q_ar': 'إيه تعريف الـ interface؟',
    },
    ('oop', 'final', 'final-02', 24): {
        'q_en': 'Which collection is commonly used to represent a one-to-many relationship?',
        'q_ar': 'أي مجموعة (collection) شائعة الاستخدام لتمثيل علاقة 1:many؟',
    },
    ('business-administration', 'quiz', 2, 'q1'): {
        'q_en': 'What is innovation?',
        'q_ar': 'إيه تعريف الابتكار؟',
    },
    ('business-administration', 'quiz', 3, 'q2'): {
        'q_en': 'Which of these is the order of the Business Model Canvas blocks?',
        'q_ar': 'أي ترتيب من دول لبلوكات الكانفس؟',
    },
    ('business-administration', 'quiz', 6, 'q3'): {
        'q_en': 'What is the fourth of the seven pitch questions?',
        'q_ar': 'إيه السؤال الرابع من أسئلة الـ pitch السبعة؟',
    },
    ('business-administration', 'final', 'final-01', 0): {
        'q_en': 'Which description matches entrepreneurship?',
        'q_ar': 'أي وصف يطابق ريادة الأعمال؟',
    },
    ('business-administration', 'final', 'final-01', 11): {
        'q_en': 'Which of these is one of the entrepreneur characteristics?',
        'q_ar': 'مين من دول من خصائص رائد الأعمال؟',
    },
    ('business-administration', 'final', 'final-01', 15): {
        'q_en': 'What is the first problem-solving step?',
        'q_ar': 'إيه أول خطوة في حل المشكلات؟',
    },
    ('business-administration', 'final', 'final-01', 27): {
        'q_en': 'What is the difference between segments and value?',
        'q_ar': 'إيه الفرق بين الشرائح (segments) والقيمة (value)؟',
    },
    ('business-administration', 'final', 'final-01', 38): {
        'q_en': 'When is a business model built and then developed?',
        'q_ar': 'النموذج (business model) بيتبنى وينمّا إمتى؟',
    },
    ('business-administration', 'final', 'final-01', 44): {
        'q_en': 'Which common pitch mistake should you avoid?',
        'q_ar': 'إيه الغلطة الشائعة اللي لازم تتجنبها في الـ pitch؟',
    },
    ('business-administration', 'final', 'final-01', 49): {
        'q_en': 'What is the key point about funding?',
        'q_ar': 'إيه النقطة الأساسية في موضوع التمويل؟',
    },
    ('project-management', 'quiz', 1, 'q1'): {
        'q_en': 'What is project management?',
        'q_ar': 'إيه تعريف إدارة المشروع؟',
    },
    ('project-management', 'quiz', 1, 'q2'): {
        'q_en': "Which of these is NOT one of a project's goals?",
        'q_ar': 'أي بند من دول مش من أهداف المشروع؟',
    },
    ('project-management', 'quiz', 2, 'q2'): {
        'q_en': "If a project's NPV comes out positive, what is the decision?",
        'q_ar': 'لو الـ NPV طلع موجب، القرار إيه؟',
    },
    ('project-management', 'quiz', 3, 'q6'): {
        'q_en': 'What is scope creep?',
        'q_ar': 'إيه تعريف الـ Scope Creep؟',
    },
    ('project-management', 'final', 'final-01', 2): {
        'q_en': "What must a project's output be?",
        'q_ar': 'مخرج المشروع لازم يكون إيه؟',
    },
    ('project-management', 'final', 'final-01', 5): {
        'q_en': "Who is affected by a project's outcome?",
        'q_ar': 'مين اللي بيتأثر بنتيجة المشروع؟',
    },
}


def qid_of(q):
    return q.get('id') or q.get('key', '').rsplit('/', 1)[-1]


def main():
    doc = load(CONTENT)
    before = load(BEFORE)
    subjects = {s['id']: s for s in doc['subjects']}
    old = {s['id']: s for s in before['subjects']}

    # 1. restore the IS calculation items to the material's own numbers
    restored = 0
    for (sub_id, n, qid), edit in RESTORE.items():
        lec = [l for l in subjects[sub_id]['lectures'] if l['n'] == n][0]
        q = [x for x in lec['quiz']['questions'] if qid_of(x) == qid][0]
        old_lec = [l for l in old[sub_id]['lectures'] if l['n'] == n][0]
        old_q = [x for x in old_lec['quiz']['questions'] if qid_of(x) == qid][0]
        q['question']['en'] = edit['q_en']
        q['question']['ar'] = edit['q_ar']
        q['choices'] = json.loads(json.dumps(old_q['choices']))
        q['explanation'] = json.loads(json.dumps(old_q['explanation']))
        assert q['correctIndex'] == old_q['correctIndex'], (sub_id, n, qid)
        restored += 1
    print('restored to the material numbers: %d' % restored)

    # 2. source references -> standalone wording
    done = set()
    for (sub_id, scope, *rest), edit in EDITS.items():
        sub = subjects[sub_id]
        if scope == 'quiz':
            n, qid = rest
            lec = [l for l in sub['lectures'] if l['n'] == n][0]
            q = [x for x in lec['quiz']['questions'] if qid_of(x) == qid][0]
        else:
            final_id, idx = rest
            f = [x for x in sub['finals'] if x.get('id') == final_id][0]
            q = f['questions'][idx]
        q['question']['en'] = edit['q_en']
        q['question']['ar'] = edit['q_ar']
        done.add((sub_id, scope, tuple(rest)))

    print('reworded: %d' % len(done))
    save(CONTENT, doc)

    # report any source reference left in a question (past papers excluded)
    pat = re.compile(r'(the summary|summary|الملخص|the lecture|lecture|the slides|slides|listed in|according to|'
                     r'المحاضرة|المحاضرات|الشرائح|زي ما|زى ما|كما جاء|كما جه|كما ذكر|كما قالت|كما عدّدت)', re.I)
    left = []
    for s in doc['subjects']:
        for l in s['lectures']:
            for q in (l.get('quiz') or {}).get('questions') or []:
                for lang in ('en', 'ar'):
                    if pat.search(q['question'][lang]):
                        left.append((s['id'], 'quiz', l['n'], qid_of(q), lang, q['question'][lang][:80]))
        for f in s.get('finals') or []:
            if f.get('pastPaper'):
                continue
            for i, q in enumerate(f.get('questions') or []):
                for lang in ('en', 'ar'):
                    if pat.search(q['question'][lang]):
                        left.append((s['id'], 'final', f.get('id'), i, lang, q['question'][lang][:80]))
    print('remaining source references: %d' % len(left))
    for item in left:
        print('  ', item)


if __name__ == '__main__':
    main()
