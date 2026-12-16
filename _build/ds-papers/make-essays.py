#!/usr/bin/env python3
"""Essay questions for Discrete Structure, written from Muse's seven section PDFs.

They live in the practice bank (assets/js/practice-questions.js), the same place
the other subjects' essay questions live: shown on the subject page, model answer
behind «عرض الحل», not marked and not on the leaderboard.
"""
import json, os, re

SITE = '/tmp/site'
P = os.path.join(SITE, 'assets/js/practice-questions.js')

E = []


def e(topic, en, ar, aen, aar, image=None, alt_en='', alt_ar=''):
    item = {'topic': topic, 'question': {'en': en, 'ar': ar},
            'modelAnswer': {'en': aen, 'ar': aar}}
    if image:
        item['image'] = image
        item['imageAlt'] = {'en': alt_en, 'ar': alt_ar}
    E.append(item)


e('sets',
  r"Explain the difference between two sets being equal and being equivalent, and between \(x\in A\) and \(\{x\}\subseteq A\). Then state the counting law for \(|A\cup B|\) and use it for \(|A|=12\), \(|B|=9\), \(|A\cap B|=4\).",
  r"اشرح الفرق بين تساوي مجموعتين وتكافؤهما، وبين \(x\in A\) و\(\{x\}\subseteq A\). ثم اذكر قانون عدّ \(|A\cup B|\) واستخدمه عند \(|A|=12\) و\(|B|=9\) و\(|A\cap B|=4\).",
  r"**Equal** means exactly the same elements, so \(A=B\) iff \(A\subseteq B\) and \(B\subseteq A\). **Equivalent** means only the same cardinality, \(|A|=|B|\); equal sets are automatically equivalent, and the converse fails, because \(\{1,2\}\) and \(\{3,4\}\) are equivalent but not equal.\n\n"
  r"**Membership is element to set**: \(x\in A\) looks for \(x\) itself among the elements. **Subset is set to set**: \(\{x\}\subseteq A\) asks whether the set containing \(x\) lies inside \(A\). The rule is: no brackets, membership; brackets, subset. So \(3\in\{1,2,3\}\) is true and \(\{3\}\subseteq\{1,2,3\}\) is true, while \(3\subseteq\{1,2,3\}\) is false.\n\n"
  r"**Counting law:** \(|A\cup B|=|A|+|B|-|A\cap B|\). Adding the two sizes counts the shared part twice, so it is subtracted once. Here \(12+9-4=17\).",
  r"**التساوي** يعني نفس العناصر بالضبط، أي \(A=B\) إذا وفقط إذا \(A\subseteq B\) و\(B\subseteq A\). و**التكافؤ** يعني تساوي عدد العناصر فقط \(|A|=|B|\)؛ والمتساويتان متكافئتان تلقائيًا، والعكس غير صحيح، لأن \(\{1,2\}\) و\(\{3,4\}\) متكافئتان وغير متساويتين.\n\n"
  r"**الانتماء من عنصر إلى مجموعة:** \(x\in A\) يبحث عن \(x\) نفسه بين العناصر. و**الاحتواء من مجموعة إلى مجموعة:** \(\{x\}\subseteq A\) يسأل هل المجموعة التي تحوي \(x\) داخل \(A\). والقاعدة: بلا أقواس انتماء، وبأقواس احتواء. فـ\(3\in\{1,2,3\}\) صحيحة و\(\{3\}\subseteq\{1,2,3\}\) صحيحة، أما \(3\subseteq\{1,2,3\}\) فخاطئة.\n\n"
  r"**قانون العدّ:** \(|A\cup B|=|A|+|B|-|A\cap B|\)؛ جمع الحجمين يعدّ الجزء المشترك مرتين فيُطرح مرة. وهنا \(12+9-4=17\).")

