#!/usr/bin/env python3
"""Model answers for the IS midterm paper, written from the course material.

Written from the IS summaries in the repo (lectures 1-4), nothing from outside.
Layout rule: explanation reads as prose paragraphs, and only a real enumeration
(the DIKW levels, the four scopes, the four management levels, the four report
types, the five steps) is numbered. Each pair is one question: (a) then (b).
"""

ANS = [
    (
        '(أ)\n\n'
        'النظام (system) مجموعة من المكونات المترابطة اللى بتشتغل مع بعض لتحقيق هدف مشترك، '
        'وبيعمل بدورة واضحة: input بتدخله البيانات والمواد والموارد، وprocess بتحوّلها، وoutput '
        'بتسلّم النتيجة للمستخدم، وfeedback بتقيس المخرجات وترجعها للتحكم فى العملية وتحسينها. '
        'وحدود النظام (system boundary) هى الخط اللى بيفصله عن بيئته، وأى حاجة بره الحدود بتأثر '
        'فى النظام أو بتتأثر بيه: العملاء والموردين والمنافسين واللوائح والتقنية.\n\n'
        'والفرق بين الأربعة (DIKW) من تحت لفوق:\n\n'
        '1. البيانات (data): حقائق وأرقام خام من غير سياق، زى الأرقام 42 و78 و91 و55 و63.\n'
        '2. المعلومات (information): بيانات اتعالجت (تجميع، تصنيف، ترتيب، حساب، تلخيص، عرض) '
        'واتدادت سياق، زى متوسط الفصل 65.8 وطالبين معرضين للخطر.\n'
        '3. المعرفة (knowledge): أنماط وخبرة، بتجاوب على «إزاى بيعمل الأمر؟» — درجات الطالبين '
        'دول بتبنى بسبب الغياب والتكليفات الناقصة.\n'
        '4. الحكمة (wisdom): تطبيق الحكم، بتجاوب على «إيه اللى المفروض نعمله؟» — إطلاق برنامج '
        'متابعة للطالبين دول.\n\n'
        'وكل ما نطلع فى الهرم القيمة والسياق بيزيدوا والحجم بيقل.',

        '(a)\n\n'
        'A system is a set of interrelated components that work together toward a common '
        'purpose, and it runs a clear cycle: input brings in data, materials and resources, '
        'process transforms them, output delivers a result to the user, and feedback measures '
        'the output and feeds it back to control and improve the process. The system boundary '
        'is the line that separates the system from its environment, and anything outside it '
        'that affects or is affected by the system belongs to that environment: customers, '
        'suppliers, competitors, regulations and technology.\n\n'
        'The four levels of DIKW, from the bottom up:\n\n'
        '1. Data: raw, unorganised facts and figures with no context, such as 42, 78, 91, 55 and 63.\n'
        '2. Information: data that has been processed (aggregated, classified, sorted, calculated, '
        'summarised, visualised) and given context, such as a class average of 65.8 with two '
        'students at risk.\n'
        '3. Knowledge: patterns and experience, answering "how does it work?" - those two students '
        'are falling behind because of absence and missing assignments.\n'
        '4. Wisdom: applying judgement, answering "what should we do?" - launch a follow-up '
        'programme for those two students.\n\n'
        'Moving up the hierarchy, value and context increase while volume decreases.',
    ),
    (
        '(ب)\n\n'
        'حد الأتمتة (automation boundary) هو القرار التصميمى لمكان الخط بين computer side '
        '(hardware وsoftware وdata) وhuman side (people وprocedures). الكمبيوتر سريع ومتسق ورخيص '
        'على نطاق واسع بس جامد، بيعمل بس اللى اتصمم عليه؛ والإنسان مرن وبيتعامل مع الاستثناءات '
        'والحكم بس أبطأ وأغلى ومحتاج تدريب. تحريك الحد لليمين بيرفع القدرة والتكلفة، وتحريكه '
        'للشمال بيحافظ على المرونة بس بيضيف شغل يدوى، والذكاء الاصطناعى (AI) أتمتة بتدفع الحد ده '
        'ليمين ناحية مهام كانت محتاجة حكم بشرى.\n\n'
        'والنطاقات الأربعة اللى بتتصنف بيهم الأنظمة:\n\n'
        '1. Personal — مستخدم واحد، زى spreadsheet شخصى.\n'
        '2. Workgroup — قسم واحد، زى نظام مواعيد عيادة أو مخزون مختبر.\n'
        '3. Enterprise — المنظمة كلها، زى ERP أو student information system.\n'
        '4. Inter-enterprise — منظمات متعددة، زى بوابة سلسلة توريد أو شبكة مدفوعات وطنية.\n\n'
        'وكل ما النطاق يتوسع بيزيد عدد المستخدمين وحجم البيانات وصعوبة التغيير، والمتطلبات '
        'المتعارضة بين الأقسام هى العقبة الرئيسية على enterprise scope.',

        '(b)\n\n'
        'The automation boundary is the design decision about where to draw the line between the '
        'computer side (hardware, software and data) and the human side (people and procedures). '
        'The computer side is fast, consistent and cheap at scale but rigid: it only does what it '
        'was built to do. The human side is flexible and handles exceptions and judgement, but it '
        'is slower, costlier and needs training. Moving the boundary right raises capability and '
        'cost, moving it left keeps flexibility but adds manual effort, and AI is automation that '
        'pushes this boundary further right into tasks that once needed human judgement.\n\n'
        'The four scopes systems are classified by:\n\n'
        '1. Personal - one user, such as a single spreadsheet.\n'
        '2. Workgroup - one department, such as a clinic appointment system or lab inventory.\n'
        '3. Enterprise - the whole organisation, such as an ERP or student information system.\n'
        '4. Inter-enterprise - several organisations, such as a supply-chain portal or a national '
        'payment network.\n\n'
        'As scope widens, the number of users, the data volume and the difficulty of change all '
        'grow, and conflicting requirements between departments are the main obstacle at '
        'enterprise scope.',
    ),
    (
        '(أ)\n\n'
        'كل مستوى إدارى بيحتاج معلومات مختلفة، وبالتالى نوع مختلف من نظم المعلومات. والمستويات '
        'الأربعة:\n\n'
        '1. كبار المديرين (strategic level): الأفق سنوات قدام، قرارات غير منظمة (unstructured) '
        'محتاجة حكم بشرى، ومعلومات ملخصة وخارجية وتوقعات.\n'
        '2. مديرو الوسط (managerial level): الأفق شهور قدام، قرارات semi-structured زى الخطط '
        'والميزانيات وقرارات التحكم، ومعلومات ملخصة ومقارنات وتقارير استثناءات.\n'
        '3. المشرفون (operational level — supervision): الأفق أيام لأسابيع، قرارات structured '
        'للجدولة والتحكم اليومى، ومعلومات مفصلة وداخلية وحديثة.\n'
        '4. الموظفون (operational level — staff): الأفق دقايق، معاملات بتتبع قواعد مبرمجة، '
        'ومعلومات سجلات فردية.\n\n'
        'والفرق فى سطر: القرارات structured بتتبع قواعد واضحة وينفع تتأتمت، والـunstructured '
        'محتاجة حكم بشرى، والـsemi-structured بينهم. وكل مستوى ليه نظامه: TPS للمعاملات اليومية، '
        'MIS لتقارير مديرى الوسط، DSS للقرارات semi-structured، وEIS لكبار المديرين. وكل ما نطلع '
        'لمستوى أعلى: تفاصيل أقل وملخصات أكثر، مستخدمين أقل ونطاق أوسع.',

        '(a)\n\n'
        'Each management level needs different information, and therefore a different kind of '
        'information system. The four levels:\n\n'
        '1. Senior managers (strategic level): a horizon of years ahead, unstructured decisions '
        'that need judgement, and summarised, external information plus forecasts.\n'
        '2. Middle managers (managerial level): a horizon of months ahead, semi-structured '
        'decisions such as plans, budgets and control decisions, and summaries, comparisons and '
        'exception reports.\n'
        '3. Supervisors (operational level, supervision): a horizon of days to weeks, structured '
        'scheduling and daily control decisions, and detailed, internal, current information.\n'
        '4. Staff (operational level): a horizon of minutes, transactions that follow programmed '
        'rules, and individual records.\n\n'
        'The one-line difference: structured decisions follow clear rules and can be automated, '
        'unstructured decisions need judgement, and semi-structured decisions sit between the '
        'two. Each level has its system: TPS for daily transactions, MIS for middle-manager '
        'reports, DSS for semi-structured decisions and EIS for executives. Reading the pyramid '
        'upward means less detail and more summary, fewer users and wider scope.',
    ),
    (
        '(ب)\n\n'
        'الـMIS بيحوّل بيانات الـTPS لتقارير منظمة لمديرى الوسط، وبيطلع أربعة أنواع:\n\n'
        '1. التقارير المجدولة (scheduled reports): بتطلع بانتظام، زى المبيعات الأسبوعية لكل فرع.\n'
        '2. تقارير الاستثناءات (exception reports): بتظهر بس لما يحصل حاجة غير عادية، زى المخزون '
        'ينزل تحت الحد الأدنى.\n'
        '3. تقارير عند الطلب (on-demand reports): بتطلع لما مدير يطلبها، زى طلبات النهارده لحد '
        'دلوقتى.\n'
        '4. تقارير التفصيل (drill-down reports): بتبدأ بملخص وبتخلى المدير ينقر للوصول للتفاصيل.\n\n'
        'والمعالجة بالدفعات (batch processing) بتجمع المعاملات وتعالجها مع بعض، زى تشغيل الرواتب '
        'الشهرية: فعالة بس البيانات مش حديثة. والمعالجة الفورية (OLTP) بتعالج كل معاملة فورًا، زى '
        'السحب من ATM: البيانات حديثة دايمًا بس النظام محتاج توافر عالى. افتكرها كده: batch = '
        'اجمع ثم عالج، وOLTP = عالج دلوقتى، ومعظم المنظمات بتستخدم online processing وبتسيب '
        'batch للتقارير والرواتب.',

        '(b)\n\n'
        'An MIS turns TPS data into structured reports for middle managers, and it produces four '
        'types:\n\n'
        '1. Scheduled reports: produced regularly, such as weekly sales by branch.\n'
        '2. Exception reports: they appear only when something unusual happens, such as stock '
        'falling below its minimum.\n'
        '3. On-demand reports: produced when a manager asks, such as today\'s orders so far.\n'
        '4. Drill-down reports: start with a summary and let the manager click into the detail.\n\n'
        'Batch processing collects transactions and processes them together, such as a monthly '
        'payroll run: efficient, but the data is not current. Online transaction processing (OLTP) '
        'processes each transaction immediately, such as an ATM withdrawal: the data is always '
        'current, but the system needs high availability. Remember it like this: batch = collect '
        'then process, OLTP = process now. Most modern organisations use online processing, '
        'keeping batch for reports and payroll.',
    ),
    (
        '(أ)\n\n'
        'شبكة القيمة (value network أو value web) مجموعة شركات مستقلة — موردين وموزعين وشركاء '
        'وعملاء — بتستخدم نظم المعلومات لتنسيق سلاسل القيمة بتاعتها وخلق قيمة مع بعض. مثال: '
        'الموردين المتوصلين ببيانات مبيعات تجار التجزئة، وشركاء اللوجستيات اللى بيشاركوا التتبع. '
        'فوايدها مخزون أقل واستجابة أسرع ورؤية مشتركة، ومتطلباتها معايير مشتركة وثقة وتبادل بيانات '
        'آمن.\n\n'
        'والمنصات (platforms) بتربط مجموعات زى المشترين والبائعين، والقيمة بتيجى من الروابط نفسها '
        'مش من امتلاك الأصول.\n\n'
        'وتأثير الشبكة (network effect) معناه إن الخدمة بتبقى أغلى قيمة كل ما عدد الناس اللى '
        'بتستخدمها زاد، وكل طرف بيجذب الطرف التانى. مثال مصرى: تطبيقات طلب السيارات وتوصيل '
        'الطعام والمدفوعات، اللى بتزداد قوة كل ما كبرت، وده بيخلق أسواق «يفوز فيها الأغلب».\n\n'
        'وتكاليف التحويل (switching costs) هى الجهد أو التكلفة اللى بيتحملها العميل عشان ينتقل '
        'لمنافس، ونظم المعلومات بتخلقها بالسجل والتفضيلات المخزنة والتكامل مع أنظمة العميل نفسه. '
        'ولازم تُستخدم بعدالة: احتفظ بالعميل بقيمة حقيقية مش بحبس بياناته.',

        '(a)\n\n'
        'A value network (or value web) is a group of independent firms - suppliers, distributors, '
        'partners and customers - that use information systems to coordinate their value chains and '
        'create value together. Example: suppliers linked to a retailer\'s sales data, and logistics '
        'partners sharing tracking. Its benefits are lower inventory, faster response and shared '
        'insight, and its requirements are shared standards, trust and secure data exchange.\n\n'
        'Platforms connect groups such as buyers and sellers, and the value comes from the '
        'connections themselves rather than from owning assets.\n\n'
        'A network effect means the service becomes more valuable as more people use it: each side '
        'attracts the other. Egyptian examples are ride-hailing, food delivery and payment apps, '
        'which grow stronger as they grow, and network effects create winner-takes-most markets.\n\n'
        'Switching costs are the effort or cost a customer bears to move to a rival, and '
        'information systems create them through stored history and preferences and through '
        'integration with the customer\'s own systems. Use them fairly: keep customers through real '
        'value, not by trapping their data.',
    ),
    (
        '(ب)\n\n'
        'المواءمة (strategic alignment) معناها إن IS تتبع الأعمال وتشكّلها فى نفس الوقت: أهداف '
        'الأعمال بتتحدد الأول وIS بيدعمها، وفى نفس الوقت IS بيخلق خيارات استراتيجية جديدة.\n\n'
        'وفى نهجين: IS تتبع الأعمال بتركز على الكفاءة وخطرها إن IS يتشاف كتكلفة بس، وIS تشكّل '
        'الأعمال بتركز على الابتكار وخطرها تكنولوجيا من غير business case.\n\n'
        'وخطوات تطوير استراتيجية IS خمسة:\n\n'
        '1. فهم أهداف الأعمال والوضع التنافسى.\n'
        '2. تقييم الأنظمة والبيانات والمهارات الحالية.\n'
        '3. تحديد الفرص اللى نظم المعلومات بتضيف فيها أكبر قيمة.\n'
        '4. ترتيب الأولويات حسب القيمة والتكلفة والمخاطر.\n'
        '5. بناء roadmap لمشاريع متتابعة على مدى كام سنة.\n\n'
        'والاستراتيجية لازم يملكها قيادات الأعمال مش قسم تكنولوجيا المعلومات لوحده، وتتراجع '
        'سنويًا لأن التكنولوجيا والمنافسة بيتغيروا بسرعة.',

        '(b)\n\n'
        'Strategic alignment means information systems follow the business and shape it at the same '
        'time: business goals are set first and IS supports them, while IS also creates new '
        'strategic options.\n\n'
        'There are two approaches: IS following the business focuses on efficiency, and its risk is '
        'that IS is seen as a cost only; IS shaping the business focuses on innovation, and its '
        'risk is technology without a business case.\n\n'
        'Developing an IS strategy takes five steps:\n\n'
        '1. Understand business goals and competitive position.\n'
        '2. Assess current systems, data and skills.\n'
        '3. Identify the opportunities where IS adds most value.\n'
        '4. Prioritise by value, cost and risk.\n'
        '5. Build a roadmap of sequenced projects over several years.\n\n'
        'The strategy must be owned by business leaders, not only the IT department, and reviewed '
        'yearly because technology and competition change fast.',
    ),
]
