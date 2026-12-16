#!/usr/bin/env python3
"""The Discrete Structure comprehensive exam: 50 MCQs written from Muse's seven
section summary PDFs (his Drive folder «ملخصات»).

Distribution: Sets 8, Relations 8, Transitive & MST 7, Trees & BST 8,
MST & Shortest Path 7, Induction & Time Complexity 6, Primes/GCD/phi/RSA 6.
Every answer is stated in the section PDF it comes from.
"""
import json
import os

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'comp.json')
Q = []


def q(sec, en, ar, cen, car, correct, een, ear):
    Q.append({'section': sec, 'question_en': en, 'question_ar': ar,
              'choices_en': cen, 'choices_ar': car, 'correct_index': correct,
              'explanation_en': een, 'explanation_ar': ear})


# ------------------------------------------------------------------- sets (8)
q(1, r"\(\mathbb{Z}^{+}\) is the set of:",
  r"\(\mathbb{Z}^{+}\) هي مجموعة:",
  [r"Positive integers \(\{1,2,3,\dots\}\)", r"Integers including zero",
   r"Negative integers", r"Rational numbers"],
  [r"الأعداد الصحيحة الموجبة \(\{1,2,3,\dots\}\)", r"الأعداد الصحيحة مع الصفر",
   r"الأعداد الصحيحة السالبة", r"الأعداد النسبية"],
  0,
  r"\(\mathbb{Z}^{+}=\{1,2,3,4,\dots\}\); zero is outside it.",
  r"\(\mathbb{Z}^{+}=\{1,2,3,4,\dots\}\)، والصفر خارجها.")

q(1, r"In \(\{x\mid P(x)\}\) the bar \(\mid\) reads:",
  r"في \(\{x\mid P(x)\}\) تُقرأ العلامة \(\mid\):",
  [r"such that", r"divided by", r"implies", r"belongs to"],
  [r"بحيث (such that)", r"مقسومًا على", r"يستلزم", r"ينتمي إلى"],
  0,
  r"The bar separates the element from its admission test, read «such that».",
  r"العلامة تفصل العنصر عن اختبار قبوله، وتُقرأ «بحيث».")

q(1, r"If \(|A|=|B|\), then:",
  r"إذا كانت \(|A|=|B|\) فإن:",
  [r"The sets are equivalent, not necessarily equal", r"The sets are equal",
   r"\(A\subseteq B\)", r"\(A\cap B=\emptyset\)"],
  [r"متكافئتان، وليس بالضرورة متساويتين", r"متساويتان",
   r"\(A\subseteq B\)", r"\(A\cap B=\emptyset\)"],
  0,
  r"Equivalence is the same cardinality; equality needs exactly the same elements, and equal sets are automatically equivalent.",
  r"التكافؤ هو تساوي العدد، أما التساوي فيحتاج نفس العناصر؛ والمتساويتان متكافئتان تلقائيًا.")

q(1, r"A set of \(4\) elements has how many subsets in total?",
  r"مجموعة من \(4\) عناصر لها كم مجموعة جزئية إجمالًا؟",
  [r"\(16\)", r"\(15\)", r"\(8\)", r"\(4\)"],
  [r"\(16\)", r"\(15\)", r"\(8\)", r"\(4\)"],
  0,
  r"Each element is in or out, so the count is \(2^{4}=16\) including the empty set and the set itself.",
  r"كل عنصر إما داخل أو خارج، فالعدد \(2^{4}=16\) شاملًا المجموعة الخالية والمجموعة نفسها.")

q(1, r"\(A\cup A\) equals:",
  r"\(A\cup A\) تساوي:",
  [r"\(A\)", r"\(U\)", r"\(\emptyset\)", r"\(A'\)"],
  [r"\(A\)", r"\(U\)", r"\(\emptyset\)", r"\(A'\)"],
  0,
  r"The idempotent identity: repeating a set in a union adds nothing.",
  r"قانون التكرار: تكرار المجموعة في الاتحاد لا يضيف شيئًا.")

q(1, r"\(\overline{(\bar{A})}\) equals:",
  r"\(\overline{(\bar{A})}\) تساوي:",
  [r"\(A\)", r"\(U\)", r"\(\emptyset\)", r"\(A'\)"],
  [r"\(A\)", r"\(U\)", r"\(\emptyset\)", r"\(A'\)"],
  0,
  r"The complement of the complement is the set itself.",
  r"متممة المتممة هي المجموعة نفسها.")

