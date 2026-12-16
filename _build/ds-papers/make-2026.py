#!/usr/bin/env python3
"""Transcribe the printed Discrete Structure 2026 final paper exactly as it stands.

Source: his Drive, «2 year frist term final → هياكل متقطعة → old finals & midterm &
oral & practical Exams → 2026.pdf» (two scanned sides). The questions are copied as
printed, including the printed date «31-12-205», which is how the paper itself has it.

The model answers are ours: every one is worked from the chapter summaries, never
from the handwriting on the scan. No marks on the items, so nothing is graded; the
printed total (60 marks) is in the paper header.
"""
import json
import os

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '2026.json')

Q = []


def q(no, en, ar, ans_en, ans_ar, image=None):
    Q.append({'no': no, 'en': en, 'ar': ar, 'ansEn': ans_en, 'ansAr': ans_ar, 'image': image})


# --------------------------------------------------------------- question one
q('1.a',
  r"Question one: [20 marks] (a) Prove by mathematical induction that for all positive integers "
  r"\(n\ge 1\): \(1+2+3+4+\dots+n=\frac{n(n+1)}{2}\)",
  r"السؤال الأول: [٢٠ درجة] (أ) أثبت بالاستقراء الرياضي أنه لكل عدد صحيح موجب \(n\ge 1\): "
  r"\(1+2+3+4+\dots+n=\frac{n(n+1)}{2}\)",
  r"**Basis \(n=1\):** the left side is \(1\) and the right side is \(\frac{1\cdot 2}{2}=1\), so it holds.\n\n"
  r"**Inductive hypothesis:** assume \(1+2+\dots+k=\frac{k(k+1)}{2}\) for some \(k\ge 1\).\n\n"
  r"**Step:** add the next term to both sides.\n"
  r"\[1+2+\dots+k+(k+1)=\frac{k(k+1)}{2}+(k+1)=\frac{k(k+1)+2(k+1)}{2}=\frac{(k+1)(k+2)}{2}\]\n"
  r"That is the formula with \(k+1\) in place of \(n\), so by induction it holds for every \(n\ge 1\).",
  r"**الأساس \(n=1\):** الطرف الأيسر \(1\) والطرف الأيمن \(\frac{1\cdot 2}{2}=1\)، فالعبارة صحيحة.\n\n"
  r"**فرض الاستقراء:** نفرض أن \(1+2+\dots+k=\frac{k(k+1)}{2}\) من أجل \(k\ge 1\).\n\n"
  r"**الخطوة:** نضيف الحد التالي للطرفين.\n"
  r"\[1+2+\dots+k+(k+1)=\frac{k(k+1)}{2}+(k+1)=\frac{k(k+1)+2(k+1)}{2}=\frac{(k+1)(k+2)}{2}\]\n"
  r"وهذه هي الصيغة نفسها مع \(k+1\) بدلًا من \(n\)، إذن بالاستقراء تصح لكل \(n\ge 1\).")

q('1.b',
  r"(b) Perform encryption and decryption using the RSA algorithm for the following: "
  r"\(p=3;\ q=11;\ e=7;\ M=5\)",
  r"(ب) نفّذ التشفير وفك التشفير بخوارزمية RSA للمعطيات: \(p=3;\ q=11;\ e=7;\ M=5\)",
  r"**Keys.** \(n=pq=3\cdot 11=33\) and \(\phi(n)=(p-1)(q-1)=2\cdot 10=20\). Check \(e\): \(\gcd(7,20)=1\), "
  r"so \(e=7\) is valid. The private exponent is the inverse of \(7\) modulo \(20\): \(7\cdot 3=21\equiv 1\pmod{20}\), "
  r"so \(d=3\).\n\n"
  r"**Encryption** \(C=M^{e}\bmod n=5^{7}\bmod 33\):\n"
  r"\(5^{2}=25\), \(5^{4}=25^{2}=625=18\cdot 33+31\equiv 31\), so "
  r"\(5^{7}=5^{4}\cdot 5^{2}\cdot 5\equiv 31\cdot 25\cdot 5=3875\equiv 3875-117\cdot 33=3875-3861=14\).\n"
  r"\(C=14\).\n\n"
  r"**Decryption** \(M=C^{d}\bmod n=14^{3}\bmod 33\): \(14^{2}=196=5\cdot 33+31\equiv 31\), "
  r"\(14^{3}\equiv 31\cdot 14=434=13\cdot 33+5\equiv 5\). The plaintext \(M=5\) comes back, which checks the keys.",
  r"**المفاتيح.** \(n=pq=3\cdot 11=33\) و\(\phi(n)=(p-1)(q-1)=2\cdot 10=20\). نتحقق من \(e\): "
  r"\(\gcd(7,20)=1\) إذن \(e=7\) صالح. والأس الخاص هو معكوس \(7\) modulo \(20\): "
  r"\(7\cdot 3=21\equiv 1\pmod{20}\)، إذن \(d=3\).\n\n"
  r"**التشفير** \(C=M^{e}\bmod n=5^{7}\bmod 33\):\n"
  r"\(5^{2}=25\)، و\(5^{4}=625=18\cdot 33+31\equiv 31\)، إذن "
  r"\(5^{7}=5^{4}\cdot 5^{2}\cdot 5\equiv 31\cdot 25\cdot 5=3875\equiv 14\).\n"
  r"إذن \(C=14\).\n\n"
  r"**فك التشفير** \(M=C^{d}\bmod n=14^{3}\bmod 33\): \(14^{2}=196\equiv 31\)، "
  r"\(14^{3}\equiv 31\cdot 14=434\equiv 5\). فرجع النص الأصلي \(M=5\)، وهذا يتحقق من المفاتيح.")

