#!/usr/bin/env python3
"""IS quizzes: make every question stand on its own.

Two things were wrong in the IS quizzes as published:
  - the question text pointed at the source ("how does the summary define…",
    «حسب الملخص», "in the summary's example"), which is noise in a quiz;
  - several items were the summary's own worked example with its own numbers,
    so the answer was recall of a line rather than the idea.

This rewrites those items in assets/js/content.js: same topic, same correct
answer and the same option order, with the reference gone and, where the item
was a worked example, fresh numbers so the arithmetic still has to be done.
Nothing else in the quiz changes: same number of questions, same marks.

Run: python3 _build/fix-is-quiz-wording.py
"""
import json

CONTENT = '/tmp/site/assets/js/content.js'
SUBJECT = 'information-systems'

# (lecture, question id) -> fields to replace. Anything not listed is left alone.
EDITS = {
    ('1', 'q1'): dict(
        q_en='What is a system?',
        q_ar='إيه هو النظام؟',
    ),
    ('1', 'q6'): dict(
        q_en='Which component of an information system is unique to the organisation, so a competitor '
              'cannot simply buy it?',
        q_ar='إيه المكوّن في نظام المعلومات اللي خاص بالمنظمة وحدها، فالمنافس ميقدرش يشتريه؟',
    ),
    ('1', 'q9'): dict(
        q_en='Which user works at the personal scope with a single spreadsheet?',
        q_ar='مين المستخدم اللي بيشتغل على نطاق «شخصي» بجدول بيانات واحد؟',
    ),
    ('1', 'q10'): dict(
        q_en='What separates digitalisation from digital transformation?',
        q_ar='إيه الفرق بين الرقمنة (digitalisation) والتحول الرقمي (digital transformation)؟',
    ),
    ('2', 'q1'): dict(
        q_en='What is an organisation?',
        q_ar='إيه هي المنظمة؟',
    ),
    ('2', 'q2'): dict(
        q_en='Which of these is NOT one of the changes information systems bring to organisations?',
        q_ar='أي واحد من دول مش من التغييرات اللي بتعملها نظم المعلومات في المنظمات؟',
    ),
    ('2', 'q3'): dict(
        q_en='In a functional structure, what is the main risk?',
        q_ar='في الهيكل الوظيفي (functional)، إيه الخطر الرئيسي؟',
    ),
    ('2', 'q5'): dict(
        q_en='What do unstructured decisions need?',
        q_ar='القرارات غير المهيكلة (unstructured) محتاجة إيه؟',
    ),
    ('2', 'q8'): dict(
        q_en='What are the three components of a DSS?',
        q_ar='إيه مكونات الـDSS التلاتة؟',
    ),
    ('2', 'q10'): dict(
        q_en='What separates the CIO from the CTO?',
        q_ar='إيه الفرق بين الـCIO والـCTO؟',
    ),
    ('3', 'q1'): dict(
        q_en='When does information create value?',
        q_ar='إمتى المعلومات بتحقق قيمة؟',
    ),
    ('3', 'q2'): dict(
        q_en='Which of these is NOT one of the six costs of information?',
        q_ar='أي بند من دول مش من تكاليف المعلومات الستة؟',
    ),
    ('3', 'q3'): dict(
        q_en='A demand forecast raises a company\'s profit from 90,000 EGP to 120,000 EGP. What is the '
              'value of that information?',
        q_ar='توقع طلب رفع ربح الشركة من 90,000 جنيه لـ120,000 جنيه. إيه قيمة المعلومات دي؟',
        ch_en=['20,000 EGP', '30,000 EGP = 120,000 − 90,000', '90,000 EGP', '120,000 EGP'],
        ch_ar=['20,000 جنيه', '30,000 جنيه = 120,000 − 90,000', '90,000 جنيه', '120,000 جنيه'],
    ),
    ('3', 'q6'): dict(
        q_en='What does GIGO (garbage in, garbage out) mean?',
        q_ar='إيه معنى GIGO (garbage in, garbage out)؟',
    ),
    ('3', 'q9'): dict(
        q_en='What is meant by «one version of the truth»?',
        q_ar='إيه المقصود بـ«نسخة واحدة من الحقيقة»؟',
    ),
    ('4', 'q1'): dict(
        q_en='When does a firm have a competitive advantage?',
        q_ar='إمتى الشركة بتكون عندها ميزة تنافسية؟',
    ),
    ('4', 'q4'): dict(
        q_en='In the Walmart case, where did the advantage come from?',
        q_ar='في حالة Walmart، الميزة كانت جاية من إيه؟',
    ),
    ('4', 'q7'): dict(
        q_en='Why does an IS advantage rarely last when it rests on software alone?',
        q_ar='ليه ميزة نظم المعلومات مش بتدوم لو كانت على البرمجيات لوحدها؟',
    ),
    ('4', 'q9'): dict(
        q_en='What is a risk of outsourcing?',
        q_ar='إيه المخاطرة في الإسناد الخارجي (outsourcing)؟',
    ),
    ('4', 'q10'): dict(
        q_en='What is the network effect?',
        q_ar='إيه تأثير الشبكة (network effect)؟',
    ),
    ('5', 'q2'): dict(
        q_en='How does the purchase price of a system compare with its total cost of ownership (TCO)?',
        q_ar='إزاي سعر شراء النظام بيتقارن بالتكلفة الإجمالية للامتلاك (TCO)؟',
    ),
    ('5', 'q3'): dict(
        q_en='Which of these is a hidden cost rather than a visible one?',
        q_ar='إيه من دول تكلفة خفية مش ظاهرة؟',
    ),
    ('5', 'q4'): dict(
        q_en='A company spends 720,000 EGP on an ordering portal and gains a net benefit of 300,000 EGP '
              'each year. What is the payback period?',
        q_ar='شركة صرفت 720,000 جنيه على بوابة طلبات وبتكسب منفعة صافية 300,000 جنيه كل سنة. إيه فترة '
              'الاسترداد؟',
    ),
    ('5', 'q5'): dict(
        q_en='Over four years a system brings total benefits of 750,000 EGP and costs 450,000 EGP. '
              'What is the ROI?',
        q_ar='على مدى أربع سنوات نظام بيجيب منافع إجمالية 750,000 جنيه وتكلفته 450,000 جنيه. إيه الـROI؟',
        ch_en=['24%', '2.4%', '66.7% over four years', '166.7%'],
        ch_ar=['24%', '2.4%', '66.7% على أربع سنوات', '166.7%'],
    ),
    ('5', 'q7'): dict(
        q_en='At the firm\'s 20% discount rate a project\'s benefits are worth 550,000 EGP today, and the '
              'project costs 500,000 EGP. What is its NPV?',
        q_ar='عند معدل خصم 20% منافع المشروع قيمتها النهارده 550,000 جنيه، وتكلفة المشروع 500,000 جنيه. '
              'إيه الـNPV؟',
        ch_en=['+50,000 EGP, so accept the project', '+550,000 EGP, so accept the project',
               '−50,000 EGP, so reject the project', 'Zero, because the IRR equals the discount rate'],
        ch_ar=['+50,000 جنيه، يعني اقبل المشروع', '+550,000 جنيه، يعني اقبل المشروع',
               '−50,000 جنيه، يعني ارفض المشروع', 'صفر، لأن IRR بيساوي معدل الخصم'],
    ),
    ('5', 'q9'): dict(
        q_en='Three options are scored in a weighted model out of 500: Odoo ERP 420, off-the-shelf 385, '
              'custom build 350. Which one wins?',
        q_ar='تلات خيارات اتقيّموا بنموذج مرجح من 500: Odoo ERP بـ420، الجاهز بـ385، البناء المخصص بـ350. '
              'مين اللي كسب؟',
        ch_en=['Odoo ERP with 420', 'Off-the-shelf with 385', 'Custom build with 350',
               'Off-the-shelf and custom tied'],
        ch_ar=['Odoo ERP بـ420', 'الجاهز (off-the-shelf) بـ385', 'البناء المخصص بـ350',
               'الجاهز والبناء المخصص بالتعادل'],
    ),
    ('5', 'q10'): dict(
        q_en='In Rogers\' diffusion of innovation theory, which group should a firm win first?',
        q_ar='في نظرية انتشار الابتكار لـRogers، مين المجموعة اللي لازم تكسبها الأول؟',
    ),
    ('8', 'q1'): dict(
        q_en='Why are information systems vulnerable?',
        q_ar='ليه نظم المعلومات معرّضة للخطر؟',
    ),
    ('8', 'q6'): dict(
        q_en='What is the best defence against social engineering?',
        q_ar='إيه أفضل دفاع ضد الهندسة الاجتماعية؟',
    ),
}