q(1, r"\(A\) is a proper subset of \(B\) when:",
  r"تكون \(A\) مجموعة جزئية فعلية من \(B\) عندما:",
  [r"\(A\subseteq B\) and \(A\ne B\)", r"\(A\subseteq B\) only", r"\(A=B\)",
   r"\(A\cap B=\emptyset\)"],
  [r"\(A\subseteq B\) و\(A\ne B\)", r"\(A\subseteq B\) فقط", r"\(A=B\)",
   r"\(A\cap B=\emptyset\)"],
  0,
  r"Proper subset adds «not equal» to the subset relation, which is why no set is a proper subset of itself.",
  r"الجزئية الفعلية تضيف «غير متساوية» إلى الاحتواء، ولهذا لا مجموعة فعلية من نفسها.")

q(1, r"With \(|A|=10\), \(|B|=8\) and \(|A\cap B|=3\), the counting law gives \(|A\cup B|\) equal to:",
  r"إذا كانت \(|A|=10\) و\(|B|=8\) و\(|A\cap B|=3\)، فقانون العدّ يعطي \(|A\cup B|\) تساوي:",
  [r"\(15\)", r"\(18\)", r"\(21\)", r"\(13\)"],
  [r"\(15\)", r"\(18\)", r"\(21\)", r"\(13\)"],
  0,
  r"\(|A\cup B|=|A|+|B|-|A\cap B|=10+8-3=15\): the shared part was counted twice.",
  r"\(|A\cup B|=|A|+|B|-|A\cap B|=10+8-3=15\): الجزء المشترك حُسب مرتين.")

# -------------------------------------------------------------- relations (8)
q(2, r"In a digraph, a self-loop at a node stands for:",
  r"في الـdigraph، الـself-loop عند عقدة تعني:",
  [r"The pair \((x,x)\)", r"The pair \((x,y)\) with \(x\ne y\)", r"An isolated element",
   r"A missing pair"],
  [r"الزوج \((x,x)\)", r"الزوج \((x,y)\) مع \(x\ne y\)", r"عنصر معزول",
   r"زوج غائب"],
  0,
  r"An arrow from a node to itself is the diagonal pair \((x,x)\).",
  r"سهم من العقدة إلى نفسها هو الزوج القطري \((x,x)\).")

q(2, r"The in-degree of an element equals:",
  r"الـin-degree لعنصر يساوي:",
  [r"The sum of its column", r"The sum of its row", r"Its number of loops",
   r"The number of elements"],
  [r"مجموع عموده", r"مجموع صفه", r"عدد الـloops له",
   r"عدد العناصر"],
  0,
  r"In-degree counts the arrows entering, which are the pairs where the element comes second: its column.",
  r"الـin-degree يعدّ الأسهم الداخلة، وهي الأزواج التي يكون فيها العنصر ثانيًا: عموده.")

q(2, r"For any relation, the total in-degree and the total out-degree:",
  r"لأي علاقة، مجموع الـin-degrees ومجموع الـout-degrees:",
  [r"Both equal \(|R|\)", r"Are unrelated", r"Sum to \(|A|^{2}\)", r"Are always zero"],
  [r"كلاهما يساوي \(|R|\)", r"غير مرتبطين", r"مجموعهما \(|A|^{2}\)", r"دائمًا صفر"],
  0,
  r"Each arrow is counted once at its start and once at its end, so both totals are the number of pairs.",
  r"كل سهم يُحسب مرة عند بدايته ومرة عند نهايته، فالمجموعان يساويان عدد الأزواج.")

q(2, r"A relation fails to be antisymmetric when:",
  r"تفشل العلاقة في أن تكون antisymmetric عندما:",
  [r"A pair and its reverse occur between two distinct elements",
   r"The diagonal is empty", r"One chain lacks its shortcut", r"One pair has no reverse"],
  [r"يوجد زوج ومعكوسه بين عنصرين مختلفين",
   r"القطر خالٍ", r"سلسلة بلا اختصار", r"زوج بلا معكوس"],
  0,
  r"Antisymmetry forbids exactly that, and a loop is its own reverse so the diagonal is safe.",
  r"الـantisymmetry تمنع ذلك بالضبط، والـloop معكوسة لنفسها فالقطر آمن.")