q('1.c',
  r"(c) Implements a function phi(n) to calculate Euler's totient function using the definition: "
  r"count of integers from 1 to n that are relatively prime to n (i.e., gcd(i, n) = 1)",
  r"(ج) اكتب دالة phi(n) تحسب دالة أويلر من التعريف: عدد الأعداد من 1 إلى n التي تكون أولية نسبيًا مع n "
  r"(أي gcd(i, n) = 1)",
  r"The function counts, for each \(i\) from \(1\) to \(n-1\), the ones with \(\gcd(i,n)=1\), so it needs the "
  r"\(\gcd\) written by repeated subtraction first.\n\n"
  r"```\nstatic int gcd(int x, int y)\n{\n    if (x == y) return x;\n"
  r"    if (x > y) return gcd(x - y, y);\n    return gcd(x, y - x);\n}\n\nstatic int Phi(int n)\n{\n"
  r"    int count = 0;\n    for (int i = 1; i < n; i++)\n    {\n"
  r"        if (gcd(i, n) == 1) count++;\n    }\n    return count;\n}\n\nstatic void Main()\n{\n"
  r"    Console.WriteLine(Phi(10));\n}\n```\n"
  r"`Phi(10)` gives \(4\), because \(1,3,7,9\) are the numbers below \(10\) coprime with it, which matches "
  r"\(\phi(10)=4\).",
  r"الدالة تعدّ، لكل \(i\) من \(1\) إلى \(n-1\)، الأعداد التي \(\gcd(i,n)=1\)، فتحتاج أولًا دالة "
  r"\(\gcd\) بالطرح المتكرر.\n\n"
  r"```\nstatic int gcd(int x, int y)\n{\n    if (x == y) return x;\n"
  r"    if (x > y) return gcd(x - y, y);\n    return gcd(x, y - x);\n}\n\nstatic int Phi(int n)\n{\n"
  r"    int count = 0;\n    for (int i = 1; i < n; i++)\n    {\n"
  r"        if (gcd(i, n) == 1) count++;\n    }\n    return count;\n}\n\nstatic void Main()\n{\n"
  r"    Console.WriteLine(Phi(10));\n}\n```\n"
  r"الناتج `Phi(10)` يساوي \(4\)، لأن \(1,3,7,9\) هي الأعداد الأصغر من \(10\) والأولية نسبيًا معها، "
  r"وهذا يطابق \(\phi(10)=4\).")

q('1.d',
  r"(d) Calculate \(\gcd(48,18)\)",
  r"(د) احسب \(\gcd(48,18)\)",
  r"**Euclid by division:** \(48=2\cdot 18+12\); \(18=1\cdot 12+6\); \(12=2\cdot 6+0\). "
  r"The last non-zero remainder is \(6\), so \(\gcd(48,18)=6\).\n\n"
  r"**By the lecture's subtraction method:** \(48-18=30\), \(30-18=12\), \(18-12=6\), \(12-6=6\), "
  r"and the two numbers are equal at \(6\).",
  r"**إقليدس بالقسمة:** \(48=2\cdot 18+12\)؛ \(18=1\cdot 12+6\)؛ \(12=2\cdot 6+0\). "
  r"آخر باقٍ غير صفري هو \(6\)، إذن \(\gcd(48,18)=6\).\n\n"
  r"**بطريقة الطرح في المحاضرة:** \(48-18=30\)، \(30-18=12\)، \(18-12=6\)، \(12-6=6\)، "
  r"ويتساوى العددان عند \(6\).")

