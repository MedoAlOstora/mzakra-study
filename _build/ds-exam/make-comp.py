#!/usr/bin/env python3
"""Build the Discrete Structure comprehensive exam (50 MCQs) from the chapter summaries.

Every question is answerable from the summary of the chapter it comes from; the
explanation names the line, table or worked example it rests on. Nothing here is
taken from Muse's final-exam-01.json, which stays in content/ unpublished.
"""
import json
import os

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'comp.json')

Q = []


def q(ch, en, ar, cen, car, correct, een, ear):
    Q.append({
        'chapter': ch,
        'question_en': en,
        'question_ar': ar,
        'choices_en': cen,
        'choices_ar': car,
        'correct_index': correct,
        'explanation_en': een,
        'explanation_ar': ear,
    })


# ---------------------------------------------------------------- chapter 1: sets
q(1,
  r"What is the cardinality of \(A=\{2,4,6,8\}\)?",
  r"ما عدد عناصر المجموعة \(A=\{2,4,6,8\}\)؟",
  [r"\(3\)", r"\(4\)", r"\(8\)", r"\(2\)"],
  [r"\(3\)", r"\(4\)", r"\(8\)", r"\(2\)"],
  1,
  r"Cardinality is the number of distinct elements: \(2,4,6,8\), so \(4\).",
  r"عدد العناصر هو عدد العناصر المختلفة: \(2,4,6,8\)، إذن \(4\).")

q(1,
  r"Which interval includes both of its endpoints?",
  r"أي فترة تحتوي طرفيها معًا؟",
  [r"\((a,b)\)", r"\([a,b]\)", r"\(]a,b[\)", r"\(\{a,b\}\)"],
  [r"\((a,b)\)", r"\([a,b]\)", r"\(]a,b[\)", r"\(\{a,b\}\)"],
  1,
  r"A closed interval \([a,b]\) includes \(a\) and \(b\); the open interval \((a,b)\), also written \(]a,b[\), excludes both.",
  r"الفترة المغلقة \([a,b]\) تحتوي \(a\) و\(b\)، أما المفتوحة \((a,b)\) وتُكتب أيضًا \(]a,b[\) فتستبعدهما.")

q(1,
  r"A set has \(4\) elements. How many proper subsets does it have?",
  r"مجموعة عدد عناصرها \(4\). كم عدد مجموعاتها الجزئية الفعلية (proper subsets)؟",
  [r"\(16\)", r"\(15\)", r"\(14\)", r"\(8\)"],
  [r"\(16\)", r"\(15\)", r"\(14\)", r"\(8\)"],
  1,
  r"Subsets are \(2^n=16\), and the proper subsets are \(2^n-1=15\) because the set itself is excluded.",
  r"عدد المجموعات الجزئية \(2^n=16\)، والـproper subsets هي \(2^n-1=15\) لأن المجموعة نفسها مستبعدة.")

q(1,
  r"How many subsets of a \(3\)-element set contain exactly \(2\) elements?",
  r"كم مجموعة جزئية من مجموعة عدد عناصرها \(3\) تحتوي على عنصرين بالضبط؟",
  [r"\(3\)", r"\(6\)", r"\(8\)", r"\(2\)"],
  [r"\(3\)", r"\(6\)", r"\(8\)", r"\(2\)"],
  0,
  r"The count is \(C(n,k)=\frac{n!}{k!(n-k)!}=\frac{3!}{2!\,1!}=3\).",
  r"العدد هو \(C(n,k)=\frac{n!}{k!(n-k)!}=\frac{3!}{2!\,1!}=3\).")

q(1,
  r"If \(A\subseteq B\) and \(B\subseteq A\), then:",
  r"إذا كان \(A\subseteq B\) و\(B\subseteq A\) فإن:",
  [r"\(A\subset B\)", r"\(A=B\)", r"\(B\subset A\)", r"\(A\cap B=\emptyset\)"],
  [r"\(A\subset B\)", r"\(A=B\)", r"\(B\subset A\)", r"\(A\cap B=\emptyset\)"],
  1,
  r"That is the standard way to prove two sets equal: each is a subset of the other, so \(A=B\).",
  r"هذه هي الطريقة المعتادة لإثبات تساوي مجموعتين: كل واحدة جزئية من الأخرى، إذن \(A=B\).")

q(1,
  r"With \(U=\{1,\dots,10\}\), \(A=\{1,2,3,4,5\}\) and \(B=\{4,5,6,7\}\), what is \(A-B\)?",
  r"إذا كانت \(U=\{1,\dots,10\}\) و\(A=\{1,2,3,4,5\}\) و\(B=\{4,5,6,7\}\)، فما \(A-B\)؟",
  [r"\(\{1,2,3\}\)", r"\(\{6,7\}\)", r"\(\{1,2,3,6,7\}\)", r"\(\{4,5\}\)"],
  [r"\(\{1,2,3\}\)", r"\(\{6,7\}\)", r"\(\{1,2,3,6,7\}\)", r"\(\{4,5\}\)"],
  0,
  r"The difference keeps what is in \(A\) but not in \(B\): \(4\) and \(5\) are removed, leaving \(\{1,2,3\}\).",
  r"الفرق يحتفظ بما في \(A\) وليس في \(B\): نستبعد \(4\) و\(5\) فيبقى \(\{1,2,3\}\).")

q(1,
  r"For the same \(A=\{1,2,3,4,5\}\) and \(B=\{4,5,6,7\}\), what is the symmetric difference \(A\oplus B\)?",
  r"لنفس \(A=\{1,2,3,4,5\}\) و\(B=\{4,5,6,7\}\)، ما الفرق المتماثل \(A\oplus B\)؟",
  [r"\(\{1,2,3,6,7\}\)", r"\(\{4,5\}\)", r"\(\{1,2,3\}\)", r"\(\{1,2,3,4,5,6,7\}\)"],
  [r"\(\{1,2,3,6,7\}\)", r"\(\{4,5\}\)", r"\(\{1,2,3\}\)", r"\(\{1,2,3,4,5,6,7\}\)"],
  0,
  r"Symmetric difference is \((A-B)\cup(B-A)=\{1,2,3\}\cup\{6,7\}=\{1,2,3,6,7\}\): the elements in exactly one of the two sets.",
  r"الفرق المتماثل هو \((A-B)\cup(B-A)=\{1,2,3\}\cup\{6,7\}=\{1,2,3,6,7\}\): العناصر الموجودة في واحدة منهما فقط.")