q(2, r"A diagonal pair \((x,x)\):",
  r"الزوج القطري \((x,x)\):",
  [r"Breaks neither symmetry nor antisymmetry", r"Breaks symmetry",
   r"Breaks antisymmetry", r"Breaks transitivity"],
  [r"لا يكسر الـsymmetry ولا الـantisymmetry", r"يكسر الـsymmetry",
   r"يكسر الـantisymmetry", r"يكسر الـtransitivity"],
  0,
  r"It is its own reverse, so it satisfies both conditions; transitivity is checked on chains.",
  r"هو معكوس نفسه، فيحقق الشرطين؛ والـtransitivity تُفحص على السلاسل.")

q(2, r"«not symmetric» means:",
  r"«not symmetric» تعني:",
  [r"Antisymmetric, or neither", r"Antisymmetric only", r"Reflexive", r"Irreflexive"],
  [r"antisymmetric، أو لا هذه ولا تلك", r"antisymmetric فقط", r"reflexive", r"irreflexive"],
  0,
  r"Symmetric and antisymmetric are not opposites: a relation can fail both at once.",
  r"الـsymmetric والـantisymmetric ليستا متعاكستين: قد تفشل العلاقة في الاثنتين معًا.")

q(2, r"An equivalence relation is:",
  r"علاقة التكافؤ هي:",
  [r"Reflexive, symmetric and transitive", r"Reflexive, antisymmetric and transitive",
   r"Antisymmetric and irreflexive", r"Symmetric and irreflexive"],
  [r"reflexive وsymmetric وtransitive", r"reflexive وantisymmetric وtransitive",
   r"antisymmetric وirreflexive", r"symmetric وirreflexive"],
  0,
  r"Equivalence joins the three; antisymmetric plus irreflexive is what the section calls asymmetric.",
  r"التكافؤ يجمع الثلاث؛ وantisymmetric مع irreflexive هو ما يسميه السكشن asymmetric.")

q(2, r"If a relation has no two-step chain at all, transitivity:",
  r"إذا لم توجد في العلاقة أي سلسلة من خطوتين، فإن الـtransitivity:",
  [r"Holds automatically", r"Fails", r"Depends on the diagonal", r"Cannot be decided"],
  [r"تتحقق تلقائيًا", r"تفشل", r"تعتمد على القطر", r"لا يمكن الحكم"],
  0,
  r"There is nothing to violate, so the conditional holds vacuously.",
  r"لا يوجد ما يخالف، فالشرطية تتحقق ضمنيًا.")

# -------------------------------------------------- transitive & MST (7)
q(3, r"The number of 1s in \(M_R\) equals:",
  r"عدد الواحدات في \(M_R\) يساوي:",
  [r"The number of pairs in \(R\)", r"The number of elements of \(A\)",
   r"The number of chains", r"The number of loops"],
  [r"عدد أزواج \(R\)", r"عدد عناصر \(A\)",
   r"عدد السلاسل", r"عدد الـloops"],
  0,
  r"It is the quick check against a dropped or duplicated pair.",
  r"هو الفحص السريع ضد زوج ساقط أو مكرر.")

q(3, r"In the transitivity condition, the middle element \(b\) is:",
  r"في شرط الـtransitivity، العنصر الأوسط \(b\) هو:",
  [r"The end of the first pair and the start of the second", r"The start of both pairs",
   r"The end of both pairs", r"Any element of \(A\)"],
  [r"نهاية الزوج الأول وبداية الثاني", r"بداية الزوجين",
   r"نهاية الزوجين", r"أي عنصر من \(A\)"],
  0,
  r"That is what makes it the link that the shortcut \((a,c)\) must close.",
  r"هذا ما يجعله حلقة الوصل التي يجب أن يُغلقها الاختصار \((a,c)\).")

q(3, r"A pair in \(M_R\) that comes from no chain:",
  r"زوج في \(M_R\) لا يأتي من أي سلسلة:",
  [r"Is harmless: the converse is not required", r"Makes the relation intransitive",
   r"Must be removed", r"Breaks antisymmetry"],
  [r"لا يضر: العكس غير مطلوب", r"يجعل العلاقة غير transitive",
   r"يجب حذفه", r"يكسر الـantisymmetry"],
  0,
  r"Transitivity only demands that chains have shortcuts, not that every pair come from a chain.",
  r"الـtransitivity تطلب فقط أن يكون للسلاسل اختصارات، لا أن يأتي كل زوج من سلسلة.")

