#!/usr/bin/env python3
"""Seven quizzes of ten MCQs each, written from Muse's seven section summary PDFs.

Source of truth: assets/summaries/ds-lN-{ar,en}.pdf (his Drive folder «ملخصات»).
Every question and its correct answer is stated in its own section's PDF; the
explanation says which rule it rests on. Nothing here comes from the old JSON
chapters, which are no longer the source.
"""
import json
import os

OUT = os.path.dirname(os.path.abspath(__file__))
SEC = {}


def q(sec, en, ar, cen, car, correct, een, ear):
    SEC.setdefault(sec, []).append({
        'question_en': en, 'question_ar': ar,
        'choices_en': cen, 'choices_ar': car,
        'correct_index': correct,
        'explanation_en': een, 'explanation_ar': ear,
    })


# ------------------------------------------------------------------ section 1
q(1, r"If \(A=\{1,2,3\}\) and \(B=\{3,1,2\}\), then:",
  r"إذا كانت \(A=\{1,2,3\}\) و\(B=\{3,1,2\}\) فإن:",
  [r"\(A=B\)", r"\(A\subset B\)", r"\(A\ne B\)", r"they are equivalent but not equal"],
  [r"\(A=B\)", r"\(A\subset B\)", r"\(A\ne B\)", r"متكافئتان لكن غير متساويتين"],
  0,
  r"Order does not change a set, so the two lists are the same set.",
  r"الترتيب لا يغيّر المجموعة، فالسردان نفس المجموعة.")

q(1, r"What is \(\left|\{\emptyset,\{\emptyset\}\}\right|\)?",
  r"ما قيمة \(\left|\{\emptyset,\{\emptyset\}\}\right|\)؟",
  [r"\(0\)", r"\(1\)", r"\(2\)", r"\(3\)"],
  [r"\(0\)", r"\(1\)", r"\(2\)", r"\(3\)"],
  2,
  r"It holds two different elements: the empty set and the set containing it.",
  r"فيها عنصران مختلفان: المجموعة الخالية والمجموعة التي تحتويها.")

q(1, r"Which form writes a set by the shared property of its elements?",
  r"أي صورة تكتب المجموعة بخاصية مشتركة لعناصرها؟",
  [r"Roster notation \(A=\{a_1,\dots,a_n\}\)", r"Set-builder notation \(A=\{x\mid P(x)\}\)",
   r"Interval notation \([a,b]\)", r"The power set \(P(A)\)"],
  [r"سرد العناصر \(A=\{a_1,\dots,a_n\}\)", r"وصف الخاصية \(A=\{x\mid P(x)\}\)",
   r"ترميز الفترات \([a,b]\)", r"مجموعة القوى \(P(A)\)"],
  1,
  r"Set-builder notation gives the admission test the elements must pass.",
  r"وصف الخاصية يعطي اختبار القبول الذي يجتازه العنصر.")

q(1, r"Which statement is always true?",
  r"أي عبارة صحيحة دائمًا؟",
  [r"\(\emptyset\subseteq A\)", r"\(\{\emptyset\}\subseteq A\)", r"\(A\subset A\)", r"\(\emptyset\in A\)"],
  [r"\(\emptyset\subseteq A\)", r"\(\{\emptyset\}\subseteq A\)", r"\(A\subset A\)", r"\(\emptyset\in A\)"],
  0,
  r"The empty set has no element that could offend, so it is a subset of every set; \(\{\emptyset\}\subseteq A\) needs \(\emptyset\in A\), and no set is a proper subset of itself.",
  r"المجموعة الخالية ليس فيها عنصر يخالف، فهي جزئية من أي مجموعة؛ أما \(\{\emptyset\}\subseteq A\) فتحتاج \(\emptyset\in A\)، ولا مجموعة جزئية فعلية من نفسها.")

q(1, r"Zero belongs to:",
  r"الصفر ينتمي إلى:",
  [r"\(\mathbb{N}\), \(\mathbb{Z}\) and \(\mathbb{Q}\)", r"\(\mathbb{Z}^{+}\) only",
   r"\(\mathbb{Z}^{-}\) only", r"none of them"],
  [r"\(\mathbb{N}\) و\(\mathbb{Z}\) و\(\mathbb{Q}\)", r"\(\mathbb{Z}^{+}\) فقط",
   r"\(\mathbb{Z}^{-}\) فقط", r"لا شيء منها"],
  0,
  r"Zero is neither positive nor negative: it is outside \(\mathbb{Z}^{+}\) and \(\mathbb{Z}^{-}\) but inside \(\mathbb{N}\), \(\mathbb{Z}\) and \(\mathbb{Q}\).",
  r"الصفر ليس موجبًا ولا سالبًا: خارج \(\mathbb{Z}^{+}\) و\(\mathbb{Z}^{-}\) وداخل \(\mathbb{N}\) و\(\mathbb{Z}\) و\(\mathbb{Q}\).")

q(1, r"A set has \(5\) elements. How many proper subsets does it have?",
  r"مجموعة عدد عناصرها \(5\). كم عدد مجموعاتها الجزئية الفعلية؟",
  [r"\(30\)", r"\(31\)", r"\(32\)", r"\(25\)"],
  [r"\(30\)", r"\(31\)", r"\(32\)", r"\(25\)"],
  1,
  r"Subsets are \(2^{5}=32\) and the proper subsets exclude the set itself: \(32-1=31\).",
  r"المجموعات الجزئية \(2^{5}=32\)، والفعلية تستبعد المجموعة نفسها: \(32-1=31\).")

q(1, r"Which identity is correct?",
  r"أي متطابقة صحيحة؟",
  [r"\(A-B=A-(A\cap B)\)", r"\(A-B=B-A\)", r"\(A-B=A\cup B\)", r"\(A-B=A\cap B\)"],
  [r"\(A-B=A-(A\cap B)\)", r"\(A-B=B-A\)", r"\(A-B=A\cup B\)", r"\(A-B=A\cap B\)"],
  0,
  r"Difference is directional, and removing the shared part gives the same set: \(A-B=A-(A\cap B)\).",
  r"الفرق اتجاهي، وإزالة الجزء المشترك تعطي نفس المجموعة: \(A-B=A-(A\cap B)\).")

q(1, r"If \(A\) and \(B\) are disjoint, then \(|A\cup B|\) equals:",
  r"إذا كانت \(A\) و\(B\) منفصلتين (disjoint) فإن \(|A\cup B|\) تساوي:",
  [r"\(|A|+|B|\)", r"\(|A|+|B|-|A\cap B|\) only", r"\(|A|\cdot|B|\)", r"\(|A|\)"],
  [r"\(|A|+|B|\)", r"\(|A|+|B|-|A\cap B|\) فقط", r"\(|A|\cdot|B|\)", r"\(|A|\)"],
  0,
  r"Disjoint means \(|A\cap B|=0\), so the counting law collapses to a plain sum — a special case, not the general law.",
  r"الانفصال يعني \(|A\cap B|=0\)، فيصير قانون العدّ جمعًا مباشرًا — حالة خاصة لا القانون العام.")

