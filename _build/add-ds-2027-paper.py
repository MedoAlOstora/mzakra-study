#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Add the 2027 Discrete Structures final paper to the site.

The paper as printed (2 pages, 3 questions, 60 marks), its three figures drawn
into assets/papers, and model answers worked out from the paper and the
subject's own lectures. Essay only, so it lives in subject.papers like the
2026 and 2025 papers: reveal-only answers, no marks, no leaderboard.
"""
import json
import os

SITE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CONTENT = os.path.join(SITE, 'assets/js/content.js')


def q(no, en, ar, ans_en, ans_ar, image=None):
    d = {
        'key': 'discrete-structure/ds-2027/q' + no.replace('.', ''),
        'no': no,
        'type': 'essay',
        'question': {'ar': ar, 'en': en},
        'modelAnswer': {'ar': ans_ar, 'en': ans_en},
    }
    if image:
        d['image'] = image
    return d


# --- Q1 ---------------------------------------------------------------
q1a_en = ("Let \\(U=\\{1,2,3,4,5,6\\}\\), \\(A=\\{1,2,3\\}\\) and \\(B=\\{2,3,4,5\\}\\). "
          "Find: \\(A\\cup B\\), \\(A\\cap B\\), \\(A-B\\) and the complement of \\(A\\). (8 marks)")
q1a_ar = ("لتكن \\(U=\\{1,2,3,4,5,6\\}\\) و \\(A=\\{1,2,3\\}\\) و \\(B=\\{2,3,4,5\\}\\). "
          "أوجد: \\(A\\cup B\\) و \\(A\\cap B\\) و \\(A-B\\) ومتممة \\(A\\). (٨ درجات)")

q1a_ans_en = (
    "**Union.** Every element that is in \\(A\\) or in \\(B\\):\n\n"
    "\\[A\\cup B=\\{1,2,3,4,5\\}\\]\n\n"
    "**Intersection.** Only the shared elements:\n\n"
    "\\[A\\cap B=\\{2,3\\}\\]\n\n"
    "**Difference.** What is in \\(A\\) and not in \\(B\\):\n\n"
    "\\[A-B=\\{1\\}\\]\n\n"
    "**Complement.** What is in \\(U\\) and not in \\(A\\):\n\n"
    "\\[A'=U-A=\\{4,5,6\\}\\]"
)
q1a_ans_ar = (
    "**الاتحاد.** كل عنصر موجود في \\(A\\) أو في \\(B\\):\n\n"
    "\\[A\\cup B=\\{1,2,3,4,5\\}\\]\n\n"
    "**التقاطع.** العناصر المشتركة فقط:\n\n"
    "\\[A\\cap B=\\{2,3\\}\\]\n\n"
    "**الفرق.** اللي في \\(A\\) ومش في \\(B\\):\n\n"
    "\\[A-B=\\{1\\}\\]\n\n"
    "**المتممة.** اللي في \\(U\\) ومش في \\(A\\):\n\n"
    "\\[A'=U-A=\\{4,5,6\\}\\]"
)

q1b_en = ("Let \\(A=\\{1,2,3\\}\\). For each relation below, state whether it is reflexive, "
          "irreflexive, symmetric, antisymmetric and transitive. Give a reason for each answer. (12 marks)\n\n"
          "\\(R_1=\\{(1,1),(2,2),(3,3),(1,2),(2,1)\\}\\)\n\n"
          "\\(R_2=\\{(1,2),(2,3),(1,3)\\}\\)\n\n"
          "\\(R_3=\\{(1,1),(2,2),(3,3),(1,2),(2,3),(1,3)\\}\\)")
q1b_ar = ("لتكن \\(A=\\{1,2,3\\}\\). لكل علاقة من العلاقات التالية، حدد إن كانت انعكاسية أو لا انعكاسية "
          "أو متماثلة أو غير متماثلة أو متعدية، مع ذكر السبب لكل إجابة. (١٢ درجة)\n\n"
          "\\(R_1=\\{(1,1),(2,2),(3,3),(1,2),(2,1)\\}\\)\n\n"
          "\\(R_2=\\{(1,2),(2,3),(1,3)\\}\\)\n\n"
          "\\(R_3=\\{(1,1),(2,2),(3,3),(1,2),(2,3),(1,3)\\}\\)")

q1b_table_en = (
    "| Relation | Reflexive | Irreflexive | Symmetric | Antisymmetric | Transitive |\n"
    "| --- | --- | --- | --- | --- | --- |\n"
    "| \\(R_1\\) | Yes | No | Yes | No | Yes |\n"
    "| \\(R_2\\) | No | Yes | No | Yes | Yes |\n"
    "| \\(R_3\\) | Yes | No | No | Yes | Yes |"
)
q1b_table_ar = (
    "| العلاقة | انعكاسية | لا انعكاسية | متماثلة | غير متماثلة | متعدية |\n"
    "| --- | --- | --- | --- | --- | --- |\n"
    "| \\(R_1\\) | نعم | لا | نعم | لا | نعم |\n"
    "| \\(R_2\\) | لا | نعم | لا | نعم | نعم |\n"
    "| \\(R_3\\) | نعم | لا | لا | نعم | نعم |"
)

q1b_ans_en = (
    q1b_table_en + "\n\n"
    "**\\(R_1\\)**\n\n"
    "- Reflexive: yes, \\((1,1)\\), \\((2,2)\\) and \\((3,3)\\) are all there.\n"
    "- Irreflexive: no, because it contains pairs of the form \\((x,x)\\).\n"
    "- Symmetric: yes, the only off-diagonal pairs are \\((1,2)\\) and \\((2,1)\\), and each has its reverse.\n"
    "- Antisymmetric: no, \\((1,2)\\) and \\((2,1)\\) are both there with \\(1\\ne2\\).\n"
    "- Transitive: yes, \\((1,2)\\) with \\((2,1)\\) gives \\((1,1)\\), which is present.\n\n"
    "**\\(R_2\\)**\n\n"
    "- Reflexive: no, none of \\((1,1)\\), \\((2,2)\\), \\((3,3)\\) is there.\n"
    "- Irreflexive: yes, no pair of the form \\((x,x)\\).\n"
    "- Symmetric: no, \\((1,2)\\) is there and \\((2,1)\\) is not.\n"
    "- Antisymmetric: yes, no pair and its reverse appear together for two different elements.\n"
    "- Transitive: yes, \\((1,2)\\) with \\((2,3)\\) gives \\((1,3)\\), which is present.\n\n"
    "**\\(R_3\\)**\n\n"
    "- Reflexive: yes, every \\((x,x)\\) is there.\n"
    "- Irreflexive: no, because it contains pairs of the form \\((x,x)\\).\n"
    "- Symmetric: no, \\((1,2)\\) is there and \\((2,1)\\) is not.\n"
    "- Antisymmetric: yes, no pair and its reverse appear together for two different elements.\n"
    "- Transitive: yes, \\((1,2)\\) with \\((2,3)\\) gives \\((1,3)\\), which is present."
)
q1b_ans_ar = (
    q1b_table_ar + "\n\n"
    "**\\(R_1\\)**\n\n"
    "- انعكاسية: نعم، لأن \\((1,1)\\) و \\((2,2)\\) و \\((3,3)\\) كلهم موجودين.\n"
    "- لا انعكاسية: لا، لأن فيها أزواج من الشكل \\((x,x)\\).\n"
    "- متماثلة: نعم، الأزواج اللي مش على القطر هي \\((1,2)\\) و \\((2,1)\\) وكل واحد معاه عكسه.\n"
    "- غير متماثلة: لا، \\((1,2)\\) و \\((2,1)\\) موجودين مع بعض و \\(1\\ne2\\).\n"
    "- متعدية: نعم، \\((1,2)\\) مع \\((2,1)\\) بيدي \\((1,1)\\) وهو موجود.\n\n"
    "**\\(R_2\\)**\n\n"
    "- انعكاسية: لا، مفيش ولا واحد من \\((1,1)\\) و \\((2,2)\\) و \\((3,3)\\).\n"
    "- لا انعكاسية: نعم، مفيش أي زوج من الشكل \\((x,x)\\).\n"
    "- متماثلة: لا، \\((1,2)\\) موجودة و \\((2,1)\\) مش موجودة.\n"
    "- غير متماثلة: نعم، مفيش زوج وعكسه مع بعض لعنصرين مختلفين.\n"
    "- متعدية: نعم، \\((1,2)\\) مع \\((2,3)\\) بيدي \\((1,3)\\) وهو موجود.\n\n"
    "**\\(R_3\\)**\n\n"
    "- انعكاسية: نعم، كل \\((x,x)\\) موجود.\n"
    "- لا انعكاسية: لا، لأن فيها أزواج من الشكل \\((x,x)\\).\n"
    "- متماثلة: لا، \\((1,2)\\) موجودة و \\((2,1)\\) مش موجودة.\n"
    "- غير متماثلة: نعم، مفيش زوج وعكسه مع بعض لعنصرين مختلفين.\n"
    "- متعدية: نعم، \\((1,2)\\) مع \\((2,3)\\) بيدي \\((1,3)\\) وهو موجود."
)

# --- Q2 ---------------------------------------------------------------
q2a_en = ("Use **Dijkstra's algorithm** on the directed graph in Figure 1 to find the shortest distance "
          "from vertex A to every other vertex. Show a table of the distances at each step, and give the "
          "shortest path from A to F. (7 marks)")
q2a_ar = ("استخدم **خوارزمية دايكسترا** على الرسم الموجّه في الشكل ١ لإيجاد أقصر مسافة من الرأس A إلى كل رأس آخر. "
          "اعرض جدولًا بالمسافات عند كل خطوة، واذكر أقصر مسار من A إلى F. (٧ درجات)")

q2a_table_en = (
    "| Step | Settled | A | B | C | D | E | F |\n"
    "| --- | --- | --- | --- | --- | --- | --- | --- |\n"
    "| 0 | — | 0 | ∞ | ∞ | ∞ | ∞ | ∞ |\n"
    "| 1 | A = 0 | 0 | 4 | 2 | ∞ | ∞ | ∞ |\n"
    "| 2 | C = 2 | 0 | 3 | 2 | 10 | 12 | ∞ |\n"
    "| 3 | B = 3 | 0 | 3 | 2 | 8 | 12 | ∞ |\n"
    "| 4 | D = 8 | 0 | 3 | 2 | 8 | 10 | 14 |\n"
    "| 5 | E = 10 | 0 | 3 | 2 | 8 | 10 | 12 |\n"
    "| 6 | F = 12 | 0 | 3 | 2 | 8 | 10 | 12 |"
)
q2a_table_ar = (
    "| الخطوة | المثبَّت | A | B | C | D | E | F |\n"
    "| --- | --- | --- | --- | --- | --- | --- | --- |\n"
    "| ٠ | — | 0 | ∞ | ∞ | ∞ | ∞ | ∞ |\n"
    "| ١ | A = 0 | 0 | 4 | 2 | ∞ | ∞ | ∞ |\n"
    "| ٢ | C = 2 | 0 | 3 | 2 | 10 | 12 | ∞ |\n"
    "| ٣ | B = 3 | 0 | 3 | 2 | 8 | 12 | ∞ |\n"
    "| ٤ | D = 8 | 0 | 3 | 2 | 8 | 10 | 14 |\n"
    "| ٥ | E = 10 | 0 | 3 | 2 | 8 | 10 | 12 |\n"
    "| ٦ | F = 12 | 0 | 3 | 2 | 8 | 10 | 12 |"
)

q2a_ans_en = (
    q2a_table_en + "\n\n"
    "**How the numbers move**\n\n"
    "- From A: \\(B=4\\) and \\(C=2\\), so \\(C=2\\) is the smallest and gets settled.\n"
    "- From C: \\(B=\\min(4,\\,2+1)=3\\), \\(D=2+8=10\\), \\(E=2+10=12\\); \\(B=3\\) gets settled.\n"
    "- From B: \\(D=\\min(10,\\,3+5)=8\\), so \\(D=8\\) gets settled.\n"
    "- From D: \\(E=\\min(12,\\,8+2)=10\\) and \\(F=8+6=14\\); \\(E=10\\) gets settled.\n"
    "- From E: \\(F=\\min(14,\\,10+2)=12\\), so \\(F=12\\) gets settled.\n\n"
    "**Shortest distances from A**\n\n"
    "\\(A=0\\), \\(B=3\\), \\(C=2\\), \\(D=8\\), \\(E=10\\), \\(F=12\\).\n\n"
    "**Shortest path A to F**\n\n"
    "\\[A\\to C\\to B\\to D\\to E\\to F\\]\n\n"
    "Its cost is \\(2+1+5+2+2=12\\), the same as the table."
)
q2a_ans_ar = (
    q2a_table_ar + "\n\n"
    "**إزاي الأرقام بتتغير**\n\n"
    "- من A: \\(B=4\\) و \\(C=2\\)، فأصغر قيمة \\(C=2\\) وبتتثبت.\n"
    "- من C: \\(B=\\min(4,\\,2+1)=3\\)، و \\(D=2+8=10\\)، و \\(E=2+10=12\\)؛ فبتتثبت \\(B=3\\).\n"
    "- من B: \\(D=\\min(10,\\,3+5)=8\\)، فبتتثبت \\(D=8\\).\n"
    "- من D: \\(E=\\min(12,\\,8+2)=10\\) و \\(F=8+6=14\\)؛ فبتتثبت \\(E=10\\).\n"
    "- من E: \\(F=\\min(14,\\,10+2)=12\\)، فبتتثبت \\(F=12\\).\n\n"
    "**أقصر المسافات من A**\n\n"
    "\\(A=0\\)، \\(B=3\\)، \\(C=2\\)، \\(D=8\\)، \\(E=10\\)، \\(F=12\\).\n\n"
    "**أقصر مسار من A إلى F**\n\n"
    "\\[A\\to C\\to B\\to D\\to E\\to F\\]\n\n"
    "تكلفته \\(2+1+5+2+2=12\\)، وهي نفس قيمة الجدول."
)

q2b_en = ("Use **Prim's algorithm**, starting from vertex A, to find the minimum spanning tree. "
          "List the edges in the order they are added, and give the total weight. (4 marks)")
q2b_ar = ("استخدم **خوارزمية بريم** بداية من الرأس A لإيجاد الشجرة الممتدة الصغرى. "
          "اذكر الحواف بترتيب إضافتها، وأوجد الوزن الكلي. (٤ درجات)")

q2b_ans_en = (
    "| Step | Tree so far | Cheapest edge leaving the tree | Added | Weight |\n"
    "| --- | --- | --- | --- | --- |\n"
    "| 1 | {A} | A–C (2), A–B (4) | A–C | 2 |\n"
    "| 2 | {A, C} | C–E (3), A–B (4), B–C (5) | C–E | 3 |\n"
    "| 3 | {A, C, E} | A–B (4), B–C (5), D–E (6), E–F (8) | A–B | 4 |\n"
    "| 4 | {A, B, C, E} | D–E (6), E–F (8), B–D (10) | D–E | 6 |\n"
    "| 5 | {A, B, C, D, E} | E–F (8), D–F (11) | E–F | 8 |\n\n"
    "**Edges in order:** A–C, C–E, A–B, D–E, E–F.\n\n"
    "**Total weight:** \\(2+3+4+6+8=23\\)."
)
q2b_ans_ar = (
    "| الخطوة | الشجرة لحد دلوقتي | أرخص حافة طالعة من الشجرة | الحافة المضافة | الوزن |\n"
    "| --- | --- | --- | --- | --- |\n"
    "| ١ | {A} | A–C (2)، A–B (4) | A–C | 2 |\n"
    "| ٢ | {A, C} | C–E (3)، A–B (4)، B–C (5) | C–E | 3 |\n"
    "| ٣ | {A, C, E} | A–B (4)، B–C (5)، D–E (6)، E–F (8) | A–B | 4 |\n"
    "| ٤ | {A, B, C, E} | D–E (6)، E–F (8)، B–D (10) | D–E | 6 |\n"
    "| ٥ | {A, B, C, D, E} | E–F (8)، D–F (11) | E–F | 8 |\n\n"
    "**الحواف بالترتيب:** A–C، C–E، A–B، D–E، E–F.\n\n"
    "**الوزن الكلي:** \\(2+3+4+6+8=23\\)."
)

q2c_en = ("Use **Kruskal's algorithm** to find the minimum spanning tree. "
          "List the edges in the order they are added, and give the total weight. (4 marks)")
q2c_ar = ("استخدم **خوارزمية كروسكال** لإيجاد الشجرة الممتدة الصغرى. "
          "اذكر الحواف بترتيب إضافتها، وأوجد الوزن الكلي. (٤ درجات)")

q2c_ans_en = (
    "| Edge (cheapest first) | Weight | Decision | Why |\n"
    "| --- | --- | --- | --- |\n"
    "| A–C | 2 | Add | — |\n"
    "| C–E | 3 | Add | — |\n"
    "| A–B | 4 | Add | B is still outside the tree |\n"
    "| B–C | 5 | Reject | it closes the cycle A–C–B–A |\n"
    "| D–E | 6 | Add | — |\n"
    "| E–F | 8 | Add | fifth edge, the tree is complete |\n\n"
    "**Edges in order:** A–C, C–E, A–B, D–E, E–F.\n\n"
    "**Total weight:** \\(2+3+4+6+8=23\\).\n\n"
    "Prim and Kruskal end on the same tree, so the weight is the same: 23."
)
q2c_ans_ar = (
    "| الحافة (من الأرخص) | الوزن | القرار | السبب |\n"
    "| --- | --- | --- | --- |\n"
    "| A–C | 2 | نضيف | — |\n"
    "| C–E | 3 | نضيف | — |\n"
    "| A–B | 4 | نضيف | B لسه برّه الشجرة |\n"
    "| B–C | 5 | نرفض | لأنها تعمل الدورة A–C–B–A |\n"
    "| D–E | 6 | نضيف | — |\n"
    "| E–F | 8 | نضيف | الحافة الخامسة، والشجرة اكتملت |\n\n"
    "**الحواف بالترتيب:** A–C، C–E، A–B، D–E، E–F.\n\n"
    "**الوزن الكلي:** \\(2+3+4+6+8=23\\).\n\n"
    "بريم وكروسكال وصلا لنفس الشجرة، فالوزن واحد: 23."
)

q2d_en = ("Write the **inorder**, **preorder** and **postorder** traversals of the binary tree in Figure 3. (5 marks)")
q2d_ar = ("اكتب نتائج المرور **inorder** و **preorder** و **postorder** للشجرة الثنائية في الشكل ٣. (٥ درجات)")

q2d_ans_en = (
    "The tree: A is the root, B its left child and C its right child; B has D (left) and E (right); "
    "E has G as its left child; C has F as its right child.\n\n"
    "**Inorder (left, root, right)**\n\n"
    "\\[D\\to B\\to G\\to E\\to A\\to C\\to F\\]\n\n"
    "**Preorder (root, left, right)**\n\n"
    "\\[A\\to B\\to D\\to E\\to G\\to C\\to F\\]\n\n"
    "**Postorder (left, right, root)**\n\n"
    "\\[D\\to G\\to E\\to B\\to F\\to C\\to A\\]"
)
q2d_ans_ar = (
    "الشجرة: A هي الجذر، و B ابنها الشمال و C ابنها اليمين؛ و B لها D (شمال) و E (يمين)؛ "
    "و E لها G ابن شمال؛ و C لها F ابن يمين.\n\n"
    "**inorder (شمال ← جذر ← يمين)**\n\n"
    "\\[D\\to B\\to G\\to E\\to A\\to C\\to F\\]\n\n"
    "**preorder (جذر ← شمال ← يمين)**\n\n"
    "\\[A\\to B\\to D\\to E\\to G\\to C\\to F\\]\n\n"
    "**postorder (شمال ← يمين ← جذر)**\n\n"
    "\\[D\\to G\\to E\\to B\\to F\\to C\\to A\\]"
)

# --- Q3 ---------------------------------------------------------------
q3a_en = "Use the **Euclidean algorithm** to find \\(\\gcd(252,105)\\). Show every step. (3 marks)"
q3a_ar = "استخدم **الخوارزمية الإقليدية** لإيجاد \\(\\gcd(252,105)\\). اعرض كل خطوة. (٣ درجات)"

q3a_ans_en = (
    "\\[252=2\\times105+42\\]\n"
    "\\[105=2\\times42+21\\]\n"
    "\\[42=2\\times21+0\\]\n\n"
    "The last non-zero remainder is 21, so \\(\\gcd(252,105)=21\\)."
)
q3a_ans_ar = (
    "\\[252=2\\times105+42\\]\n"
    "\\[105=2\\times42+21\\]\n"
    "\\[42=2\\times21+0\\]\n\n"
    "آخر باقٍ غير صفري هو 21، إذن \\(\\gcd(252,105)=21\\)."
)

q3b_en = ("Find **Euler's function** \\(\\varphi(n)\\) for: (1) \\(\\varphi(17)\\), (2) \\(\\varphi(35)\\), "
          "(3) \\(\\varphi(36)\\). (4 marks)")
q3b_ar = ("أوجد **دالة أويلر** \\(\\varphi(n)\\) لكل من: (١) \\(\\varphi(17)\\)، (٢) \\(\\varphi(35)\\)، "
          "(٣) \\(\\varphi(36)\\). (٤ درجات)")

q3b_ans_en = (
    "**(1) \\(\\varphi(17)\\):** 17 is prime, so every number from 1 to 16 is coprime with it.\n\n"
    "\\[\\varphi(17)=17-1=16\\]\n\n"
    "**(2) \\(\\varphi(35)\\):** \\(35=5\\times7\\), two different primes.\n\n"
    "\\[\\varphi(35)=\\varphi(5)\\times\\varphi(7)=4\\times6=24\\]\n\n"
    "**(3) \\(\\varphi(36)\\):** \\(36=2^2\\times3^2\\), so the distinct primes are 2 and 3.\n\n"
    "\\[\\varphi(36)=36\\left(1-\\tfrac12\\right)\\left(1-\\tfrac13\\right)"
    "=36\\times\\tfrac12\\times\\tfrac23=12\\]"
)
q3b_ans_ar = (
    "**(١) \\(\\varphi(17)\\):** العدد 17 أولي، فكل الأعداد من 1 إلى 16 أولية معاه.\n\n"
    "\\[\\varphi(17)=17-1=16\\]\n\n"
    "**(٢) \\(\\varphi(35)\\):** \\(35=5\\times7\\)، عددان أوليان مختلفان.\n\n"
    "\\[\\varphi(35)=\\varphi(5)\\times\\varphi(7)=4\\times6=24\\]\n\n"
    "**(٣) \\(\\varphi(36)\\):** \\(36=2^2\\times3^2\\)، فالعوامل الأولية المختلفة هي 2 و 3.\n\n"
    "\\[\\varphi(36)=36\\left(1-\\tfrac12\\right)\\left(1-\\tfrac13\\right)"
    "=36\\times\\tfrac12\\times\\tfrac23=12\\]"
)

q3c_en = ("**RSA:** let \\(p=5\\), \\(q=11\\) and the public key \\(e=3\\). (7 marks)\n\n"
          "1. Find \\(n\\) and \\(\\varphi(n)\\).\n"
          "2. Find the private key \\(d\\), where \\(e\\times d\\equiv1\\pmod{\\varphi(n)}\\).\n"
          "3. Encrypt the message \\(M=9\\) using \\(C=M^e\\bmod n\\).\n"
          "4. Show how the receiver decrypts \\(C\\) to get \\(M\\) back.")
q3c_ar = ("**RSA:** لتكن \\(p=5\\) و \\(q=11\\) والمفتاح العام \\(e=3\\). (٧ درجات)\n\n"
          "١. أوجد \\(n\\) و \\(\\varphi(n)\\).\n"
          "٢. أوجد المفتاح الخاص \\(d\\) بحيث \\(e\\times d\\equiv1\\pmod{\\varphi(n)}\\).\n"
          "٣. شفّر الرسالة \\(M=9\\) باستخدام \\(C=M^e\\bmod n\\).\n"
          "٤. بيّن كيف يفك المستقبل \\(C\\) ليحصل على \\(M\\) مرة أخرى.")

q3c_ans_en = (
    "**1) The modulus and \\(\\varphi(n)\\)**\n\n"
    "\\[n=p\\times q=5\\times11=55\\]\\[\\varphi(n)=(p-1)(q-1)=4\\times10=40\\]\n\n"
    "**2) The private key \\(d\\)**\n\n"
    "We need \\(3d\\equiv1\\pmod{40}\\), that is \\(3d=1+40k\\). At \\(k=2\\), \\(3d=81\\), so \\(d=27\\).\n\n"
    "\\[3\\times27=81=2\\times40+1\\]\n\n"
    "Public key \\((n=55,\\ e=3)\\), private key \\((n=55,\\ d=27)\\).\n\n"
    "**3) Encryption**\n\n"
    "\\[C=9^3\\bmod55=729\\bmod55=14\\] because \\(13\\times55=715\\) and \\(729-715=14\\).\n\n"
    "**4) Decryption**\n\n"
    "\\[M=C^d\\bmod n=14^{27}\\bmod55\\]\n\n"
    "Square and multiply, with \\(27=16+8+2+1\\):\n\n"
    "\\[14^1=14,\\quad 14^2=196\\equiv31,\\quad 14^4=31^2=961\\equiv26,\\]"
    "\\[14^8=26^2=676\\equiv16,\\quad 14^{16}=16^2=256\\equiv36\\]\n\n"
    "\\[14^{27}=14^{16}\\times14^8\\times14^2\\times14^1\\]\n"
    "\\[36\\times16=576\\equiv26,\\quad 26\\times31=806\\equiv36,\\quad 36\\times14=504\\equiv9\\]\n\n"
    "\\[M=9\\]\n\nThe original message comes back."
)
q3c_ans_ar = (
    "**١) المعامل و \\(\\varphi(n)\\)**\n\n"
    "\\[n=p\\times q=5\\times11=55\\]\\[\\varphi(n)=(p-1)(q-1)=4\\times10=40\\]\n\n"
    "**٢) المفتاح الخاص \\(d\\)**\n\n"
    "عايزين \\(3d\\equiv1\\pmod{40}\\)، يعني \\(3d=1+40k\\). عند \\(k=2\\) يكون \\(3d=81\\)، إذن \\(d=27\\).\n\n"
    "\\[3\\times27=81=2\\times40+1\\]\n\n"
    "المفتاح العام \\((n=55,\\ e=3)\\)، والمفتاح الخاص \\((n=55,\\ d=27)\\).\n\n"
    "**٣) التشفير**\n\n"
    "\\[C=9^3\\bmod55=729\\bmod55=14\\] لأن \\(13\\times55=715\\) و \\(729-715=14\\).\n\n"
    "**٤) فك التشفير**\n\n"
    "\\[M=C^d\\bmod n=14^{27}\\bmod55\\]\n\n"
    "بالتربيع والضرب، و \\(27=16+8+2+1\\):\n\n"
    "\\[14^1=14,\\quad 14^2=196\\equiv31,\\quad 14^4=31^2=961\\equiv26,\\]"
    "\\[14^8=26^2=676\\equiv16,\\quad 14^{16}=16^2=256\\equiv36\\]\n\n"
    "\\[14^{27}=14^{16}\\times14^8\\times14^2\\times14^1\\]\n"
    "\\[36\\times16=576\\equiv26,\\quad 26\\times31=806\\equiv36,\\quad 36\\times14=504\\equiv9\\]\n\n"
    "\\[M=9\\]\n\nفرجعت الرسالة الأصلية."
)

q3d_en = ("Write a **function** (in any programming language) for each of the following: (6 marks)\n\n"
          "1. \\(\\gcd(a,b)\\): returns the greatest common divisor of \\(a\\) and \\(b\\) using the Euclidean algorithm.\n"
          "2. \\(\\varphi(n)\\): returns Euler's function \\(\\varphi(n)\\) by counting the numbers from 1 to \\(n\\) "
          "that have \\(\\gcd=1\\) with \\(n\\).")
q3d_ar = ("اكتب **دالة** (بأي لغة برمجة) لكل من: (٦ درجات)\n\n"
          "١. \\(\\gcd(a,b)\\): ترجّع القاسم المشترك الأكبر لـ \\(a\\) و \\(b\\) باستخدام الخوارزمية الإقليدية.\n"
          "٢. \\(\\varphi(n)\\): ترجّع دالة أويلر \\(\\varphi(n)\\) عن طريق عدّ الأعداد من 1 إلى \\(n\\) "
          "التي \\(\\gcd\\) بينها وبين \\(n\\) يساوي 1.")

CODE = """static int Gcd(int a, int b)
{
    while (b != 0)
    {
        int r = a % b;
        a = b;
        b = r;
    }
    return a;
}