q(3, r"When two edges have the same cost, the minimum spanning tree:",
  r"عندما تتساوى كلفة حافتين، فإن الشجرة الممتدة الصغرى:",
  [r"May differ between runs, but the minimum cost is unique", r"Does not exist",
   r"Takes both edges", r"Always takes the first one in the drawing"],
  [r"قد تختلف بين المحاولات، لكن أقل كلفة وحيدة", r"غير موجودة",
   r"تأخذ الحافتين", r"تأخذ الأولى في الرسم دائمًا"],
  0,
  r"Ties allow several trees with the same total, so the cost is unique and the edges may differ.",
  r"التساوي يسمح بأكثر من شجرة بنفس المجموع، فالكلفة وحيدة والحواف قد تختلف.")

q(3, r"A minimum spanning tree requires that the graph is:",
  r"الشجرة الممتدة الصغرى تشترط أن يكون الرسم:",
  [r"Connected", r"Complete", r"Directed", r"Free of ties"],
  [r"موصولًا", r"كاملًا", r"موجّهًا", r"خاليًا من التساوي"],
  0,
  r"A spanning tree reaches every vertex, which is impossible if the graph is not connected.",
  r"الشجرة الممتدة تصل لكل رأس، وهذا مستحيل إن لم يكن الرسم موصولًا.")

q(3, r"While Kruskal runs, the partial answer is:",
  r"أثناء تشغيل Kruskal يكون الحل الجزئي:",
  [r"A forest of separate parts merging together", r"One tree growing from a seed",
   r"A single path", r"A cycle"],
  [r"غابة أجزاء منفصلة تندمج معًا", r"شجرة واحدة تنمو من بذرة",
   r"مسار واحد", r"دورة"],
  0,
  r"Kruskal works on the whole graph and merges components; Prim is the one tree growing from a seed.",
  r"Kruskal يعمل على الرسم كله ويدمج المكوّنات؛ أما Prim فهو الشجرة الواحدة التي تنمو من بذرة.")

q(3, r"The vertex Prim starts from:",
  r"الرأس الذي يبدأ منه Prim:",
  [r"Is free and does not change the final minimum cost", r"Must be the smallest vertex",
   r"Must have the highest degree", r"Changes the minimum cost"],
  [r"حر، ولا يغيّر أقل كلفة نهائية", r"يجب أن يكون أصغر رأس",
   r"يجب أن يكون الأعلى درجة", r"يغيّر أقل كلفة"],
  0,
  r"The start is arbitrary; both algorithms end at the same minimum cost.",
  r"البداية اعتباطية، والطريقتان تنتهيان لنفس أقل كلفة.")

# ------------------------------------------------------------ trees & BST (8)
q(4, r"Which of these is a linear structure?",
  r"أي من هذه بنية خطية؟",
  [r"Queue", r"Tree", r"Graph", r"BST"],
  [r"Queue", r"Tree", r"Graph", r"BST"],
  0,
  r"Linear structures keep elements in one sequential level: array, list, stack, queue; trees and graphs are non-linear.",
  r"البنى الخطية في مستوى متسلسل واحد: array وlist وstack وqueue؛ أما الأشجار والرسوم فغير خطية.")

q(4, r"A leaf is a node:",
  r"الـleaf عقدة:",
  [r"With no children", r"With one child", r"With no parent", r"With two children"],
  [r"بلا أبناء", r"بابن واحد", r"بلا أب", r"بابنين"],
  0,
  r"The branch ends there, so its degree is 0 and its height is 0.",
  r"الفرع ينتهي عندها، فدرجتها 0 وارتفاعها 0.")

q(4, r"The depth of a node is:",
  r"عمق العقدة هو:",
  [r"The edges from the root down to it", r"The edges from it down to its deepest leaf",
   r"Its number of children", r"Its value"],
  [r"الحواف من الجذر إليها", r"الحواف منها إلى أعمق leaf",
   r"عدد أبنائها", r"قيمتها"],
  0,
  r"Depth is measured from the root downward; height is measured from the node downward.",
  r"العمق يُقاس من الجذر نزولًا، والارتفاع يُقاس من العقدة نزولًا.")

