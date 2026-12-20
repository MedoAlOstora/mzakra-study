#!/usr/bin/env python3
"""The Information Systems midterm paper, as printed, in the subject's exams tab.

Source: his Drive, the IS exams folder, «medterm is.pdf» (one page, scanned).
Printed heading: «Information  system Fundamentals Midterm Exam — 8 Nov 2026».
Three questions, each printed as two parts (a) and (b); the paper prints no
model answers, so nothing is invented here: the questions carry no answer and
paper.js shows no «عرض الحل» button for a question without one.

Formatting fix only: where the scan runs (a) and (b) together in one block, each
part now sits in its own paragraph. Not a word of the questions is changed.
"""
import json
import sys

CONTENT = '/tmp/site/assets/js/content.js'
SUBJECT = 'information-systems'
PAPER_ID = 'paper-midterm-2026'

Q = [
    {
        'no': '1',
        'en': ('(a) Define a system and explain the input-process-output-feedback cycle and the system '
               'boundary. Then distinguish between data, information, knowledge and wisdom (DIKW) with an '
               'example.\n\n'
               '(b) What is the automation boundary, and what are the four scopes of information systems?'),
        'ar': ('(أ) عرّف النظام واشرح دورة المدخلات والمعالجة والمخرجات والتغذية الراجعة وحدود النظام. '
               'وبعدها فرّق بين البيانات والمعلومات والمعرفة والحكمة (DIKW) مع مثال.\n\n'
               '(ب) إيه هو حد الأتمتة (automation boundary)، وإيه هى نطاقات نظم المعلومات الأربعة؟'),
    },
    {
        'no': '2',
        'en': ('(a) Describe the four levels of management and compare them in time horizon, decision type '
               'and information needed.\n\n'
               '(b) Explain the four types of MIS report, and the difference between batch processing and '
               'online transaction processing, with an example of each.'),
        'ar': ('(أ) اوصف مستويات الإدارة الأربعة وقارن بينها من حيث المدى الزمنى ونوع القرار والمعلومات '
               'المطلوبة.\n\n'
               '(ب) اشرح أنواع تقارير MIS الأربعة، والفرق بين المعالجة بالدفعات (batch processing) '
               'والمعالجة الفورية (online transaction processing)، مع مثال لكل واحدة.'),
    },
    {
        'no': '3',
        'en': ('(a) Explain value networks, platforms and network effects, and switching costs, with an '
               'example of each.\n\n'
               '(b) What does aligning IS strategy with business strategy mean, and what are the steps for '
               'developing an IS strategy?'),
        'ar': ('(أ) اشرح شبكات القيمة (value networks)، والمنصات وتأثيرات الشبكة (network effects)، وتكاليف '
               'التحويل (switching costs)، مع مثال لكل واحدة.\n\n'
               '(ب) إيه معنى مواءمة استراتيجية نظم المعلومات مع استراتيجية العمل، وإيه خطوات تطوير '
               'استراتيجية نظم المعلومات؟'),
    },
]