# ----------------------------------------------------------- chapter 2: relations
q(2,
  r"On \(A=\{1,2,3\}\) take \(R=\{(1,1),(1,2),(1,3),(2,2),(2,3),(3,1)\}\). Is \(R\) reflexive?",
  r"على \(A=\{1,2,3\}\) خذ \(R=\{(1,1),(1,2),(1,3),(2,2),(2,3),(3,1)\}\). هل \(R\) reflexive؟",
  [r"No, because \((3,3)\) is missing",
   r"Yes, because every element appears in some pair",
   r"Yes, because the matrix has more 1s than 0s",
   r"It cannot be decided from the matrix"],
  [r"لا، لأن \((3,3)\) غائبة",
   r"نعم، لأن كل عنصر يظهر في زوج ما",
   r"نعم، لأن المصفوفة فيها واحدات أكثر من الأصفار",
   r"لا يمكن الحكم من المصفوفة"],
  0,
  r"Reflexive needs \((a,a)\in R\) for every \(a\in A\). The diagonal has \((1,1)\) and \((2,2)\) but not \((3,3)\), so it is not reflexive.",
  r"الـreflexive تحتاج \((a,a)\in R\) لكل \(a\in A\). القطر فيه \((1,1)\) و\((2,2)\) لكن \((3,3)\) غائبة، فهي ليست reflexive.")

q(2,
  r"The matrix of the empty relation \(R=\varnothing\) is:",
  r"مصفوفة العلاقة الخالية \(R=\varnothing\) تكون:",
  [r"All zeros", r"All ones", r"Ones on the diagonal only", r"The identity matrix"],
  [r"كلها أصفار", r"كلها واحدات", r"واحدات على القطر فقط", r"مصفوفة الوحدة"],
  0,
  r"No pair belongs to \(R\), so no cell holds a 1: the matrix is all zeros, which is also why it is irreflexive.",
  r"لا يوجد زوج في \(R\)، فلا توجد خانة فيها 1: المصفوفة كلها أصفار، ولهذا أيضًا هي irreflexive.")

q(2,
  r"A relation forbids every reversed pair of distinct elements but allows loops. It is:",
  r"علاقة تمنع كل زوج معكوس لعنصرين مختلفين وتسمح بالـloops. فهي:",
  [r"Symmetric", r"Antisymmetric", r"Asymmetric", r"Irreflexive"],
  [r"Symmetric", r"Antisymmetric", r"Asymmetric", r"Irreflexive"],
  1,
  r"Antisymmetric only forbids a reversed pair of distinct elements, so loops are allowed; asymmetric forbids the reversed pair altogether, loops included.",
  r"الـantisymmetric تمنع الزوج المعكوس لعنصرين مختلفين فقط، فالـloops مسموحة؛ أما asymmetric فتمنع الزوج المعكوس تمامًا حتى الـloops.")

q(2,
  r"On \(A=\{1,2\}\), take \(R=\{(1,1),(2,2)\}\). Which statement is true?",
  r"على \(A=\{1,2\}\) خذ \(R=\{(1,1),(2,2)\}\). أي عبارة صحيحة؟",
  [r"\(R\) is transitive: the only chains are loops that close themselves",
   r"\(R\) is not transitive because it has no other pairs",
   r"\(R\) is not reflexive",
   r"\(R\) is not antisymmetric"],
  [r"\(R\) transitive: السلاسل الوحيدة loops تُغلق نفسها",
   r"\(R\) ليست transitive لأنه لا يوجد غير هذه الأزواج",
   r"\(R\) ليست reflexive",
   r"\(R\) ليست antisymmetric"],
  0,
  r"A relation made only of loops is transitive: there is no chain \((a,b),(b,c)\) with \(a\ne b\) to close, so it holds vacuously.",
  r"العلاقة المكوّنة من loops فقط تكون transitive: لا توجد سلسلة \((a,b),(b,c)\) مع \(a\ne b\) تحتاج إغلاقًا، فتتحقق تحققًا ضمنيًا.")

q(2,
  r"On \(A=\{-1,0,1,2\}\) let \(R\) be defined by \(a=-b\). Why is \(R\) not transitive?",
  r"على \(A=\{-1,0,1,2\}\) لتكن \(R\) معرّفة بـ\(a=-b\). لماذا \(R\) ليست transitive؟",
  [r"Because \((-1,1)\) and \((1,-1)\) are in \(R\) but \((-1,-1)\) is not",
   r"Because \((0,0)\) is in \(R\)",
   r"Because \(R\) is symmetric",
   r"Because \((-1,1)\) has no reverse"],
  [r"لأن \((-1,1)\) و\((1,-1)\) في \(R\) لكن \((-1,-1)\) ليست فيها",
   r"لأن \((0,0)\) في \(R\)",
   r"لأن \(R\) symmetric",
   r"لأن \((-1,1)\) ليس لها معكوس"],
  0,
  r"\(R=\{(-1,1),(1,-1),(0,0)\}\). The chain \((-1,1),(1,-1)\) forces \((-1,-1)\), which is absent, so it is not transitive.",
  r"\(R=\{(-1,1),(1,-1),(0,0)\}\). السلسلة \((-1,1),(1,-1)\) تفرض \((-1,-1)\) وهي غائبة، فهي ليست transitive.")

