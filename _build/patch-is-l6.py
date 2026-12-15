#!/usr/bin/env python3
"""Replace IS lecture 6, its summary, the comprehensive summary, the lecture 6 quiz
and the three exam questions that came from the old lecture 6 material."""
import json, os, sys

CONTENT = '/tmp/site/assets/js/content.js'
prefix = 'window.MZ_CONTENT = '
raw = open(CONTENT, encoding='utf-8').read()
assert raw.startswith(prefix)
doc = json.loads(raw[len(prefix):].rstrip().rstrip(';'))

sub = next(s for s in doc['subjects'] if s['id'] == 'information-systems')
L6 = next(l for l in sub['lectures'] if l['n'] == 6)

TITLE_AR = 'الأعمال الإلكترونية وتطبيقات المؤسسات'
TITLE_EN = 'E-Business and Enterprise Applications'

L6['titleAr'] = TITLE_AR
L6['titleEn'] = TITLE_EN
L6['summary']['titleAr'] = TITLE_AR
L6['summary']['titleEn'] = TITLE_EN
L6['file'] = {
    'path': 'assets/lectures/is-06.pdf',
    'name': 'IS217_IS201_Lecture6_E-Business_and_Enterprise_Applications.pdf',
    'bytes': os.path.getsize('/tmp/site/assets/lectures/is-06.pdf'),
    'pages': 30,
    'driveId': '1GubqbzQtWMmB_nnFCvlSFmWkinizb6Cc',
}

quiz = json.load(open('/tmp/basrc/is-quiz-l6.json', encoding='utf-8'))
for i, q in enumerate(quiz['questions'], 1):
    q['id'] = 'q%d' % i
L6['quiz'] = quiz
L6['hasQuiz'] = True

NEW = {
    'q22': {
        'question': {'ar': 'إيه اللى بيفرّق الـ e-business عن الـ e-commerce؟',
                     'en': 'What separates e-business from e-commerce?'},
        'choices': {
            'ar': ['الـ e-business بتستخدم التكنولوجيا الرقمية فى الشركة كلها، بما فيها العمليات الداخلية والموردين والشركاء، والـ e-commerce جزء منها',
                   'الـ e-business بيع أونلاين بس',
                   'الـ e-commerce أشمل من الـ e-business',
                   'الاتنين مفيش بينهم فرق'],
            'en': ['E-business uses digital technology across the whole firm, including internal processes, suppliers and partners, and e-commerce is one part of it',
                   'E-business is only online selling',
                   'E-commerce is broader than e-business',
                   'There is no difference between them']},
        'correctIndex': 0,
        'explanation': {'ar': 'الملخص الشامل: الـ e-commerce معاملات بيع وشراء أونلاين، والـ e-business الرقمنة فى الشركة كلها. وكل طلب بيحتاج أنظمة مخزون ودفع وتوصيل وراه.',
                        'en': 'The comprehensive summary: e-commerce is buying and selling online, e-business is digitalisation across the firm. Every order needs stock, payment and delivery systems behind it.'},
    },
    'q24': {
        'question': {'ar': 'إيه اللى بيميّز الـ ERP عن الأنظمة المنفصلة (silos)؟',
                     'en': 'What distinguishes ERP from separate functional silos?'},
        'choices': {
            'ar': ['الـ ERP بيدمج العمليات حوالين قاعدة بيانات واحدة مشتركة، فالطلب الواحد بيحدّث المخزون والحسابات والتسليم فى نفس الوقت',
                   'الـ ERP بيخلى كل قسم يحتفظ ببياناته لوحده',
                   'الـ ERP برنامج محاسبة بس',
                   'الـ ERP بيشتغل بعد إغلاق الشهر بس'],
            'en': ['ERP integrates processes around one shared database, so a single order updates stock, accounts and delivery at once',
                   'ERP keeps each department on its own data',
                   'ERP is only accounting software',
                   'ERP only runs after the month is closed']},
        'correctIndex': 0,
        'explanation': {'ar': 'فى الأنظمة المنفصلة كل قسم عنده بياناته والطلبات بتتعاد كتابتها والتقارير بتختلف؛ والـ ERP بيدّى نسخة واحدة من الحقيقة وتقارير فورية.',
                        'en': 'In silos each department holds its own data, orders are re-typed and reports disagree; ERP gives one version of the truth and real-time reports.'},
    },
    'q49': {
        'question': {'ar': 'إيه الدرس الأساسى من فشل هيرشى سنة ١٩٩٩ فى تشغيل الـ ERP؟',
                     'en': 'What is the main lesson from Hershey\'s failed 1999 ERP go-live?'},
        'choices': {
            'ar': ['ماتطلعش نظام جديد فى وقت الذروة، واختبره بأحجام حقيقية قبل التشغيل',
                   'الأفضل التشغيل فى أكبر موسم عشان الفريق يتعلم بسرعة',
                   'التخصيص الكتير للبرنامج أرخص من تعديل العمليات',
                   'المستخدمين مش محتاجين تدريب لو البرنامج كويس'],
            'en': ['Never go live at peak time, and test with real volumes before switching over',
                   'Go live during the busiest season so the team learns fast',
                   'Heavy customisation is cheaper than adapting processes',
                   'Users need no training if the software is good']},
        'correctIndex': 0,
        'explanation': {'ar': 'هيرشى ضغط الجدول وطلع للنظام قبل الهالوين، فحوالى ١٠٠ مليون دولار من الطلبات ماتنفذتش. والدرس الأشمل إن أصعب حاجة تغيير طريقة شغل الناس، وإن تعديل العمليات على البرنامج أرحم من تخصيصه بكثافة.',
                        'en': 'Hershey compressed the schedule and went live before Halloween, so roughly $100m of orders went unfulfilled. The wider lesson: changing how people work is the hard part, and adapting processes is safer than heavy customisation.'},
    },
}

exam = next(f for f in sub['finals'] if f['key'] == 'information-systems/final-01')
changed = []
for q in exam['questions']:
    tail = q['key'].rsplit('/', 1)[-1]
    if tail in NEW:
        q['question'] = NEW[tail]['question']
        q['choices'] = NEW[tail]['choices']
        q['correctIndex'] = NEW[tail]['correctIndex']
        q['explanation'] = NEW[tail]['explanation']
        changed.append(tail)
if len(changed) != 3:
    sys.exit('expected 3 exam questions replaced, got %s' % changed)

open(CONTENT, 'w', encoding='utf-8').write(
    prefix + json.dumps(doc, ensure_ascii=False, separators=(',', ':')) + ';\n')
print('lecture 6 replaced; quiz questions:', len(quiz['questions']), '; exam questions changed:', changed,
      '; exam total:', len(exam['questions']))
