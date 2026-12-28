#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Add the Technical Writing paper of 27/12/2027 (first term 2026-2027) to the site.

The paper is his scan of the printed sheet (2 pages): Q1 twenty multiple-choice
questions, Q2 a case study in two parts, Q3 two essay questions. Every answer is
worked out from his own lectures (Lec 1-5) and checked against them; the
handwritten ticks on the scan are ignored.

Published as a past paper (subject.papers) so nothing is recorded and there is no
leaderboard. The 20 multiple-choice questions are scored on the page; the case
study and the essay questions sit behind «Show answer».

Run: python3 _build/tw-papers/make-2027.py
"""
import json
import os

HERE = os.path.dirname(os.path.abspath(__file__))
SITE = os.path.abspath(os.path.join(HERE, '..', '..'))
CONTENT = os.path.join(SITE, 'assets/js/content.js')
SUBJECT_ID = 'technical-writing'

MCQ = [
    dict(
        n=1,
        en="A document explaining how to bake a cake counts as technical writing because it:",
        ar="مستند بيشرح إزاى تعمل كيكة بيتحسب كتابة تقنية لأنه:",
        opts_en=["Is written for experts only",
                 "Provides instructions on how to do something, regardless of the task's technical nature",
                 "Is about a highly technical topic",
                 "Uses specialized technology"],
        opts_ar=["مكتوب للمتخصصين بس",
                 "بيقدّم تعليمات عن كيفية عمل حاجة، بغض النظر عن كون المهمة تقنية أو لأ",
                 "عن موضوع تقنى جدًا",
                 "بيستخدم تكنولوجيا متخصصة"],
        k=1,
        ex_en="The Society definition's third characteristic is providing instructions about how to do something, regardless of the task's technical nature, so baking instructions count even though baking is not a technical field.",
        ex_ar="الخاصية الثالثة فى تعريف الجمعية هى تقديم تعليمات عن كيفية عمل حاجة بغض النظر عن كون المهمة تقنية، فتعليمات عمل الكيكة تتحسب كتابة تقنية رغم إن الطبخ مش مجال تقنى.",
    ),
    dict(
        n=2,
        en="What is the difference between letters and memoranda (memos)?",
        ar="إيه الفرق بين الخطابات والمذكرات (memos)؟",
        opts_en=["There is no difference",
                 "Letters are always emails; memos are printed",
                 "Letters go to employees; memos go outside the company",
                 "Letters go outside the company; memos go to employees"],
        opts_ar=["مفيش فرق",
                 "الخطابات دايمًا إيميلات، والمذكرات مطبوعة",
                 "الخطابات بتروح للموظفين، والمذكرات بتروح برة الشركة",
                 "الخطابات بتروح لناس برة الشركة، والمذكرات بتروح للموظفين"],
        k=3,
        ex_en="Lecture 1: letters are usually written to people outside the company; memoranda are documents written to other employees within the business.",
        ex_ar="المحاضرة الأولى: الخطابات بتتكتب عادةً لناس برة الشركة، والمذكرات بتتكتب لموظفين تانيين جوه الشركة.",
    ),
    dict(
        n=3,
        en="When a company wants to publicly reveal a new product or service, a technical writer authors a:",
        ar="لما شركة تحب تعلن منتج أو خدمة جديدة للجمهور، كاتب المحتوى التقنى بيكتب:",
        opts_en=["Press release", "Memo", "Case study", "Specification"],
        opts_ar=["بيان صحفى (press release)", "مذكرة", "دراسة حالة", "مواصفات"],
        k=0,
        ex_en="Lecture 1: when a company wants to publicly reveal a new product or service, they will have a technical writer author a press release.",
        ex_ar="المحاضرة الأولى: لما الشركة تحب تعلن منتج أو خدمة جديدة للجمهور، كاتب المحتوى التقنى بيكتب بيان صحفى.",
    ),
    dict(
        n=4,
        en="Help Authoring Tools (HAT) are used to:",
        ar="أدوات تأليف المساعدة (Help Authoring Tools - HAT) بتُستخدم عشان:",
        opts_en=["Create help systems packaged with software",
                 "Build corporate websites",
                 "Edit photos",
                 "Record screen videos"],
        opts_ar=["تعمل أنظمة مساعدة بتتبعت مع البرامج",
                 "تبنى مواقع الشركات",
                 "تعدّل الصور",
                 "تسجّل فيديو للشاشة"],
        k=0,
        ex_en="Lecture 1: HAT create help systems that are packaged with software products, delivered through web browsers or provided as files users can open; examples are Adobe RoboHelp, MadCap Flare and HelpNDoc.",
        ex_ar="المحاضرة الأولى: أدوات تأليف المساعدة بتعمل أنظمة مساعدة بتتبعت مع البرامج أو بتتقدّم من خلال المتصفح أو كملفات؛ ومن أمثلتها Adobe RoboHelp وMadCap Flare وHelpNDoc.",
    ),
    dict(
        n=5,
        en="Why are screen capture tools useful for software instructions?",
        ar="ليه أدوات تصوير الشاشة مفيدة فى تعليمات البرامج؟",
        opts_en=["Recording a task is easier than writing lengthy instructions",
                 "They replace the software",
                 "They fix software bugs",
                 "They translate the instructions"],
        opts_ar=["تسجيل المهمة أسهل من كتابة تعليمات طويلة",
                 "بتستبدل البرنامج",
                 "بتصلّح أخطاء البرنامج",
                 "بتترجم التعليمات"],
        k=0,
        ex_en="Lecture 1: for software instructions it is much easier to record completing a task than to write a lengthy series of instructions describing how the task must be performed.",
        ex_ar="المحاضرة الأولى: فى تعليمات البرامج، تسجيل تنفيذ المهمة أسهل بكتير من كتابة سلسلة تعليمات طويلة تشرح إزاى المهمة بتتعمل.",
    ),
    dict(
        n=6,
        en="Why must a technical writer as an \"interpreter\" be accurate?",
        ar="ليه لازم كاتب المحتوى التقنى يكون دقيق فى دوره كـ«مفسّر» (interpreter)؟",
        opts_en=["Mistakes can be costly or even dangerous",
                 "Readers prefer complex words",
                 "Accuracy is optional",
                 "Accuracy makes documents longer"],
        opts_ar=["الأخطاء ممكن تكلّف كتير أو تكون خطيرة",
                 "القراء بيفضّلوا الكلمات المعقدة",
                 "الدقة اختيارية",
                 "الدقة بتطوّل المستندات"],
        k=0,
        ex_en="Lecture 1: the technical writer as interpreter must be accurate, since mistakes can be costly or even dangerous.",
        ex_ar="المحاضرة الأولى: كاتب المحتوى التقنى فى دوره كمفسّر لازم يكون دقيق، لأن الأخطاء ممكن تكلّف كتير أو تكون خطيرة.",
    ),
    dict(
        n=7,
        en="What is the last step of the technical writing development lifecycle?",
        ar="إيه آخر خطوة فى دورة حياة تطوير الكتابة التقنية؟",
        opts_en=["Planning",
                 "Disposition (revision, archiving, or destruction)",
                 "Testing / review and revision",
                 "Delivery / production"],
        opts_ar=["التخطيط",
                 "التصريف (Disposition): المراجعة أو الأرشفة أو الإتلاف",
                 "الاختبار والمراجعة والتعديل",
                 "التسليم أو الإنتاج"],
        k=1,
        ex_en="The lifecycle has seven stages: identification of audience needs and scope, planning, research and content development, testing/review and revision, delivery/production, evaluation and feedback, and finally disposition (revision, archiving, or destruction).",
        ex_ar="دورة الحياة سبع مراحل: تحديد احتياجات الجمهور والنطاق، التخطيط، البحث وتطوير المحتوى، الاختبار والمراجعة والتعديل، التسليم والإنتاج، التقييم والتغذية الراجعة، وأخيرًا التصريف (مراجعة أو أرشفة أو إتلاف).",
    ),
    dict(
        n=8,
        en="The most common form of superfluous material is:",
        ar="أشهر صورة من صور المادة الزايدة (superfluous material) هى:",
        opts_en=["Tables", "Simple wordiness", "Headings", "Examples"],
        opts_ar=["الجداول", "الحشو البسيط (simple wordiness)", "العناوين", "الأمثلة"],
        k=1,
        ex_en="Lecture 2: the manuscript must eliminate all irrelevant or duplicated material, and one common form of superfluous material is simple wordiness.",
        ex_ar="المحاضرة الثانية: المستند لازم يشيل كل مادة مش متعلقة أو مكررة، ومن أشهر صور المادة الزايدة الحشو البسيط (simple wordiness).",
    ),
    dict(
        n=9,
        en="Uniformity of presentation means a technical manuscript should:",
        ar="توحّد العرض (uniformity of presentation) معناه إن المستند التقنى لازم:",
        opts_en=["Use a different format on every page",
                 "Present only one interpretation of the facts",
                 "Present many interpretations",
                 "Avoid presenting facts"],
        opts_ar=["يستخدم تنسيق مختلف فى كل صفحة",
                 "يعرض تفسير واحد بس للحقائق",
                 "يعرض تفسيرات كتير",
                 "يتجنب عرض الحقائق"],
        k=1,
        ex_en="Lecture 2: a technical manuscript should present only one interpretation of the facts, although a diversity of perspective in non-technical writing can be valuable.",
        ex_ar="المحاضرة الثانية: المستند التقنى لازم يعرض تفسير واحد للحقائق، أما تعدد وجهات النظر فقيمته فى الكتابة غير التقنية.",
    ),
    dict(
        n=10,
        en="\"One idea to each paragraph, one thought to each sentence\" is related to:",
        ar="«فكرة واحدة لكل فقرة، وفكرة واحدة لكل جملة» بتتعلق بـ:",
        opts_en=["Consistency", "Conciseness", "Correctness", "Disposition"],
        opts_ar=["الاتساق", "الإيجاز", "الصحة", "التصريف"],
        k=1,
        ex_en="Lecture 2 puts it under conciseness: identify the message, focus it, avoid false starts, and stay simple, one idea to each paragraph and one thought to each sentence.",
        ex_ar="المحاضرة الثانية بتحطها تحت الإيجاز: حدّد الرسالة وركّز عليها وابعد عن البدايات الغلط وخليك بسيط، فكرة واحدة لكل فقرة وفكرة واحدة لكل جملة.",
    ),
    dict(
        n=11,
        en="Using headings, lists, and layers so readers can see how elements cohere in groups is the design strategy of:",
        ar="استخدام العناوين والقوايم والطبقات عشان القارئ يشوف إزاى العناصر بتتماسك فى مجموعات هى استراتيجية التصميم:",
        opts_en=["Ethos", "Tone", "Arrangement", "Emphasis"],
        opts_ar=["الإيثوس (المصداقية)", "النبرة", "الترتيب (Arrangement)", "التأكيد (Emphasis)"],
        k=2,
        ex_en="Lecture 3: arrangement is the order and organisation of visual elements, so readers can see their structure, how they cohere in groups, differ from one another and create layers, using headings, lists, charts and images.",
        ex_ar="المحاضرة الثالثة: الترتيب هو ترتيب وتنظيم العناصر البصرية عشان القارئ يشوف بنيتها، وإزاى بتتماسك فى مجموعات وبتختلف عن بعضها وبتعمل طبقات، باستخدام العناوين والقوايم والرسوم والصور.",
    ),
    dict(
        n=12,
        en="Deciding whether a document should be formal or light-hearted, through language, spacing, images, and typefaces, relates to:",
        ar="تحديد إذا كان المستند رسمى أو خفيف الظل، عن طريق اللغة والمسافات والصور والخطوط، بيتعلق بـ:",
        opts_en=["Clarity", "Conciseness", "Ethos", "Tone"],
        opts_ar=["الوضوح", "الإيجاز", "الإيثوس", "النبرة (Tone)"],
        k=3,
        ex_en="Lecture 3: tone is the sound or feel of a document; the document type and audience dictate whether it should be formal and professional or light-hearted and humorous, and the writer sets it through language, spacing, images and typefaces.",
        ex_ar="المحاضرة الثالثة: النبرة هى إحساس المستند؛ نوع المستند والجمهور بيحددوا إذا كان رسمى ومهنى أو خفيف وفكاهى، والكاتب بيضبطها باللغة والمسافات والصور والخطوط.",
    ),
    dict(
        n=13,
        en="After an article is submitted to a journal, who first decides whether to send it for full peer review?",
        ar="بعد ما المقال يتقدّم لمجلة، مين أول واحد يقرر إذا كان يتبعت لمراجعة الأقران الكاملة؟",
        opts_en=["The journal editor", "The authors", "The readers", "The printing house"],
        opts_ar=["محرر المجلة", "المؤلفون", "القراء", "المطبعة"],
        k=0,
        ex_en="Lecture 4: after an article is submitted to a journal, a journal editor first checks it, and only if it passes these initial checks is it sent for full peer review to two or more independent reviewers.",
        ex_ar="المحاضرة الرابعة: بعد تقديم المقال، محرر المجلة بيفحصه الأول، ولو عدّى الفحص المبدئى بيتبعت لمراجعة الأقران الكاملة عند مراجعين مستقلين اتنين أو أكتر.",
    ),
    dict(
        n=14,
        en="Journals usually ask reviewers to complete their reviews within:",
        ar="المجلات عادةً بتطلب من المراجعين يخلصوا المراجعة فى خلال:",
        opts_en=["24 hours", "One year", "3-4 weeks", "6 months"],
        opts_ar=["٢٤ ساعة", "سنة", "٣-٤ أسابيع", "٦ شهور"],
        k=2,
        ex_en="Lecture 4: journals usually ask reviewers to complete their reviews within 3-4 weeks, though few journals can enforce the deadline.",
        ex_ar="المحاضرة الرابعة: المجلات عادةً بتطلب إن المراجعين يخلصوا فى ٣-٤ أسابيع، رغم إن قليل من المجلات اللى بتقدر تفرض الموعد.",
    ),
    dict(
        n=15,
        en="In a thesis report, the caption of a table is written:",
        ar="فى تقرير الرسالة، عنوان الجدول (caption) بيتكتب:",
        opts_en=["Below the table",
                 "Inside the table",
                 "In the appendix only",
                 "Above the table, as \"Table 1.5\""],
        opts_ar=["تحت الجدول",
                 "جوه الجدول",
                 "فى الملحق بس",
                 "فوق الجدول، بالشكل «Table 1.5»"],
        k=3,
        ex_en="Lecture 4 guidelines: a figure is indicated below the figure as Fig.1.5, but a table is indicated above the table as Table 1.5, and all captions are 12 pt, bold and title case.",
        ex_ar="إرشادات المحاضرة الرابعة: الشكل بيتكتب تحته Fig.1.5، أما الجدول فبيتكتب فوقه Table 1.5، وكل العناوين بخط ١٢ عريض وبنمط Title Case.",
    ),
    dict(
        n=16,
        en="In the literature survey of a thesis, a previous work should be cited as:",
        ar="فى مسح الأدبيات (literature survey) فى الرسالة، العمل السابق بيتذكر إزاى؟",
        opts_en=["The full title of the paper",
                 "The paper's URL only",
                 "\"Chatterji et al. as [1] have reported ...\"",
                 "The journal name only"],
        opts_ar=["العنوان الكامل للورقة",
                 "رابط الورقة بس",
                 "«Chatterji et al. as [1] have reported ...»",
                 "اسم المجلة بس"],
        k=2,
        ex_en="Lecture 4 guideline 10: in the literature survey do not give the full mention of the paper; write \"Chatterji et al in [1], have discussed/concluded/suggested/reported ...\", where [1] is the paper's number in References and Bibliography.",
        ex_ar="إرشاد ١٠ فى المحاضرة الرابعة: فى مسح الأدبيات ممنوع تذكر الورقة كاملة؛ اكتب «Chatterji et al in [1], have discussed/concluded/suggested/reported ...» و[1] هو رقم الورقة فى References and Bibliography.",
    ),
    dict(
        n=17,
        en="The Survey section of a technical report must show that:",
        ar="قسم المسح (Survey) فى التقرير التقنى لازم يوضّح إن:",
        opts_en=["Other works are useless",
                 "No previous work exists",
                 "The results are final",
                 "Your work is different from other work"],
        opts_ar=["الأعمال التانية عديمة الفايدة",
                 "مفيش أعمال سابقة",
                 "النتايج نهائية",
                 "شغلك مختلف عن شغل التانيين"],
        k=3,
        ex_en="The literature review must be critical, not a description of past research: it ensures your work does not replicate previous research and concludes by showing how your study contributes to the literature. The chapter structure follows it with \"Inferences Drawn out of Literature Review\" and then \"Scope of the Work\".",
        ex_ar="مراجعة الأدبيات لازم تكون نقدية مش وصف لبحوث سابقة: بتضمن إن شغلك مش تكرار لبحث سابق، وبتُختم ببيان إضافة بحثك للأدبيات. وترتيب الفصول بعدها «Inferences Drawn out of Literature Review» ثم «Scope of the Work».",
    ),
    dict(
        n=18,
        en="MLA in-text citations use:",
        ar="الاقتباس داخل النص بنظام MLA بيستخدم:",
        opts_en=["The author's last name and the year",
                 "A superscript number",
                 "The author's name and the page number",
                 "The DOI only"],
        opts_ar=["اسم عائلة المؤلف والسنة",
                 "رقم علوى (superscript)",
                 "اسم المؤلف ورقم الصفحة",
                 "الـ DOI بس"],
        k=2,
        ex_en="Lecture 4: MLA is used for humanities, foreign language, English and rhetoric studies, and its in-text citations use the author's name and the page number, with the full details on a Works Cited page. The author's last name and the year is APA.",
        ex_ar="المحاضرة الرابعة: MLA بيُستخدم فى العلوم الإنسانية واللغات واللغة الإنجليزية والخطابة، والاقتباس فيه باسم المؤلف ورقم الصفحة، والتفاصيل الكاملة فى صفحة Works Cited. أما اسم العائلة والسنة فهو APA.",
    ),
    dict(
        n=19,
        en="Which of the following is a major citation database that a quality journal should be indexed in?",
        ar="أى مما يلى قاعدة بيانات اقتباس كبيرة المفروض إن المجلة الجيدة تكون مفهرسة فيها؟",
        opts_en=["Snagit", "RoboHelp", "Elsevier Scopus", "Google Docs"],
        opts_ar=["Snagit", "RoboHelp", "Elsevier Scopus", "Google Docs"],
        k=2,
        ex_en="Lecture 4, indexing status: a quality journal is indexed by major bibliographic and citation databases such as MEDLINE, Elsevier Scopus, EMBASE, Web of Science and CINAHL. Snagit is a screen capture tool and RoboHelp is a help authoring tool.",
        ex_ar="المحاضرة الرابعة، الفهرسة: المجلة الجيدة بتكون مفهرسة فى قواعد بيانات كبيرة زى MEDLINE وElsevier Scopus وEMBASE وWeb of Science وCINAHL. أما Snagit فأداة تصوير شاشة وRoboHelp أداة تأليف مساعدة.",
    ),
    dict(
        n=20,
        en="The exact words of an author, copied word for word from a source, are called a:",
        ar="كلام المؤلف بالحرف، منقول كلمة بكلمة من المصدر، اسمه:",
        opts_en=["Summary", "Paraphrase", "Plagiarism", "Quotation"],
        opts_ar=["تلخيص", "إعادة صياغة", "انتحال", "اقتباس (Quotation)"],
        k=3,
        ex_en="Lecture 4: quotations are the exact words of an author, copied directly from a source, word for word, and they must be cited; a paraphrase reworks the source's ideas in your own words.",
        ex_ar="المحاضرة الرابعة: الاقتباس هو كلام المؤلف بالحرف منقول من المصدر كلمة بكلمة ولازم يتوثّق؛ أما إعادة الصياغة فبتعيد صياغة أفكار المصدر بكلامك.",
    ),
]

PART_A_EN = (
    "Read the following title and abstract submitted by a student. Find any FIVE problems, "
    "and for each one state the rule that is violated and how to correct it.\n\n"
    "Title: Using a New Smart Method to Classify Images\n\n"
    "Abstract: Image classification is used in many fields, many researchers have studied it. "
    "In this paper, we use a convolutional neural network (CNN) to classify chest X-ray images. "
    "First, the images are resized to 224x224 pixels. Then, they are normalized. "
    "Next, the data is augmented using rotation and flipping. After that, the convnet is trained "
    "for 50 epochs with a learning rate of 0.001. Having trained the model, the accuracy was checked. "
    "Our method is much better than all other existing methods. We hope this work will be useful."
)
PART_A_AR = (
    "اقرأ العنوان والملخص اللى قدّمهم طالب، واستخرج أى خمس مشاكل، واذكر لكل واحدة القاعدة اللى اتخالفت وإزاى تتصحح.\n\n"
    "العنوان: Using a New Smart Method to Classify Images\n\n"
    "الملخص: Image classification is used in many fields, many researchers have studied it. "
    "In this paper, we use a convolutional neural network (CNN) to classify chest X-ray images. "
    "First, the images are resized to 224x224 pixels. Then, they are normalized. "
    "Next, the data is augmented using rotation and flipping. After that, the convnet is trained "
    "for 50 epochs with a learning rate of 0.001. Having trained the model, the accuracy was checked. "
    "Our method is much better than all other existing methods. We hope this work will be useful."
)

ANS_A_EN = (
    "Five problems, each with the rule it breaks and the correction:\n\n"
    "1. The title is not descriptive. \"Using a New Smart Method to Classify Images\" says neither "
    "what is being classified nor which method is used, and \"new smart method\" is a vague label. "
    "Rule: the title must be concise and descriptive and reflect the research focus (pre-thesis/final "
    "thesis guidelines; a non-descriptive title is also a warning sign of poor editorial quality). "
    "Correction: \"Classification of Chest X-ray Images Using a Convolutional Neural Network\".\n"
    "2. The abstract is written in the first person: \"we use\", \"Our method\", \"we hope\". "
    "Rule: never write the report in the first person; write \"the author ...\". "
    "Correction: \"In this paper, the authors use ...\", \"The proposed method ...\", or the passive voice.\n"
    "3. Previous work is mentioned with no citation: \"many researchers have studied it\". "
    "Rule: earlier work is cited in the text as [1], [2] in the order of occurrence, with the full "
    "details in References and Bibliography; the survey never gives the full title of the paper. "
    "Correction: \"Image classification has been studied extensively [1], [2].\" and list the two papers "
    "in References and Bibliography.\n"
    "4. No result is reported: \"the accuracy was checked\" gives no figure and no test set. "
    "Rule: the abstract must state the main findings or results of the work. "
    "Correction: give the number, for example \"The model reached 94.2% accuracy on a test set of 1,000 images.\"\n"
    "5. An absolute claim with no evidence: \"Our method is much better than all other existing methods.\" "
    "Rule: every claim must be supported by the results, and a comparison must name the methods compared "
    "and give the differences in numbers. "
    "Correction: \"The model outperformed [baseline] by 2.1 percentage points on the same test set.\"\n\n"
    "Other acceptable problems: the closing sentence \"We hope this work will be useful\" states no "
    "significance or implication, which the abstract is supposed to give; and the abstract never states "
    "the problem or the gap the work fills."
)
ANS_A_AR = (
    "خمس مشاكل، وكل واحدة بقاعدتها وتصحيحها:\n\n"
    "1. العنوان مش وصفى. «Using a New Smart Method to Classify Images» مبيقولش إيه اللى بيتصنّف ولا "
    "إيه الطريقة المستخدمة، و«new smart method» وصف غامض. القاعدة: العنوان لازم يكون مختصر ووصفى "
    "ويعبّر عن محور البحث (إرشادات تقرير الرسالة، والعنوان غير الوصفى كمان علامة على ضعف الجودة "
    "التحريرية). التصحيح: «Classification of Chest X-ray Images Using a Convolutional Neural Network».\n"
    "2. الملخص مكتوب بصيغة المتكلم: «we use» و«Our method» و«we hope». القاعدة: ممنوع كتابة التقرير "
    "بصيغة المتكلم، ويكتب «the author ...». التصحيح: «In this paper, the authors use ...» و«The proposed "
    "method ...» أو صيغة المبنى للمجهول.\n"
    "3. أعمال سابقة من غير توثيق: «many researchers have studied it». القاعدة: الأعمال السابقة بتتذكر فى "
    "النص بالشكل [1] و[2] بترتيب ظهورها، وتفاصيلها فى References and Bibliography، وممنوع ذكر عنوان "
    "الورقة كامل فى المسح. التصحيح: «Image classification has been studied extensively [1], [2].» مع "
    "ذكر الورقتين فى المراجع.\n"
    "4. مفيش نتيجة: «the accuracy was checked» من غير رقم ولا مجموعة اختبار. القاعدة: الملخص لازم يعرض "
    "أهم النتائج اللى وصل لها البحث. التصحيح: ذكر الرقم، مثلاً «The model reached 94.2% accuracy on a "
    "test set of 1,000 images.»\n"
    "5. حكم مطلق من غير دليل: «Our method is much better than all other existing methods.» القاعدة: كل "
    "ادعاء لازم يكون مسنود بالنتائج، والمقارنة تسمّى الطرق المقارَن بها وتذكر الفروق بالأرقام. "
    "التصحيح: «The model outperformed [baseline] by 2.1 percentage points on the same test set.»\n\n"
    "ومشاكل تانية مقبولة: الجملة الأخيرة «We hope this work will be useful» مفيهاش أى دلالة أو أهمية "
    "للنتائج، والمفروض الملخص يقولها؛ والملخص مبيذكرش المشكلة ولا الفجوة اللى البحث بيعالجها."
)

PART_B_EN = (
    "A student wrote the following headings of his pre-thesis report in random order: "
    "(a) Methodology  (b) Scope of the Work  (c) References and Bibliography  (d) Introduction  "
    "(e) Problem Definition  (f) Proposed Work  (g) Expected Outcome  (h) Literature Review  "
    "(i) Inferences Drawn out of Literature Review.\n\n"
    "1. Arrange them into the correct chapter structure of a pre-thesis report, showing the chapters "
    "and their sub-sections.\n"
    "2. Is \"References and Bibliography\" a chapter? Where is it placed? And what should appear at the "
    "end of each chapter?"
)
PART_B_AR = (
    "طالب كتب عناوين تقرير ما قبل الرسالة بتاعه بترتيب عشوائى: (a) Methodology  (b) Scope of the Work  "
    "(c) References and Bibliography  (d) Introduction  (e) Problem Definition  (f) Proposed Work  "
    "(g) Expected Outcome  (h) Literature Review  (i) Inferences Drawn out of Literature Review.\n\n"
    "١. رتّبهم فى شكل فصول تقرير ما قبل الرسالة الصحيح، مع بيان الفصول وأقسامها الفرعية.\n"
    "٢. هل «References and Bibliography» فصل؟ وفين مكانها؟ وإيه اللى لازم يظهر فى آخر كل فصل؟"
)

ANS_B_EN = (
    "1. The correct structure, following the report guidelines:\n\n"
    "| Place in the report | Heading |\n"
    "| --- | --- |\n"
    "| Chapter 1 | (d) Introduction |\n"
    "| Chapter 2 | (h) Literature Review |\n"
    "| 2.1 | Introduction |\n"
    "| 2.2 | Literature Review |\n"
    "| 2.3 | (i) Inferences Drawn out of Literature Review |\n"
    "| 2.4 | (b) Scope of the Work |\n"
    "| Chapter 3 | (f) Proposed Work |\n"
    "| 3.1 | (e) Problem Definition |\n"
    "| 3.2 | Proposed Work |\n"
    "| Chapter 4 | (a) Methodology |\n"
    "| under Chapter 4 | (g) Expected Outcome |\n"
    "| End of the report | (c) References and Bibliography |\n\n"
    "2. No, \"References and Bibliography\" is not a chapter: it should not be a chapter and is included "
    "at the end, after the last chapter. At the end of each chapter there is a concluding paragraph - the "
    "conclusion of that chapter and an introduction to the next one - and it is given no heading called "
    "\"Conclusion\"."
)
ANS_B_AR = (
    "١. الترتيب الصحيح حسب إرشادات التقرير:\n\n"
    "| المكان فى التقرير | العنوان |\n"
    "| --- | --- |\n"
    "| Chapter 1 | (d) Introduction |\n"
    "| Chapter 2 | (h) Literature Review |\n"
    "| 2.1 | Introduction |\n"
    "| 2.2 | Literature Review |\n"
    "| 2.3 | (i) Inferences Drawn out of Literature Review |\n"
    "| 2.4 | (b) Scope of the Work |\n"
    "| Chapter 3 | (f) Proposed Work |\n"
    "| 3.1 | (e) Problem Definition |\n"
    "| 3.2 | Proposed Work |\n"
    "| Chapter 4 | (a) Methodology |\n"
    "| تحت Chapter 4 | (g) Expected Outcome |\n"
    "| آخر التقرير | (c) References and Bibliography |\n\n"
    "٢. لأ، «References and Bibliography» مش فصل: المفروض متبقاش فصل وتتكتب فى آخر التقرير بعد آخر "
    "فصل. وفى آخر كل فصل فقرة ختامية، وهى خلاصة الفصل ده ومقدمة للفصل اللى بعده، ومن غير عنوان اسمه "
    "«Conclusion»."
)

Q31_EN = "List, in order, the seven stages of the technical writing development lifecycle."
Q31_AR = "اذكر بالترتيب المراحل السبع لدورة حياة تطوير الكتابة التقنية."
ANS_31_EN = (
    "In order:\n\n"
    "1. Identification of audience needs and scope.\n"
    "2. Planning.\n"
    "3. Research and content development.\n"
    "4. Testing / review and revision.\n"
    "5. Delivery / production.\n"
    "6. Evaluation and feedback.\n"
    "7. Disposition (revision, archiving, or destruction).\n\n"
    "The lifecycle often parallels the product development lifecycle of an organisation."
)
ANS_31_AR = (
    "بالترتيب:\n\n"
    "1. تحديد احتياجات الجمهور والنطاق.\n"
    "2. التخطيط.\n"
    "3. البحث وتطوير المحتوى.\n"
    "4. الاختبار والمراجعة والتعديل.\n"
    "5. التسليم والإنتاج.\n"
    "6. التقييم والتغذية الراجعة.\n"
    "7. التصريف: مراجعة أو أرشفة أو إتلاف.\n\n"
    "ودورة الحياة دى بتوازى غالبًا دورة حياة تطوير المنتج فى المؤسسة."
)

Q32_EN = ("How can an author judge the quality of a journal before submitting a paper? "
          "Explain any FIVE criteria.")
Q32_AR = ("إزاى المؤلف يحكم على جودة المجلة قبل ما يبعتلها بحثه؟ اشرح أى خمسة معايير.")
ANS_32_EN = (
    "The author judges the journal on several criteria; any five of these:\n\n"
    "1. Scientific rigor: review the journal's recent publications and look at the purpose of the research, "
    "design and methodology, data analysis, results and discussion, with tables and figures clearly marked "
    "and references comprehensive and current.\n"
    "2. Editorial quality: misspellings, grammar and punctuation errors, or lack of clarity and cohesiveness "
    "point to weak editorial oversight; a title that is not descriptive or an abstract that has to be read "
    "twice is a warning sign.\n"
    "3. Peer review process: a reputable journal discloses the peer review criteria, how reviewers are "
    "selected, the type of review, the timeframes, and how conflicts of interest and confidentiality are "
    "handled.\n"
    "4. Ethics: the journal states its policy on plagiarism, conflicts of interest, review board approval, "
    "informed consent, confidentiality, fraud and data manipulation, and endorses guidelines such as ICMJE, "
    "COPE and WAME.\n"
    "5. Indexing status: a quality journal is indexed in major databases such as MEDLINE, Elsevier Scopus, "
    "EMBASE, Web of Science and CINAHL.\n\n"
    "Other criteria the lectures give: the editorial board members (established experts affiliated with known "
    "institutions), the journal's reputation and business model (publisher, sponsoring society, aim and scope), "
    "author rights and copyright policy, and the impact factor scores (JCR impact factor, Eigenfactor, CiteScore)."
)
ANS_32_AR = (
    "المؤلف بيحكم على المجلة بعدة معايير، وأى خمسة من دول:\n\n"
    "1. الصرامة العلمية: يراجع أبحاث المجلة فى السنين الأخيرة ويبص على هدف البحث وتصميمه ومنهجيته وتحليل "
    "البيانات والنتائج والمناقشة، والجداول والرسوم واضحة، والمراجع شاملة وحديثة.\n"
    "2. جودة التحرير: أخطاء الإملاء والنحو والترقيم، أو عدم الوضوح والترابط، علامة على ضعف الإشراف "
    "التحريرى؛ وكذلك عنوان مش وصفى أو ملخص محتاج قراءة أكتر من مرة.\n"
    "3. مراجعة الأقران: المجلة الجيدة بتعلن معايير المراجعة وإزاى بيتختار المراجعين ونوع المراجعة "
    "والمدد الزمنية وإدارة تعارض المصالح والسرية.\n"
    "4. الأخلاقيات: المجلة بتعلن سياستها فى الانتحال وتعارض المصالح وموافقة لجنة المراجعة والموافقة "
    "المستنيرة والسرية والغش والتلاعب فى البيانات، وبتتبنّى إرشادات زى ICMJE وCOPE وWAME.\n"
    "5. الفهرسة: المجلة الجيدة بتكون مفهرسة فى قواعد كبيرة زى MEDLINE وElsevier Scopus وEMBASE وWeb of "
    "Science وCINAHL.\n\n"
    "ومن المعايير التانية اللى فى المحاضرات: هيئة التحرير (خبراء معروفين تابعين لمؤسسات معروفة)، وسمعة "
    "المجلة ونموذج العمل (الناشر والجهة الراعية والهدف والنطاق)، وحقوق المؤلف والحقوق، ومعامل التأثير "
    "(JCR Impact Factor وEigenfactor وCiteScore)."
)

PAPER = {
    'id': 'tw-2027',
    'year': 2027,
    'tagAr': 'امتحان ٢٠٢٧',
    'tagEn': '2027 paper',
    'titleAr': 'امتحان ٢٠٢٧ — الكتابة التقنية',
    'titleEn': 'Technical Writing — First Term Exam 2026-2027',
    'metaAr': ('الورقة الأصلية: امتحان الفصل الأول (٢٠٢٦-٢٠٢٧) — الزمن: ساعتان — الفرقة الثانية — '
               'Technical Writing — جامعة كفر الشيخ الوطنية (Kafrelsheikh National University) — '
               'البرنامج المطبوع على الورقة: Artificial Intelligence / Computer Science Program — '
               'واضع الامتحان: Dr. Mohammed Attya — التاريخ المطبوع على الورقة: 27/12/2027 — '
               'الدرجات المطبوعة: س١ ٢٠ درجة، س٢ ٢٠ درجة، س٣ ٢٠ درجة'),
    'metaEn': ('Original paper: first term exam (2026-2027) — Time: 2 Hours — Second year — Technical '
               'Writing — Kafrelsheikh National University — program printed on the paper: Artificial '
               'Intelligence / Computer Science Program — examiner: Dr. Mohammed Attya — date printed on '
               'the paper: 27/12/2027 — marks printed: Q1 20, Q2 20, Q3 20'),
    'noteAr': ('ورقة مطبوعة من صفحتين — س١: ٢٠ سؤال اختيار من متعدد (٢٠ درجة) — س٢: دراسة حالة، جزء أ '
               'وجزء ب (٢٠ درجة) — س٣: سؤالان مقاليان (٢٠ درجة). اللى بيتصحح على الموقع أسئلة الاختيار '
               'بس، والباقى وراه زر «عرض الحل»، ومفيش لوحة متصدرين.'),
    'noteEn': ('Two printed pages — Q1: 20 multiple-choice questions (20 marks) — Q2: case study, parts A '
               'and B (20 marks) — Q3: two essay questions (20 marks). Only the multiple-choice questions '
               'are graded here; the rest sit behind «Show answer», and there is no leaderboard.'),
    'questions': [],
}


def build():
    items = []
    for q in MCQ:
        if len(q['opts_en']) != 4 or len(q['opts_ar']) != 4:
            raise SystemExit('q%d: expected four choices' % q['n'])
        if not 0 <= q['k'] < 4:
            raise SystemExit('q%d: bad correct index' % q['n'])
        items.append({
            'key': '%s/tw-2027/q%d' % (SUBJECT_ID, q['n']),
            'no': str(q['n']),
            'type': 'mcq',
            'marks': 1,
            'question': {'ar': q['ar'], 'en': q['en']},
            'choices': {'ar': q['opts_ar'], 'en': q['opts_en']},
            'correctIndex': q['k'],
            'explanation': {'ar': q['ex_ar'], 'en': q['ex_en']},
        })
    items.append({
        'key': '%s/tw-2027/q2a' % SUBJECT_ID,
        'no': '2 (Part A)',
        'type': 'essay',
        'question': {'ar': PART_A_AR, 'en': PART_A_EN},
        'modelAnswer': {'ar': ANS_A_AR, 'en': ANS_A_EN},
    })
    items.append({
        'key': '%s/tw-2027/q2b' % SUBJECT_ID,
        'no': '2 (Part B)',
        'type': 'essay',
        'question': {'ar': PART_B_AR, 'en': PART_B_EN},
        'modelAnswer': {'ar': ANS_B_AR, 'en': ANS_B_EN},
    })
    items.append({
        'key': '%s/tw-2027/q31' % SUBJECT_ID,
        'no': '3.1',
        'type': 'essay',
        'question': {'ar': Q31_AR, 'en': Q31_EN},
        'modelAnswer': {'ar': ANS_31_AR, 'en': ANS_31_EN},
    })
    items.append({
        'key': '%s/tw-2027/q32' % SUBJECT_ID,
        'no': '3.2',
        'type': 'essay',
        'question': {'ar': Q32_AR, 'en': Q32_EN},
        'modelAnswer': {'ar': ANS_32_AR, 'en': ANS_32_EN},
    })
    paper = dict(PAPER)
    paper['questions'] = items
    return paper


def patch(paper):
    src = open(CONTENT, encoding='utf-8').read()
    i = src.find('window.MZ_CONTENT = ')
    j = src.find(';\n', i)
    doc = json.loads(src[i + len('window.MZ_CONTENT = '):j].rstrip().rstrip(';'))
    sub = [s for s in doc['subjects'] if s['id'] == SUBJECT_ID][0]
    papers = [p for p in (sub.get('papers') or []) if p['id'] != paper['id']]
    papers.insert(0, paper)
    papers.sort(key=lambda p: -int(p['year']))
    sub['papers'] = papers
    out = src[:i] + 'window.MZ_CONTENT = ' + json.dumps(doc, ensure_ascii=False, separators=(',', ':')) + src[j:]
    open(CONTENT, 'w', encoding='utf-8').write(out)
    print('content.js written, technical-writing papers =', [p['id'] for p in papers])


if __name__ == '__main__':
    paper = build()
    json.dump(paper, open(os.path.join(HERE, '2027.json'), 'w', encoding='utf-8'),
              ensure_ascii=False, indent=1)
    print('2027: %d questions (%d mcq, %d written)' % (
        len(paper['questions']),
        sum(1 for q in paper['questions'] if q['type'] == 'mcq'),
        sum(1 for q in paper['questions'] if q['type'] != 'mcq')))
    patch(paper)