q('1.e',
  r"(e) Calculate \(\phi(48)\)",
  r"(هـ) احسب \(\phi(48)\)",
  r"\(48=2^{4}\cdot 3\), so by the prime-power rule and the product rule\n"
  r"\[\phi(48)=48\left(1-\frac{1}{2}\right)\left(1-\frac{1}{3}\right)=48\cdot\frac{1}{2}\cdot\frac{2}{3}=16 .\]\n"
  r"Check with the two factors: \(\phi(16)=16-8=8\) and \(\phi(3)=2\), and \(8\cdot 2=16\).",
  r"\(48=2^{4}\cdot 3\)، إذن بقاعدة قوة العدد الأولي وقاعدة الضرب\n"
  r"\[\phi(48)=48\left(1-\frac{1}{2}\right)\left(1-\frac{1}{3}\right)=48\cdot\frac{1}{2}\cdot\frac{2}{3}=16 .\]\n"
  r"وللتحقق بالعاملين: \(\phi(16)=16-8=8\) و\(\phi(3)=2\)، و\(8\cdot 2=16\).")

# --------------------------------------------------------------- question two
q('2.a',
  r"Question two: [20 marks] (a) Use recurrence tree to solve \(T(n)=T\left(\frac{n}{3}\right)"
  r"+T\left(\frac{2n}{3}\right)+n\)",
  r"السؤال الثاني: [٢٠ درجة] (أ) استخدم شجرة التكرار لحل \(T(n)=T\left(\frac{n}{3}\right)"
  r"+T\left(\frac{2n}{3}\right)+n\)",
  r"The two subproblem sizes are different, so the master theorem does not apply and a recursion tree is used.\n\n"
  r"**Level cost.** The root costs \(n\). Its two children cost \(\frac{n}{3}+\frac{2n}{3}=n\). Each level in the "
  r"same way splits its total into \(\frac{1}{3}\) and \(\frac{2}{3}\), so every level costs \(n\).\n\n"
  r"**Number of levels.** The deepest branch is the \(\frac{2}{3}\) one: it reaches a constant after "
  r"\(\log_{3/2}n\) levels, because \(\left(\frac{2}{3}\right)^{k}n=1\) gives \(k=\log_{3/2}n=\frac{\log n}{\log \frac{3}{2}}\). "
  r"The \(\frac{1}{3}\) branch stops earlier, at \(\log_{3}n\) levels.\n\n"
  r"**Total.** With \(\Theta(n)\) cost per level over \(\Theta(\log n)\) levels,\n"
  r"\[T(n)=\Theta(n\log n).\]",
  r"حجما المسألتين مختلفان، فالـmaster theorem لا ينطبق ونستخدم شجرة التكرار.\n\n"
  r"**كلفة المستوى.** الجذر يكلف \(n\)، وابناه يكلفان \(\frac{n}{3}+\frac{2n}{3}=n\). وكل مستوى يقسّم "
  r"مجموعه إلى \(\frac{1}{3}\) و\(\frac{2}{3}\)، فكل مستوى يكلف \(n\).\n\n"
  r"**عدد المستويات.** أعمق فرع هو فرع \(\frac{2}{3}\): يصل إلى ثابت بعد \(\log_{3/2}n\) مستوى، لأن "
  r"\(\left(\frac{2}{3}\right)^{k}n=1\) تعطي \(k=\log_{3/2}n\). وفرع \(\frac{1}{3}\) يتوقف قبل ذلك عند "
  r"\(\log_{3}n\) مستوى.\n\n"
  r"**المجموع.** بكلفة \(\Theta(n)\) لكل مستوى على \(\Theta(\log n)\) مستوى:\n"
  r"\[T(n)=\Theta(n\log n).\]")

q('2.b',
  r"(b) solve the next recurrence equations using mater theorem: \(T(n)=2T\left(\frac{n}{2}\right)+n\)",
  r"(ب) حل المعادلة التكرارية الآتية بالـmaster theorem: \(T(n)=2T\left(\frac{n}{2}\right)+n\)",
  r"Here \(a=2\), \(b=2\), \(f(n)=n\), so \(n^{\log_{b}a}=n^{\log_{2}2}=n\). Since \(f(n)=\Theta(n)=\Theta(n^{\log_{b}a})\), "
  r"this is case 2, and\n\[T(n)=\Theta\left(n^{\log_{b}a}\log n\right)=\Theta(n\log n).\]\n"
  r"This is merge sort: \(n\) work per level over \(\log n\) levels.",
  r"هنا \(a=2\) و\(b=2\) و\(f(n)=n\)، إذن \(n^{\log_{b}a}=n^{\log_{2}2}=n\). وبما أن "
  r"\(f(n)=\Theta(n)=\Theta(n^{\log_{b}a})\) فهذه الحالة الثانية، و\n"
  r"\[T(n)=\Theta\left(n^{\log_{b}a}\log n\right)=\Theta(n\log n).\]\n"
  r"وهذا هو merge sort: شغل \(n\) في كل مستوى على \(\log n\) مستوى.")