q(1, r"Which is true about the complement \(\bar{A}\)?",
  r"أي عبارة صحيحة عن المتممة \(\bar{A}\)؟",
  [r"It is \(U-A\) and changes when \(U\) changes", r"It is always \(A\)",
   r"It does not depend on \(U\)", r"It is \(A\cap U\)"],
  [r"هي \(U-A\) وتتغير بتغيّر \(U\)", r"هي \(A\) دائمًا",
   r"لا تعتمد على \(U\)", r"هي \(A\cap U\)"],
  0,
  r"The complement is everything outside the set but inside the universal set, so a different \(U\) gives a different complement.",
  r"المتممة كل ما هو خارج المجموعة وداخل \(U\)، فإذا تغيرت \(U\) تغيرت المتممة.")

q(1, r"In a combined expression, what is computed first?",
  r"في تعبير مركّب، ما الذي يُحسب أولًا؟",
  [r"Complements and parentheses", r"Unions from left to right",
   r"Differences first, always", r"Whatever is on the right"],
  [r"المتممات والأقواس", r"الاتحادات من اليسار لليمين",
   r"الفروق أولًا دائمًا", r"ما على اليمين"],
  0,
  r"Work from the inside out: complements and parentheses first, then step by step.",
  r"نعمل من الداخل للخارج: المتممات والأقواس أولًا، ثم خطوة بخطوة.")

# ------------------------------------------------------------------ section 2
q(2, r"A relation from \(A\) to \(B\) is:",
  r"العلاقة من \(A\) إلى \(B\) هي:",
  [r"A subset of \(A\times B\)", r"A subset of \(A\)", r"A function from \(B\) to \(A\)",
   r"A subset of \(B\times B\)"],
  [r"مجموعة جزئية من \(A\times B\)", r"مجموعة جزئية من \(A\)", r"دالة من \(B\) إلى \(A\)",
   r"مجموعة جزئية من \(B\times B\)"],
  0,
  r"It is a set of ordered pairs \((a,b)\) with \(a\in A\) and \(b\in B\).",
  r"هي مجموعة أزواج مرتبة \((a,b)\) حيث \(a\in A\) و\(b\in B\).")

q(2, r"The out-degree of an element equals:",
  r"الـout-degree لعنصر يساوي:",
  [r"The sum of its row", r"The sum of its column", r"The number of loops only",
   r"The number of elements in \(A\)"],
  [r"مجموع صفه", r"مجموع عموده", r"عدد الـloops فقط",
   r"عدد عناصر \(A\)"],
  0,
  r"Out-degree counts the arrows leaving, which are the pairs where the element comes first: its row.",
  r"الـout-degree يعدّ الأسهم الخارجة، وهي الأزواج التي يكون فيها العنصر أولًا: صفه.")

q(2, r"A relation fails to be reflexive when:",
  r"تفشل العلاقة في أن تكون reflexive عندما:",
  [r"One diagonal pair is missing", r"One reversed pair is missing",
   r"One chain is missing its shortcut", r"One off-diagonal cell is 1"],
  [r"يغيب زوج واحد على القطر", r"يغيب زوج معكوس واحد",
   r"سلسلة واحدة بلا اختصار", r"خانة واحدة خارج القطر تساوي 1"],
  0,
  r"Reflexive needs \((x,x)\in R\) for every \(x\), so a single missing diagonal pair destroys it.",
  r"الـreflexive تحتاج \((x,x)\in R\) لكل \(x\)، فغياب زوج واحد على القطر يكسرها.")

q(2, r"Some diagonal pairs are present and some are absent. The relation is:",
  r"بعض أزواج القطر موجود وبعضها غائب. فالعلاقة:",
  [r"Neither reflexive nor irreflexive", r"Reflexive", r"Irreflexive",
   r"Both reflexive and irreflexive"],
  [r"لا reflexive ولا irreflexive", r"reflexive", r"irreflexive",
   r"reflexive وirreflexive معًا"],
  0,
  r"The diagonal alone settles it: all present is reflexive, none is irreflexive, a mix is neither.",
  r"القطر وحده يحسم الأمر: كله موجود يعني reflexive، ولا شيء يعني irreflexive، والمزيج لا هذه ولا تلك.")

q(2, r"Antisymmetric means:",
  r"الـantisymmetric تعني:",
  [r"For \(a\ne b\), \((a,b)\in R\Rightarrow(b,a)\notin R\)", r"Every pair has its reverse",
   r"\((a,a)\in R\) for every \(a\)", r"Every chain is closed"],
  [r"من أجل \(a\ne b\): \((a,b)\in R\Rightarrow(b,a)\notin R\)", r"كل زوج له معكوس",
   r"\((a,a)\in R\) لكل \(a\)", r"كل سلسلة مغلقة"],
  0,
  r"Only a reversed pair of distinct elements is forbidden, so loops are allowed.",
  r"الممنوع هو الزوج المعكوس لعنصرين مختلفين فقط، فالـloops مسموحة.")

q(2, r"Transitivity fails when:",
  r"تفشل الـtransitivity عندما:",
  [r"A chain exists and its shortcut is missing", r"The diagonal is empty",
   r"A pair has no reverse", r"The matrix is not symmetric"],
  [r"توجد سلسلة ويغيب اختصارها", r"القطر خالٍ",
   r"زوج بلا معكوس", r"المصفوفة غير متماثلة"],
  0,
  r"\((a,b)\) and \((b,c)\) require \((a,c)\); one missing shortcut is enough to fail.",
  r"\((a,b)\) و\((b,c)\) تفرضان \((a,c)\)؛ وغياب اختصار واحد يكفي للفشل.")

q(2, r"On \(A=\{a,b,c\}\), \(R=\{(a,b)\}\). Is \(R\) transitive?",
  r"على \(A=\{a,b,c\}\)، \(R=\{(a,b)\}\). هل \(R\) transitive؟",
  [r"Yes: there is no two-step chain, so it holds vacuously",
   r"No: \((b,a)\) is missing", r"No: \((a,a)\) is missing",
   r"Yes, because it is symmetric"],
  [r"نعم: لا توجد سلسلة من خطوتين، فتحقق ضمنيًا",
   r"لا: \((b,a)\) غائبة", r"لا: \((a,a)\) غائبة",
   r"نعم، لأنها symmetric"],
  0,
  r"If the situation never arises the property holds automatically — vacuous truth.",
  r"إذا لم تحدث الحالة أصلًا تتحقق الخاصية تلقائيًا — تحقق ضمني.")