q(2,
  r"A partial order is a relation that is:",
  r"الـpartial order علاقة تكون:",
  [r"Reflexive, antisymmetric and transitive",
   r"Reflexive, symmetric and transitive",
   r"Irreflexive, asymmetric and transitive",
   r"Symmetric, antisymmetric and transitive"],
  [r"reflexive وantisymmetric وtransitive",
   r"reflexive وsymmetric وtransitive",
   r"irreflexive وasymmetric وtransitive",
   r"symmetric وantisymmetric وtransitive"],
  0,
  r"That is the definition in the lecture, with divisibility on the positive integers as the example drawn by a Hasse diagram.",
  r"هذا هو التعريف في المحاضرة، ومثاله القسمة على الأعداد الموجبة المرسومة بالـHasse diagram.")

# -------------------------------------------------------------- chapter 3: trees
q(3,
  r"In this lecture the root has depth \(1\), and the deepest node \(H\) of the example tree has depth \(4\). What is the height of the tree?",
  r"في هذه المحاضرة الـroot عندها depth \(1\)، وأعمق node \(H\) في شجرة المثال عندها depth \(4\). فما ارتفاع الشجرة (height)؟",
  [r"\(3\)", r"\(4\)", r"\(5\)", r"\(8\)"],
  [r"\(3\)", r"\(4\)", r"\(5\)", r"\(8\)"],
  1,
  r"Height is taken for the root only and equals the largest depth in the tree, so it is \(4\).",
  r"الـheight تُحسب للـroot فقط وتساوي أكبر depth في الشجرة، إذن \(4\).")

q(3,
  r"In the example tree the leaves are:",
  r"في شجرة المثال الـleaves هي:",
  [r"\(\{D,E,G,H\}\)", r"\(\{D,E,F,G,H\}\)", r"\(\{H\}\)", r"\(\{A\}\)"],
  [r"\(\{D,E,G,H\}\)", r"\(\{D,E,F,G,H\}\)", r"\(\{H\}\)", r"\(\{A\}\)"],
  0,
  r"A leaf has no children. \(F\) has the child \(H\), so \(F\) is not a leaf and the leaves are \(\{D,E,G,H\}\).",
  r"الـleaf ليس لها أبناء. \(F\) لها الابن \(H\)، إذن \(F\) ليست leaf والـleaves هي \(\{D,E,G,H\}\).")

q(3,
  r"Which traversal visits the left subtree, then the root, then the right subtree?",
  r"أي traversal يزور الشجرة اليسرى ثم الـroot ثم اليمنى؟",
  [r"Inorder", r"Preorder", r"Postorder", r"Level-order"],
  [r"Inorder", r"Preorder", r"Postorder", r"Level-order"],
  0,
  r"Inorder is left, root, right; preorder is root, left, right; postorder is left, right, root.",
  r"الـinorder هو left ثم root ثم right، والـpreorder هو root ثم left ثم right، والـpostorder هو left ثم right ثم root.")

q(3,
  r"Which data structure does depth-first search use?",
  r"أي بنية بيانات يستخدمها الـdepth-first search؟",
  [r"A FIFO queue", r"A LIFO stack", r"A priority queue", r"A hash table"],
  [r"Queue من نوع FIFO", r"Stack من نوع LIFO", r"Priority queue", r"Hash table"],
  1,
  r"DFS uses a LIFO stack and corresponds to preorder traversal; BFS uses a FIFO queue.",
  r"الـDFS يستخدم stack من نوع LIFO ويقابل الـpreorder traversal، أما BFS فيستخدم queue من نوع FIFO.")

q(3,
  r"Which strategy expands the node with the lowest path cost \(g(n)\) using a priority queue?",
  r"أي استراتيجية توسّع العقدة صاحبة أقل كلفة طريق \(g(n)\) باستخدام priority queue؟",
  [r"Breadth-first search", r"Depth-first search", r"Uniform-cost search", r"Greedy best-first search"],
  [r"Breadth-first search", r"Depth-first search", r"Uniform-cost search", r"Greedy best-first search"],
  2,
  r"UCS orders by \(g(n)\) alone and is Dijkstra's algorithm; greedy orders by \(h(n)\) and BFS by depth.",
  r"الـUCS يرتب بـ\(g(n)\) وحدها وهو خوارزمية Dijkstra؛ والـgreedy يرتب بـ\(h(n)\)، والـBFS بالعمق.")

q(3,
  r"On the lecture's graph, which strategies give the optimal solution?",
  r"على رسم المحاضرة، أي الاستراتيجيات تعطي الحل الأمثل؟",
  [r"BFS and DFS", r"Greedy best-first and hill climbing", r"Uniform-cost and A* with an admissible heuristic", r"DFS and depth-limited search"],
  [r"BFS وDFS", r"greedy best-first وhill climbing", r"uniform-cost وA* مع heuristic admissible", r"DFS وdepth-limited search"],
  2,
  r"In the comparison table only uniform-cost and A* (with admissible \(h\)) are marked optimal; both give \(S\to B\to D\to G\) with cost \(8\).",
  r"في جدول المقارنة الـuniform-cost وA* (مع \(h\) admissible) فقط مكتوب لهما optimal؛ وكلاهما يعطي \(S\to B\to D\to G\) بكلفة \(8\).")

# ---------------------------------------------------------- chapter 4: induction
q(4,
  r"By the master theorem, \(T(n)=2T(\frac{n}{2})+n\) is:",
  r"بـmaster theorem، الحل \(T(n)=2T(\frac{n}{2})+n\) هو:",
  [r"\(\Theta(n)\)", r"\(\Theta(n\log n)\)", r"\(\Theta(n^{2})\)", r"\(\Theta(\log n)\)"],
  [r"\(\Theta(n)\)", r"\(\Theta(n\log n)\)", r"\(\Theta(n^{2})\)", r"\(\Theta(\log n)\)"],
  1,
  r"\(n^{\log_2 2}=n\) and \(f(n)=n\) is of the same order, so it is case 2 and the answer carries a \(\log n\) factor: merge sort.",
  r"\(n^{\log_2 2}=n\) و\(f(n)=n\) من نفس الرتبة، فهي الحالة الثانية والجواب يحمل عامل \(\log n\): هذه حالة merge sort.")