q('2.c',
  r"(c) Solve the MST using prim and Kruskal",
  r"(ج) أوجد الشجرة الصغرى (MST) باستخدام Prim وKruskal",
  r"The graph is the one printed beside the question.\n\n"
  r"**Kruskal — sort the edges by weight:** \(a-b=2\), \(d-e=2\), \(a-c=3\), \(b-d=3\), \(d-f=3\), "
  r"\(b-e=4\), \(c-e=4\), \(b-c=5\), \(e-f=5\).\n"
  r"Take \(a-b=2\); take \(d-e=2\); take \(a-c=3\); take \(b-d=3\); take \(d-f=3\). Six vertices are now "
  r"connected by five edges, so the tree is complete. The remaining edges are rejected because each one closes "
  r"a cycle: \(b-e\) and \(c-e\) close \(b-d-e\) with \(d-e\), and \(b-c\) closes \(a-b-c\) with \(a-c\).\n"
  r"Cost \(=2+2+3+3+3=13\).\n\n"
  r"**Prim from \(a\):** the cheapest edge leaving \(a\) is \(a-b=2\), so \(b\) enters; then \(a-c=3\), so \(c\) "
  r"enters; from \(\{a,b,c\}\) the cheapest edge out is \(b-d=3\), so \(d\) enters; then \(d-e=2\), so \(e\) "
  r"enters; then \(d-f=3\), so \(f\) enters.\n"
  r"Cost \(=2+3+3+2+3=13\).\n\n"
  r"Both methods give the same tree with cost \(13\).",
  r"الرسم هو المطبوع بجانب السؤال.\n\n"
  r"**Kruskal — ترتيب الحواف بالوزن:** \(a-b=2\)، \(d-e=2\)، \(a-c=3\)، \(b-d=3\)، \(d-f=3\)، "
  r"\(b-e=4\)، \(c-e=4\)، \(b-c=5\)، \(e-f=5\).\n"
  r"نأخذ \(a-b=2\)، ثم \(d-e=2\)، ثم \(a-c=3\)، ثم \(b-d=3\)، ثم \(d-f=3\). صارت الرؤوس الستة موصولة "
  r"بخمس حواف، فاكتملت الشجرة. وتُرفض الباقية لأن كل واحدة تُغلق دورة: \(b-e\) و\(c-e\) تُغلقان "
  r"\(b-d-e\) مع \(d-e\)، و\(b-c\) تُغلق \(a-b-c\) مع \(a-c\).\n"
  r"الكلفة \(=2+2+3+3+3=13\).\n\n"
  r"**Prim من \(a\):** أرخص حافة خارجة من \(a\) هي \(a-b=2\) فيدخل \(b\)؛ ثم \(a-c=3\) فيدخل \(c\)؛ "
  r"ومن \(\{a,b,c\}\) أرخص حافة خارجة \(b-d=3\) فيدخل \(d\)؛ ثم \(d-e=2\) فيدخل \(e\)؛ ثم \(d-f=3\) فيدخل \(f\).\n"
  r"الكلفة \(=2+3+3+2+3=13\).\n\n"
  r"الطريقتان تعطيان نفس الشجرة بكلفة \(13\).",
  image='assets/papers/ds-mst.svg')