q(4, r"In the tree table, a dash in the Left column means:",
  r"في جدول الشجرة، الشرطة في عمود Left تعني:",
  [r"No left child on that side", r"The node has no children at all",
   r"The value is zero", r"The row is the root"],
  [r"لا يوجد ابن أيسر في هذا الجانب", r"العقدة بلا أبناء إطلاقًا",
   r"القيمة صفر", r"الصف هو الجذر"],
  0,
  r"The dash is complete information: it distinguishes a lone left child from a lone right one.",
  r"الشرطة معلومة كاملة: تفرّق بين ابن أيسر وحيد وابن أيمن وحيد.")

q(4, r"Every BST is a binary tree, and:",
  r"كل شجرة بحث ثنائية هي شجرة ثنائية، و:",
  [r"Not every binary tree is a BST", r"Every binary tree is a BST",
   r"A binary tree may have three children", r"A BST may have three children"],
  [r"ليس كل شجرة ثنائية شجرة بحث", r"كل شجرة ثنائية شجرة بحث",
   r"الشجرة الثنائية قد يكون لها ثلاثة أبناء", r"شجرة البحث قد يكون لها ثلاثة أبناء"],
  0,
  r"The BST adds the ordering rule on top of the two-children limit, so the classes tighten.",
  r"شجرة البحث تضيف قاعدة الترتيب فوق حد الابنين، فالأنواع تتضيق تدريجيًا.")

q(4, r"When inserting into a BST, a value equal to the node goes:",
  r"عند الإدخال في شجرة بحث، القيمة المساوية للعقدة تذهب:",
  [r"Left", r"Right", r"To the root", r"The insertion is refused"],
  [r"يسارًا", r"يمينًا", r"إلى الجذر", r"يُرفض الإدخال"],
  0,
  r"The rule is left \(\le\) parent \(<\) right, so equals go left.",
  r"القاعدة: اليسرى \(\le\) الأب \(<\) اليمنى، فالمتساوية تذهب يسارًا.")

q(4, r"In a BST search, the sequence of nodes recorded on the way to the target is:",
  r"في البحث داخل شجرة بحث، تسلسل العقد المسجلة في الطريق إلى الهدف هو:",
  [r"The path, and its edge length is the target's depth", r"The traversal order",
   r"The height of the tree", r"The degree of the target"],
  [r"المسار، وطول حوافه هو عمق الهدف", r"ترتيب المرور",
   r"ارتفاع الشجرة", r"درجة الهدف"],
  0,
  r"Reaching an empty spot instead means the value is not in the tree.",
  r"والوصول إلى موضع فارغ بدلًا من ذلك يعني أن القيمة غير موجودة.")

q(4, r"A node with one child:",
  r"العقدة ذات الابن الواحد:",
  [r"Still makes the tree binary, since the degree is 1", r"Makes it general",
   r"Makes it a BST", r"Breaks the tree rule"],
  [r"تبقي الشجرة ثنائية، لأن الدرجة 1", r"تجعلها عامة",
   r"تجعلها شجرة بحث", r"تكسر قاعدة الشجرة"],
  0,
  r"Binarity is decided by every node's degree, and 1 is within the limit; the side of the lone child matters for traversals.",
  r"الثنائية تُحدد بدرجة كل عقدة، و1 داخل الحد؛ وجانب الابن الوحيد يؤثر في المرور.")

# ------------------------------------------------- MST & shortest path (7)
q(5, r"The cost of a minimum spanning tree is:",
  r"كلفة الشجرة الممتدة الصغرى هي:",
  [r"The sum of the chosen edge weights", r"The number of vertices",
   r"The number of edges", r"The largest chosen weight"],
  [r"مجموع أوزان الحواف المختارة", r"عدد الرؤوس",
   r"عدد الحواف", r"أكبر وزن مختار"],
  0,
  r"Only the accepted edges are added, and there are \(n-1\) of them.",
  r"تُجمع الحواف المقبولة فقط، وعددها \(n-1\).")