q(4,
  r"By the master theorem, \(T(n)=4T(\frac{n}{2})+n\) is:",
  r"بـmaster theorem، الحل \(T(n)=4T(\frac{n}{2})+n\) هو:",
  [r"\(\Theta(n^{2})\)", r"\(\Theta(n\log n)\)", r"\(\Theta(n)\)", r"\(\Theta(n^{2}\log n)\)"],
  [r"\(\Theta(n^{2})\)", r"\(\Theta(n\log n)\)", r"\(\Theta(n)\)", r"\(\Theta(n^{2}\log n)\)"],
  0,
  r"\(n^{\log_2 4}=n^{2}\) and \(f(n)=n\) is smaller, so it is case 1: the leaves dominate and \(T(n)=\Theta(n^{2})\).",
  r"\(n^{\log_2 4}=n^{2}\) و\(f(n)=n\) أصغر، فهي الحالة الأولى: الأوراق تغلب والحل \(T(n)=\Theta(n^{2})\).")

q(4,
  r"When the characteristic equation has a repeated root \(r\), the general solution is:",
  r"عندما يكون للمعادلة المميزة جذر مكرر \(r\)، فالحل العام هو:",
  [r"\(Ar^{n}+Br^{n}\)", r"\((A+Bn)r^{n}\)", r"\(Ar_{1}^{n}+Br_{2}^{n}\)", r"\(\rho^{n}(A\cos n\theta+B\sin n\theta)\)"],
  [r"\(Ar^{n}+Br^{n}\)", r"\((A+Bn)r^{n}\)", r"\(Ar_{1}^{n}+Br_{2}^{n}\)", r"\(\rho^{n}(A\cos n\theta+B\sin n\theta)\)"],
  1,
  r"The factor \(n\) is essential: \(Ar^{n}\) alone carries one constant and cannot satisfy two initial conditions.",
  r"عامل \(n\) ضروري: \(Ar^{n}\) وحدها فيها ثابت واحد ولا تكفي لشرطين ابتدائيين.")

q(4,
  r"In the induction step of the proof that \(7\) divides \(8^{n}-1\), which line is used?",
  r"في خطوة الاستقراء لإثبات أن \(7\) يقسم \(8^{n}-1\)، أي سطر يُستخدم؟",
  [r"\(8^{k+1}-1=8(8^{k}-1)+7\)", r"\(8^{k+1}-1=8(8^{k}-1)+1\)", r"\(8^{k+1}-1=8^{k}(8-1)\)", r"\(8^{k+1}-1=8(8^{k}+1)-9\)"],
  [r"\(8^{k+1}-1=8(8^{k}-1)+7\)", r"\(8^{k+1}-1=8(8^{k}-1)+1\)", r"\(8^{k+1}-1=8^{k}(8-1)\)", r"\(8^{k+1}-1=8(8^{k}+1)-9\)"],
  0,
  r"Writing it as \(8(8^{k}-1)+7\) shows a multiple of \(7\) (by the hypothesis) plus \(7\), so the sum is divisible by \(7\).",
  r"كتابتها \(8(8^{k}-1)+7\) تُظهر مضاعفًا لـ\(7\) (بفرض الاستقراء) زائد \(7\)، فالمجموع يقبل القسمة على \(7\).")

q(4,
  r"What is \(1^{3}+2^{3}+\dots+n^{3}\)?",
  r"ما قيمة \(1^{3}+2^{3}+\dots+n^{3}\)؟",
  [r"\(\left[\frac{n(n+1)}{2}\right]^{2}\)", r"\(\frac{n(n+1)(2n+1)}{6}\)", r"\(\frac{n(n+1)(n+2)}{3}\)", r"\(\frac{n(n+1)}{2}\)"],
  [r"\(\left[\frac{n(n+1)}{2}\right]^{2}\)", r"\(\frac{n(n+1)(2n+1)}{6}\)", r"\(\frac{n(n+1)(n+2)}{3}\)", r"\(\frac{n(n+1)}{2}\)"],
  0,
  r"The sum of cubes is the square of the sum of the first \(n\) integers; the induction step adds \((k+1)^{3}\) to \(\left[\frac{k(k+1)}{2}\right]^{2}\).",
  r"مجموع المكعبات هو مربع مجموع أول \(n\) عدد صحيح؛ وخطوة الاستقراء تضيف \((k+1)^{3}\) إلى \(\left[\frac{k(k+1)}{2}\right]^{2}\).")

q(4,
  r"With \(b_{0}=1\) and \(b_{n}=3b_{n-1}+2\), the closed form is:",
  r"إذا كانت \(b_{0}=1\) و\(b_{n}=3b_{n-1}+2\)، فالصيغة المغلقة هي:",
  [r"\(b_{n}=2\cdot 3^{n}-1\)", r"\(b_{n}=3^{n}-1\)", r"\(b_{n}=2\cdot 3^{n}+1\)", r"\(b_{n}=3\cdot 2^{n}-1\)"],
  [r"\(b_{n}=2\cdot 3^{n}-1\)", r"\(b_{n}=3^{n}-1\)", r"\(b_{n}=2\cdot 3^{n}+1\)", r"\(b_{n}=3\cdot 2^{n}-1\)"],
  0,
  r"The values are \(1,5,17,53\), and the step \(3(2\cdot 3^{k}-1)+2=2\cdot 3^{k+1}-1\) confirms \(b_{n}=2\cdot 3^{n}-1\).",
  r"القيم \(1,5,17,53\)، والخطوة \(3(2\cdot 3^{k}-1)+2=2\cdot 3^{k+1}-1\) تؤكد \(b_{n}=2\cdot 3^{n}-1\).")