q(2, r"How is transitivity tested with the matrix \(M_R\)?",
  r"كيف تُختبر الـtransitivity بمصفوفة \(M_R\)؟",
  [r"The positive positions of \(M_R^{2}\) must all be 1s in \(M_R\)",
   r"\(M_R\) must equal \(M_R^{2}\) exactly", r"The diagonal must be all 1s",
   r"\(M_R\) must be symmetric"],
  [r"مواضع القيم الموجبة في \(M_R^{2}\) يجب أن تكون 1 في \(M_R\)",
   r"يجب أن تتساوى \(M_R\) و\(M_R^{2}\) بالضبط", r"القطر يجب أن يكون كله 1",
   r"\(M_R\) يجب أن تكون متماثلة"],
  0,
  r"Square entries count intermediaries and can exceed 1, so compare positions, not numeric equality.",
  r"خانات المربع تعدّ الوسطاء وقد تتجاوز 1، فنقارن المواضع لا التساوي العددي.")

q(2, r"The empty relation \(R=\varnothing\) on a non-empty set is:",
  r"العلاقة الخالية \(R=\varnothing\) على مجموعة غير خالية:",
  [r"Irreflexive, and symmetric, antisymmetric and transitive vacuously",
   r"Reflexive and symmetric", r"Not symmetric and not antisymmetric",
   r"An equivalence relation"],
  [r"irreflexive، وsymmetric وantisymmetric وtransitive تحققًا ضمنيًا",
   r"reflexive وsymmetric", r"غير symmetric وغير antisymmetric",
   r"علاقة تكافؤ"],
  0,
  r"No pairs means no loops and nothing to violate, so the three conditional properties hold automatically.",
  r"لا أزواج يعني لا loops ولا ما يخالف، فالخصائص الشرطية الثلاث تتحقق تلقائيًا.")

q(2, r"The full relation \(R=A\times A\) on a set of \(4\) elements has:",
  r"العلاقة الكاملة \(R=A\times A\) على مجموعة من \(4\) عناصر فيها:",
  [r"\(16\) pairs, and it is an equivalence relation", r"\(4\) pairs, and it is irreflexive",
   r"\(16\) pairs, and it is not symmetric", r"\(8\) pairs, and it is antisymmetric"],
  [r"\(16\) زوجًا، وهي علاقة تكافؤ", r"\(4\) أزواج، وهي irreflexive",
   r"\(16\) زوجًا، وهي غير symmetric", r"\(8\) أزواج، وهي antisymmetric"],
  0,
  r"Every element relates to every element including itself: \(|A|^{2}=16\) pairs, reflexive, symmetric and transitive.",
  r"كل عنصر مرتبط بكل عنصر بما فيه نفسه: \(|A|^{2}=16\) زوجًا، وهي reflexive وsymmetric وtransitive.")

# ------------------------------------------------------------------ section 3
q(3, r"A relation \(R\) is transitive when:",
  r"العلاقة \(R\) تكون transitive عندما:",
  [r"\((a,b)\in R\) and \((b,c)\in R\) force \((a,c)\in R\)",
   r"Every pair has its reverse", r"Every element is related to itself",
   r"No two elements are related"],
  [r"\((a,b)\in R\) و\((b,c)\in R\) تفرضان \((a,c)\in R\)",
   r"كل زوج له معكوس", r"كل عنصر مرتبط بنفسه",
   r"لا عنصرين مرتبطين"],
  0,
  r"Every two-step chain must have its direct shortcut.",
  r"كل سلسلة من خطوتين يجب أن يكون لها اختصار مباشر.")

q(3, r"In the matrix \(M_R\), the row is:",
  r"في المصفوفة \(M_R\)، الصف هو:",
  [r"The first element of the pair", r"The second element of the pair",
   r"The number of pairs", r"Always the diagonal"],
  [r"العنصر الأول في الزوج", r"العنصر الثاني في الزوج",
   r"عدد الأزواج", r"القطر دائمًا"],
  0,
  r"Rows are the starts and columns the destinations, with one fixed element order.",
  r"الصفوف هي البدايات والأعمدة هي النهايات، بترتيب واحد ثابت للعناصر.")

q(3, r"A positive entry \((i,j)\) in \(M_R^{2}\) means:",
  r"خانة موجبة \((i,j)\) في \(M_R^{2}\) تعني:",
  [r"Some intermediary \(k\) gives the chain \(i\to k\to j\)", r"The pair \((i,j)\) is absent",
   r"\(i\) and \(j\) are equal", r"The relation is not transitive"],
  [r"يوجد وسيط \(k\) يعطي السلسلة \(i\to k\to j\)", r"الزوج \((i,j)\) غائب",
   r"\(i\) و\(j\) متساويان", r"العلاقة غير transitive"],
  0,
  r"The entry counts intermediaries, and their existence is what requires the shortcut.",
  r"الخانة تعدّ الوسطاء، ووجودهم هو ما يفرض الاختصار.")

q(3, r"Why is checking two steps enough for transitivity?",
  r"لماذا يكفي فحص خطوتين للـtransitivity؟",
  [r"Longer chains shrink: each two steps are replaced by their shortcut",
   r"Because every relation has at most two steps", r"Because the matrix is square",
   r"Because chains longer than two never occur"],
  [r"السلاسل الأطول تتقلص: كل خطوتين تُستبدلان باختصارهما",
   r"لأن كل علاقة فيها خطوتان فقط", r"لأن المصفوفة مربعة",
   r"لأن السلاسل الأطول من خطوتين لا تحدث"],
  0,
  r"Replacing pairs of steps by their shortcuts reduces any chain until one pair remains.",
  r"استبدال كل خطوتين باختصارهما يقلّص أي سلسلة حتى يبقى زوج واحد.")

q(3, r"The section writes the test as \(M_R=M_R^{2}\). Why is that wrong?",
  r"السكشن يكتب الاختبار \(M_R=M_R^{2}\). لماذا هذا خطأ؟",
  [r"Square entries can exceed 1, so positions are compared instead",
   r"Because squaring a matrix is impossible", r"Because \(M_R\) is not square",
   r"Because transitivity needs three steps"],
  [r"خانات المربع قد تتجاوز 1، فتُقارن المواضع بدلًا من القيم",
   r"لأن تربيع المصفوفة مستحيل", r"لأن \(M_R\) ليست مربعة",
   r"لأن الـtransitivity تحتاج ثلاث خطوات"],
  0,
  r"An entry counts intermediaries, so the criterion is containment of positive positions.",
  r"الخانة تعدّ الوسطاء، فالمعيار هو احتواء المواضع الموجبة.")

q(3, r"A minimum spanning tree of a connected weighted graph has:",
  r"الشجرة الممتدة الصغرى لرسم موصول وموزون لها:",
  [r"\(V-1\) edges, no cycle, smallest total cost", r"\(V\) edges and one cycle",
   r"\(V-1\) edges but not necessarily connected", r"All the edges of the graph"],
  [r"\(V-1\) حافة، بلا دورة، وبأقل كلفة كلية", r"\(V\) حافة ودورة واحدة",
   r"\(V-1\) حافة لكن غير موصولة بالضرورة", r"كل حواف الرسم"],
  0,
  r"All vertices connected, no cycles, exactly \(V-1\) edges and the minimum total cost.",
  r"كل الرؤوس موصولة، بلا دورات، وبالضبط \(V-1\) حافة وبأقل كلفة كلية.")