# إجابات نموذجية مكتوبة من مادة المادة نفسها (المحاضرات ١–٤)، مش من الورقة:
# الورقة المطبوعة مفيهاش إجابات. كل نقطة فى سطر لوحدها عشان تتعرض متباعدة.
ANS = [
    (
        '1. النظام (system): مجموعة من المكونات المترابطة (interrelated components) بتشتغل مع بعض '
        'لتحقيق هدف مشترك، وليه حدود (boundary) بتفصله عن بيئته.\n'
        '2. دورة العمل: input بتدخل البيانات والمواد والموارد ← process بتتحول ← output النتيجة '
        'بتتسلم للمستخدم ← feedback المخرجات بتتقاس وتُرجع للتحكم فى العملية وتحسينها.\n'
        '3. حدود النظام (system boundary): الخط اللى بيفصل النظام عن بيئته (عملاء، موردين، '
        'منافسين، لوائح، تقنية)، وأى حاجة بره الحدود بتأثر فى النظام أو بتتأثر بيه.\n'
        '4. البيانات (data): حقائق وأرقام خام من غير سياق، زى الأرقام 42 و78 و91 و55 و63.\n'
        '5. المعلومات (information): بيانات اتعالجت واتدادت سياق (تجميع، تصنيف، ترتيب، حساب، '
        'تلخيص، عرض)، زى متوسط الفصل 65.8 وطالبين معرضين للخطر.\n'
        '6. المعرفة (knowledge): أنماط وخبرة، بتجاوب على «إزاى بيعمل الأمر؟» — مثلًا درجات '
        'الطالبين دول بتبنى بسبب الغياب والتكليفات الناقصة.\n'
        '7. الحكمة (wisdom): تطبيق الحكم، بتجاوب على «إيه اللى المفروض نعمله؟» — مثلًا إطلاق '
        'برنامج متابعة للطالبين دول.\n'
        '8. وكل ما نطلع فى هرم DIKW القيمة والسياق بيزيدوا والحجم بيقل.',
        '1. A system is a set of interrelated components that work together toward a common '
        'purpose, and it has a boundary that separates it from its environment.\n'
        '2. How it works: input (data, materials, resources go in) -> process (the input is '
        'transformed) -> output (a result is delivered) -> feedback (the output is measured and '
        'fed back to control and improve the process).\n'
        '3. The system boundary is the line that separates the system from its environment '
        '(customers, suppliers, competitors, regulations, technology); anything outside it that '
        'affects or is affected by the system is part of the environment.\n'
        '4. Data: raw, unorganised facts and figures with no context, such as 42, 78, 91, 55 and 63.\n'
        '5. Information: data that has been processed and given context (aggregating, classifying, '
        'sorting, calculating, summarising, visualising), such as a class average of 65.8 with two '
        'students at risk.\n'
        '6. Knowledge: patterns and experience, answering "how does it work?" - the two students are '
        'falling behind because of absence and missing assignments.\n'
        '7. Wisdom: applying judgement, answering "what should we do?" - launch a follow-up '
        'programme for those two students.\n'
        '8. Moving up the DIKW hierarchy, value and context increase while volume decreases.',
    ),
    (
        '1. حد الأتمتة (automation boundary) هو القرار التصميمى لمكان الخط بين computer side '
        '(hardware وsoftware وdata) وhuman side (people وprocedures).\n'
        '2. الـcomputer side: سريع ومتسق ورخيص على نطاق واسع، بس جامد — بيعمل بس اللى اتصمم عليه.\n'
        '3. الـhuman side: مرن وبيتعامل مع الاستثناءات والحكم، بس أبطأ وأغلى ومحتاج تدريب.\n'
        '4. تحريك الحد لليمين بيرفع القدرة والتكلفة، وتحريكه للشمال بيحافظ على المرونة بس بيضيف '
        'شغل يدوى؛ والذكاء الاصطناعى (AI) أتمتة بتدفع الحد ده لليمين ناحية مهام كانت محتاجة حكم '
        'بشرى.\n'
        '5. النطاقات الأربعة (scopes): Personal — مستخدم واحد (spreadsheet شخصى)؛ Workgroup — قسم '
        'واحد (نظام مواعيد عيادة)؛ Enterprise — المنظمة كلها (ERP أو student information system)؛ '
        'Inter-enterprise — منظمات متعددة (بوابة سلسلة توريد أو شبكة مدفوعات وطنية).\n'
        '6. وكل ما النطاق يتوسع: عدد المستخدمين وحجم البيانات وصعوبة التغيير بيزيدوا، والمتطلبات '
        'المتعارضة بين الأقسام هى العقبة الرئيسية على enterprise scope.',
        '1. The automation boundary is the design decision about where to draw the line between the '
        'computer side (hardware, software and data) and the human side (people and procedures).\n'
        '2. The computer side is fast, consistent and cheap at scale, but rigid: it only does what it '
        'was built to do.\n'
        '3. The human side is flexible and handles exceptions and judgement, but it is slower, '
        'costlier and needs training.\n'
        '4. Moving the boundary right raises capability and cost; moving it left keeps flexibility but '
        'adds manual effort. AI is automation that pushes this boundary further right, into tasks that '
        'once needed human judgement.\n'
        '5. The four scopes: Personal (one user, a single spreadsheet); Workgroup (one department, a '
        'clinic appointment system); Enterprise (the whole organisation, an ERP or student information '
        'system); Inter-enterprise (several organisations, a supply-chain portal or a national payment '
        'network).\n'
        '6. As scope widens, the number of users, the data volume and the difficulty of change all '
        'grow, and conflicting requirements between departments are the main obstacle at enterprise '
        'scope.',
    ),
    (
        '1. كبار المديرين (strategic level): الأفق سنوات قدام، قرارات غير منظمة (unstructured) '
        'محتاجة حكم بشرى، ومعلومات ملخصة وخارجية وتوقعات.\n'
        '2. مديرو الوسط (managerial level): الأفق شهور قدام، قرارات semi-structured (خطط وميزانيات '
        'وقرارات تحكم)، ومعلومات ملخصة ومقارنات وتقارير استثناءات.\n'
        '3. المشرفون (operational level — supervision): الأفق أيام لأسابيع، قرارات structured '
        'للجدولة والتحكم اليومى، ومعلومات مفصلة وداخلية وحديثة.\n'
        '4. الموظفون (operational level — staff): الأفق دقايق، معاملات بتتبع قواعد مبرمجة، '
        'ومعلومات سجلات فردية.\n'
        '5. الفرق فى سطر: القرارات structured بتتبع قواعد واضحة وينفع تتأتمت، والـunstructured '
        'محتاجة حكم بشرى، والـsemi-structured بينهم — جزء بقواعد وجزء بحكم.\n'
        '6. وكل مستوى بيحتاج نوع نظام مختلف: TPS للمعاملات اليومية، MIS لتقارير مديرى الوسط، DSS '
        'للقرارات semi-structured، وEIS لكبار المديرين.\n'
        '7. يعنى كل ما نطلع لمستوى أعلى: تفاصيل أقل وملخصات أكثر، مستخدمين أقل ونطاق أوسع، '
        'وقرارات أقل structured.',
        '1. Senior managers (strategic level): a horizon of years ahead, unstructured decisions that '
        'need judgement, and summarised, external information plus forecasts.\n'
        '2. Middle managers (managerial level): a horizon of months ahead, semi-structured decisions '
        '(plans, budgets and control decisions), and summaries, comparisons and exception reports.\n'
        '3. Supervisors (operational level, supervision): a horizon of days to weeks, structured '
        'scheduling and daily control decisions, and detailed, internal, current information.\n'
        '4. Staff (operational level): a horizon of minutes, transactions that follow programmed '
        'rules, and individual records.\n'
        '5. The one-line difference: structured decisions follow clear rules and can be automated, '
        'unstructured decisions need judgement, and semi-structured decisions sit between the two.\n'
        '6. Each level needs a different system: TPS for daily transactions, MIS for middle-manager '
        'reports, DSS for semi-structured decisions and EIS for executives.\n'
        '7. Reading the pyramid upward means less detail and more summary, fewer users and wider '
        'scope, and less structured decisions.',
    ),
    (
        '1. التقارير المجدولة (scheduled reports): بتطلع بانتظام، زى المبيعات الأسبوعية لكل فرع.\n'
        '2. تقارير الاستثناءات (exception reports): بتظهر بس لما يحصل حاجة غير عادية، زى المخزون '
        'ينزل تحت الحد الأدنى.\n'
        '3. تقارير عند الطلب (on-demand reports): بتطلع لما مدير يطلبها، زى طلبات النهارده لحد '
        'دلوقتى.\n'
        '4. تقارير التفصيل (drill-down reports): بتبدأ بملخص وبتخلى المدير ينقر للوصول للتفاصيل.\n'
        '5. المعالجة بالدفعات (batch processing): المعاملات بتتجمع وتتعالج مع بعض، زى تشغيل '
        'الرواتب الشهرية — فعالة، بس البيانات مش حديثة.\n'
        '6. المعالجة الفورية (OLTP): كل معاملة بتتعالج فورًا، زى السحب من ATM — البيانات حديثة '
        'دايمًا، بس النظام محتاج توافر عالى.\n'
        '7. افتكرها كده: batch = اجمع ثم عالج، وOLTP = عالج دلوقتى. معظم المنظمات بتستخدم online '
        'processing، وبتسيب batch للتقارير والرواتب.',
        '1. Scheduled reports: produced regularly, such as weekly sales by branch.\n'
        '2. Exception reports: they appear only when something unusual happens, such as stock falling '
        'below its minimum.\n'
        '3. On-demand reports: produced when a manager asks, such as today\'s orders so far.\n'
        '4. Drill-down reports: start with a summary and let the manager click into the detail.\n'
        '5. Batch processing: transactions are collected and processed together, such as a monthly '
        'payroll run - efficient, but the data is not current.\n'
        '6. Online transaction processing (OLTP): each transaction is processed immediately, such as '
        'an ATM withdrawal - the data is always current, but the system needs high availability.\n'
        '7. Remember it like this: batch = collect then process, OLTP = process now. Most modern '
        'organisations use online processing, keeping batch for reports and payroll.',
    ),
    (
        '1. شبكة القيمة (value network / value web): مجموعة شركات مستقلة — موردين وموزعين وشركاء '
        'وعملاء — بتستخدم نظم المعلومات لتنسيق سلاسل القيمة بتاعتها وخلق قيمة مع بعض. مثال: '
        'الموردين المتوصلين ببيانات مبيعات تجار التجزئة، وشركاء اللوجستيات اللى بيشاركوا التتبع. '
        'الفوايد: مخزون أقل واستجابة أسرع ورؤية مشتركة؛ والمتطلبات: معايير مشتركة وثقة وتبادل '
        'بيانات آمن.\n'
        '2. المنصات (platforms): بتربط مجموعات زى المشترين والبائعين، والقيمة بتيجى من الروابط '
        'نفسها مش من امتلاك الأصول.\n'
        '3. تأثير الشبكة (network effect): الخدمة بتبقى أغلى قيمة كل ما عدد الناس اللى بتستخدمها '
        'زاد، وكل طرف بيجذب الطرف التانى. مثال مصرى: تطبيقات طلب السيارات وتوصيل الطعام '
        'والمدفوعات، اللى بتزداد قوة كل ما كبرت. وده بيخلق أسواق «يفوز فيها الأغلب».\n'
        '4. تكاليف التحويل (switching costs): الجهد أو التكلفة اللى بيتحملها العميل عشان ينتقل '
        'لمنافس، ونظم المعلومات بتخلقها بالسجل والتفضيلات المخزنة والتكامل مع أنظمة العميل نفسه. '
        'ولازم تُستخدم بعدالة: احتفظ بالعميل بقيمة حقيقية مش بحبس بياناته.',
        '1. A value network (or value web) is a group of independent firms - suppliers, distributors, '
        'partners and customers - that use information systems to coordinate their value chains and '
        'create value together. Example: suppliers linked to a retailer\'s sales data, and logistics '
        'partners sharing tracking. Benefits: lower inventory, faster response and shared insight; '
        'requirements: shared standards, trust and secure data exchange.\n'
        '2. Platforms connect groups such as buyers and sellers, and the value comes from the '
        'connections rather than from owning assets.\n'
        '3. A network effect means the service becomes more valuable as more people use it: each side '
        'attracts the other. Egyptian examples are ride-hailing, food delivery and payment apps, which '
        'grow stronger as they grow. Network effects create winner-takes-most markets.\n'
        '4. Switching costs are the effort or cost a customer bears to move to a rival; information '
        'systems create them through stored history and preferences and through integration with the '
        'customer\'s own systems. Use them fairly: keep customers through real value, not by trapping '
        'their data.',
    ),
    (
        '1. المواءمة (strategic alignment) معناها إن IS تتبع الأعمال وتشكّلها فى نفس الوقت: أهداف '
        'الأعمال بتتحدد الأول وIS بيدعمها، وفى نفس الوقت IS بيخلق خيارات استراتيجية جديدة.\n'
        '2. IS تتبع الأعمال: التركيز على الكفاءة، والخطر إن IS يتشاف كتكلفة بس.\n'
        '3. IS تشكّل الأعمال: التركيز على الابتكار، والخطر تكنولوجيا من غير business case.\n'
        '4. خطوات تطوير استراتيجية IS خمسة: (أ) فهم أهداف الأعمال والوضع التنافسى، (ب) تقييم '
        'الأنظمة والبيانات والمهارات الحالية، (ج) تحديد الفرص اللى نظم المعلومات بتضيف فيها أكبر '
        'قيمة، (د) ترتيب الأولويات حسب القيمة والتكلفة والمخاطر، (هـ) بناء roadmap لمشاريع '
        'متتابعة على مدى كام سنة.\n'
        '5. والاستراتيجية لازم يملكها قيادات الأعمال مش قسم تكنولوجيا المعلومات لوحده، وتتراجع '
        'سنويًا لأن التكنولوجيا والمنافسة بيتغيروا بسرعة.',
        '1. Strategic alignment means information systems follow the business and shape it at the same '
        'time: business goals are set first and IS supports them, while IS also creates new strategic '
        'options.\n'
        '2. IS follows the business: the focus is efficiency, and the risk is that IS is seen as a cost '
        'only.\n'
        '3. IS shapes the business: the focus is innovation, and the risk is technology without a '
        'business case.\n'
        '4. Developing an IS strategy takes five steps: (a) understand business goals and competitive '
        'position, (b) assess current systems, data and skills, (c) identify the opportunities where IS '
        'adds most value, (d) prioritise by value, cost and risk, (e) build a roadmap of sequenced '
        'projects over several years.\n'
        '5. The strategy must be owned by business leaders, not only the IT department, and reviewed '
        'yearly because technology and competition change fast.',
    ),
]