static int Phi(int n)
{
    int count = 0;
    for (int k = 1; k <= n; k++)
        if (Gcd(k, n) == 1)
            count++;
    return count;
}"""

q3d_ans_en = (
    "In C#:\n\n```csharp\n" + CODE + "\n```\n\n"
    "A quick check: `Gcd(252, 105)` gives 21, `Phi(17)` gives 16, `Phi(35)` gives 24 and `Phi(36)` gives 12, "
    "the same numbers as parts (a) and (b)."
)
q3d_ans_ar = (
    "بلغة C#:\n\n```csharp\n" + CODE + "\n```\n\n"
    "تحقق سريع: `Gcd(252, 105)` بترجّع 21، و `Phi(17)` بترجّع 16، و `Phi(35)` بترجّع 24، و `Phi(36)` بترجّع 12، "
    "نفس نتائج الجزأين (أ) و (ب)."
)

PAPER = {
    'id': 'ds-2027',
    'year': 2027,
    'tagAr': 'امتحان ٢٠٢٧',
    'tagEn': '2027 paper',
    'titleAr': 'امتحان ٢٠٢٧ — هياكل متقطعة',
    'titleEn': 'Discrete Structures — Final Exam 2027',
    'metaAr': ('الورقة الأصلية: امتحان نهائي — ٦٠ درجة — ٣ ساعات (١:٠٠ – ٤:٠٠ مساءً) — كلية الحاسبات والمعلومات، '
               'جامعة كفر الشيخ — المستوى ٢ — كود CS-201 — واضع الامتحان: د. مصطفى الباز — '
               'التاريخ المطبوع على الورقة: الأحد ٣ يناير ٢٠٢٧'),
    'metaEn': ('Original paper: final exam — 60 points — 3 hours (1:00 – 4:00 PM) — Faculty of Computers and '
               'Information, Kafrelsheikh University — Level 2 — code CS-201 — examiner: Dr. Mostafa Elbaz — '
               'date printed on the paper: Sunday, 3 January 2027'),
    'noteAr': 'ثلاثة أسئلة — أجب عن كل الأسئلة وأظهر خطواتك',
    'noteEn': 'Three questions — answer all questions and show your steps',
    'files': [
        {'ar': 'الورقة كما طُبعت', 'en': 'The paper as printed',
         'path': 'assets/papers/ds-2027.pdf'},
        {'ar': 'حل الامتحان', 'en': 'The worked solution',
         'path': 'assets/papers/ds-2027-solution.pdf'},
    ],
    'questions': [
        q('1.a', q1a_en, q1a_ar, q1a_ans_en, q1a_ans_ar),
        q('1.b', q1b_en, q1b_ar, q1b_ans_en, q1b_ans_ar),
        q('2.a', q2a_en, q2a_ar, q2a_ans_en, q2a_ans_ar, 'assets/papers/ds-2027-fig1.svg'),
        q('2.b', q2b_en, q2b_ar, q2b_ans_en, q2b_ans_ar, 'assets/papers/ds-2027-fig2.svg'),
        q('2.c', q2c_en, q2c_ar, q2c_ans_en, q2c_ans_ar, 'assets/papers/ds-2027-fig2.svg'),
        q('2.d', q2d_en, q2d_ar, q2d_ans_en, q2d_ans_ar, 'assets/papers/ds-2027-fig3.svg'),
        q('3.a', q3a_en, q3a_ar, q3a_ans_en, q3a_ans_ar),
        q('3.b', q3b_en, q3b_ar, q3b_ans_en, q3b_ans_ar),
        q('3.c', q3c_en, q3c_ar, q3c_ans_en, q3c_ans_ar),
        q('3.d', q3d_en, q3d_ar, q3d_ans_en, q3d_ans_ar),
    ],
}


def main():
    src = open(CONTENT, encoding='utf-8').read()
    doc = json.loads(src[src.find('{'):src.rfind('}') + 1])
    sub = [s for s in doc['subjects'] if s['id'] == 'discrete-structure'][0]
    papers = sub.setdefault('papers', [])
    papers[:] = [p for p in papers if p.get('id') != 'ds-2027']
    papers.insert(0, PAPER)
    papers.sort(key=lambda p: -(p.get('year') or 0))
    open(CONTENT, 'w', encoding='utf-8').write(
        'window.MZ_CONTENT = ' + json.dumps(doc, ensure_ascii=False, separators=(',', ':')) + ';\n')
    print('papers now:', [p['id'] for p in papers])
    print('questions:', len(PAPER['questions']))


if __name__ == '__main__':
    main()