q(5, r"The first thing to do before running an MST algorithm is:",
  r"أول ما يُفعل قبل تشغيل خوارزمية الشجرة الصغرى:",
  [r"Count the vertices, since it fixes how many edges to accept", r"Count the edges",
   r"Sort the vertices", r"Draw the graph again"],
  [r"عدّ الرؤوس، لأنه يحدد عدد الحواف المقبولة", r"عدّ الحواف",
   r"ترتيب الرؤوس", r"إعادة رسم الرسم"],
  0,
  r"The vertex count gives \(n-1\), which is the stopping rule for both algorithms.",
  r"عدد الرؤوس يعطي \(n-1\)، وهي قاعدة التوقف للطريقتين.")

q(5, r"In Dijkstra's table, a visited vertex:",
  r"في جدول Dijkstra، الرأس المزار:",
  [r"Is never revisited", r"Can be revisited if a cheaper route appears",
   r"Returns to the unvisited set", r"Is removed from the graph"],
  [r"لا يُزار مرة أخرى", r"يمكن زيارته ثانية إن ظهر طريق أرخص",
   r"يعود إلى مجموعة غير المزارة", r"يُحذف من الرسم"],
  0,
  r"Its distance is final, which is exactly why negative weights are not allowed.",
  r"مسافته نهائية، ولهذا بالضبط لا تُسمح الأوزان السالبة.")

q(5, r"After the distances are final, the path to the target is found by:",
  r"بعد أن تصبح المسافات نهائية، يُوجد المسار إلى الهدف بـ:",
  [r"Following the previous-vertex pointers back to the source, then reversing",
   r"Sorting the distances", r"Taking the largest distance first",
   r"Re-running the algorithm"],
  [r"تتبّع مؤشرات الرأس السابق رجوعًا إلى المصدر ثم عكسها",
   r"ترتيب المسافات", r"أخذ أكبر مسافة أولًا",
   r"إعادة تشغيل الخوارزمية"],
  0,
  r"Each vertex stores its previous vertex, so the pointers rebuild the route backwards.",
  r"كل رأس يخزن الرأس السابق، فالمؤشرات تعيد بناء الطريق بالعكس.")

q(5, r"A* first converts the graph into:",
  r"A* يحوّل الرسم أولًا إلى:",
  [r"A tree rooted at the start, where a vertex may repeat on different branches",
   r"A matrix of distances", r"A single path", r"A sorted edge list"],
  [r"شجرة جذرها البداية، وقد يتكرر الرأس في فروع مختلفة",
   r"مصفوفة مسافات", r"مسار واحد", r"قائمة حواف مرتبة"],
  0,
  r"Each root-to-target branch is a candidate path, and the branch with the smallest \(f\) expands next.",
  r"كل فرع من الجذر إلى الهدف مسار مرشح، والفرع الأصغر \(f\) يُوسَّع تاليًا.")

q(5, r"\(g(n)\) in A* is:",
  r"\(g(n)\) في A* هي:",
  [r"The exact edge cost paid from the root to \(n\) on this branch", r"An estimate of what remains",
   r"The number of expansions", r"The heuristic"],
  [r"الكلفة الفعلية المدفوعة من الجذر إلى \(n\) في هذا الفرع", r"تقدير لما تبقى",
   r"عدد التوسيعات", r"الـheuristic"],
  0,
  r"It is already paid and exact; \(h\) is the estimate of the remainder.",
  r"هي مدفوعة بالفعل ونهائية، أما \(h\) فهو تقدير الباقي.")

q(5, r"From coordinates, the heuristic \(h(n)\) is taken as:",
  r"من الإحداثيات، تُؤخذ الـheuristic \(h(n)\) كـ:",
  [r"The straight-line (Euclidean) distance to the target", r"The number of remaining edges",
   r"The weight of the last edge", r"The depth of the node"],
  [r"المسافة المستقيمة (الإقليدية) إلى الهدف", r"عدد الحواف الباقية",
   r"وزن الحافة الأخيرة", r"عمق العقدة"],
  0,
  r"That is the section's rule for a coordinate heuristic, with \(h(\text{target})=0\).",
  r"هذه قاعدة السكشن للـheuristic من الإحداثيات، مع \(h(\text{target})=0\).")