e('relations',
  r"State the five properties of a relation and how each one fails. Then explain why «not symmetric» does not mean antisymmetric, and why a diagonal pair breaks neither symmetry nor antisymmetry.",
  r"اذكر خواص العلاقة الخمس وكيف تفشل كل واحدة. ثم اشرح لماذا «not symmetric» لا تعني antisymmetric، ولماذا الزوج القطري لا يكسر أيًّا منهما.",
  r"**Reflexive:** \((x,x)\in R\) for all \(x\); it fails on one missing diagonal pair. **Irreflexive:** \((x,x)\notin R\) for all \(x\); it fails on one present diagonal pair. **Symmetric:** \((a,b)\) present forces \((b,a)\); it fails when a pair has no reverse. **Antisymmetric:** for \(a\ne b\), \((a,b)\) present forces \((b,a)\) absent; it fails when a pair and its reverse occur between distinct elements. **Transitive:** \((a,b)\) and \((b,c)\) force \((a,c)\); it fails when a chain lacks its shortcut. One violating case destroys any of them.\n\n"
  r"**Not symmetric** covers two situations: antisymmetric, or a mix where one link returns and another does not. Symmetric and antisymmetric are therefore not opposites; they hold together when no links join distinct elements.\n\n"
  r"**A diagonal pair** \((x,x)\) is its own reverse, so it satisfies symmetry (its reverse is present) and antisymmetry (there is no second distinct element to forbid). Transitivity is checked on chains, not on the diagonal.",
  r"**reflexive:** \((x,x)\in R\) لكل \(x\)، وتفشل بغياب زوج واحد على القطر. **irreflexive:** \((x,x)\notin R\) لكل \(x\)، وتفشل بوجود زوج واحد على القطر. **symmetric:** وجود \((a,b)\) يفرض \((b,a)\)، وتفشل إذا وُجد زوج بلا معكوس. **antisymmetric:** من أجل \(a\ne b\) وجود \((a,b)\) يفرض غياب \((b,a)\)، وتفشل إذا وُجد زوج ومعكوسه بين عنصرين مختلفين. **transitive:** \((a,b)\) و\((b,c)\) تفرضان \((a,c)\)، وتفشل إذا خلت سلسلة من اختصارها. وحالة واحدة مخالفة تكسر أيًّا منها.\n\n"
  r"**«not symmetric»** تشمل حالتين: antisymmetric، أو مزيجًا يعود فيه رابط ولا يعود آخر. فالـsymmetric والـantisymmetric ليستا متعاكستين، وتجتمعان عندما لا توجد روابط بين عناصر مختلفة.\n\n"
  r"**الزوج القطري** \((x,x)\) معكوس نفسه، فيحقق الـsymmetry (معكوسه موجود) والـantisymmetry (لا يوجد عنصر ثانٍ مختلف يُمنع). والـtransitivity تُفحص على السلاسل لا على القطر.")

e('transitive-mst',
  r"Explain how transitivity is tested with \(M_R^{2}\), and why the criterion is not \(M_R=M_R^{2}\).",
  r"اشرح كيف تُختبر الـtransitivity بـ\(M_R^{2}\)، ولماذا المعيار ليس \(M_R=M_R^{2}\).",
  r"Build \(M_R\) from the pairs with one fixed element order for rows and columns. Entry \((i,j)\) of \(M_R^{2}\) is positive exactly when some intermediary \(k\) gives \((i,k)\in R\) and \((k,j)\in R\), that is a chain \(i\to k\to j\), so the shortcut \((i,j)\) is required. Compare the positions of the positive entries of the square with the 1s of \(M_R\): every positive matched by a 1 means transitive, and a positive matched by a 0 means the shortcut is missing.\n\n"
  r"Two steps suffice because longer chains shrink: each two steps are replaced by their shortcut until one pair remains. The converse is not required — a pair in \(M_R\) that comes from no chain is harmless.\n\n"
  r"The criterion is **not** \(M_R=M_R^{2}\): an entry of the square counts the intermediaries, so it can be 2 or more, and a transitive relation with no chains has an all-zero square. Compare positions, not numeric values.",
  r"نبني \(M_R\) من الأزواج بترتيب واحد ثابت للصفوف والأعمدة. والخانة \((i,j)\) في \(M_R^{2}\) موجبة بالضبط عندما يوجد وسيط \(k\) بحيث \((i,k)\in R\) و\((k,j)\in R\)، أي سلسلة \(i\to k\to j\)، فتصبح الحاجة إلى الاختصار \((i,j)\) قائمة. ثم نقارن مواضع الخانات الموجبة في المربع بواحدات \(M_R\): كل موجب يقابله 1 يعني transitive، وكل موجب يقابله 0 يعني اختصارًا غائبًا.\n\n"
  r"ويكفي فحص خطوتين لأن السلاسل الأطول تتقلص: كل خطوتين تُستبدلان باختصارهما حتى يبقى زوج واحد. والعكس غير مطلوب، فزوج في \(M_R\) لا يأتي من سلسلة لا يضر.\n\n"
  r"والمعيار **ليس** \(M_R=M_R^{2}\): خانة المربع تعدّ الوسطاء فقد تكون 2 أو أكثر، والعلاقة الـtransitive التي بلا سلاسل مربعها أصفار. فنقارن المواضع لا القيم.")