q('2.d',
  r"(d) Consider the relation \(R\) on set \(A=\{1,2,3,4\}\) represented by the following matrix:\n"
  r"\[\begin{array}{c|cccc} & 1 & 2 & 3 & 4\\ \hline 1 & 1 & 1 & 0 & 0\\ 2 & 1 & 1 & 0 & 0\\ "
  r"3 & 0 & 0 & 1 & 1\\ 4 & 0 & 0 & 1 & 1\end{array}\]\n"
  r"Write \(R\) as a set of ordered pairs — Determine if \(R\) is: Reflexive, Symmetric, Transitive",
  r"(د) خذ العلاقة \(R\) على المجموعة \(A=\{1,2,3,4\}\) الممثلة بالمصفوفة الآتية:\n"
  r"\[\begin{array}{c|cccc} & 1 & 2 & 3 & 4\\ \hline 1 & 1 & 1 & 0 & 0\\ 2 & 1 & 1 & 0 & 0\\ "
  r"3 & 0 & 0 & 1 & 1\\ 4 & 0 & 0 & 1 & 1\end{array}\]\n"
  r"اكتب \(R\) كمجموعة أزواج مرتبة — وحدد هل \(R\): reflexive، symmetric، transitive",
  r"**The pairs:** a 1 in row \(i\), column \(j\) means \((i,j)\in R\), so\n"
  r"\[R=\{(1,1),(1,2),(2,1),(2,2),(3,3),(3,4),(4,3),(4,4)\}.\]\n\n"
  r"**Reflexive:** yes — the diagonal is all ones, so \((1,1),(2,2),(3,3),(4,4)\) are all present.\n\n"
  r"**Symmetric:** yes — every pair has its reverse: \((1,2)\) with \((2,1)\), \((3,4)\) with \((4,3)\), and the "
  r"loops are their own reverse. The matrix is symmetric about the diagonal.\n\n"
  r"**Transitive:** yes — check every chain: \((1,2),(2,1)\) needs \((1,1)\), present; \((2,1),(1,2)\) needs "
  r"\((2,2)\), present; \((3,4),(4,3)\) needs \((3,3)\), present; \((4,3),(3,4)\) needs \((4,4)\), present; chains "
  r"through a loop close themselves. No chain is missing its closing pair.\n\n"
  r"Since it is reflexive, symmetric and transitive together, \(R\) is an equivalence relation, with the two "
  r"classes \(\{1,2\}\) and \(\{3,4\}\).",
  r"**الأزواج:** الواحد في الصف \(i\) والعمود \(j\) يعني \((i,j)\in R\)، إذن\n"
  r"\[R=\{(1,1),(1,2),(2,1),(2,2),(3,3),(3,4),(4,3),(4,4)\}.\]\n\n"
  r"**reflexive:** نعم — القطر كله واحدات، فالأزواج \((1,1),(2,2),(3,3),(4,4)\) كلها موجودة.\n\n"
  r"**symmetric:** نعم — كل زوج له معكوس: \((1,2)\) مع \((2,1)\)، و\((3,4)\) مع \((4,3)\)، والـloops "
  r"معكوسة لنفسها. والمصفوفة متماثلة حول القطر.\n\n"
  r"**transitive:** نعم — نفحص كل سلسلة: \((1,2),(2,1)\) تحتاج \((1,1)\) وهي موجودة؛ \((2,1),(1,2)\) تحتاج "
  r"\((2,2)\) وهي موجودة؛ \((3,4),(4,3)\) تحتاج \((3,3)\) وهي موجودة؛ \((4,3),(3,4)\) تحتاج \((4,4)\) وهي "
  r"موجودة؛ والسلاسل المارة بـloop تُغلق نفسها. فلا سلسلة ينقصها زوجها المُغلق.\n\n"
  r"وبما أنها reflexive وsymmetric وtransitive معًا، فإن \(R\) علاقة تكافؤ بفئتين: \(\{1,2\}\) و\(\{3,4\}\).")