q(3, r"Why is an edge that closes a cycle rejected?",
  r"لماذا تُرفض الحافة التي تُغلق دورة؟",
  [r"Its endpoints are already connected, so it adds nothing new",
   r"It is always the heaviest edge", r"It would disconnect the graph",
   r"Because it joins two new components"],
  [r"طرفاها موصولان بالفعل، فلا تضيف جديدًا",
   r"لأنها دائمًا الأثقل", r"لأنها تفصل الرسم",
   r"لأنها تضم مكوّنين جديدين"],
  0,
  r"Endpoints already connected means the edge only adds cost, so dropping it keeps connectivity.",
  r"طرفان موصولان يعني أن الحافة تزيد الكلفة فقط، وحذفها يحفظ الوصل.")

q(3, r"Kruskal's algorithm scans the edges:",
  r"خوارزمية Kruskal تفحص الحواف:",
  [r"Ascending by cost, accepting those joining two different components",
   r"Descending by cost, accepting the heaviest first", r"In the order they appear in the drawing",
   r"Only the edges touching the start vertex"],
  [r"تصاعديًا بالكلفة، وتقبل ما يصل مكوّنين مختلفين",
   r"تنازليًا بالكلفة، وتقبل الأثقل أولًا", r"بترتيب ظهورها في الرسم",
   r"الحواف الملامسة لرأس البداية فقط"],
  0,
  r"Cheapest first; an edge is accepted when its endpoints lie in two separate parts.",
  r"الأرخص أولًا؛ وتُقبل الحافة عندما يكون طرفاها في جزءين منفصلين.")

q(3, r"Prim's algorithm grows the tree by:",
  r"خوارزمية Prim تنمّي الشجرة بـ:",
  [r"Taking the cheapest edge from a visited vertex to an unvisited one",
   r"Taking the heaviest boundary edge", r"Sorting all edges once",
   r"Starting from every vertex at once"],
  [r"أخذ أرخص حافة من رأس مزار إلى رأس غير مزار",
   r"أخذ أثقل حافة على الحدود", r"ترتيب كل الحواف مرة واحدة",
   r"البدء من كل الرؤوس معًا"],
  0,
  r"Only the boundary between the tree and the rest is considered, cheapest first.",
  r"يُفحص الحد الفاصل بين الشجرة والباقي فقط، والأرخص أولًا.")

q(3, r"Which edge is never in a minimum spanning tree?",
  r"أي حافة لا تكون في الشجرة الممتدة الصغرى أبدًا؟",
  [r"The most expensive edge on a cycle", r"The cheapest edge in the graph",
   r"Any edge of degree 1", r"The edge touching the root"],
  [r"أغلى حافة على دورة", r"أرخص حافة في الرسم",
   r"أي حافة عند رأس درجته 1", r"الحافة الملامسة للجذر"],
  0,
  r"Dropping the dearest edge of a cycle keeps the graph connected and lowers the cost.",
  r"حذف أغلى حافة في دورة يبقي الرسم موصولًا ويقلل الكلفة.")

# ------------------------------------------------------------------ section 4
q(4, r"A tree is:",
  r"الشجرة هي:",
  [r"A non-linear structure from one root, with no cycles and one parent per node",
   r"A linear structure of one level", r"A graph that may contain cycles",
   r"A structure where a node may have two parents"],
  [r"بنية غير خطية من جذر واحد، بلا دورات، ولكل عقدة أب واحد",
   r"بنية خطية من مستوى واحد", r"رسم قد يحتوي دورات",
   r"بنية قد يكون للعقدة فيها أبوان"],
  0,
  r"It branches downward from a single root, and every node except the root has exactly one parent.",
  r"تتفرع من جذر واحد، وكل عقدة غير الجذر لها أب واحد بالضبط.")

q(4, r"Siblings are nodes that:",
  r"الـsiblings عقد:",
  [r"Share the same parent", r"Are on the same level only", r"Have the same value",
   r"Have the same degree"],
  [r"تشترك في نفس الأب", r"في نفس المستوى فقط", r"لها نفس القيمة",
   r"لها نفس الدرجة"],
  0,
  r"The same parent is required; the same level alone is not enough.",
  r"يجب اشتراك الأب؛ المستوى نفسه وحده لا يكفي.")

q(4, r"Height and depth are measured in:",
  r"الـheight والـdepth يُقاسان بـ:",
  [r"Edges, so a leaf has height 0 and the root has depth 0", r"Nodes, so a leaf has height 1",
   r"Levels starting at 1", r"Degrees"],
  [r"الحواف، فالـleaf ارتفاعها 0 والجذر عمقه 0", r"العقد، فالـleaf ارتفاعها 1",
   r"المستويات بدءًا من 1", r"الدرجات"],
  0,
  r"Both are counted in edges: height runs from a node down to its deepest leaf, depth from the root down to the node.",
  r"كلاهما بالحواف: الارتفاع من العقدة إلى أعمق leaf، والعمق من الجذر إلى العقدة.")

q(4, r"The degree of a node is:",
  r"درجة العقدة هي:",
  [r"Its number of direct children", r"Its depth plus its height",
   r"The number of nodes below it", r"Its value"],
  [r"عدد أبنائها المباشرين", r"عمقها زائد ارتفاعها",
   r"عدد العقد تحتها", r"قيمتها"],
  0,
  r"Degree counts outgoing edges only, so a leaf has degree 0.",
  r"الدرجة تعدّ الحواف الخارجة فقط، فالـleaf درجتها 0.")

q(4, r"In the table representation of a tree, the root is:",
  r"في تمثيل الشجرة بجدول، الجذر هو:",
  [r"The ID that never appears in any Left or Right column", r"The first row always",
   r"The row with the largest value", r"The row with two dashes"],
  [r"المعرّف الذي لا يظهر في أي عمود Left أو Right", r"الصف الأول دائمًا",
   r"الصف صاحب أكبر قيمة", r"الصف الذي فيه شرطتان"],
  0,
  r"Every node except the root appears as somebody's child; row order does not matter.",
  r"كل عقدة غير الجذر تظهر كابن لأحد؛ وترتيب الصفوف لا يؤثر.")

q(4, r"A tree where one node has three children is:",
  r"شجرة فيها عقدة لها ثلاثة أبناء تكون:",
  [r"General, not binary", r"Binary", r"A BST", r"Still binary if the rest has two"],
  [r"عامة (general) وليست ثنائية", r"ثنائية", r"شجرة بحث ثنائية", r"ثنائية إن كان الباقي بابنين"],
  0,
  r"Binarity is tested by every node's degree; more than two children makes it general.",
  r"الثنائية تُختبر بدرجة كل عقدة؛ وأكثر من ابنين يجعلها عامة.")