e('trees',
  r"Explain height, depth and degree, give the values for the root and a leaf, and state the BST rule with an example of insertion.",
  r"اشرح الـheight والـdepth والـdegree، واذكر قيمتها عند الجذر وعند الـleaf، ثم اذكر قاعدة شجرة البحث الثنائية بمثال إدخال.",
  r"All three are counted in **edges**. **Height** is measured from a node down to its deepest leaf, so the root has the largest height and a leaf has height 0; the tree's height is the root's height. **Depth** is measured from the root down to the node, so the root has depth 0 and the tree's depth is the maximum depth. **Degree** is the number of direct children, so a leaf has degree 0. Depth plus height of any node never exceeds the tree's height.\n\n"
  r"**BST rule:** for every node, all values in its left subtree are \(\le\) the node and all values in its right subtree are \(>\). Equals go left. So inserting \(45,25,65,30\): 45 becomes the root; 25 \(\le 45\) goes left; 65 \(>45\) goes right; 30 \(>25\) goes right of 25. Each node is a decision point, and the insertion order fixes the shape.",
  r"الثلاثة تُقاس بـ**الحواف**. **الـheight** من العقدة نزولًا إلى أعمق leaf، فالجذر له أكبر ارتفاع والـleaf ارتفاعها 0، وارتفاع الشجرة هو ارتفاع الجذر. **والـdepth** من الجذر نزولًا إلى العقدة، فالجذر عمقه 0 وعمق الشجرة أقصى عمق. **والـdegree** عدد الأبناء المباشرين، فالـleaf درجتها 0. ومجموع عمق أي عقدة وارتفاعها لا يتجاوز ارتفاع الشجرة.\n\n"
  r"**قاعدة شجرة البحث:** عند كل عقدة، كل قيم شجرتها اليسرى \(\le\) العقدة وكل قيم اليمنى \(>\)، والمتساوية تذهب يسارًا. فإدخال \(45,25,65,30\): يصبح 45 جذرًا؛ و25 \(\le 45\) يسارًا؛ و65 \(>45\) يمينًا؛ و30 \(>25\) يمين 25. وكل عقدة نقطة قرار، وترتيب الإدخال يحدد الشكل.")

e('kruskal-prim',
  r"Compare Kruskal and Prim: where each starts, what grows, what is accepted and rejected, and when it stops. Then say why both reach the same minimum cost.",
  r"قارن بين Kruskal وPrim: من أين يبدأ كل منهما، وما الذي ينمو، وما يُقبل ويُرفض، ومتى يتوقف. ثم اشرح لماذا يصل الاثنان إلى نفس أقل كلفة.",
  r"**Kruskal** starts from all the edges sorted ascending by cost. What grows is a forest of separate parts that merge. It accepts an edge whose endpoints lie in two different parts and rejects an edge whose endpoints are already connected, because that would close a cycle. It stops at \(n-1\) accepted edges.\n\n"
  r"**Prim** starts from any single vertex, which is free and does not change the final cost. What grows is one tree. Its candidates are the frontier edges from visited to unvisited vertices; it takes the cheapest and rejects edges with both ends already visited. It stops when every vertex is visited, again at \(n-1\) edges.\n\n"
  r"Both are greedy on the same principle: the cheapest edge joining two separate groups is always safe, because any complete solution must cross between those groups and cannot do it more cheaply. Ties can give different trees with the same minimum cost, but the cost itself is unique.",
  r"**Kruskal** يبدأ من كل الحواف مرتبة تصاعديًا بالكلفة. والذي ينمو غابة أجزاء منفصلة تندمج. ويقبل الحافة التي طرفاها في جزءين مختلفين، ويرفض الحافة التي طرفاها موصولان بالفعل لأنها تُغلق دورة. ويتوقف عند \(n-1\) حافة مقبولة.\n\n"
  r"**Prim** يبدأ من أي رأس واحد، والبداية حرة ولا تغيّر الكلفة النهائية. والذي ينمو شجرة واحدة. ومرشحاته حواف الحد الفاصل من المزار إلى غير المزار؛ يأخذ الأرخص ويرفض الحواف التي طرفاها مزاران. ويتوقف عند زيارة كل الرؤوس، أيضًا عند \(n-1\) حافة.\n\n"
  r"كلاهما جشع على نفس المبدأ: أرخص حافة تصل مجموعتين منفصلتين آمنة دائمًا، لأن أي حل كامل لا بد أن يعبر بينهما ولا يستطيع ذلك بأرخص منها. والتساوي قد يعطي أشجارًا مختلفة بنفس أقل كلفة، لكن الكلفة نفسها وحيدة.")