# -------------------------------------------------------------- chapter 5: logic
q(5,
  r"For the statement «if \(n\) is divisible by \(4\) then \(n\) is even», which of the three is true?",
  r"في العبارة «إذا كان \(n\) يقبل القسمة على \(4\) فإن \(n\) زوجي»، أي الثلاثة صحيح؟",
  [r"The converse", r"The inverse", r"The contrapositive", r"All three"],
  [r"العكس (converse)", r"المعكوس (inverse)", r"النقيض (contrapositive)", r"الثلاثة كلهم"],
  2,
  r"The contrapositive «if \(n\) is odd then \(n\) is not divisible by \(4\)» is true and equivalent to the statement; the converse and inverse fail at \(n=6\).",
  r"النقيض «إذا كان \(n\) فرديًا فإن \(n\) لا يقبل القسمة على \(4\)» صحيح ومكافئ للعبارة، أما العكس والمعكوس فيفشلان عند \(n=6\).")

q(5,
  r"To show \((p\wedge q)\rightarrow q\) is a tautology by the laws, which chain is correct?",
  r"لإثبات أن \((p\wedge q)\rightarrow q\) tautology بالقوانين، أي سلسلة صحيحة؟",
  [r"\(\neg(p\wedge q)\vee q\equiv \neg p\vee \neg q\vee q\equiv \neg p\vee T\equiv T\)",
   r"\(\neg(p\wedge q)\wedge q\equiv \neg p\vee \neg q\wedge q\equiv F\)",
   r"\((p\wedge q)\vee q\equiv q\)",
   r"\(\neg(p\wedge q)\vee q\equiv p\vee q\)"],
  [r"\(\neg(p\wedge q)\vee q\equiv \neg p\vee \neg q\vee q\equiv \neg p\vee T\equiv T\)",
   r"\(\neg(p\wedge q)\wedge q\equiv \neg p\vee \neg q\wedge q\equiv F\)",
   r"\((p\wedge q)\vee q\equiv q\)",
   r"\(\neg(p\wedge q)\vee q\equiv p\vee q\)"],
  0,
  r"Rewrite the conditional as \(\neg(p\wedge q)\vee q\), apply De Morgan, then the complement law \(\neg q\vee q\equiv T\), then domination.",
  r"نكتب الشرطية \(\neg(p\wedge q)\vee q\)، ثم De Morgan، ثم قانون المتممة \(\neg q\vee q\equiv T\)، ثم قانون الغلبة.")

q(5,
  r"What is the DNF of the proposition that is true only when exactly two of \(p,q,r\) are true?",
  r"ما الـDNF للعبارة الصحيحة فقط عندما يكون اثنان بالضبط من \(p,q,r\) صحيحين؟",
  [r"\((p\wedge q\wedge \neg r)\vee (p\wedge \neg q\wedge r)\vee (\neg p\wedge q\wedge r)\)",
   r"\((p\wedge q\wedge r)\)",
   r"\((p\vee q\vee r)\wedge \neg(p\wedge q\wedge r)\)",
   r"\((p\wedge \neg q\wedge \neg r)\vee (\neg p\wedge q\wedge \neg r)\)"],
  [r"\((p\wedge q\wedge \neg r)\vee (p\wedge \neg q\wedge r)\vee (\neg p\wedge q\wedge r)\)",
   r"\((p\wedge q\wedge r)\)",
   r"\((p\vee q\vee r)\wedge \neg(p\wedge q\wedge r)\)",
   r"\((p\wedge \neg q\wedge \neg r)\vee (\neg p\wedge q\wedge \neg r)\)"],
  0,
  r"One conjunction per combination with exactly two true variables, joined by OR: the three terms cover \(pq\bar r\), \(p\bar q r\) and \(\bar p q r\).",
  r"حد جزئي لكل تركيب فيه متغيران صحيحان بالضبط، موصولة بـOR: الحدود الثلاثة تغطي \(pq\bar r\) و\(p\bar q r\) و\(\bar p q r\).")

q(5,
  r"From the premises \(p\vee q\), \(\neg q\vee r\) and \(\neg r\), does \(p\) follow?",
  r"من المقدمات \(p\vee q\) و\(\neg q\vee r\) و\(\neg r\)، هل يلزم \(p\)؟",
  [r"Yes: \(\neg q\) follows from \(\neg q\vee r\) and \(\neg r\), then \(p\) follows from \(p\vee q\) and \(\neg q\)",
   r"No: the premises are consistent with \(\neg p\)",
   r"Yes, but only from \(p\vee q\) alone",
   r"No: \(r\) is needed again"],
  [r"نعم: \(\neg q\) تلزم من \(\neg q\vee r\) و\(\neg r\)، ثم \(p\) تلزم من \(p\vee q\) و\(\neg q\)",
   r"لا: المقدمات متوافقة مع \(\neg p\)",
   r"نعم، لكن من \(p\vee q\) وحدها",
   r"لا: نحتاج \(r\) مرة أخرى"],
  0,
  r"\(\neg q\vee r\) with \(\neg r\) gives \(\neg q\); then \(p\vee q\) with \(\neg q\) gives \(p\). The argument is valid.",
  r"\(\neg q\vee r\) مع \(\neg r\) تعطي \(\neg q\)؛ ثم \(p\vee q\) مع \(\neg q\) تعطي \(p\). والحجة صحيحة.")

q(5,
  r"With \(p=T\), \(q=F\), \(r=T\), what is \((p\vee q)\rightarrow (q\wedge r)\)?",
  r"إذا كانت \(p=T\) و\(q=F\) و\(r=T\)، فما قيمة \((p\vee q)\rightarrow (q\wedge r)\)؟",
  [r"\(T\)", r"\(F\)", r"Undefined", r"Both \(T\) and \(F\)"],
  [r"\(T\)", r"\(F\)", r"غير معرّفة", r"\(T\) و\(F\) معًا"],
  1,
  r"\(p\vee q\) is \(T\), while \(q\wedge r\) is \(F\); a true hypothesis with a false conclusion makes the conditional false.",
  r"\(p\vee q\) تساوي \(T\)، و\(q\wedge r\) تساوي \(F\)؛ فرض صحيح مع نتيجة خاطئة يجعل الشرطية خاطئة.")