q(4, r"The BST rule is:",
  r"قاعدة شجرة البحث الثنائية هي:",
  [r"Left subtree \(\le\) parent \(<\) right subtree, at every node",
   r"Left subtree \(<\) parent \(<\) right, for direct children only",
   r"Left subtree \(>\) parent \(>\) right subtree", r"Any order, as long as it is binary"],
  [r"الشجرة اليسرى \(\le\) الأب \(<\) اليمنى، عند كل عقدة",
   r"اليسرى \(<\) الأب \(<\) اليمنى، للأبناء المباشرين فقط",
   r"اليسرى \(>\) الأب \(>\) اليمنى", r"أي ترتيب، ما دامت ثنائية"],
  0,
  r"The order holds for all values in every subtree, and equal values go left.",
  r"الترتيب يسري على كل قيم كل شجرة فرعية، والقيم المتساوية تذهب يسارًا.")

q(4, r"Inorder traversal of a BST gives the values:",
  r"المرور Inorder لشجرة بحث ثنائية يعطي القيم:",
  [r"In ascending order", r"In descending order", r"Starting with the root",
   r"Ending with the root"],
  [r"بترتيب تصاعدي", r"بترتيب تنازلي", r"بدءًا بالجذر",
   r"منتهيًا بالجذر"],
  0,
  r"Left, then parent, then right on a search tree reads the values from smallest to largest.",
  r"يسار ثم الأب ثم يمين في شجرة بحث يقرأ القيم من الأصغر للأكبر.")

q(4, r"Which is true of the three traversals?",
  r"أي عبارة صحيحة عن المرور الثلاثة؟",
  [r"Preorder starts with the root and postorder ends with it", r"Inorder starts with the root",
   r"Postorder starts with the root", r"All three end with the root"],
  [r"الـpreorder يبدأ بالجذر والـpostorder ينتهي به", r"الـinorder يبدأ بالجذر",
   r"الـpostorder يبدأ بالجذر", r"الثلاثة ينتهون بالجذر"],
  0,
  r"Only the parent's position changes: first in preorder, middle in inorder, last in postorder.",
  r"موضع الأب وحده يتغير: أولًا في preorder، ووسطًا في inorder، وأخيرًا في postorder.")

q(4, r"To rebuild a BST from its preorder sequence:",
  r"لإعادة بناء شجرة بحث من تسلسل preorder:",
  [r"The first value is the root, and the rest splits by comparison with it",
   r"The last value is the root", r"The values are copied into postorder directly",
   r"Any value can be the root"],
  [r"أول قيمة هي الجذر، والباقي يُقسَّم بالمقارنة معها",
   r"آخر قيمة هي الجذر", r"تُنسخ القيم إلى postorder مباشرة",
   r"أي قيمة تصلح جذرًا"],
  0,
  r"Preorder puts the parent first, so it is the root; smaller values go left, larger right, keeping their order.",
  r"الـpreorder يضع الأب أولًا فهو الجذر؛ الأصغر يسارًا والأكبر يمينًا مع حفظ الترتيب.")

# ------------------------------------------------------------------ section 5
q(5, r"The MST question and the shortest-path question differ because:",
  r"سؤال الشجرة الممتدة الصغرى وسؤال أقصر مسار يختلفان لأن:",
  [r"The MST minimises the total cost of connecting every vertex, the path minimises one route",
   r"The MST minimises one route, the path connects every vertex",
   r"Both minimise the same total", r"Both work on one route only"],
  [r"الشجرة الصغرى تقلل كلفة توصيل كل الرؤوس، والمسار يقلل طريقًا واحدًا",
   r"الشجرة تقلل طريقًا واحدًا والمسار يوصّل كل الرؤوس",
   r"كلاهما يقلل نفس المجموع", r"كلاهما يعمل على طريق واحد"],
  0,
  r"Cheapest network to build is a different question from cheapest route to travel.",
  r"أرخص شبكة تُبنى سؤال مختلف عن أرخص طريق للسفر.")

q(5, r"A spanning tree needs \(n-1\) edges because:",
  r"الشجرة الممتدة تحتاج \(n-1\) حافة لأن:",
  [r"Each accepted edge joining two groups reduces the group count by one",
   r"Each vertex needs two edges", r"The last edge must close a cycle",
   r"\(n-1\) is the number of vertices"],
  [r"كل حافة مقبولة تصل مجموعتين تقلل عدد المجموعات بواحد",
   r"كل رأس يحتاج حافتين", r"الحافة الأخيرة يجب أن تغلق دورة",
   r"\(n-1\) هو عدد الرؤوس"],
  0,
  r"From \(n\) separate vertices to one group takes exactly \(n-1\) joins.",
  r"من \(n\) رأسًا منفصلًا إلى مجموعة واحدة يلزم بالضبط \(n-1\) وصلة.")

q(5, r"Kruskal rejects an edge when:",
  r"Kruskal يرفض الحافة عندما:",
  [r"Its endpoints are already connected", r"It is the cheapest remaining edge",
   r"It touches the start vertex", r"It has the largest weight on the graph"],
  [r"طرفاها موصولان بالفعل", r"تكون أرخص حافة متبقية",
   r"تلامس رأس البداية", r"تكون أكبر وزن في الرسم"],
  0,
  r"Connected endpoints mean the edge would form a cycle, adding nothing.",
  r"طرفان موصولان يعني أن الحافة تُغلق دورة ولا تضيف شيئًا.")

q(5, r"Prim's frontier is:",
  r"حدود Prim هي:",
  [r"Edges from visited vertices to unvisited ones", r"All edges of the graph",
   r"Edges inside the tree", r"The edges of the last vertex added"],
  [r"الحواف من الرؤوس المزارة إلى غير المزارة", r"كل حواف الرسم",
   r"الحواف داخل الشجرة", r"حواف آخر رأس أُضيف"],
  0,
  r"Only edges crossing from the tree to the outside are candidates, and the cheapest wins.",
  r"الحواف العابرة من الشجرة للخارج فقط هي المرشحة، والأرخص يفوز.")

q(5, r"Dijkstra starts with:",
  r"Dijkstra يبدأ بـ:",
  [r"\(\mathrm{dist}(S)=0\) and every other distance \(\infty\)", r"Every distance \(0\)",
   r"Every distance \(\infty\) including the source", r"\(\mathrm{dist}(S)=1\)"],
  [r"\(\mathrm{dist}(S)=0\) وكل المسافات الأخرى \(\infty\)", r"كل المسافات \(0\)",
   r"كل المسافات \(\infty\) بما فيها المصدر", r"\(\mathrm{dist}(S)=1\)"],
  0,
  r"The source is at zero and every other vertex has no known route yet.",
  r"المصدر عند صفر وكل رأس آخر بلا طريق معروف بعد.")