e('dijkstra-astar',
  r"Explain Dijkstra's steps and why it needs non-negative weights. Then state the difference between A* and greedy best-first.",
  r"اشرح خطوات Dijkstra ولماذا يحتاج أوزانًا غير سالبة. ثم اذكر الفرق بين A* وgreedy best-first.",
  r"**Dijkstra:** start with \(\mathrm{dist}(S)=0\) and \(\infty\) everywhere else. Repeatedly pick the unvisited vertex with the smallest tentative distance and mark it visited — final. Relax its outgoing neighbours: keep the candidate \(\mathrm{dist}(u)+w(u,v)\) only if it is smaller than the stored distance, and record the previous vertex. Stop when the target is final, then follow the previous-vertex pointers back to \(S\) and reverse them to get the path.\n\n"
  r"**Why non-negative weights:** finalising a vertex assumes no later route can be shorter. Any other route leaves through an unvisited vertex that is already at least as far, which is only true when no edge can subtract cost. A negative edge would break that, so Dijkstra is not used there.\n\n"
  r"**A* versus greedy:** both order branches of the search tree, but A* scores \(f(n)=g(n)+h(n)\) — the exact cost paid plus the estimated remainder — while greedy uses \(f(n)=h(n)\) alone and ignores what it has already paid. The path cost is always the sum of the chosen edge weights, never \(f\).",
  r"**Dijkstra:** نبدأ بـ\(\mathrm{dist}(S)=0\) و\(\infty\) لكل الباقي. ثم نختار كل مرة الرأس غير المزار صاحب أصغر مسافة مؤقتة ونثبّته مزارًا — أي نهائيًا. ونحدّث جيرانه الخارجين: نُبقي المرشح \(\mathrm{dist}(u)+w(u,v)\) فقط إن كان أصغر من المسافة المسجلة، ونسجّل الرأس السابق. ونتوقف عند تثبيت الهدف، ثم نتبع مؤشرات الرأس السابق رجوعًا إلى \(S\) ونعكسها للحصول على المسار.\n\n"
  r"**لماذا أوزان غير سالبة:** تثبيت رأس يفترض ألا يكون هناك طريق أقصر لاحقًا. وأي طريق آخر يخرج عبر رأس غير مزار مسافته لا تقل عن مسافته، وهذا صحيح فقط إذا لم توجد حافة تطرح كلفة. والحافة السالبة تكسر ذلك، فلا يُستخدم Dijkstra معها.\n\n"
  r"**A* مقابل greedy:** كلاهما يرتب فروع شجرة البحث، لكن A* يحسب \(f(n)=g(n)+h(n)\) — الكلفة المدفوعة بالضبط زائد تقدير الباقي — أما greedy فيستخدم \(f(n)=h(n)\) وحده ويتجاهل ما دُفع. وكلفة المسار دائمًا مجموع أوزان الحواف المختارة، لا \(f\).")

e('induction',
  r"Write the induction template in order, and explain why neither the basis alone nor the step alone proves the statement.",
  r"اكتب قالب الاستقراء بالترتيب، واشرح لماذا لا يكفي الأساس وحده ولا الخطوة وحدها لإثبات العبارة.",
  r"**1. Name the statement:** «Let \(P(n)\) be: [sum of the first \(n\) terms] = [formula in \(n\)]». \(P(n)\) is a family, one statement per \(n\), with the sum as L.H.S and the formula as R.H.S.\n"
  r"**2. Basis \(P(1)\):** substitute the smallest \(n\) the claim covers into both sides, compute each side separately, compare, and state the verdict.\n"
  r"**3. Hypothesis \(P(k)\):** assume \(P(k)\) for an arbitrary \(k\), written out in full; it is a borrowed substitution rule.\n"
  r"**4. Step \(P(k+1)\):** take the new term from the general term at \(k+1\), split the sum to \(k+1\) into the sum to \(k\) plus that term, replace the bracket by the hypothesis, then simplify to the formula at \(k+1\) and compare with the R.H.S computed separately.\n"
  r"**5. Verdict and conclusion:** if both parts hold, the statement is true for all \(n\).\n\n"
  r"The basis alone proves one case only; the step alone proves «if \(P(k)\) then \(P(k+1)\)» without ever starting the chain. Together the basis is the anchor and the step the relay. Using \(P(k+1)\) inside the derivation is circular and proves nothing.",
  r"**١. تسمية العبارة:** «لتكن \(P(n)\): [مجموع أول \(n\) حدًا] = [صيغة في \(n\)]». فالـ\(P(n)\) عائلة عبارات، واحدة لكل \(n\)، والمجموع هو الطرف الأيسر والصيغة الطرف الأيمن.\n"
  r"**٢. الأساس \(P(1)\):** نعوّض أصغر \(n\) تشملها العبارة في الطرفين، ونحسب كل طرف منفصلًا، ونقارن، ونذكر الحكم.\n"
  r"**٣. الفرض \(P(k)\):** نفرض \(P(k)\) من أجل \(k\) عشوائي، مكتوبة كاملة؛ وهي قاعدة تعويض مستعارة.\n"
  r"**٤. الخطوة \(P(k+1)\):** نأخذ الحد الجديد من الحد العام عند \(k+1\)، ونقسم المجموع حتى \(k+1\) إلى مجموع حتى \(k\) زائد ذلك الحد، ونستبدل القوس بالفرض، ثم نبسّط إلى صيغة \(k+1\) ونقارن بالطرف الأيمن محسوبًا منفصلًا.\n"
  r"**٥. الحكم والنتيجة:** إذا تحقق النصفان فالعبارة صحيحة لكل \(n\).\n\n"
  r"الأساس وحده يثبت حالة واحدة؛ والخطوة وحدها تثبت «إذا \(P(k)\) فإن \(P(k+1)\)» دون أن تبدأ السلسلة. ومعًا: الأساس مرساة والخطوة تتابع. واستخدام \(P(k+1)\) داخل الاستنتاج دوري ولا يثبت شيئًا.")