q(5,
  r"Which proposition is a contradiction?",
  r"أي عبارة تتناقض (contradiction)؟",
  [r"\(p\wedge \neg p\)", r"\(p\vee \neg p\)", r"\(p\rightarrow q\)", r"\(p\leftrightarrow q\)"],
  [r"\(p\wedge \neg p\)", r"\(p\vee \neg p\)", r"\(p\rightarrow q\)", r"\(p\leftrightarrow q\)"],
  0,
  r"\(p\wedge \neg p\) is false in every row; \(p\vee \neg p\) is a tautology and the other two are contingencies.",
  r"\(p\wedge \neg p\) خاطئة في كل الصفوف؛ و\(p\vee \neg p\) tautology، والاثنتان الأخريان contingencies.")

# ------------------------------------------------- chapter 6: MST and shortest paths
q(6,
  r"In Example 1 (seven vertices), the minimum spanning tree found by both methods costs:",
  r"في المثال الأول (سبعة رؤوس)، كلفة الشجرة الصغرى التي تصل إليها الطريقتان:",
  [r"\(16\)", r"\(15\)", r"\(14\)", r"\(17\)"],
  [r"\(16\)", r"\(15\)", r"\(14\)", r"\(17\)"],
  0,
  r"Kruskal takes \(b-d=1\), \(f-g=1\), \(a-b=2\), \(d-e=2\), \(b-g=4\), \(c-g=6\), and the cost is \(2+1+2+4+1+6=16\).",
  r"الـKruskal يأخذ \(b-d=1\) و\(f-g=1\) و\(a-b=2\) و\(d-e=2\) و\(b-g=4\) و\(c-g=6\)، والكلفة \(2+1+2+4+1+6=16\).")

q(6,
  r"In Example 2 (five vertices), which edge does Kruskal reject, and why?",
  r"في المثال الثاني (خمسة رؤوس)، أي حافة يرفضها Kruskal ولماذا؟",
  [r"\(A-C=4\), because it closes the cycle \(A-B-C\)",
   r"\(B-C=3\), because it is heavier than \(A-B\)",
   r"\(C-D=3\), because \(C\) already has two edges",
   r"\(C-E=4\), because \(E\) is already in the tree"],
  [r"\(A-C=4\)، لأنها تُغلق الدورة \(A-B-C\)",
   r"\(B-C=3\)، لأنها أثقل من \(A-B\)",
   r"\(C-D=3\)، لأن \(C\) عندها حافتان بالفعل",
   r"\(C-E=4\)، لأن \(E\) في الشجرة بالفعل"],
  0,
  r"The tree takes \(A-B=2\), \(B-C=3\), \(C-D=3\), then \(A-C=4\) is rejected as a cycle, and \(C-E=4\) completes it: cost \(12\).",
  r"الشجرة تأخذ \(A-B=2\) و\(B-C=3\) و\(C-D=3\)، ثم تُرفض \(A-C=4\) لأنها دورة، وتكملها \(C-E=4\): الكلفة \(12\).")

q(6,
  r"In Example 3 (six vertices), the cost of the minimum spanning tree is:",
  r"في المثال الثالث (ستة رؤوس)، كلفة الشجرة الصغرى:",
  [r"\(14\)", r"\(13\)", r"\(15\)", r"\(12\)"],
  [r"\(14\)", r"\(13\)", r"\(15\)", r"\(12\)"],
  0,
  r"Both methods give \(2+2+2+3+5=14\): \(A-C\), \(B-C\), \(B-E\), \(C-D\) and \(E-F\).",
  r"الطريقتان تعطيان \(2+2+2+3+5=14\): \(A-C\) و\(B-C\) و\(B-E\) و\(C-D\) و\(E-F\).")

q(6,
  r"In Example 3, the first edge Prim's algorithm takes from \(A\) is:",
  r"في المثال الثالث، أول حافة يأخذها Prim من \(A\) هي:",
  [r"\(A-C=2\)", r"\(A-B=4\)", r"\(B-C=2\)", r"\(C-D=3\)"],
  [r"\(A-C=2\)", r"\(A-B=4\)", r"\(B-C=2\)", r"\(C-D=3\)"],
  0,
  r"Prim starts from \(A\) and takes the cheapest edge leaving it, \(A-C=2\), so \(C\) enters the tree.",
  r"يبدأ Prim من \(A\) ويأخذ أرخص حافة خارجة منها \(A-C=2\)، فيدخل \(C\) الشجرة.")

q(6,
  r"In the lecture's Dijkstra table, the tentative distance to \(b\) is \(5\) after expanding \(S\). After expanding \(a\) it becomes:",
  r"في جدول Dijkstra بالمحاضرة، المسافة المؤقتة إلى \(b\) تساوي \(5\) بعد توسيع \(S\). وبعد توسيع \(a\) تصبح:",
  [r"\(3\)", r"\(4\)", r"\(5\)", r"\(\infty\)"],
  [r"\(3\)", r"\(4\)", r"\(5\)", r"\(\infty\)"],
  0,
  r"Row \(a\) of the table reads \(1,3,3,2,\infty\): \(b\) improves from \(5\) to \(1+2=3\) through \(a\).",
  r"صف \(a\) في الجدول هو \(1,3,3,2,\infty\): تتحسن \(b\) من \(5\) إلى \(1+2=3\) عن طريق \(a\).")

q(6,
  r"In the same table, the final shortest distance from \(S\) to \(e\) is:",
  r"في نفس الجدول، أقصر مسافة نهائية من \(S\) إلى \(e\) هي:",
  [r"\(3\)", r"\(4\)", r"\(5\)", r"\(6\)"],
  [r"\(3\)", r"\(4\)", r"\(5\)", r"\(6\)"],
  1,
  r"The final row reads \(1,3,3,2,4\), so \(e\) is reached at distance \(4\), through \(d\).",
  r"الصف الأخير هو \(1,3,3,2,4\)، إذن \(e\) تُبلغ بالمسافة \(4\) عن طريق \(d\).")