q(5, r"Dijkstra requires non-negative weights because:",
  r"Dijkstra يشترط أوزانًا غير سالبة لأن:",
  [r"Finalising a vertex assumes no later route can be shorter",
   r"Negative weights make the graph disconnected", r"The matrix cannot hold negatives",
   r"Negative weights create cycles"],
  [r"تثبيت رأس يفترض ألا يكون هناك طريق أقصر لاحقًا",
   r"الأوزان السالبة تفصل الرسم", r"المصفوفة لا تحمل سالبًا",
   r"الأوزان السالبة تُنشئ دورات"],
  0,
  r"A negative edge could beat a distance already declared final, so the guarantee collapses.",
  r"حافة سالبة قد تتفوق على مسافة ثُبّتت بالفعل، فيسقط الضمان.)")

q(5, r"A neighbour's distance is updated when:",
  r"مسافة الجار تُحدَّث عندما:",
  [r"\(\mathrm{dist}(u)+w(u,v)<\mathrm{dist}(v)\)", r"\(\mathrm{dist}(u)+w(u,v)>\mathrm{dist}(v)\)",
   r"\(w(u,v)<\mathrm{dist}(u)\)", r"Always, at every step"],
  [r"\(\mathrm{dist}(u)+w(u,v)<\mathrm{dist}(v)\)", r"\(\mathrm{dist}(u)+w(u,v)>\mathrm{dist}(v)\)",
   r"\(w(u,v)<\mathrm{dist}(u)\)", r"دائمًا، في كل خطوة"],
  0,
  r"Only an improving candidate replaces the stored distance, and the previous vertex is recorded.",
  r"المرشح الأفضل وحده يستبدل المسافة المسجلة، ويُسجَّل الرأس السابق.")

q(5, r"In A* and greedy best-first, the score compared is:",
  r"في A* وgreedy best-first، القيمة المقارَنة هي:",
  [r"\(f=g+h\) for A* and \(f=h\) for greedy", r"\(f=h\) for A* and \(f=g+h\) for greedy",
   r"\(f=g\) for both", r"\(f=h-g\) for both"],
  [r"\(f=g+h\) في A* و\(f=h\) في greedy", r"\(f=h\) في A* و\(f=g+h\) في greedy",
   r"\(f=g\) في الاثنين", r"\(f=h-g\) في الاثنين"],
  0,
  r"A* adds the cost already paid to the estimate; greedy uses the estimate alone.",
  r"A* يجمع الكلفة المدفوعة مع التقدير، وgreedy يستخدم التقدير وحده.")

q(5, r"The cost of the answer path is:",
  r"كلفة المسار الناتج هي:",
  [r"The sum of the edge weights on the chosen path", r"The final value of \(f\)",
   r"The value of \(h\) at the goal", r"The number of nodes expanded"],
  [r"مجموع أوزان الحواف على المسار المختار", r"القيمة النهائية لـ\(f\)",
   r"قيمة \(h\) عند الهدف", r"عدد العقد الموسَّعة"],
  0,
  r"\(f\) and \(h\) only guide the search; the cost is the weights of the chosen path.",
  r"\(f\) و\(h\) يوجّهان البحث فقط؛ والكلفة هي أوزان المسار المختار.")

q(5, r"With a heuristic table, the value at the target is:",
  r"مع جدول heuristic، قيمة الهدف تكون:",
  [r"\(h=0\)", r"\(h=1\)", r"The largest value in the table", r"Equal to \(g\)"],
  [r"\(h=0\)", r"\(h=1\)", r"أكبر قيمة في الجدول", r"تساوي \(g\)"],
  0,
  r"Nothing remains to travel at the target, so its estimate is zero; from coordinates \(h\) is the straight-line distance.",
  r"لا يبقى شيء للسير عند الهدف فتكون تقديره صفرًا؛ ومن الإحداثيات \(h\) هي المسافة المستقيمة.")

# ------------------------------------------------------------------ section 6
q(6, r"Why is one half of an induction proof not enough?",
  r"لماذا لا يكفي نصف برهان الاستقراء؟",
  [r"Basis alone proves one case; step alone never starts the chain",
   r"Because the basis is always false", r"Because the step is always false",
   r"Because both halves prove the same thing"],
  [r"الأساس وحده يثبت حالة واحدة، والخطوة وحدها لا تبدأ السلسلة",
   r"لأن الأساس خاطئ دائمًا", r"لأن الخطوة خاطئة دائمًا",
   r"لأن النصفين يثبتان الشيء نفسه"],
  0,
  r"The basis is the anchor and the step is the relay; each without the other proves nothing.",
  r"الأساس هو المرساة والخطوة هي التتابع؛ وكل منهما بلا الآخر لا يثبت شيئًا.")

q(6, r"In the hypothesis part of the proof you:",
  r"في جزء الفرض من البرهان أنت:",
  [r"Assume \(P(k)\) for an arbitrary \(k\), written out in full",
   r"Assume \(P(k+1)\) and derive \(P(k)\)", r"Substitute \(n=1\) only",
   r"Prove \(P(k)\) from the basis"],
  [r"تفترض \(P(k)\) من أجل \(k\) عشوائي، مكتوبة كاملة",
   r"تفترض \(P(k+1)\) وتستنتج \(P(k)\)", r"تعوّض \(n=1\) فقط",
   r"تثبت \(P(k)\) من الأساس"],
  0,
  r"The hypothesis is borrowed, not proved: it is the substitution rule used in the step.",
  r"الفرض مستعار لا مُثبت: وهو قاعدة التعويض المستخدمة في الخطوة.")

q(6, r"The step \(P(k)\Rightarrow P(k+1)\) starts by:",
  r"الخطوة \(P(k)\Rightarrow P(k+1)\) تبدأ بـ:",
  [r"Splitting the sum to \(k+1\) into the sum to \(k\) plus the new term",
   r"Replacing \(k+1\) by \(k\)", r"Assuming the conclusion",
   r"Checking the basis again"],
  [r"تقسيم المجموع حتى \(k+1\) إلى مجموع حتى \(k\) زائد الحد الجديد",
   r"استبدال \(k+1\) بـ\(k\)", r"افتراض النتيجة",
   r"إعادة فحص الأساس"],
  0,
  r"The new term comes from the general term at \(k+1\), and the bracket is then replaced by the hypothesis.",
  r"الحد الجديد من الحد العام عند \(k+1\)، ثم يُستبدل القوس بالفرض.")