e('asymptotic',
  r"Explain the five asymptotic notations and the quick method for sorting functions, with one example.",
  r"اشرح الرمزيات التقاربية الخمس والطريقة السريعة لترتيب الدوال، مع مثال.",
  r"**O** is an upper bound (a ceiling): \(f\le c\cdot g\), so \(g\) may be of the same order or bigger. **\(\Omega\)** is a lower bound (a floor): \(f\ge c\cdot g\), so \(g\) may be the same order or smaller. **\(\Theta\)** needs both bounds, so \(g\) must be the same order only. **o** is a ceiling that does not touch: \(g\) strictly bigger. **\(\omega\)** is a floor that does not touch: \(g\) strictly smaller.\n\n"
  r"**Sorting quickly:** simplify first (cancel common factors, write roots as powers, so \(\sqrt{n}=n^{1/2}\)), keep only the dominant term and drop coefficients and constants, then compare on the ladder \(1<\log n<\sqrt{n}<n<n\log n<n^{2}<n^{2}\log n<n^{3}<2^{n}<n!<n^{n}\). If still unsure, substitute \(n=1024\) so \(\log_{2}n=10\) and compare numbers.\n\n"
  r"**Example:** \(f(n)=3n^{2}+5n+2\) becomes \(n^{2}\), so \(O(n^{2})\) examples are \(n^{2}\) and above, \(\Omega(n^{2})\) examples are \(n^{2}\) and below, \(\Theta(n^{2})\) is \(n^{2}\) with lower terms added, \(o(n^{2})\) is \(n^{3}\), and \(\omega(n^{2})\) is \(n\log n\).",
  r"**O** حد أعلى (سقف): \(f\le c\cdot g\)، فقد تكون \(g\) من نفس الرتبة أو أكبر. و**\(\Omega\)** حد أدنى (أرضية): \(f\ge c\cdot g\)، فقد تكون \(g\) من نفس الرتبة أو أصغر. و**\(\Theta\)** تحتاج الحدين، فـ\(g\) من نفس الرتبة فقط. و**o** سقف لا يلامس: \(g\) أكبر تمامًا. و**\(\omega\)** أرضية لا تلامس: \(g\) أصغر تمامًا.\n\n"
  r"**الترتيب السريع:** بسّط أولًا (اختصر العوامل المشتركة واكتب الجذور كقوى، فـ\(\sqrt{n}=n^{1/2}\))، واحتفظ بالحد الغالب واسقط المعاملات والثوابت، ثم قارن على السلّم \(1<\log n<\sqrt{n}<n<n\log n<n^{2}<n^{2}\log n<n^{3}<2^{n}<n!<n^{n}\). وإن لم تتأكد عوّض \(n=1024\) فيكون \(\log_{2}n=10\) وقارن الأرقام.\n\n"
  r"**مثال:** \(f(n)=3n^{2}+5n+2\) تصبح \(n^{2}\)، فأمثلة \(O(n^{2})\) هي \(n^{2}\) وما فوق، و\(\Omega(n^{2})\) هي \(n^{2}\) وما تحت، و\(\Theta(n^{2})\) هي \(n^{2}\) مع حدود أصغر، و\(o(n^{2})\) هي \(n^{3}\)، و\(\omega(n^{2})\) هي \(n\log n\).")