# ---------------------------------------------------------- chapter 7: functions
q(7,
  r"For \(f:\mathbb{Z}\to\mathbb{Z}\), \(f(x)=2x\), which is true?",
  r"للدالة \(f:\mathbb{Z}\to\mathbb{Z}\) حيث \(f(x)=2x\)، أي عبارة صحيحة؟",
  [r"Injective and surjective", r"Injective but not surjective", r"Surjective but not injective", r"Neither"],
  [r"injective وsurjective", r"injective وليست surjective", r"surjective وليست injective", r"لا هذه ولا تلك"],
  0 if False else 1,
  r"Doubling never repeats a value, so it is injective; the odd numbers are never reached, so it is not surjective.",
  r"الضرب في \(2\) لا يكرر قيمة، فهي injective؛ لكن الأعداد الفردية لا تُصاب، فهي ليست surjective.")

q(7,
  r"For \(f:\mathbb{Z}\to\mathbb{Z}\), \(f(x)=\lfloor \frac{x}{2}\rfloor\), which is true?",
  r"للدالة \(f:\mathbb{Z}\to\mathbb{Z}\) حيث \(f(x)=\lfloor \frac{x}{2}\rfloor\)، أي عبارة صحيحة؟",
  [r"Neither injective nor surjective", r"Injective but not surjective", r"Surjective but not injective", r"Bijective"],
  [r"لا injective ولا surjective", r"injective وليست surjective", r"surjective وليست injective", r"bijective"],
  2,
  r"\(f(4)=f(5)=2\), so it is not injective; every \(y\) equals \(f(2y)\), so it is surjective.",
  r"\(f(4)=f(5)=2\) فهي ليست injective؛ وكل \(y\) يساوي \(f(2y)\)، فهي surjective.")

q(7,
  r"How many bijections are there from a set of \(n\) elements to itself?",
  r"كم عدد الـbijections من مجموعة عدد عناصرها \(n\) إلى نفسها؟",
  [r"\(n!\)", r"\(n^{n}\)", r"\(2^{n}\)", r"\(n^{2}\)"],
  [r"\(n!\)", r"\(n^{n}\)", r"\(2^{n}\)", r"\(n^{2}\)"],
  0,
  r"Bijections between equal finite sets are the permutations of the elements: \(n!\) of them.",
  r"الـbijections بين مجموعتين متساويتين ومنتهيتين هي تباديل العناصر: عددها \(n!\).")

q(7,
  r"In this lecture \(\log\) is base \(2\). What is \(\log 2048\)?",
  r"في هذه المحاضرة \(\log\) أساسه \(2\). فما \(\log 2048\)؟",
  [r"\(10\)", r"\(11\)", r"\(12\)", r"\(2048\)"],
  [r"\(10\)", r"\(11\)", r"\(12\)", r"\(2048\)"],
  1,
  r"\(2^{11}=2048\), which is the lecture's proof that the logarithm is base \(2\).",
  r"\(2^{11}=2048\)، وبهذا تثبت المحاضرة أن اللوغاريتم أساسه \(2\).")

q(7,
  r"How many injective functions are there from a \(3\)-element set to a \(4\)-element set?",
  r"كم عدد الدوال الـinjective من مجموعة عدد عناصرها \(3\) إلى مجموعة عدد عناصرها \(4\)؟",
  [r"\(24\)", r"\(64\)", r"\(12\)", r"\(0\)"],
  [r"\(24\)", r"\(64\)", r"\(12\)", r"\(0\)"],
  0,
  r"\(\frac{n!}{(n-m)!}=4\cdot3\cdot2=24\): the first input has \(4\) choices, the next \(3\), the last \(2\).",
  r"\(\frac{n!}{(n-m)!}=4\cdot3\cdot2=24\): للمدخل الأول \(4\) اختيارات، ثم \(3\)، ثم \(2\).")

q(7,
  r"If \(|A|>|B|\) for finite sets, then:",
  r"إذا كان \(|A|>|B|\) لمجموعتين منتهيتين، فإن:",
  [r"No function \(A\to B\) is injective", r"No function \(A\to B\) is surjective", r"Every function \(A\to B\) is injective", r"Every function \(A\to B\) is a bijection"],
  [r"لا توجد دالة \(A\to B\) تكون injective", r"لا توجد دالة \(A\to B\) تكون surjective", r"كل دالة \(A\to B\) تكون injective", r"كل دالة \(A\to B\) تكون bijection"],
  0,
  r"More inputs than outputs forces two inputs to share an output, so injectivity is impossible; surjectivity is still possible.",
  r"مدخلات أكثر من المخرجات تفرض أن مدخلين يشتركان في مخرج، فالـinjectivity مستحيلة، أما الـsurjectivity فما زالت ممكنة.")

q(7,
  r"To prove \(4n^{2}+6n+10=O(n^{2})\) by the lecture's fast method, the constants are:",
  r"لإثبات \(4n^{2}+6n+10=O(n^{2})\) بالطريقة السريعة في المحاضرة، تكون الثوابت:",
  [r"\(C=20,\ n_{0}=1\)", r"\(C=4,\ n_{0}=1\)", r"\(C=10,\ n_{0}=1\)", r"\(C=20,\ n_{0}=10\)"],
  [r"\(C=20,\ n_{0}=1\)", r"\(C=4,\ n_{0}=1\)", r"\(C=10,\ n_{0}=1\)", r"\(C=20,\ n_{0}=10\)"],
  0,
  r"In the \(O\) direction the coefficients are added and \(n_{0}=1\) is taken: \(C=4+6+10=20\).",
  r"في اتجاه \(O\) نجمع المعاملات ونأخذ \(n_{0}=1\): إذن \(C=4+6+10=20\).")

# ------------------------------------------------------ chapter 8: number theory
q(8,
  r"The gcd by repeated subtraction stops when:",
  r"الـgcd بالطرح المتكرر يتوقف عندما:",
  [r"The two numbers become equal", r"One of them becomes \(0\)", r"Both are even", r"The remainder is \(1\)"],
  [r"يتساوى العددان", r"يصبح أحدهما \(0\)", r"يكون الاثنان زوجيين", r"يكون الباقي \(1\)"],
  0,
  r"Subtract the smaller from the larger and repeat until the two numbers are equal; that common value is the gcd.",
  r"اطرح الأصغر من الأكبر وكرر حتى يتساوى العددان؛ والقيمة المشتركة هي الـgcd.")