q(6, r"Which mistake makes an induction proof circular?",
  r"أي خطأ يجعل برهان الاستقراء دائريًا؟",
  [r"Using the goal \(P(k+1)\) inside the derivation", r"Computing both sides of the basis separately",
   r"Writing the hypothesis in full", r"Naming the statement \(P(n)\)"],
  [r"استخدام الهدف \(P(k+1)\) داخل الاستنتاج", r"حساب طرفي الأساس منفصلين",
   r"كتابة الفرض كاملًا", r"تسمية العبارة \(P(n)\)"],
  0,
  r"Only \(P(k)\) may be assumed; aiming the algebra at the target shape is allowed, assuming it is not.",
  r"لا يُفترض إلا \(P(k)\)؛ ويجوز توجيه الجبر نحو شكل الهدف، لا افتراضه.")

q(6, r"Which order of growth is correct, fastest first?",
  r"أي ترتيب للنمو صحيح، الأسرع أولًا؟",
  [r"\(1<\log n<\sqrt{n}<n<n\log n<n^{2}<2^{n}\)", r"\(1<n<\log n<n^{2}<n\log n<2^{n}\)",
   r"\(2^{n}<n^{2}<n\log n<n<\log n<1\)", r"\(n<\log n<\sqrt{n}<1<n^{2}<2^{n}\)"],
  [r"\(1<\log n<\sqrt{n}<n<n\log n<n^{2}<2^{n}\)", r"\(1<n<\log n<n^{2}<n\log n<2^{n}\)",
   r"\(2^{n}<n^{2}<n\log n<n<\log n<1\)", r"\(n<\log n<\sqrt{n}<1<n^{2}<2^{n}\)"],
  0,
  r"That is the ladder in the section; a constant is always fastest whatever its value.",
  r"هذا هو السلّم في السكشن؛ والثابت أسرع دائمًا مهما كانت قيمته.")

q(6, r"Big-O and Big-Omega are:",
  r"Big-O وBig-Omega هما:",
  [r"An upper bound and a lower bound", r"A lower bound and an upper bound",
   r"Both upper bounds", r"Both exact fits"],
  [r"حد أعلى وحد أدنى", r"حد أدنى وحد أعلى",
   r"كلاهما حد أعلى", r"كلاهما مطابقة تامة"],
  0,
  r"\(O\) is the ceiling and \(\Omega\) the floor; \(\Theta\) is the exact order.",
  r"\(O\) هي السقف و\(\Omega\) هي الأرضية، و\(\Theta\) هي الرتبة نفسها.")

q(6, r"\(f=\Theta(g)\) means:",
  r"\(f=\Theta(g)\) تعني:",
  [r"\(f\) and \(g\) have the same order", r"\(f\) grows strictly slower",
   r"\(f\) grows strictly faster", r"Nothing about their growth"],
  [r"\(f\) و\(g\) من نفس الرتبة", r"\(f\) أبطأ تمامًا",
   r"\(f\) أسرع تمامًا", r"لا شيء عن نموهما"],
  0,
  r"Theta needs both bounds at the same order, so only the matching order qualifies.",
  r"الـTheta تحتاج الحدين بنفس الرتبة، فلا تصلح إلا الرتبة المطابقة.")

q(6, r"To sort functions quickly you:",
  r"لترتيب الدوال سريعًا أنت:",
  [r"Keep the dominant term and drop coefficients and constants", r"Keep every term and its coefficient",
   r"Compare their values at \(n=1\)", r"Sort them alphabetically"],
  [r"تحتفظ بالحد الغالب وتطرح المعاملات والثوابت", r"تحتفظ بكل حد ومعامله",
   r"تقارن قيمها عند \(n=1\)", r"ترتبها أبجديًا"],
  0,
  r"Simplify, keep the dominant term, and if unsure substitute \(n=1024\) so \(\log_{2}n=10\).",
  r"بسّط واحتفظ بالحد الغالب، وإن لم تتأكد عوّض \(n=1024\) فيكون \(\log_{2}n=10\).")

q(6, r"How does \(\sqrt{n}\) compare on the ladder?",
  r"كيف يقع \(\sqrt{n}\) على السلّم؟",
  [r"Faster than \(n\), slower than \(\log n\)", r"Faster than \(\log n\)",
   r"Slower than \(n^{2}\) and faster than \(n\)", r"Equal to \(n\)"],
  [r"أسرع من \(n\) وأبطأ من \(\log n\)", r"أسرع من \(\log n\)",
   r"أبطأ من \(n^{2}\) وأسرع من \(n\)", r"تساوي \(n\)"],
  0,
  r"\(\sqrt{n}=n^{1/2}\) sits between \(\log n\) and \(n\).",
  r"\(\sqrt{n}=n^{1/2}\) تقع بين \(\log n\) و\(n\).")

q(6, r"Substituting \(n=1024\) gives:",
  r"التعويض بـ\(n=1024\) يعطي:",
  [r"\(\log_{2}n=10\)", r"\(\log_{2}n=11\)", r"\(\log_{2}n=1024\)", r"\(\log_{2}n=2\)"],
  [r"\(\log_{2}n=10\)", r"\(\log_{2}n=11\)", r"\(\log_{2}n=1024\)", r"\(\log_{2}n=2\)"],
  0,
  r"\(2^{10}=1024\), so the logarithm is 10; for 2048 it is 11.",
  r"\(2^{10}=1024\) فاللوغاريتم 10، ولـ2048 يكون 11.")

# ------------------------------------------------------------------ section 7
q(7, r"A composite number always has:",
  r"العدد المركّب دائمًا له:",
  [r"A prime divisor \(\le\sqrt{n}\)", r"A divisor larger than \(n\)",
   r"Exactly two divisors", r"No prime divisors"],
  [r"قاسم أولي \(\le\sqrt{n}\)", r"قاسم أكبر من \(n\)",
   r"قاسمان بالضبط", r"لا قواسم أولية"],
  0,
  r"Divisors come in pairs meeting at \(\sqrt{n}\), so testing up to \(\sqrt{n}\) decides the question.",
  r"القواسم تأتي أزواجًا تلتقي عند \(\sqrt{n}\)، فالفحص حتى \(\sqrt{n}\) يحسم الأمر.")

q(7, r"Testing primality up to \(\sqrt{n}\) instead of \(n-1\):",
  r"فحص الأولية حتى \(\sqrt{n}\) بدلًا من \(n-1\):",
  [r"Gives the same verdict with far less work", r"Gives a different verdict",
   r"Only works for even numbers", r"Finds the factors themselves"],
  [r"يعطي نفس الحكم بعمل أقل بكثير", r"يعطي حكمًا مختلفًا",
   r"يعمل للأعداد الزوجية فقط", r"يجد العوامل نفسها"],
  0,
  r"Any divisor above \(\sqrt{n}\) is paired with one below it, so nothing is missed.",
  r"أي قاسم فوق \(\sqrt{n}\) له قاسم مقابل تحته، فلا يُفوَّت شيء.")