e('gcd-phi',
  r"Explain the three methods for the GCD and the C# code, then state the rules for Euler's \(\phi\) with one example each.",
  r"اشرح طرق الـGCD الثلاث والكود بـC#، ثم اذكر قواعد دالة أويلر \(\phi\) مع مثال لكل قاعدة.",
  r"**GCD methods.** By factorization: take the common primes only, each with the smaller exponent, and multiply. By mod (Euclid): \(\gcd(m,n)=\gcd(m\bmod n,n)\), stopping when the remainder is 0, and then the GCD is the other number. By subtraction: \(\gcd(m,n)=\gcd(m-n,n)\), stopping when the two numbers are equal, and that number is the GCD. Also \(\gcd(0,x)=x\) and \(\gcd(1,x)=1\).\n\n"
  r"**Code** (the section's subtraction version): `static int gcd(int a, int b) { if (a == b) return a; if (a > b) return gcd(a - b, b); return gcd(a, b - a); }` — subtract the smaller from the larger until the two are equal.\n\n"
  r"**\(\phi(n)\)** counts the integers \(x<n\) with \(\gcd(n,x)=1\). For a prime, \(\phi(p)=p-1\), e.g. \(\phi(13)=12\). For a prime power, \(\phi(p^{k})=p^{k}-p^{k-1}\), e.g. \(\phi(125)=125-25=100\). For distinct primes multiplied, \(\phi(p_{1}p_{2})=\phi(p_{1})\phi(p_{2})\), e.g. \(\phi(21)=2\cdot 6=12\). In general \(\phi(n)=n\prod(1-1/p)\) over the distinct primes dividing \(n\), e.g. \(\phi(1000)=1000(1-\frac12)(1-\frac15)=400\). The rule splits only across coprime factors, never across the same base.",
  r"**طرق الـGCD.** بالتحليل: نأخذ الأعداد الأولية المشتركة فقط، كل واحد بأصغر أسه، ونضرب. وبالـmod (إقليدس): \(\gcd(m,n)=\gcd(m\bmod n,n)\) حتى يصبح الباقي 0، فيكون الـGCD هو العدد الآخر. وبالطرح: \(\gcd(m,n)=\gcd(m-n,n)\) حتى يتساوى العددان، فذلك العدد هو الـGCD. وأيضًا \(\gcd(0,x)=x\) و\(\gcd(1,x)=1\).\n\n"
  r"**الكود** (نسخة الطرح في السكشن): `static int gcd(int a, int b) { if (a == b) return a; if (a > b) return gcd(a - b, b); return gcd(a, b - a); }` — اطرح الأصغر من الأكبر حتى يتساوى العددان.\n\n"
  r"**\(\phi(n)\)** تعدّ الأعداد \(x<n\) التي \(\gcd(n,x)=1\). ولعدد أولي \(\phi(p)=p-1\)، مثل \(\phi(13)=12\). ولقوة عدد أولي \(\phi(p^{k})=p^{k}-p^{k-1}\)، مثل \(\phi(125)=125-25=100\). ولحاصل ضرب أوليين مختلفين \(\phi(p_{1}p_{2})=\phi(p_{1})\phi(p_{2})\)، مثل \(\phi(21)=2\cdot 6=12\). وبصفة عامة \(\phi(n)=n\prod(1-1/p)\) على الأولية المختلفة التي تقسم \(n\)، مثل \(\phi(1000)=1000(1-\frac12)(1-\frac15)=400\). والقاعدة تتوزع على العوامل المتبادلة الأولية فقط، لا على نفس الأساس.")

e('rsa',
  r"Write the five steps of RSA key generation and explain why the public key can be published. Encrypt \(P=5\) with \(p=3\), \(q=11\), \(e=7\).",
  r"اكتب خطوات توليد مفاتيح RSA الخمس واشرح لماذا يمكن نشر المفتاح العام. وشفّر \(P=5\) عند \(p=3\) و\(q=11\) و\(e=7\).",
  r"**Steps:** (1) choose two large distinct primes \(p\ne q\); (2) \(n=pq\); (3) \(\phi(n)=(p-1)(q-1)\); (4) choose a small \(e\) with \(1<e<\phi(n)\) and \(\gcd(e,\phi(n))=1\); (5) \(d\) is the inverse of \(e\) modulo \(\phi(n)\), that is \(d\cdot e\bmod\phi(n)=1\), found by trying \(k\) until \((\phi(n)k+1)/e\) is an integer. The public key is \((n,e)\) and the private key is \((p,q,d)\).\n\n"
  r"**Why publishing is safe:** multiplying two large primes is easy, but recovering them from \(n\) is infeasible, so \(\phi(n)\) stays hidden; without \(\phi(n)\) the inverse \(d\) cannot be computed. Locking with \(e\) is not unlocking.\n\n"
  r"**Example:** \(n=3\cdot 11=33\), \(\phi=2\cdot 10=20\), \(e=7\) with \(\gcd(7,20)=1\), and \(d=3\) since \(7\cdot 3=21\equiv1\pmod{20}\). Then \(C=P^{e}\bmod n=5^{7}\bmod 33\): \(5^{2}=25\), \(5^{4}=625\equiv31\), so \(5^{7}\equiv31\cdot25\cdot5=3875\equiv14\). The ciphertext is \(14\), and \(14^{3}\bmod33=5\) recovers the plaintext.",
  r"**الخطوات:** (١) اختيار عددين أوليين كبيرين مختلفين \(p\ne q\)؛ (٢) \(n=pq\)؛ (٣) \(\phi(n)=(p-1)(q-1)\)؛ (٤) اختيار \(e\) صغير بحيث \(1<e<\phi(n)\) و\(\gcd(e,\phi(n))=1\)؛ (٥) \(d\) هو معكوس \(e\) modulo \(\phi(n)\)، أي \(d\cdot e\bmod\phi(n)=1\)، ويُوجد بتجربة \(k\) حتى يصبح \((\phi(n)k+1)/e\) عددًا صحيحًا. والمفتاح العام \((n,e)\) والخاص \((p,q,d)\).\n\n"
  r"**لماذا النشر آمن:** ضرب عددين أوليين كبيرين سهل، أما استرجاعهما من \(n\) فمستحيل عمليًا، فيبقى \(\phi(n)\) مخفيًا؛ وبدون \(\phi(n)\) لا يمكن حساب \(d\). فالإغلاق بـ\(e\) ليس فتحًا.\n\n"
  r"**المثال:** \(n=3\cdot 11=33\)، و\(\phi=2\cdot 10=20\)، و\(e=7\) حيث \(\gcd(7,20)=1\)، و\(d=3\) لأن \(7\cdot 3=21\equiv1\pmod{20}\). ثم \(C=P^{e}\bmod n=5^{7}\bmod 33\): \(5^{2}=25\) و\(5^{4}=625\equiv31\)، إذن \(5^{7}\equiv31\cdot25\cdot5=3875\equiv14\). النص المشفّر \(14\)، و\(14^{3}\bmod33=5\) يعيد النص الأصلي.")