# Explanations that opened by pointing at the source: same content, no pointer.
# (The one in lecture 2 q7 Arabic that says «من الملخص للتفاصيل» is the drill-down
# idea, not the study summary, so it is left alone.)
EXPLAIN_EDITS = {
    ('1', 'q1', 'en'): 'A system is a set of interrelated components working toward a common purpose, '
                       'with a boundary separating it from its environment.',
    ('1', 'q1', 'ar'): 'النظام مجموعة مكونات مترابطة لهدف مشترك، وله حدود (boundary) بتفصله عن البيئة.',
    ('1', 'q4', 'en'): 'Moving up the DIKW hierarchy, value and context increase while volume decreases.',
    ('1', 'q4', 'ar'): 'كل ما تطلع لفوق في هرم DIKW القيمة والسياق بيزيدوا والحجم بيقل.',
    ('1', 'q5', 'en'): 'You can buy IT, but you cannot buy an IS: the system is built, and people and '
                       'procedures are part of it.',
    ('1', 'q5', 'ar'): 'تقدر تشتري تكنولوجيا المعلومات، لكن متقدرش تشتري نظام معلومات؛ النظام بيتبني والناس '
                       'والإجراءات جزء منه.',
    ('1', 'q7', 'en'): 'Data is the bridge: the technology side produces it and the human side consumes it.',
    ('1', 'q7', 'ar'): 'البيانات هي الجسر؛ الجانب التكنولوجي بينتجها والجانب البشري بيستهلكها.',
    ('2', 'q1', 'en'): 'An organisation is a structured group of people working toward shared goals through '
                       'defined processes, with IS supporting its processes, decisions and people.',
    ('2', 'q1', 'ar'): 'المنظمة مجموعة منظَّمة من الأشخاص بيعملوا نحو أهداف مشتركة عبر عمليات محدَّدة، '
                       'والنظم بتدعم عملياتها وقراراتها وناسها.',
    ('3', 'q1', 'en'): 'Producing it costs money, and it creates value only when it improves decisions or '
                       'operations.',
    ('3', 'q1', 'ar'): 'إنتاجها بيكلف فلوس، وبتخلق قيمة بس لما تحسّن القرارات أو العمليات.',
    ('3', 'q4', 'en'): 'At 35,000 EGP the same information would destroy value (30,000 − 35,000 < 0).',
    ('3', 'q4', 'ar'): 'لو النظام كلّف 35,000 جنيه، نفس المعلومات كانت هتدمّر القيمة (30,000 − 35,000 < 0).',
    ('3', 'q5', 'en'): 'This is a timeliness failure: the data is not current when needed, so orders are '
                       'accepted for items out of stock.',
    ('3', 'q5', 'ar'): 'ده فشل في التوقيت: البيانات مش حديثة وقت الحاجة، فطلبات بتتقبل لأصناف خلصانة.',
    ('5', 'q1', 'en'): 'Evaluation justifies funding, compares alternatives fairly, and measures afterwards '
                       'whether the benefits arrived.',
    ('5', 'q1', 'ar'): 'التقييم بيبرر التمويل ويختار بين البدائل بعدالة ويقيس بعد التنفيذ هل تحققت المنافع.',
    ('5', 'q8', 'en'): 'Payback and ROI do not account for the time value of money, while NPV and IRR do.',
    ('5', 'q8', 'ar'): 'فترة الاسترداد وROI لا تراعيان القيمة الزمنية للمال، وNPV وIRR تراعيانها.',
    ('6', 'q1', 'en'): 'E-commerce focuses on the customer transaction; e-business covers internal processes, '
                       'suppliers and partners. Every e-commerce firm needs e-business behind it.',
    ('6', 'q1', 'ar'): 'الـ e-commerce بتركّز على معاملة العميل، والـ e-business بتشمل العمليات الداخلية '
                       'والموردين والشركاء. وكل شركة e-commerce محتاجة e-business وراها.',
    ('6', 'q2', 'en'): 'B2B is far larger than B2C in value; examples are e-procurement with approvals, '
                       'industry marketplaces and EDI.',
    ('6', 'q2', 'ar'): 'B2B أكبر بكتير من B2C فى القيمة، وأمثلته الشراء الإلكترونى بكталوجات وموافقات، '
                       'والأسواق الصناعية، والـ EDI.',
    ('6', 'q3', 'en'): 'There are three B2C models: e-tailer, marketplace and subscription.',
    ('6', 'q3', 'ar'): 'فيه تلات موديلات B2C: e-tailer، وmarketplace، وsubscription.',
    ('6', 'q4', 'en'): 'The revenue models: advertising, sales, subscription, freemium, transaction fee and '
                       'affiliate.',
    ('6', 'q4', 'ar'): 'نماذج الإيراد: إعلانات، وبيع، واشتراك، وfreemium، وعمولة على العملية، وعمولة إحالة '
                       '(affiliate).',
    ('8', 'q3', 'en'): 'Ransomware encrypts files and demands payment, and its main harm is loss of '
                       'availability; spyware records activity secretly and harms confidentiality.',
    ('8', 'q3', 'ar'): 'الفدية بتشفّر الملفات وتطلب دفع، والضرر الرئيسي فقدان التوافر؛ والتجسس بيسجل النشاط '
                       'سرًّا وضرره فقدان السرية.',
    ('8', 'q4', 'en'): 'A virus attaches to files and spreads when they run (damage and spread), while a worm '
                       'spreads by itself across networks (very fast outbreaks).',
    ('8', 'q4', 'ar'): 'فيروس يلتصق بالملفات وينتشر لما تشتغل (تلف وانتشار)؛ دودة تنتشر لوحدها عبر الشبكات '
                       '(تفشٍّ سريع جدًا).',
    ('8', 'q6', 'en'): 'The best defence is trained people who pause, verify through another channel and '
                       'report, because technical defences cannot fully stop trust, urgency and fear.',
    ('8', 'q6', 'ar'): 'أفضل دفاع ناس مدرّبة بتتوقف وتتحقق من قناة تانية وتبلّغ، لأن الثقة والاستعجال والخوف '
                       'مش بتوقفها الدفاعات التقنية بالكامل.',
    ('8', 'q10', 'en'): 'Three copies, two media, one off-site, plus one offline against ransomware; and a '
                        'backup never restored is only a hope.',
    ('8', 'q10', 'ar'): 'تلات نسخ، ووسيطين، ونسخة برّه الموقع — ونسخة أوفلاين ضد الفدية؛ ونسخة عمرها ما '
                        'اتستعادت مجرد أمل.',
}
EXPLAIN_EDITS.update({
    ('3', 'q3', 'en'): 'Value of information = outcome with it minus outcome without it = 120,000 − 90,000 '
                       '= 30,000 EGP. Subtract what it costs to produce to get the net benefit.',
    ('3', 'q3', 'ar'): 'قيمة المعلومات = النتيجة بوجودها ناقص النتيجة من غيرها = 120,000 − 90,000 = 30,000 جنيه. '
                       'وتطرح منها تكلفة الحصول عليها للوصول للمنفعة الصافية.',
    ('5', 'q4', 'en'): 'Payback = initial investment ÷ annual net benefit = 720,000 ÷ 300,000 = 2.4 years.',
    ('5', 'q4', 'ar'): 'فترة الاسترداد = الاستثمار المبدئي ÷ المنفعة الصافية السنوية = 720,000 ÷ 300,000 = 2.4 سنة.',
    ('5', 'q5', 'en'): 'ROI = (total benefits − total cost) ÷ total cost = (750,000 − 450,000) ÷ 450,000 = 66.7% '
                       'over four years.',
    ('5', 'q5', 'ar'): 'ROI = (إجمالي المنافع − إجمالي التكلفة) ÷ إجمالي التكلفة = (750,000 − 450,000) ÷ 450,000 '
                       '= 66.7% على مدى أربع سنوات.',
    ('5', 'q7', 'en'): 'NPV = present value of the benefits − cost = 550,000 − 500,000 = +50,000 EGP, so the project '
                       'creates value and is accepted; a positive NPV at the 20% hurdle means the IRR is above 20%.',
    ('5', 'q7', 'ar'): 'NPV = القيمة الحالية للمنافع − التكلفة = 550,000 − 500,000 = +50,000 جنيه، فالمشروع بيخلق قيمة '
                       'وبيتقبل؛ ولما NPV يطلع موجب عند معدل 20% يبقى IRR أعلى من 20%.',
    ('5', 'q9', 'en'): 'Weighted scoring multiplies each criterion’s weight by its score and adds them up; 420 beats '
                       '385 and 350, so Odoo ERP wins, but changing the weights can change the answer.',
    ('5', 'q9', 'ar'): 'التقييم المرجح بيضرب وزن كل معيار في درجته ويجمعهم؛ 420 أعلى من 385 و350، فيكسب Odoo ERP، '
                       'لكن تغيير الأوزان ممكن يغيّر النتيجة.',
})