def main():
    src = open(CONTENT, encoding='utf-8').read()
    head = src[:src.find('{')]
    tail = src[src.rfind('}') + 1:]
    doc = json.loads(src[src.find('{'):src.rfind('}') + 1])
    sub = [s for s in doc['subjects'] if s['id'] == SUBJECT][0]

    qs = []
    for i, item in enumerate(Q, 1):
        # كل سؤال فى الورقة جزئين (أ) و(ب)، وكل جزء ليه إجابته: نقطتين فى ANS لكل سؤال.
        a_ar, a_en = ANS[(i - 1) * 2]
        b_ar, b_en = ANS[(i - 1) * 2 + 1]
        qs.append({
            'key': '%s/%s/q%d' % (SUBJECT, PAPER_ID, i),
            'no': item['no'],
            'type': 'essay',
            'question': {'ar': item['ar'], 'en': item['en']},
            'modelAnswer': {
                'ar': '(أ)\n' + a_ar + '\n\n(ب)\n' + b_ar,
                'en': '(a)\n' + a_en + '\n\n(b)\n' + b_en,
            },
        })
    paper = {
        'id': PAPER_ID,
        'year': 2026,
        'tagAr': 'ميدتيرم',
        'tagEn': 'Midterm',
        'titleAr': 'امتحان الميدتيرم — أساسيات نظم المعلومات',
        'titleEn': 'Information system Fundamentals Midterm Exam — 8 Nov 2026',
        'metaAr': 'الورقة الأصلية: ميدتيرم — ٨ نوفمبر ٢٠٢٦ — صفحة واحدة، ٣ أسئلة، كل سؤال جزئين (أ) و(ب).',
        'metaEn': 'The printed paper: midterm, 8 Nov 2026, one page, three questions with parts (a) and (b).',
        'noteAr': ('الورقة مطبوعة من غير إجابات نموذجية؛ الإجابات اللى تحت مش من الورقة، هى إجابات '
                   'نموذجية مكتوبة من مادة المادة (المحاضرات ١–٤).'),
        'noteEn': ('The printed paper carries no model answers. The answers here are not from the paper: '
                   'they are model answers written from the course material (lectures 1-4).'),
        'questions': qs,
    }
    sub['papers'] = [p for p in (sub.get('papers') or []) if p.get('id') != PAPER_ID]
    # الترتيب: الأحدث الأول، يعنى الميدتيرم قبل امتحانات السنين
    sub['papers'].insert(0, paper)
    print('papers now:', [(p['id'], p.get('year')) for p in sub['papers']])

    out = head + json.dumps(doc, ensure_ascii=False, separators=(',', ':')) + tail
    open(CONTENT, 'w', encoding='utf-8').write(out)
    print('content.js written', len(out), 'bytes')


if __name__ == '__main__':
    main()