e('relations',
  r"The digraph shows a relation \(R\) on \(A=\{1,2,3,4\}\). Write \(R\) as a set of ordered pairs, give its matrix, and decide whether it is reflexive, symmetric, antisymmetric and transitive, with one reason for each verdict.",
  r"الـdigraph يوضح علاقة \(R\) على \(A=\{1,2,3,4\}\). اكتب \(R\) كمجموعة أزواج مرتبة، وأعطِ مصفوفتها، وحدد هل هي reflexive وsymmetric وantisymmetric وtransitive، مع سبب لكل حكم.",
  r"**Pairs:** each arrow is one pair, and the loop at \(1\) is \((1,1)\): "
  r"\[R=\{(1,1),(1,2),(2,3),(3,2),(3,4),(4,1)\}.\]" "\n\n"
  r"**Matrix:** row = start, column = destination." "\n"
  r"\[\begin{array}{c|cccc} & 1 & 2 & 3 & 4\\ \hline 1 & 1 & 1 & 0 & 0\\ 2 & 0 & 0 & 1 & 0\\ 3 & 0 & 1 & 0 & 1\\ 4 & 1 & 0 & 0 & 0\end{array}\]" "\n\n"
  r"**Reflexive?** No: only \((1,1)\) is on the diagonal, and \((2,2),(3,3),(4,4)\) are missing. It is not irreflexive either, so it is a mix." "\n\n"
  r"**Symmetric?** No: \((1,2)\in R\) but \((2,1)\notin R\)." "\n\n"
  r"**Antisymmetric?** No: \((2,3)\) and \((3,2)\) are both present between two distinct elements." "\n\n"
  r"**Transitive?** No: \((1,2)\) and \((2,3)\) are present but \((1,3)\notin R\), so a chain lacks its shortcut.",
  r"**الأزواج:** كل سهم زوج واحد، والـloop عند \(1\) هو \((1,1)\): "
  r"\[R=\{(1,1),(1,2),(2,3),(3,2),(3,4),(4,1)\}.\]" "\n\n"
  r"**المصفوفة:** الصف البداية والعمود النهاية." "\n"
  r"\[\begin{array}{c|cccc} & 1 & 2 & 3 & 4\\ \hline 1 & 1 & 1 & 0 & 0\\ 2 & 0 & 0 & 1 & 0\\ 3 & 0 & 1 & 0 & 1\\ 4 & 1 & 0 & 0 & 0\end{array}\]" "\n\n"
  r"**reflexive؟** لا: الموجود على القطر \((1,1)\) فقط، و\((2,2),(3,3),(4,4)\) غائبة. وهي ليست irreflexive أيضًا، فهي مزيج." "\n\n"
  r"**symmetric؟** لا: \((1,2)\in R\) لكن \((2,1)\notin R\)." "\n\n"
  r"**antisymmetric؟** لا: \((2,3)\) و\((3,2)\) موجودان بين عنصرين مختلفين." "\n\n"
  r"**transitive؟** لا: \((1,2)\) و\((2,3)\) موجودان و\((1,3)\notin R\)، فسلسلة بلا اختصار.",
  image='assets/papers/ds-relation-digraph.svg',
  alt_en='A digraph on the nodes 1, 2, 3 and 4: a loop at 1, and arrows 1 to 2, 2 to 3, 3 to 2, 3 to 4 and 4 to 1.',
  alt_ar='digraph على العقد 1 و2 و3 و4: loop عند 1، وأسهم من 1 إلى 2 ومن 2 إلى 3 ومن 3 إلى 2 ومن 3 إلى 4 ومن 4 إلى 1.')