# Wording polish on three rewritten items (Arabic phrasing / explanation fit).
POLISH = {
    ('1', 'q10'): {
        'ch_ar': [
            'الرقمنة بتحوّل الورق لرقمي، والتحول الرقمي بيغيّر طريقة عمل العملية',
            'الرقمنة بتغيّر طريقة عمل العملية، والتحول الرقمي بيعيد التفكير في نموذج العمل',
            'الاتنين معناهم تحويل السجلات الورقية لرقمية',
            'التحول الرقمي بيخص الأجهزة، والرقمنة بتخص البرامج',
        ],
        'exp_ar': 'الترتيب: digitisation (ورقي ← رقمي)، ثم digitalisation (تغيير طريقة عمل العملية)، '
                  'ثم digital transformation (إعادة التفكير في نموذج العمل)؛ والمستوى التالت بس بيغيّر تقديم القيمة.',
    },
    ('6', 'q3'): {
        'exp_en': 'A marketplace hosts many sellers and takes a fee, scaling without owning stock; an e-tailer '
                  'sells its own stock and controls price and quality. Subscription is the third B2C model.',
        'exp_ar': 'الـ marketplace بيستضيف بائعين كتير وياخد رسم، وبيكبر من غير ما يملك مخزون؛ والـ e-tailer '
                  'بيبيع مخزونه هو وبيتحكم في السعر والجودة. والاشتراك هو الموديل التالت.',
    },
    ('8', 'q4'): {
        'ch_ar': [
            'الفيروس بيسجل النشاط سرًّا',
            'الدودة بتلتصق بالملفات والفيروس بينتشر لوحده',
            'الاتنين مش بينتشاروا',
            'الفيروس يلتصق بالملفات وينتشر لما تشتغل، والدودة تنتشر لوحدها عبر الشبكات',
        ],
    },
}