q(7, r"The gcd code in the section works by:",
  r"كود الـgcd في السكشن يعمل بـ:",
  [r"Subtracting the smaller from the larger until the two are equal",
   r"Multiplying the two numbers", r"Dividing the larger by the smaller once",
   r"Testing every divisor from 2 to \(n\)"],
  [r"طرح الأصغر من الأكبر حتى يتساوى العددان",
   r"ضرب العددين", r"قسمة الأكبر على الأصغر مرة واحدة",
   r"فحص كل قاسم من 2 إلى \(n\)"],
  0,
  r"That is the subtraction method, the same rule as \(\gcd(m,n)=\gcd(m-n,n)\).",
  r"هذه طريقة الطرح، وهي نفس القاعدة \(\gcd(m,n)=\gcd(m-n,n)\).")

q(7, r"\(\gcd(0,x)\) equals:",
  r"\(\gcd(0,x)\) تساوي:",
  [r"\(x\)", r"\(0\)", r"\(1\)", r"\(x/2\)"],
  [r"\(x\)", r"\(0\)", r"\(1\)", r"\(x/2\)"],
  0,
  r"Zero is divisible by everything, so the other number is the greatest common divisor.",
  r"الصفر يقبل القسمة على كل شيء، فيكون العدد الآخر هو القاسم المشترك الأكبر.")

q(7, r"For a prime \(p\) and \(k\ge1\), \(\phi(p^{k})\) equals:",
  r"من أجل عدد أولي \(p\) و\(k\ge1\)، فإن \(\phi(p^{k})\) تساوي:",
  [r"\(p^{k}-p^{k-1}\)", r"\(p^{k}-1\)", r"\(p^{k-1}\)", r"\(p^{k}\cdot p\)"],
  [r"\(p^{k}-p^{k-1}\)", r"\(p^{k}-1\)", r"\(p^{k-1}\)", r"\(p^{k}\cdot p\)"],
  0,
  r"Only the multiples of \(p\) are disqualified, and they are \(p^{k-1}\) of them.",
  r"مضاعفات \(p\) وحدها هي المستبعدة، وعددها \(p^{k-1}\).")

q(7, r"The general rule for \(\phi(n)\) is:",
  r"القاعدة العامة لـ\(\phi(n)\) هي:",
  [r"\(n\prod\left(1-\frac{1}{p}\right)\) over the distinct primes \(p\) dividing \(n\)",
   r"\(n-1\) always", r"\(n\prod\left(1-p\right)\)", r"The sum of the primes dividing \(n\)"],
  [r"\(n\prod\left(1-\frac{1}{p}\right)\) على الأعداد الأولية المختلفة \(p\) التي تقسم \(n\)",
   r"\(n-1\) دائمًا", r"\(n\prod\left(1-p\right)\)", r"مجموع الأعداد الأولية التي تقسم \(n\)"],
  0,
  r"Each distinct prime removes its share \(1/p\), and the exponent does not enter the factor.",
  r"كل عدد أولي مختلف يزيل نصيبه \(1/p\)، والأس لا يدخل في العامل.")

q(7, r"\(\phi\) splits across factors only when:",
  r"\(\phi\) تتوزع على العوامل فقط عندما:",
  [r"The factors are coprime, that is different primes", r"The factors are equal",
   r"The number is even", r"The number is prime"],
  [r"العوامل أولية نسبيًا، أي أعداد أولية مختلفة", r"العوامل متساوية",
   r"العدد زوجي", r"العدد أولي"],
  0,
  r"It never splits across the same base, so a prime power is computed whole.",
  r"لا تتوزع أبدًا على نفس الأساس، فقوة العدد الأولي تُحسب كاملة.")

q(7, r"In RSA key generation, \(d\) is:",
  r"في توليد مفاتيح RSA، الـ\(d\) هو:",
  [r"The inverse of \(e\) modulo \(\phi(n)\)", r"The product \(pq\)",
   r"Any number smaller than \(n\)", r"The inverse of \(n\) modulo \(e\)"],
  [r"معكوس \(e\) modulo \(\phi(n)\)", r"حاصل الضرب \(pq\)",
   r"أي عدد أصغر من \(n\)", r"معكوس \(n\) modulo \(e\)"],
  0,
  r"\(d\cdot e\bmod\phi(n)=1\), found by trying \(k\) until \((\phi(n)k+1)/e\) is an integer.",
  r"\(d\cdot e\bmod\phi(n)=1\)، ويُوجد بتجربة \(k\) حتى يصبح \((\phi(n)k+1)/e\) عددًا صحيحًا.")

q(7, r"Which pair is published as the public key?",
  r"أي زوج يُنشر كمفتاح عام؟",
  [r"\(n\) and \(e\)", r"\(p\) and \(q\)", r"\(p\), \(q\) and \(d\)", r"\(d\) and \(\phi(n)\)"],
  [r"\(n\) و\(e\)", r"\(p\) و\(q\)", r"\(p\) و\(q\) و\(d\)", r"\(d\) و\(\phi(n)\)"],
  0,
  r"The public key locks and is published; \(p\), \(q\) and \(d\) stay private.",
  r"المفتاح العام يُغلق ويُنشر، أما \(p\) و\(q\) و\(d\) فتبقى خاصة.")

q(7, r"Modular exponentiation \(b^{n}\bmod m\) is computed by:",
  r"الأس النمطي \(b^{n}\bmod m\) يُحسب بـ:",
  [r"Reducing after every multiplication", r"Forming the whole power first",
   r"Dividing \(n\) by \(m\)", r"Adding the exponent to the base"],
  [r"الاختزال بعد كل ضرب", r"تكوين القوة كاملة أولًا",
   r"قسمة \(n\) على \(m\)", r"جمع الأس مع الأساس"],
  0,
  r"\((a\cdot b)\bmod m=(a\cdot(b\bmod m))\bmod m\), with squaring for even exponents and one factor split off for odd ones.",
  r"\((a\cdot b)\bmod m=(a\cdot(b\bmod m))\bmod m\)، مع التربيع للأسس الزوجية وفصل عامل للفردية.")


def main():
    assert sorted(SEC) == [1, 2, 3, 4, 5, 6, 7], sorted(SEC)
    total = 0
    for sec in sorted(SEC):
        items = SEC[sec]
        assert len(items) == 10, (sec, len(items))
        out = []
        for i, item in enumerate(items, 1):
            for k in ('choices_en', 'choices_ar'):
                assert len(item[k]) == 4, (sec, i, k)
            assert 0 <= item['correct_index'] < 4, (sec, i)
            assert item['question_en'] and item['question_ar'], (sec, i)
            assert item['explanation_en'] and item['explanation_ar'], (sec, i)
            row = dict(item)
            row['id'] = 'q%d' % i
            row['type'] = 'mcq'
            row['answer_mode'] = 'mcq'
            row['marks'] = 1
            out.append(row)
        json.dump(out, open(os.path.join(OUT, '%02d.json' % sec), 'w', encoding='utf-8'),
                  ensure_ascii=False, indent=1)
        total += len(out)
        print('section %d: %d questions' % (sec, len(out)))
    print('total', total)


if __name__ == '__main__':
    main()