# ------------------------------------- induction & time complexity (6)
q(6, r"\(P(n)\) in an induction proof is:",
  r"\(P(n)\) في برهان الاستقراء هي:",
  [r"A family of statements, one for each \(n\)", r"One statement only",
   r"The conclusion of the proof", r"The hypothesis"],
  [r"عائلة عبارات، واحدة لكل \(n\)", r"عبارة واحدة فقط",
   r"نتيجة البرهان", r"الفرض"],
  0,
  r"\(P(1)\) is the first term only, \(P(k)\) the first \(k\) terms, and so on.",
  r"\(P(1)\) الحد الأول فقط، و\(P(k)\) أول \(k\) حدًا، وهكذا.")

q(6, r"The basis of an induction proof is:",
  r"أساس برهان الاستقراء هو:",
  [r"The smallest \(n\) the claim covers", r"Always \(n=0\)", r"Any convenient \(n\)",
   r"The largest \(n\)"],
  [r"أصغر \(n\) تشملها العبارة", r"دائمًا \(n=0\)", r"أي \(n\) مناسب",
   r"أكبر \(n\)"],
  0,
  r"The anchor must be the first case of the claim, computed on both sides separately.",
  r"المرساة يجب أن تكون أول حالة في العبارة، وتُحسب على الطرفين منفصلين.")

q(6, r"Written in full, the hypothesis \(P(k)\) works as:",
  r"الفرض \(P(k)\) مكتوبًا كاملًا يعمل كـ:",
  [r"A substitution rule in the step", r"A second basis", r"The conclusion",
   r"A counterexample"],
  [r"قاعدة تعويض في الخطوة", r"أساس ثانٍ", r"النتيجة",
   r"مثال مضاد"],
  0,
  r"The sum to \(k\) may be replaced by the formula at \(k\), which is how the step proceeds.",
  r"المجموع حتى \(k\) يُستبدل بصيغته عند \(k\)، وهكذا تمضي الخطوة.")

q(6, r"Which is slower for large \(n\)?",
  r"أيها أبطأ عند \(n\) الكبيرة؟",
  [r"\(n^{3}\)", r"\(n^{2}\log n\)", r"\(n\log n\)", r"\(\sqrt{n}\)"],
  [r"\(n^{3}\)", r"\(n^{2}\log n\)", r"\(n\log n\)", r"\(\sqrt{n}\)"],
  0,
  r"On the ladder \(n^{2}\log n\) comes before \(n^{3}\), so \(n^{3}\) is slower.",
  r"على السلّم تأتي \(n^{2}\log n\) قبل \(n^{3}\)، فـ\(n^{3}\) أبطأ.")

q(6, r"In \(f=O(g)\), the function \(g\) may be:",
  r"في \(f=O(g)\)، قد تكون الدالة \(g\):",
  [r"Of the same order as \(f\) or bigger", r"Of the same order only",
   r"Strictly bigger only", r"Strictly smaller only"],
  [r"من نفس رتبة \(f\) أو أكبر", r"من نفس الرتبة فقط",
   r"أكبر تمامًا فقط", r"أصغر تمامًا فقط"],
  0,
  r"\(O\) is the ceiling: same order or bigger, which is what the five-examples trick uses.",
  r"\(O\) هي السقف: نفس الرتبة أو أكبر، وهذا ما تستخدمه حيلة الأمثلة الخمسة.")

q(6, r"In \(f=o(g)\), the function \(g\) must be:",
  r"في \(f=o(g)\)، يجب أن تكون \(g\):",
  [r"Strictly bigger in growth", r"Of the same order", r"Strictly smaller",
   r"Equal to \(f\)"],
  [r"أكبر تمامًا في النمو", r"من نفس الرتبة", r"أصغر تمامًا",
   r"مساوية لـ\(f\)"],
  0,
  r"little-o is the ceiling that does not touch: strictly bigger only.",
  r"little-o هي السقف الذي لا يلامس: أكبر تمامًا فقط.")

# --------------------------------------------- primes, gcd, phi, RSA (6)
q(7, r"Every integer greater than 1 is:",
  r"كل عدد صحيح أكبر من 1 هو:",
  [r"Prime or a product of primes", r"Prime", r"Composite", r"A prime power"],
  [r"أولي أو حاصل ضرب أعداد أولية", r"أولي", r"مركّب", r"قوة عدد أولي"],
  0,
  r"That is why factorization writes the number with prime factors only, ascending.",
  r"لهذا يكتب التحليل العدد بعوامله الأولية فقط تصاعديًا.")