def main():
    src = open(CONTENT, encoding='utf-8').read()
    head = src[:src.find('{')]
    tail = src[src.rfind('}') + 1:]
    doc = json.loads(src[src.find('{'):src.rfind('}') + 1])
    sub = [s for s in doc['subjects'] if s['id'] == SUBJECT][0]

    seen = set()
    for lec in sub['lectures']:
        qs = (lec.get('quiz') or {}).get('questions') or []
        for q in qs:
            key = (str(lec['n']), q['id'])
            if key not in EDITS:
                continue
            seen.add(key)
            e = EDITS[key]
            if 'q_en' in e:
                q['question']['en'] = e['q_en']
            if 'q_ar' in e:
                q['question']['ar'] = e['q_ar']
            if 'ch_en' in e:
                assert len(e['ch_en']) == len(q['choices']['en']), key
                q['choices']['en'] = e['ch_en']
            if 'ch_ar' in e:
                assert len(e['ch_ar']) == len(q['choices']['ar']), key
                q['choices']['ar'] = e['ch_ar']


    exp_done = 0
    for lec in sub['lectures']:
        for q in (lec.get('quiz') or {}).get('questions') or []:
            for lang in ('en', 'ar'):
                new_exp = EXPLAIN_EDITS.get((str(lec['n']), q['id'], lang))
                if new_exp:
                    q.setdefault('explanation', {})[lang] = new_exp
                    exp_done += 1
    print('rewrote %d explanations' % exp_done)

    for lec in sub['lectures']:
        for q in (lec.get('quiz') or {}).get('questions') or []:
            pol = POLISH.get((str(lec['n']), q['id']))
            if not pol:
                continue
            if 'ch_ar' in pol:
                assert len(pol['ch_ar']) == len(q['choices']['ar'])
                q['choices']['ar'] = pol['ch_ar']
            for lang in ('en', 'ar'):
                if pol.get('exp_' + lang):
                    q['explanation'][lang] = pol['exp_' + lang]

    missing = set(EDITS) - seen
    if missing:
        raise SystemExit('questions not found: %s' % sorted(missing))

    out = head + json.dumps(doc, ensure_ascii=False, separators=(',', ':')) + tail
    open(CONTENT, 'w', encoding='utf-8').write(out)
    print('rewrote %d questions in %s (%d bytes)' % (len(seen), CONTENT, len(out)))


if __name__ == '__main__':
    main()