# ------------------------------------------------------------- question three
q('3.a',
  r"Question Three: [20 marks] (a) Given the set descriptions below, answer the following questions.\n"
  r"\(U=\) All Integers from 1 to 10\n\(A=\) Odd Integers from 1 to 10\n"
  r"\(B=\) Even Integers from 1 to 10\n\(C=\) Multiples of 2 from 1 to 10\n"
  r"1. Write each of the sets in roster notation.\n2. What is the cardinality of Sets U and A?\n"
  r"3. Are Set B and Set C Equal?\n4. Are Set A and Set C Equivalent?\n"
  r"5. How many Proper Subsets of Set U are there?\n6. Find \(B'\) and \(C'\)\n"
  r"7. Find \(A\cup C'\)\n8. Find \(B'\cap C\)",
  r"السؤال الثالث: [٢٠ درجة] (أ) من أوصاف المجموعات الآتية أجب عن الأسئلة.\n"
  r"\(U=\) كل الأعداد الصحيحة من 1 إلى 10\n\(A=\) الأعداد الفردية من 1 إلى 10\n"
  r"\(B=\) الأعداد الزوجية من 1 إلى 10\n\(C=\) مضاعفات 2 من 1 إلى 10\n"
  r"١. اكتب كل مجموعة بصيغة سرد العناصر.\n٢. ما عدد عناصر \(U\) و\(A\)؟\n"
  r"٣. هل \(B\) و\(C\) متساويتان؟\n٤. هل \(A\) و\(C\) متكافئتان (equivalent)؟\n"
  r"٥. كم عدد المجموعات الجزئية الفعلية لـ\(U\)؟\n٦. أوجد \(B'\) و\(C'\)\n"
  r"٧. أوجد \(A\cup C'\)\n٨. أوجد \(B'\cap C\)",
  r"**1.** \(U=\{1,2,3,4,5,6,7,8,9,10\}\), \(A=\{1,3,5,7,9\}\), \(B=\{2,4,6,8,10\}\), "
  r"\(C=\{2,4,6,8,10\}\).\n\n"
  r"**2.** \(|U|=10\) and \(|A|=5\).\n\n"
  r"**3.** Yes: \(B\) and \(C\) hold exactly the same elements, \(\{2,4,6,8,10\}\), so \(B=C\).\n\n"
  r"**4.** Yes: two sets are equivalent when they have the same number of elements, and \(|A|=5=|C|\). They "
  r"are equivalent but not equal, because the elements themselves differ: \(A\) holds odd numbers and "
  r"\(C\) holds multiples of \(2\).\n\n"
  r"**5.** A set of \(10\) elements has \(2^{10}=1024\) subsets, and the proper subsets exclude the set itself, "
  r"so \(2^{10}-1=1023\).\n\n"
  r"**6.** \(B'=U-B=\{1,3,5,7,9\}\) and \(C'=U-C=\{1,3,5,7,9\}\).\n\n"
  r"**7.** \(A\cup C'=\{1,3,5,7,9\}\cup\{1,3,5,7,9\}=\{1,3,5,7,9\}\).\n\n"
  r"**8.** \(B'\cap C=\{1,3,5,7,9\}\cap\{2,4,6,8,10\}=\emptyset\), because no element is both odd and a multiple of "
  r"\(2\).",
  r"**١.** \(U=\{1,2,3,4,5,6,7,8,9,10\}\)، \(A=\{1,3,5,7,9\}\)، \(B=\{2,4,6,8,10\}\)، "
  r"\(C=\{2,4,6,8,10\}\).\n\n"
  r"**٢.** \(|U|=10\) و\(|A|=5\).\n\n"
  r"**٣.** نعم: \(B\) و\(C\) تحتويان نفس العناصر \(\{2,4,6,8,10\}\)، إذن \(B=C\).\n\n"
  r"**٤.** نعم: المجموعتان متكافئتان إذا تساوى عدد عناصرهما، و\(|A|=5=|C|\). فهما متكافئتان لكن غير "
  r"متساويتين، لأن العناصر نفسها مختلفة: \(A\) عناصرها فردية و\(C\) عناصرها مضاعفات \(2\).\n\n"
  r"**٥.** مجموعة من \(10\) عناصر لها \(2^{10}=1024\) مجموعة جزئية، والـproper subsets تستبعد المجموعة نفسها، "
  r"إذن \(2^{10}-1=1023\).\n\n"
  r"**٦.** \(B'=U-B=\{1,3,5,7,9\}\) و\(C'=U-C=\{1,3,5,7,9\}\).\n\n"
  r"**٧.** \(A\cup C'=\{1,3,5,7,9\}\cup\{1,3,5,7,9\}=\{1,3,5,7,9\}\).\n\n"
  r"**٨.** \(B'\cap C=\{1,3,5,7,9\}\cap\{2,4,6,8,10\}=\emptyset\)، لأنه لا يوجد عدد فردي ومضاعف لـ\(2\) معًا.")