e('trees',
  r"For the binary tree shown, list the leaves, give the height of the tree and the depth of every node counting the root at depth 0, then write the inorder, preorder and postorder traversals.",
  r"للشجرة الثنائية الموضحة، اذكر الـleaves، وارتفاع الشجرة، وعمق كل عقدة بعدّ الجذر عند depth 0، ثم اكتب المرور inorder وpreorder وpostorder.",
  r"**Leaves:** \(2,6,10,14\), the nodes with no children." "\n\n"
  r"**Depths** (root at 0): \(8\) at \(0\); \(4,12\) at \(1\); \(2,6,10,14\) at \(2\). The height is the largest depth, so \(2\)." "\n\n"
  r"**Inorder** (left, root, right): \(2,4,6,8,10,12,14\), ascending because the tree is a BST." "\n"
  r"**Preorder** (root, left, right): \(8,4,2,6,12,10,14\)." "\n"
  r"**Postorder** (left, right, root): \(2,6,4,10,14,12,8\).",
  r"**الـleaves:** \(2,6,10,14\)، وهي العقد التي بلا أبناء." "\n\n"
  r"**الأعماق** (الجذر عند 0): \(8\) عند \(0\)؛ و\(4,12\) عند \(1\)؛ و\(2,6,10,14\) عند \(2\). والارتفاع أكبر عمق، فهو \(2\)." "\n\n"
  r"**inorder** (يسار، جذر، يمين): \(2,4,6,8,10,12,14\)، تصاعديًا لأن الشجرة BST." "\n"
  r"**preorder** (جذر، يسار، يمين): \(8,4,2,6,12,10,14\)." "\n"
  r"**postorder** (يسار، يمين، جذر): \(2,6,4,10,14,12,8\).",
  image='assets/papers/ds-tree-traversal.svg',
  alt_en='A binary tree: 8 at the root, 4 and 12 below it, then 2 and 6 under 4, and 10 and 14 under 12.',
  alt_ar='شجرة ثنائية: 8 جذر، وتحته 4 و12، ثم 2 و6 تحت 4، و10 و14 تحت 12.')

e('kruskal-prim',
  r"From the weighted graph shown, run Kruskal and Prim from \(a\), list the edges each one accepts and the edges it rejects, and give the total cost.",
  r"من الرسم الموزون الموضح، شغّل Kruskal وPrim من \(a\)، واذكر الحواف التي يقبلها كل منهما والحواف التي يرفضها، وأعطِ الكلفة الكلية.",
  r"**Kruskal** sorts the edges: \(a-b=2\), \(d-e=2\), \(a-c=3\), \(b-d=3\), \(d-f=3\), \(b-e=4\), \(c-e=4\), \(b-c=5\), \(e-f=5\). It takes \(a-b\), \(d-e\), \(a-c\), \(b-d\), \(d-f\), and six vertices are then joined by five edges. The rest are rejected as cycles: \(b-e\) and \(c-e\) close \(b-d-e\) together with \(d-e\), and \(b-c\) closes \(a-b-c\) together with \(a-c\)." "\n\n"
  r"**Prim from \(a\):** \(a-b=2\), \(a-c=3\), then \(b-d=3\), then \(d-e=2\), then \(d-f=3\); every other edge has both ends already inside the tree." "\n\n"
  r"**Cost:** \(2+2+3+3+3=13\), and both methods give the same tree.",
  r"**Kruskal** يرتب الحواف: \(a-b=2\)، \(d-e=2\)، \(a-c=3\)، \(b-d=3\)، \(d-f=3\)، \(b-e=4\)، \(c-e=4\)، \(b-c=5\)، \(e-f=5\). ويأخذ \(a-b\) و\(d-e\) و\(a-c\) و\(b-d\) و\(d-f\)، فتصبح الرؤوس الستة موصولة بخمس حواف. والباقي يُرفض لأنه يُغلق دورات: \(b-e\) و\(c-e\) تُغلقان \(b-d-e\) مع \(d-e\)، و\(b-c\) تُغلق \(a-b-c\) مع \(a-c\)." "\n\n"
  r"**Prim من \(a\):** \(a-b=2\) ثم \(a-c=3\) ثم \(b-d=3\) ثم \(d-e=2\) ثم \(d-f=3\)؛ وكل حافة أخرى طرفاها داخل الشجرة بالفعل." "\n\n"
  r"**الكلفة:** \(2+2+3+3+3=13\)، والطريقتان تعطيان نفس الشجرة.",
  image='assets/papers/ds-mst.svg',
  alt_en='A weighted graph on the vertices a to f: a-b 2, a-c 3, b-c 5, b-d 3, b-e 4, c-e 4, d-e 2, d-f 3, e-f 5.',
  alt_ar='رسم موزون على الرؤوس a إلى f: a-b 2، a-c 3، b-c 5، b-d 3، b-e 4، c-e 4، d-e 2، d-f 3، e-f 5.')


def main():
    src = open(P, encoding='utf-8').read()
    i = src.find('var DATA = ')
    j = src.find(';\n', i)
    data = json.loads(src[i + len('var DATA = '):j])
    items = []
    for n, item in enumerate(E, 1):
        q = {
            'key': 'discrete-structure/essay/%d' % n,
            'mode': 'essay',
            'marks': 5,
            'topic': item['topic'],
            'question': item['question'],
            'modelAnswer': item['modelAnswer'],
        }
        if item.get('image'):
            q['image'] = item['image']
            q['imageAlt'] = item['imageAlt']
        items.append(q)
    data['discrete-structure'] = items
    out = src[:i] + 'var DATA = ' + json.dumps(data, ensure_ascii=False, separators=(',', ':')) + src[j:]
    open(P, 'w', encoding='utf-8').write(out)
    print('wrote %d essay questions for discrete-structure; bank now has %s'
          % (len(items), {k: len(v) for k, v in data.items()}))


if __name__ == '__main__':
    main()