q(7, r"In a prime factorization, the exponent of a prime is:",
  r"في التحليل إلى عوامل أولية، أس العدد الأولي هو:",
  [r"The number of copies of that prime", r"The prime itself", r"The number of divisors",
   r"Always 1"],
  [r"عدد مرات تكرار ذلك العدد الأولي", r"العدد الأولي نفسه", r"عدد القواسم",
   r"دائمًا 1"],
  0,
  r"Repeats are collected into exponents, and a composite factor must be split further.",
  r"التكرارات تُجمع في أسس، والعامل المركّب يجب تحليله أكثر.")

q(7, r"Two numbers are coprime when:",
  r"العددان أوليان نسبيًا عندما:",
  [r"Their GCD is 1", r"Both are prime", r"One divides the other", r"Their GCD is 0"],
  [r"الـGCD بينهما 1", r"كلاهما أولي", r"أحدهما يقسم الآخر", r"الـGCD بينهما 0"],
  0,
  r"Coprime means no shared prime; neither number need be prime itself.",
  r"الأولية النسبية تعني لا عدد أولي مشترك، ولا يشترط أن يكون أي منهما أوليًا.")

q(7, r"To decide whether \(n\) is prime, it is enough to test divisors up to:",
  r"للحكم على \(n\) بأنه أولي يكفي فحص القواسم حتى:",
  [r"\(\sqrt{n}\)", r"\(n-1\)", r"\(n/2\)", r"\(n\)"],
  [r"\(\sqrt{n}\)", r"\(n-1\)", r"\(n/2\)", r"\(n\)"],
  0,
  r"Divisors come in pairs meeting at \(\sqrt{n}\), so the verdict is the same with far less work.",
  r"القواسم تأتي أزواجًا تلتقي عند \(\sqrt{n}\)، فالحكم نفسه بعمل أقل بكثير.")

q(7, r"The problem with symmetric encryption is that:",
  r"مشكلة التشفير المتماثل أنه:",
  [r"The shared key must be sent, so it can be intercepted",
   r"It needs two different keys", r"It cannot be decrypted", r"It needs no key"],
  [r"المفتاح المشترك يجب إرساله، فقد يُعترض",
   r"يحتاج مفتاحين مختلفين", r"لا يمكن فك تشفيره", r"لا يحتاج مفتاحًا"],
  0,
  r"One key serves both directions, so sending it exposes the secret; asymmetric keys avoid that.",
  r"مفتاح واحد يخدم الاتجاهين، فإرساله يكشف السر، والمفاتيح غير المتماثلة تتجنب ذلك.")

q(7, r"RSA encryption of plaintext \(P\) is:",
  r"تشفير RSA للنص \(P\) هو:",
  [r"\(C=P^{e}\bmod n\)", r"\(C=P^{d}\bmod n\)", r"\(C=P\cdot e\bmod n\)", r"\(C=P+\phi(n)\)"],
  [r"\(C=P^{e}\bmod n\)", r"\(C=P^{d}\bmod n\)", r"\(C=P\cdot e\bmod n\)", r"\(C=P+\phi(n)\)"],
  0,
  r"Encryption uses the public exponent and decryption \(P=C^{d}\bmod n\) uses the private one.",
  r"التشفير يستخدم الأس العام، وفك التشفير \(P=C^{d}\bmod n\) يستخدم الأس الخاص.")


def main():
    assert len(Q) == 50, len(Q)
    per = {}
    for i, item in enumerate(Q, 1):
        per[item['section']] = per.get(item['section'], 0) + 1
        for k in ('choices_en', 'choices_ar'):
            assert len(item[k]) == 4, (i, k)
        assert 0 <= item['correct_index'] < 4, i
        assert item['question_en'] and item['question_ar'], i
        assert item['explanation_en'] and item['explanation_ar'], i
    out = []
    for i, item in enumerate(Q, 1):
        row = dict(item)
        row['id'] = 'q%d' % i
        row['type'] = 'mcq'
        row['answer_mode'] = 'mcq'
        row['marks'] = 1
        out.append(row)
    json.dump(out, open(OUT, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    print('wrote', OUT, len(out), 'questions; per section', per)


if __name__ == '__main__':
    main()