q('3.b',
  r"(b) Given the following memory storage table for a binary tree: Note: -1 indicates NULL (no child exists)\n"
  r"\[\begin{array}{c|c|c|c}\text{Node} & \text{Data} & \text{Left Child} & \text{Right Child}\\ \hline "
  r"1 & 45 & 2 & 3\\ 2 & 25 & 4 & 5\\ 3 & 65 & 6 & 7\\ 4 & 15 & -1 & -1\\ 5 & 35 & 8 & -1\\ "
  r"6 & 55 & -1 & -1\\ 7 & 75 & -1 & 9\\ 8 & 30 & -1 & -1\\ 9 & 80 & -1 & -1\end{array}\]\n"
  r"Complete the following table: Component / Value(s) — Root Node; Leaf Nodes; Height of Tree; "
  r"Total Number of Nodes; Total Number of Edges.\n"
  r"Fill in the complete relationship table: Node (Data) / Parent / Left Child / Right Child / Sibling(s) / Depth.\n"
  r"Perform all traversal methods: In-order Traversal, Pre-order Traversal, Post-order Traversal.",
  r"(ب) من جدول التخزين الآتي لشجرة ثنائية: ملاحظة: -1 تعني NULL (لا يوجد ابن)\n"
  r"\[\begin{array}{c|c|c|c}\text{Node} & \text{Data} & \text{Left Child} & \text{Right Child}\\ \hline "
  r"1 & 45 & 2 & 3\\ 2 & 25 & 4 & 5\\ 3 & 65 & 6 & 7\\ 4 & 15 & -1 & -1\\ 5 & 35 & 8 & -1\\ "
  r"6 & 55 & -1 & -1\\ 7 & 75 & -1 & 9\\ 8 & 30 & -1 & -1\\ 9 & 80 & -1 & -1\end{array}\]\n"
  r"أكمل الجدول: المكوّن / القيمة — Root Node؛ Leaf Nodes؛ Height of Tree؛ Total Number of Nodes؛ "
  r"Total Number of Edges.\n"
  r"واملأ جدول العلاقات: Node (Data) / Parent / Left Child / Right Child / Sibling(s) / Depth.\n"
  r"ونفّذ كل طرق المرور: In-order، Pre-order، Post-order.",
  r"**The tree:** \(45\) at the root; its left child \(25\) with children \(15\) and \(35\), and \(35\) has the "
  r"left child \(30\); its right child \(65\) with children \(55\) and \(75\), and \(75\) has the right child "
  r"\(80\).\n\n"
  r"**Component table.** Root Node: \(45\). Leaf Nodes: \(15,30,55,80\). Total Number of Nodes: \(9\). "
  r"Total Number of Edges: \(9-1=8\). Height of Tree: the lecture counts the root at depth \(1\), so the depths "
  r"are \(45\!:1\), \(25,65\!:2\), \(15,35,55,75\!:3\), \(30,80\!:4\), and the height is \(4\). (If the root is "
  r"counted at depth \(0\) every depth and the height drop by one, giving \(3\).)\n\n"
  r"**Relationship table.**\n\n"
  r"\[ \begin{array}{c|c|c|c|c|c}\text{Node} & \text{Parent} & \text{Left} & \text{Right} & \text{Sibling} & \text{Depth}\\ \hline "
  r"45 & - & 25 & 65 & - & 1\\ 25 & 45 & 15 & 35 & 65 & 2\\ 65 & 45 & 55 & 75 & 25 & 2\\ "
  r"15 & 25 & - & - & 35 & 3\\ 35 & 25 & 30 & - & 15 & 3\\ 55 & 65 & - & - & 75 & 3\\ "
  r"75 & 65 & - & 80 & 55 & 3\\ 30 & 35 & - & - & - & 4\\ 80 & 75 & - & - & - & 4\end{array}\]\n\n"
  r"**Traversals.**\n\n"
  r"In-order (left, root, right): \(15,25,30,35,45,55,65,75,80\) — sorted, which is what a BST gives.\n"
  r"Pre-order (root, left, right): \(45,25,15,35,30,65,55,75,80\).\n"
  r"Post-order (left, right, root): \(15,30,35,25,55,80,75,65,45\).",
  r"**الشجرة:** \(45\) في الجذر؛ ابنها الأيسر \(25\) وله \(15\) و\(35\)، و\(35\) لها الابن الأيسر \(30\)؛ "
  r"وابنها الأيمن \(65\) وله \(55\) و\(75\)، و\(75\) لها الابن الأيمن \(80\).\n\n"
  r"**جدول المكوّنات.** Root Node: \(45\). Leaf Nodes: \(15,30,55,80\). Total Number of Nodes: \(9\). "
  r"Total Number of Edges: \(9-1=8\). Height of Tree: المحاضرة تعدّ الجذر عند depth \(1\)، فالـdepths هي "
  r"\(45\!:1\)، \(25,65\!:2\)، \(15,35,55,75\!:3\)، \(30,80\!:4\)، والارتفاع \(4\). (ولو عُدّ الجذر عند "
  r"depth \(0\) ينقص كل depth والارتفاع واحدًا فيصير \(3\).)\n\n"
  r"**جدول العلاقات.**\n\n"
  r"\[ \begin{array}{c|c|c|c|c|c}\text{Node} & \text{Parent} & \text{Left} & \text{Right} & \text{Sibling} & \text{Depth}\\ \hline "
  r"45 & - & 25 & 65 & - & 1\\ 25 & 45 & 15 & 35 & 65 & 2\\ 65 & 45 & 55 & 75 & 25 & 2\\ "
  r"15 & 25 & - & - & 35 & 3\\ 35 & 25 & 30 & - & 15 & 3\\ 55 & 65 & - & - & 75 & 3\\ "
  r"75 & 65 & - & 80 & 55 & 3\\ 30 & 35 & - & - & - & 4\\ 80 & 75 & - & - & - & 4\end{array}\]\n\n"
  r"**المرور.**\n\n"
  r"In-order (يسار، جذر، يمين): \(15,25,30,35,45,55,65,75,80\) — مرتبة تصاعديًا، وهذا ما تعطيه شجرة BST.\n"
  r"Pre-order (جذر، يسار، يمين): \(45,25,15,35,30,65,55,75,80\).\n"
  r"Post-order (يسار، يمين، جذر): \(15,30,35,25,55,80,75,65,45\).")