q(8,
  r"Using \(\phi(p_{1}p_{2})=\phi(p_{1})\phi(p_{2})\), what is \(\phi(35)\)?",
  r"باستخدام \(\phi(p_{1}p_{2})=\phi(p_{1})\phi(p_{2})\)، ما قيمة \(\phi(35)\)؟",
  [r"\(24\)", r"\(20\)", r"\(34\)", r"\(12\)"],
  [r"\(24\)", r"\(20\)", r"\(34\)", r"\(12\)"],
  0,
  r"\(35=5\times7\) with distinct primes, so \(\phi(35)=4\times6=24\).",
  r"\(35=5\times7\) عددان أوليان مختلفان، إذن \(\phi(35)=4\times6=24\).")

q(8,
  r"Extended Euclid on \(252\) and \(105\) gives which Bézout identity for \(21\)?",
  r"الـextended Euclid على \(252\) و\(105\) يعطي أي متطابقة Bézout للعدد \(21\)؟",
  [r"\(252\cdot(-2)+105\cdot 5=21\)", r"\(252\cdot 5+105\cdot(-2)=21\)", r"\(252\cdot(-2)+105\cdot(-5)=21\)", r"\(252\cdot 2+105\cdot 5=21\)"],
  [r"\(252\cdot(-2)+105\cdot 5=21\)", r"\(252\cdot 5+105\cdot(-2)=21\)", r"\(252\cdot(-2)+105\cdot(-5)=21\)", r"\(252\cdot 2+105\cdot 5=21\)"],
  0,
  r"Back-substituting \(21=105-2\cdot42\) and \(42=252-2\cdot105\) gives \(5\cdot105-2\cdot252=21\); check \(-504+525=21\).",
  r"بالتعويض الخلفي \(21=105-2\cdot42\) و\(42=252-2\cdot105\) نحصل على \(5\cdot105-2\cdot252=21\)؛ وتحقّق: \(-504+525=21\).")

q(8,
  r"Why does \(6\) have no inverse modulo \(26\)?",
  r"لماذا لا يوجد معكوس للعدد \(6\) modulo \(26\)؟",
  [r"Because \(\gcd(6,26)=2\), and an inverse exists only when the gcd is \(1\)",
   r"Because \(6\) is even",
   r"Because \(26\) is not prime",
   r"Because \(6\cdot 15=90\)"],
  [r"لأن \(\gcd(6,26)=2\)، والمعكوس يوجد فقط عندما يكون الـgcd يساوي \(1\)",
   r"لأن \(6\) عدد زوجي",
   r"لأن \(26\) ليس أوليًا",
   r"لأن \(6\cdot 15=90\)"],
  0,
  r"An inverse exists if and only if \(\gcd(a,m)=1\); every multiple of \(6\) is even and never \(\equiv 1\pmod{26}\).",
  r"المعكوس يوجد إذا وفقط إذا كان \(\gcd(a,m)=1\)؛ وكل مضاعفات \(6\) زوجية ولا تساوي \(1\pmod{26}\) أبدًا.")

q(8,
  r"In RSA with \(n=pq\) for distinct primes, \(\phi(n)\) equals:",
  r"في RSA حيث \(n=pq\) لعددين أوليين مختلفين، فإن \(\phi(n)\) تساوي:",
  [r"\((p-1)(q-1)\)", r"\(pq-1\)", r"\((p+1)(q+1)\)", r"\(p+q\)"],
  [r"\((p-1)(q-1)\)", r"\(pq-1\)", r"\((p+1)(q+1)\)", r"\(p+q\)"],
  0,
  r"The RSA steps are \(n=pq\), then \(\phi(n)=(p-1)(q-1)\), then \(e\), then \(d\), then \(m^{e}\bmod n\).",
  r"خطوات RSA هي \(n=pq\) ثم \(\phi(n)=(p-1)(q-1)\) ثم \(e\) ثم \(d\) ثم \(m^{e}\bmod n\).")

q(8,
  r"Which factorisation of \(756\) is correct?",
  r"أي تحليل للعدد \(756\) صحيح؟",
  [r"\(2^{2}\cdot 3^{3}\cdot 7\)", r"\(2^{2}\cdot 3^{2}\cdot 7\)", r"\(2\cdot 3^{3}\cdot 7\)", r"\(2^{3}\cdot 3^{2}\cdot 7\)"],
  [r"\(2^{2}\cdot 3^{3}\cdot 7\)", r"\(2^{2}\cdot 3^{2}\cdot 7\)", r"\(2\cdot 3^{3}\cdot 7\)", r"\(2^{3}\cdot 3^{2}\cdot 7\)"],
  0,
  r"\(756=2^{2}\cdot189\) and \(189=3^{3}\cdot7\), so \(756=2^{2}\cdot3^{3}\cdot7=4\cdot27\cdot7\).",
  r"\(756=2^{2}\cdot189\) و\(189=3^{3}\cdot7\)، إذن \(756=2^{2}\cdot3^{3}\cdot7=4\cdot27\cdot7\).")


def main():
    assert len(Q) == 50, len(Q)
    per = {}
    for i, item in enumerate(Q, 1):
        per[item['chapter']] = per.get(item['chapter'], 0) + 1
        for k in ('choices_en', 'choices_ar'):
            assert len(item[k]) == 4, (i, k)
        assert 0 <= item['correct_index'] < 4, i
        assert item['question_en'] and item['question_ar'], i
        assert item['explanation_en'] and item['explanation_ar'], i
    out = []
    for i, item in enumerate(Q, 1):
        item = dict(item)
        item['id'] = 'q%d' % i
        item['type'] = 'mcq'
        item['answer_mode'] = 'mcq'
        item['marks'] = 1
        out.append(item)
    json.dump(out, open(OUT, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    print('wrote', OUT, len(out), 'questions; per chapter', per)


if __name__ == '__main__':
    main()