q('3.d',
  r"(d) Perform all types of search (show the order of nodes visited):\n"
  r"I. Breadth-First Search (BFS)\nII. Depth-Limited Search (DLS) with \(L=2\)\n"
  r"III. Iterative Deepening Search (IDS) — Goal = 80:\nDepth 0, Depth 1, Depth 2, Depth 3, Goal Found at Depth",
  r"(د) نفّذ كل أنواع البحث (مع ترتيب العقد المزارة):\n"
  r"I. Breadth-First Search (BFS)\nII. Depth-Limited Search (DLS) مع \(L=2\)\n"
  r"III. Iterative Deepening Search (IDS) — الهدف = 80:\nDepth 0، Depth 1، Depth 2، Depth 3، Goal Found at Depth",
  r"Counting the root as depth \(0\) (the usual convention for search limits):\n\n"
  r"**I. BFS** — a FIFO queue, level by level:\n"
  r"\(45,\ 25,\ 65,\ 15,\ 35,\ 55,\ 75,\ 30,\ 80\).\n\n"
  r"**II. DLS with \(L=2\)** — depth-first, but never deeper than level \(2\):\n"
  r"\(45,\ 25,\ 15,\ 35,\ 65,\ 55,\ 75\). The goal \(80\) sits at depth \(3\), so DLS with \(L=2\) does not "
  r"reach it and the search fails.\n\n"
  r"**III. IDS, goal \(80\):**\n"
  r"Depth \(0\): \(45\).\n"
  r"Depth \(1\): \(45,\ 25,\ 65\).\n"
  r"Depth \(2\): \(45,\ 25,\ 15,\ 35,\ 65,\ 55,\ 75\).\n"
  r"Depth \(3\): \(45,\ 25,\ 15,\ 35,\ 30,\ 65,\ 55,\ 75,\ 80\).\n"
  r"Goal found at depth \(3\).",
  r"نعدّ الجذر عند depth \(0\) (وهو الاصطلاح المعتاد في حدود البحث):\n\n"
  r"**I. BFS** — queue من نوع FIFO، مستوى بعد مستوى:\n"
  r"\(45,\ 25,\ 65,\ 15,\ 35,\ 55,\ 75,\ 30,\ 80\).\n\n"
  r"**II. DLS مع \(L=2\)** — عمق أولًا لكن لا يتجاوز المستوى \(2\):\n"
  r"\(45,\ 25,\ 15,\ 35,\ 65,\ 55,\ 75\). والهدف \(80\) عند depth \(3\)، إذن DLS مع \(L=2\) لا يصل "
  r"إليه والبحث يفشل.\n\n"
  r"**III. IDS والهدف \(80\):**\n"
  r"Depth \(0\): \(45\).\n"
  r"Depth \(1\): \(45,\ 25,\ 65\).\n"
  r"Depth \(2\): \(45,\ 25,\ 15,\ 35,\ 65,\ 55,\ 75\).\n"
  r"Depth \(3\): \(45,\ 25,\ 15,\ 35,\ 30,\ 65,\ 55,\ 75,\ 80\).\n"
  r"الهدف عند depth \(3\).")


def main():
    assert len(Q) == 12, len(Q)
    paper = {
        'id': 'ds-2026',
        'year': 2026,
        'tagAr': 'امتحان ٢٠٢٦',
        'tagEn': '2026 paper',
        'titleAr': 'امتحان ٢٠٢٦ — هياكل متقطعة',
        'titleEn': 'Discrete Structures — Final Exam 2026',
        'metaAr': ('الورقة الأصلية: امتحان نهائي — ٦٠ درجة — ٣ ساعات — كلية الحاسبات والمعلومات، '
                   'جامعة كفر الشيخ — المستوى ٢ — كود CS-201 — واضع الامتحان: د. مصطفى الباز — '
                   'التاريخ المطبوع على الورقة: 31-12-205'),
        'metaEn': ('Original paper: final exam — 60 points — 3 hours — Faculty of Computers and Informatics, '
                   'Kafr El-Sheikh University — Level 2 — code CS-201 — examiner: Dr. Mustapha Elbaz — '
                   'date printed on the paper: 31-12-205'),
        'noteAr': 'ورقة واحدة — وجهان — أجب عن كل الأسئلة',
        'noteEn': 'One page exam — two sides — answer all questions',
        'questions': [],
    }
    def norm(t):
        return t.replace('\\n', '\n')

    for i, item in enumerate(Q, 1):
        qq = {
            'key': 'discrete-structure/ds-2026/q%d' % i,
            'no': item['no'],
            'type': 'essay',
            'question': {'ar': norm(item['ar']), 'en': norm(item['en'])},
            'modelAnswer': {'ar': norm(item['ansAr']), 'en': norm(item['ansEn'])},
        }
        if item['image']:
            qq['image'] = item['image']
        paper['questions'].append(qq)
    json.dump(paper, open(OUT, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    print('wrote', OUT, len(paper['questions']), 'questions')


if __name__ == '__main__':
    main()
