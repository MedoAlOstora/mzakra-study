#!/usr/bin/env python3
"""Transcribe the printed Discrete Structure 2025 final paper exactly as it stands.

Source: his Drive, «2 year frist term final → هياكل متقطعة → old finals & midterm &
oral & practical Exams → 2025.pdf» (two scanned sides). The questions are copied as
printed; the model answers are ours, worked from the chapter summaries and never
from the handwriting on the scan. No marks on the items, so nothing is graded; the
printed total (60 marks) is in the paper header.
"""
import json
import os

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '2025.json')

Q = []


def q(no, en, ar, ans_en, ans_ar, image=None):
    Q.append({'no': no, 'en': en, 'ar': ar, 'ansEn': ans_en, 'ansAr': ans_ar, 'image': image})


# --------------------------------------------------------------- question one
q('1.a',
  r"Question one: [30 marks] (a) Show that \(1+3+5+\dots+(2n-1)=n^{2}\)\n"
  r"Show that \(1+2+3+\dots+n=\frac{n(n+1)}{2}\)",
  r"السؤال الأول: [٣٠ درجة] (أ) أثبت أن \(1+3+5+\dots+(2n-1)=n^{2}\)\n"
  r"وأثبت أن \(1+2+3+\dots+n=\frac{n(n+1)}{2}\)",
  r"**First: \(1+3+5+\dots+(2n-1)=n^{2}\).**\n"
  r"Basis \(n=1\): the left side is \(1\) and the right side is \(1^{2}=1\).\n"
  r"Hypothesis: assume \(1+3+\dots+(2k-1)=k^{2}\).\n"
  r"Step: the next odd term is \(2(k+1)-1=2k+1\), so\n"
  r"\[1+3+\dots+(2k-1)+(2k+1)=k^{2}+2k+1=(k+1)^{2}.\]\n\n"
  r"**Second: \(1+2+3+\dots+n=\frac{n(n+1)}{2}\).**\n"
  r"Basis \(n=1\): \(1=\frac{1\cdot 2}{2}\).\n"
  r"Hypothesis: assume \(1+2+\dots+k=\frac{k(k+1)}{2}\).\n"
  r"Step:\n"
  r"\[\frac{k(k+1)}{2}+(k+1)=\frac{k(k+1)+2(k+1)}{2}=\frac{(k+1)(k+2)}{2}.\]\n"
  r"Both hold for every \(n\ge 1\) by induction.",
  r"**أولًا: \(1+3+5+\dots+(2n-1)=n^{2}\).**\n"
  r"الأساس \(n=1\): الطرف الأيسر \(1\) والأيمن \(1^{2}=1\).\n"
  r"الفرض: نفرض أن \(1+3+\dots+(2k-1)=k^{2}\).\n"
  r"الخطوة: الحد الفردي التالي هو \(2(k+1)-1=2k+1\)، إذن\n"
  r"\[1+3+\dots+(2k-1)+(2k+1)=k^{2}+2k+1=(k+1)^{2}.\]\n\n"
  r"**ثانيًا: \(1+2+3+\dots+n=\frac{n(n+1)}{2}\).**\n"
  r"الأساس \(n=1\): \(1=\frac{1\cdot 2}{2}\).\n"
  r"الفرض: نفرض أن \(1+2+\dots+k=\frac{k(k+1)}{2}\).\n"
  r"الخطوة:\n"
  r"\[\frac{k(k+1)}{2}+(k+1)=\frac{k(k+1)+2(k+1)}{2}=\frac{(k+1)(k+2)}{2}.\]\n"
  r"والعبارتان تصحان لكل \(n\ge 1\) بالاستقراء.")

q('1.b',
  r"(b) Given the set descriptions below, answer the following questions.\n"
  r"\(U=\) All Integers from 1 to 20.\n\(A=\) Odd Integers from 1 to 20.\n"
  r"\(B=\) Integers from 1 to 20, since (Integer \(\%\) 3 = 1)\n"
  r"\(C=\) prime numbers from 1 to 20\n"
  r"1. Write each of the sets in roster notation.\n2. What is the cardinality of Sets U and A?\n"
  r"3. Are Set B and Set C Equal?\n4. Are Set A and Set C Equivalent?\n"
  r"5. How many Proper Subsets of Set U are there?\n6. Find \(B'\) and \(C'\)\n"
  r"7. Find \(A\cup C\), \(A\cup C'\)",
  r"(ب) من أوصاف المجموعات الآتية أجب عن الأسئلة.\n"
  r"\(U=\) كل الأعداد الصحيحة من 1 إلى 20.\n\(A=\) الأعداد الفردية من 1 إلى 20.\n"
  r"\(B=\) الأعداد من 1 إلى 20 التي (Integer \(\%\) 3 = 1)\n"
  r"\(C=\) الأعداد الأولية من 1 إلى 20\n"
  r"١. اكتب كل مجموعة بصيغة سرد العناصر.\n٢. ما عدد عناصر \(U\) و\(A\)؟\n"
  r"٣. هل \(B\) و\(C\) متساويتان؟\n٤. هل \(A\) و\(C\) متكافئتان (equivalent)؟\n"
  r"٥. كم عدد المجموعات الجزئية الفعلية لـ\(U\)؟\n٦. أوجد \(B'\) و\(C'\)\n"
  r"٧. أوجد \(A\cup C\) و\(A\cup C'\)",
  r"**1.** \(U=\{1,2,\dots,20\}\); \(A=\{1,3,5,7,9,11,13,15,17,19\}\); "
  r"\(B=\{1,4,7,10,13,16,19\}\) (the numbers leaving remainder \(1\) on division by \(3\)); "
  r"\(C=\{2,3,5,7,11,13,17,19\}\).\n\n"
  r"**2.** \(|U|=20\) and \(|A|=10\).\n\n"
  r"**3.** No: \(B\ne C\). For example \(1\in B\) but \(1\) is not prime, and \(2\in C\) but \(2\bmod 3=2\), so "
  r"\(2\notin B\).\n\n"
  r"**4.** No: \(A\) has \(10\) elements and \(C\) has \(8\), and equivalence needs the same cardinality.\n\n"
  r"**5.** \(2^{20}=1{,}048{,}576\) subsets in all, and the proper subsets exclude the set itself: "
  r"\(2^{20}-1=1{,}048{,}575\).\n\n"
  r"**6.** \(B'=U-B=\{2,3,5,6,8,9,11,12,14,15,17,18,20\}\) and "
  r"\(C'=U-C=\{1,4,6,8,9,10,12,14,15,16,18,20\}\).\n\n"
  r"**7.** \(A\cup C=\{1,2,3,5,7,9,11,13,15,17,19\}\) (the odd numbers plus \(2\)), and "
  r"\(A\cup C'=\{1,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20\}\), which is \(U\) without \(2\).",
  r"**١.** \(U=\{1,2,\dots,20\}\)؛ \(A=\{1,3,5,7,9,11,13,15,17,19\}\)؛ "
  r"\(B=\{1,4,7,10,13,16,19\}\) (الأعداد التي باقي قسمتها على \(3\) يساوي \(1\))؛ "
  r"\(C=\{2,3,5,7,11,13,17,19\}\).\n\n"
  r"**٢.** \(|U|=20\) و\(|A|=10\).\n\n"
  r"**٣.** لا: \(B\ne C\). مثلًا \(1\in B\) وليس أوليًا، و\(2\in C\) لكن \(2\bmod 3=2\)، إذن "
  r"\(2\notin B\).\n\n"
  r"**٤.** لا: \(A\) عدد عناصرها \(10\) و\(C\) عدد عناصرها \(8\)، والتكافؤ يحتاج تساوي العدد.\n\n"
  r"**٥.** عدد المجموعات الجزئية \(2^{20}=1{,}048{,}576\)، والـproper subsets تستبعد المجموعة نفسها: "
  r"\(2^{20}-1=1{,}048{,}575\).\n\n"
  r"**٦.** \(B'=U-B=\{2,3,5,6,8,9,11,12,14,15,17,18,20\}\) و"
  r"\(C'=U-C=\{1,4,6,8,9,10,12,14,15,16,18,20\}\).\n\n"
  r"**٧.** \(A\cup C=\{1,2,3,5,7,9,11,13,15,17,19\}\) (الأعداد الفردية مع \(2\))، و"
  r"\(A\cup C'=\{1,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20\}\)، وهي \(U\) بدون \(2\).")

q('1.c',
  r"(c) solve using prim and Kruskal",
  r"(ج) حل باستخدام Prim وKruskal",
  r"**Kruskal.** Sort the edges: \(a-b=2\), \(d-e=2\), \(a-c=3\), \(b-d=3\), \(d-f=3\), \(b-e=4\), "
  r"\(c-e=4\), \(b-c=5\), \(e-f=5\).\n"
  r"Take \(a-b=2\); take \(d-e=2\); take \(a-c=3\); take \(b-d=3\); take \(d-f=3\). Six vertices are joined by "
  r"five edges, so the tree is complete. The rest are rejected as cycles: \(b-e\) and \(c-e\) close "
  r"\(b-d-e\) together with \(d-e\), and \(b-c\) closes \(a-b-c\) together with \(a-c\).\n"
  r"Cost \(=2+2+3+3+3=13\).\n\n"
  r"**Prim from \(a\).** \(a-b=2\) (b enters); \(a-c=3\) (c enters); \(b-d=3\) (d enters); \(d-e=2\) "
  r"(e enters); \(d-f=3\) (f enters).\n"
  r"Cost \(=2+3+3+2+3=13\).\n\n"
  r"The same tree by both methods, cost \(13\).",
  r"**Kruskal.** ترتيب الحواف: \(a-b=2\)، \(d-e=2\)، \(a-c=3\)، \(b-d=3\)، \(d-f=3\)، \(b-e=4\)، "
  r"\(c-e=4\)، \(b-c=5\)، \(e-f=5\).\n"
  r"نأخذ \(a-b=2\)، ثم \(d-e=2\)، ثم \(a-c=3\)، ثم \(b-d=3\)، ثم \(d-f=3\). الرؤوس الستة موصولة بخمس "
  r"حواف فاكتملت الشجرة. والباقي يُرفض لأنه يُغلق دورات: \(b-e\) و\(c-e\) تُغلقان \(b-d-e\) مع \(d-e\)، "
  r"و\(b-c\) تُغلق \(a-b-c\) مع \(a-c\).\n"
  r"الكلفة \(=2+2+3+3+3=13\).\n\n"
  r"**Prim من \(a\).** \(a-b=2\) (يدخل \(b\))؛ \(a-c=3\) (يدخل \(c\))؛ \(b-d=3\) (يدخل \(d\))؛ "
  r"\(d-e=2\) (يدخل \(e\))؛ \(d-f=3\) (يدخل \(f\)).\n"
  r"الكلفة \(=2+3+3+2+3=13\).\n\n"
  r"نفس الشجرة بالطريقتين، والكلفة \(13\).",
  image='assets/papers/ds-mst.svg')

q('1.d',
  r"(d) Compute the following: \(\phi(512)\), \(\phi(2000)\) and \(\phi(3252)\).",
  r"(د) احسب: \(\phi(512)\) و\(\phi(2000)\) و\(\phi(3252)\).",
  r"**\(\phi(512)\).** \(512=2^{9}\) is a prime power, so \(\phi(512)=512-256=256\), or "
  r"\(512\left(1-\frac{1}{2}\right)=256\).\n\n"
  r"**\(\phi(2000)\).** \(2000=2^{4}\cdot 5^{3}\), so\n"
  r"\[\phi(2000)=2000\left(1-\frac{1}{2}\right)\left(1-\frac{1}{5}\right)=2000\cdot\frac{1}{2}\cdot\frac{4}{5}=800 .\]\n\n"
  r"**\(\phi(3252)\).** \(3252=2^{2}\cdot 3\cdot 271\), and \(271\) is prime, so\n"
  r"\[\phi(3252)=3252\left(1-\frac{1}{2}\right)\left(1-\frac{1}{3}\right)\left(1-\frac{1}{271}\right)"
  r"=3252\cdot\frac{1}{2}\cdot\frac{2}{3}\cdot\frac{270}{271}=1080 .\]",
  r"**\(\phi(512)\).** \(512=2^{9}\) قوة عدد أولي، إذن \(\phi(512)=512-256=256\)، أو "
  r"\(512\left(1-\frac{1}{2}\right)=256\).\n\n"
  r"**\(\phi(2000)\).** \(2000=2^{4}\cdot 5^{3}\)، إذن\n"
  r"\[\phi(2000)=2000\left(1-\frac{1}{2}\right)\left(1-\frac{1}{5}\right)=2000\cdot\frac{1}{2}\cdot\frac{4}{5}=800 .\]\n\n"
  r"**\(\phi(3252)\).** \(3252=2^{2}\cdot 3\cdot 271\)، و\(271\) أولي، إذن\n"
  r"\[\phi(3252)=3252\left(1-\frac{1}{2}\right)\left(1-\frac{1}{3}\right)\left(1-\frac{1}{271}\right)"
  r"=3252\cdot\frac{1}{2}\cdot\frac{2}{3}\cdot\frac{270}{271}=1080 .\]")

q('1.e',
  r"(e) Find the gcd of and write code to accomplish this task\n"
  r"1. 1010 and 7575\n2. 4848 and 360360\n3. 93579357 and 5864",
  r"(هـ) أوجد الـgcd واكتب كودًا ينفّذ ذلك\n١. 1010 و7575\n٢. 4848 و360360\n٣. 93579357 و5864",
  r"**1.** \(7575=7\cdot 1010+505\), \(1010=2\cdot 505+0\), so \(\gcd(1010,7575)=505\).\n\n"
  r"**2.** \(360360=74\cdot 4848+1608\); \(4848=3\cdot 1608+24\); \(1608=67\cdot 24+0\), so "
  r"\(\gcd(4848,360360)=24\).\n\n"
  r"**3.** \(93579357=15958\cdot 5864+1645\); \(5864=3\cdot 1645+929\); \(1645=1\cdot 929+716\); "
  r"\(929=1\cdot 716+213\); \(716=3\cdot 213+77\); \(213=2\cdot 77+59\); \(77=1\cdot 59+18\); "
  r"\(59=3\cdot 18+5\); \(18=3\cdot 5+3\); \(5=1\cdot 3+2\); \(3=1\cdot 2+1\); \(2=2\cdot 1+0\), so "
  r"\(\gcd(93579357,5864)=1\): the two numbers are coprime.\n\n"
  r"**Code** (the lecture's subtraction version, called from `Main`):\n\n"
  r"```\nstatic int gcd(int x, int y)\n{\n    if (x == y) return x;\n"
  r"    if (x > y) return gcd(x - y, y);\n    return gcd(x, y - x);\n}\n\nstatic void Main()\n{\n"
  r"    Console.WriteLine(gcd(1010, 7575));\n    Console.WriteLine(gcd(4848, 360360));\n"
  r"    Console.WriteLine(gcd(93579357, 5864));\n}\n```",
  r"**١.** \(7575=7\cdot 1010+505\)، و\(1010=2\cdot 505+0\)، إذن \(\gcd(1010,7575)=505\).\n\n"
  r"**٢.** \(360360=74\cdot 4848+1608\)؛ \(4848=3\cdot 1608+24\)؛ \(1608=67\cdot 24+0\)، إذن "
  r"\(\gcd(4848,360360)=24\).\n\n"
  r"**٣.** \(93579357=15958\cdot 5864+1645\)؛ \(5864=3\cdot 1645+929\)؛ \(1645=1\cdot 929+716\)؛ "
  r"\(929=1\cdot 716+213\)؛ \(716=3\cdot 213+77\)؛ \(213=2\cdot 77+59\)؛ \(77=1\cdot 59+18\)؛ "
  r"\(59=3\cdot 18+5\)؛ \(18=3\cdot 5+3\)؛ \(5=1\cdot 3+2\)؛ \(3=1\cdot 2+1\)؛ \(2=2\cdot 1+0\)، إذن "
  r"\(\gcd(93579357,5864)=1\): العددان أوليان نسبيًا.\n\n"
  r"**الكود** (نسخة الطرح في المحاضرة، وتُنادى من `Main`):\n\n"
  r"```\nstatic int gcd(int x, int y)\n{\n    if (x == y) return x;\n"
  r"    if (x > y) return gcd(x - y, y);\n    return gcd(x, y - x);\n}\n\nstatic void Main()\n{\n"
  r"    Console.WriteLine(gcd(1010, 7575));\n    Console.WriteLine(gcd(4848, 360360));\n"
  r"    Console.WriteLine(gcd(93579357, 5864));\n}\n```")

q('1.f',
  r"(f) Let \(A=\{a,b,c\}\). Give an example of a relation on \(A\) that is\n"
  r"(a) antisymmetric and symmetric. (b) antisymmetric, reflexive, and not symmetric. "
  r"(c) antisymmetric, not reflexive, and not symmetric. (d) symmetric and not antisymmetric. "
  r"(e) not symmetric and not antisymmetric. (f) irreflexive and not symmetric. "
  r"(g) irreflexive and not antisymmetric. (h) antisymmetric, not reflexive, and not irreflexive. "
  r"(i) transitive, antisymmetric, and irreflexive.",
  r"(و) لتكن \(A=\{a,b,c\}\). أعطِ مثالًا لعلاقة على \(A\) تكون\n"
  r"(a) antisymmetric وsymmetric. (b) antisymmetric وreflexive وغير symmetric. "
  r"(c) antisymmetric وغير reflexive وغير symmetric. (d) symmetric وغير antisymmetric. "
  r"(e) غير symmetric وغير antisymmetric. (f) irreflexive وغير symmetric. "
  r"(g) irreflexive وغير antisymmetric. (h) antisymmetric وغير reflexive وغير irreflexive. "
  r"(i) transitive وantisymmetric وirreflexive.",
  r"Each answer is one example; any relation with the same properties is also correct.\n\n"
  r"**(a)** \(R=\{(a,a),(b,b),(c,c)\}\): every pair is a loop, so each loop is its own reverse (symmetric) and no "
  r"reversed pair of distinct elements exists (antisymmetric).\n\n"
  r"**(b)** \(R=\{(a,a),(b,b),(c,c),(a,b)\}\): the diagonal is complete (reflexive), \((a,b)\) has no \((b,a)\) "
  r"(antisymmetric), and the missing \((b,a)\) makes it not symmetric.\n\n"
  r"**(c)** \(R=\{(a,b)\}\): no loops (not reflexive), \((a,b)\) has no reverse (antisymmetric), and that same "
  r"missing reverse makes it not symmetric.\n\n"
  r"**(d)** \(R=\{(a,b),(b,a)\}\): each pair has its reverse (symmetric), but a reversed pair of distinct elements "
  r"exists, so it is not antisymmetric.\n\n"
  r"**(e)** \(R=\{(a,b),(b,a),(b,c)\}\): \((b,c)\) has no \((c,b)\), so it is not symmetric; \((a,b)\) and "
  r"\((b,a)\) together make it not antisymmetric.\n\n"
  r"**(f)** \(R=\{(a,b)\}\): no loops at all (irreflexive), and \((b,a)\) is missing, so it is not symmetric.\n\n"
  r"**(g)** \(R=\{(a,b),(b,a)\}\): no loops (irreflexive), and the reversed pair makes it not antisymmetric.\n\n"
  r"**(h)** \(R=\{(a,a),(a,b)\}\): \((a,a)\) means it is not irreflexive, \((b,b)\) and \((c,c)\) are missing so "
  r"it is not reflexive, and no reversed pair of distinct elements exists, so it is antisymmetric.\n\n"
  r"**(i)** \(R=\{(a,b),(b,c),(a,c)\}\): no loops (irreflexive), no reversed pairs (antisymmetric), and the chain "
  r"\((a,b),(b,c)\) is closed by \((a,c)\), so it is transitive.",
  r"كل إجابة مثال واحد، وأي علاقة لها نفس الخصائص صحيحة أيضًا.\n\n"
  r"**(a)** \(R=\{(a,a),(b,b),(c,c)\}\): كل زوج loop، فكل loop معكوسة لنفسها (symmetric)، ولا يوجد زوج معكوس "
  r"لعنصرين مختلفين (antisymmetric).\n\n"
  r"**(b)** \(R=\{(a,a),(b,b),(c,c),(a,b)\}\): القطر كامل (reflexive)، و\((a,b)\) ليس لها \((b,a)\) "
  r"(antisymmetric)، وغياب \((b,a)\) يجعلها غير symmetric.\n\n"
  r"**(c)** \(R=\{(a,b)\}\): لا loops (غير reflexive)، و\((a,b)\) بلا معكوس (antisymmetric)، ونفس الغياب "
  r"يجعلها غير symmetric.\n\n"
  r"**(d)** \(R=\{(a,b),(b,a)\}\): كل زوج له معكوسه (symmetric)، لكن يوجد زوج معكوس لعنصرين مختلفين فهي غير "
  r"antisymmetric.\n\n"
  r"**(e)** \(R=\{(a,b),(b,a),(b,c)\}\): \((b,c)\) بلا \((c,b)\) فهي غير symmetric؛ و\((a,b)\) مع \((b,a)\) "
  r"يجعلانها غير antisymmetric.\n\n"
  r"**(f)** \(R=\{(a,b)\}\): لا loops إطلاقًا (irreflexive)، و\((b,a)\) غائبة فهي غير symmetric.\n\n"
  r"**(g)** \(R=\{(a,b),(b,a)\}\): لا loops (irreflexive)، والزوج المعكوس يجعلها غير antisymmetric.\n\n"
  r"**(h)** \(R=\{(a,a),(a,b)\}\): وجود \((a,a)\) يعني أنها غير irreflexive، وغياب \((b,b)\) و\((c,c)\) يعني "
  r"أنها غير reflexive، ولا يوجد زوج معكوس لعنصرين مختلفين فهي antisymmetric.\n\n"
  r"**(i)** \(R=\{(a,b),(b,c),(a,c)\}\): لا loops (irreflexive)، ولا أزواج معكوسة (antisymmetric)، والسلسلة "
  r"\((a,b),(b,c)\) مغلقة بـ\((a,c)\) فهي transitive.")

# --------------------------------------------------------------- question two
q('2.a',
  r"Question two: [30 marks] (a) You are given a table representing a binary tree with additional attributes "
  r"for each node. The structure of the table is as follows:\n"
  r"\[\begin{array}{c|c|c|c}\text{Node ID} & \text{Value} & \text{Left Child ID} & \text{Right Child ID}\\ \hline "
  r"1\ \text{(start)} & A & 2 & 3\\ 2 & B & 4 & 5\\ 3 & C & 6 & 7\\ 4 & D & \text{NULL} & \text{NULL}\\ "
  r"5 & E & \text{NULL} & \text{NULL}\\ 6 & F & \text{NULL} & \text{NULL}\\ "
  r"7 & G & \text{NULL} & \text{NULL}\end{array}\]\n"
  r"Tasks: 1. Construct the Binary Tree: using the information provided in the table, describe how you would "
  r"construct the corresponding binary tree. Include the relationships between nodes.\n"
  r"2. Get the Leaf Nodes: identify and list the leaf nodes in the binary tree. Explain how you determine which "
  r"nodes are leaves.\n"
  r"3. Find the Root of the Tree: identify the root of the binary tree and explain why this node is considered "
  r"the root.\n"
  r"4. Calculate Depth: define and calculate the depth of the binary tree. Provide the depth value based on the "
  r"constructed tree.\n"
  r"5. Calculate Height: define and calculate the height of the binary tree. Explain the difference between depth "
  r"and height. Provide the height value based on the constructed tree.\n"
  r"6. Traversal Results: list the nodes in the following traversal orders: Inorder Traversal, Preorder "
  r"Traversal, Postorder Traversal — provide the order of nodes visited for each traversal method.",
  r"السؤال الثاني: [٣٠ درجة] (أ) لديك جدول يمثل شجرة ثنائية مع خصائص إضافية لكل عقدة، وهيكله كالآتي:\n"
  r"\[\begin{array}{c|c|c|c}\text{Node ID} & \text{Value} & \text{Left Child ID} & \text{Right Child ID}\\ \hline "
  r"1\ \text{(start)} & A & 2 & 3\\ 2 & B & 4 & 5\\ 3 & C & 6 & 7\\ 4 & D & \text{NULL} & \text{NULL}\\ "
  r"5 & E & \text{NULL} & \text{NULL}\\ 6 & F & \text{NULL} & \text{NULL}\\ "
  r"7 & G & \text{NULL} & \text{NULL}\end{array}\]\n"
  r"المطلوب: ١. أنشئ الشجرة الثنائية: اشرح كيف تبنيها من الجدول، واذكر العلاقات بين العقد.\n"
  r"٢. الـLeaf Nodes: حدّدها واذكر كيف تعرف أن العقدة leaf.\n"
  r"٣. جذر الشجرة: حدّده واشرح لماذا يُعدّ جذرًا.\n"
  r"٤. احسب الـDepth: عرّفه واحسبه من الشجرة.\n"
  r"٥. احسب الـHeight: عرّفه واحسبه، واشرح الفرق بين depth وheight.\n"
  r"٦. نتائج المرور: اذكر ترتيب العقد في Inorder وPreorder وPostorder.",
  r"**1. Constructing the tree.** Node \(1\) has no parent in the table (it is the start row), so it is the "
  r"root with value \(A\). Its left child is node \(2\) \((B)\) and its right child node \(3\) \((C)\). Node "
  r"\(2\) has left \(4\) \((D)\) and right \(5\) \((E)\), and node \(3\) has left \(6\) \((F)\) and right \(7\) "
  r"\((G)\). Rows \(4\) to \(7\) have NULL in both child columns, so they end the tree. The relationships are "
  r"therefore: \(A\) is the parent of \(B\) and \(C\); \(B\) is the parent of \(D\) and \(E\); \(C\) is the "
  r"parent of \(F\) and \(G\).\n\n"
  r"**2. Leaf nodes: \(D,E,F,G\).** A leaf is a node with no children, which in this table means both child "
  r"columns are NULL, so nodes \(4,5,6,7\) are the leaves.\n\n"
  r"**3. Root: \(A\).** The root is the only node with no parent; node \(1\) is the start row and never appears "
  r"as a left or right child of another node, while every other node does.\n\n"
  r"**4. Depth.** The depth of a node is the number of edges on the path from the root down to it; the depth of "
  r"the tree is the depth of its deepest node. With the root counted at depth \(1\) (the lecture's convention) "
  r"the levels are \(A\!:1\), \(B,C\!:2\), \(D,E,F,G\!:3\), so the depth of the tree is \(3\).\n\n"
  r"**5. Height.** The height is taken for the root and is the largest depth in the tree; depth is measured per "
  r"node from the root, while height is a single number for the whole tree (the longest path from the root to a "
  r"leaf). Here the height is \(3\), the same number as the deepest level, because every leaf sits at the same "
  r"level. (Counting the root at depth \(0\) both become \(2\).)\n\n"
  r"**6. Traversals.**\n"
  r"Inorder (left, root, right): \(D,\ B,\ E,\ A,\ F,\ C,\ G\).\n"
  r"Preorder (root, left, right): \(A,\ B,\ D,\ E,\ C,\ F,\ G\).\n"
  r"Postorder (left, right, root): \(D,\ E,\ B,\ F,\ G,\ C,\ A\).",
  r"**١. بناء الشجرة.** العقدة \(1\) ليس لها أب في الجدول (صف البداية)، فهي الجذر وقيمته \(A\). ابنها الأيسر "
  r"العقدة \(2\) \((B)\) وابنها الأيمن العقدة \(3\) \((C)\). والعقدة \(2\) لها \(4\) \((D)\) يسارًا و\(5\) "
  r"\((E)\) يمينًا، والعقدة \(3\) لها \(6\) \((F)\) يسارًا و\(7\) \((G)\) يمينًا. والصفوف \(4\) إلى \(7\) فيها "
  r"NULL في العمودين، فتنتهي عندها الشجرة. فالعلاقات: \(A\) أب لـ\(B\) و\(C\)، و\(B\) أب لـ\(D\) و\(E\)، "
  r"و\(C\) أب لـ\(F\) و\(G\).\n\n"
  r"**٢. الـleaf nodes: \(D,E,F,G\).** الـleaf عقدة بلا أبناء، أي أن عمودي الأبناء فيها NULL، وهذه هي "
  r"العقد \(4,5,6,7\).\n\n"
  r"**٣. الجذر: \(A\).** الجذر هو العقدة الوحيدة التي بلا أب؛ العقدة \(1\) هي صف البداية ولا تظهر كابن "
  r"لغيرها، بينما كل العقد الأخرى تظهر كأبناء.\n\n"
  r"**٤. الـDepth.** الـdepth هو عدد الحواف على الطريق من الجذر إلى العقدة، وdepth الشجرة هو depth أعمق "
  r"عقدة. وبعدّ الجذر عند depth \(1\) (اصطلاح المحاضرة) تكون المستويات \(A\!:1\)، \(B,C\!:2\)، "
  r"\(D,E,F,G\!:3\)، فdepth الشجرة \(3\).\n\n"
  r"**٥. الـHeight.** الـheight يُحسب للجذر ويساوي أكبر depth في الشجرة؛ فالـdepth يُقاس لكل عقدة من "
  r"الجذر، أما الـheight فرقم واحد للشجرة كلها (أطول طريق من الجذر إلى leaf). وهنا الـheight \(3\)، وهو "
  r"نفس أعمق مستوى لأن كل الـleaves في نفس المستوى. (ولو عُدّ الجذر عند depth \(0\) يصير الاثنان \(2\).)\n\n"
  r"**٦. المرور.**\n"
  r"Inorder (يسار، جذر، يمين): \(D,\ B,\ E,\ A,\ F,\ C,\ G\).\n"
  r"Preorder (جذر، يسار، يمين): \(A,\ B,\ D,\ E,\ C,\ F,\ G\).\n"
  r"Postorder (يسار، يمين، جذر): \(D,\ E,\ B,\ F,\ G,\ C,\ A\).")

q('2.b',
  r"(b) A RSA cryptosystem uses two prime numbers, 3 and 11, to generate private key = 7. What is the value of "
  r"ciphertext for a plain text 5 using the RSA public-key encryption algorithm?",
  r"(ب) نظام RSA يستخدم عددين أوليين 3 و11، والمفتاح 7. ما قيمة النص المشفّر للنص الأصلي 5 بخوارزمية "
  r"التشفير بالمفتاح العام RSA؟",
  r"\(n=pq=3\cdot 11=33\) and \(\phi(n)=(p-1)(q-1)=2\cdot 10=20\). The exponent \(7\) given in the question is "
  r"the one used for encryption, and it is valid because \(\gcd(7,20)=1\); its inverse modulo \(20\) is "
  r"\(d=3\), since \(7\cdot 3=21\equiv 1\pmod{20}\).\n\n"
  r"\[C=M^{e}\bmod n=5^{7}\bmod 33 .\]\n\n"
  r"\(5^{2}=25\), \(5^{4}=625=18\cdot 33+31\equiv 31\), so \(5^{7}\equiv 31\cdot 25\cdot 5=3875\equiv 14\).\n\n"
  r"The ciphertext is \(14\). Decrypting checks it: \(14^{3}\bmod 33=2744-83\cdot 33=5\).",
  r"\(n=pq=3\cdot 11=33\) و\(\phi(n)=(p-1)(q-1)=2\cdot 10=20\). والأس \(7\) المعطى في السؤال هو أس "
  r"التشفير، وهو صالح لأن \(\gcd(7,20)=1\)، ومعكوسه modulo \(20\) هو \(d=3\) لأن "
  r"\(7\cdot 3=21\equiv 1\pmod{20}\).\n\n"
  r"\[C=M^{e}\bmod n=5^{7}\bmod 33 .\]\n\n"
  r"\(5^{2}=25\)، و\(5^{4}=625\equiv 31\)، إذن \(5^{7}\equiv 31\cdot 25\cdot 5=3875\equiv 14\).\n\n"
  r"النص المشفّر \(14\). وللتحقق: \(14^{3}\bmod 33=2744-83\cdot 33=5\).")

q('2.c',
  r"(c) Solve using A* and greedy Assuming A is the source and H is the destination",
  r"(ج) حل باستخدام A* وgreedy بافتراض أن \(A\) هي المصدر و\(H\) هي الهدف",
  r"**Greedy best-first** orders by \(h\) alone. At \(A\) the neighbours are \(B\) \((h=3)\), \(C\) \((h=4)\) "
  r"and \(H\) \((h=0)\), and \(H\) has the smallest heuristic, so greedy goes straight to the goal:\n"
  r"\(A\rightarrow H\), cost \(7\). It never compares costs, so it stops at a dearer path.\n\n"
  r"**A\*** orders by \(f=g+h\).\n"
  r"Start: \(A\), \(f=0+5=5\). Expand \(A\): \(B\) \(g=1,h=3,f=4\); \(C\) \(g=2,h=4,f=6\); "
  r"\(H\) \(g=7,h=0,f=7\).\n"
  r"Expand \(B\) \((f=4)\): \(D\) \(g=5,h=2,f=7\); \(E\) \(g=7,h=6,f=13\).\n"
  r"Expand \(C\) \((f=6)\): \(F\) \(g=5,h=3,f=8\); \(G\) \(g=4,h=1,f=5\).\n"
  r"Expand \(G\) \((f=5)\): \(H\) improves to \(g=4+2=6\), so \(f=6+0=6\), better than \(7\).\n"
  r"Expand \(H\) \((f=6)\): goal.\n\n"
  r"Order of expansion: \(A,\ B,\ C,\ G,\ H\). Path \(A\rightarrow C\rightarrow G\rightarrow H\), cost \(6\).\n\n"
  r"So A* finds the optimal path with cost \(6\), while greedy returns \(A\rightarrow H\) with cost \(7\): the "
  r"heuristic alone was misleading.",
  r"**greedy best-first** يرتب بـ\(h\) وحدها. عند \(A\) الجيران \(B\) \((h=3)\) و\(C\) \((h=4)\) و"
  r"\(H\) \((h=0)\)، وأصغر heuristic هي \(H\)، فيذهب greedy مباشرة إلى الهدف:\n"
  r"\(A\rightarrow H\) بكلفة \(7\). فهو لا يقارن الكلف، فيتوقف عند طريق أغلى.\n\n"
  r"**A\*** يرتب بـ\(f=g+h\).\n"
  r"البداية: \(A\)، \(f=0+5=5\). توسيع \(A\): \(B\) \(g=1,h=3,f=4\)؛ \(C\) \(g=2,h=4,f=6\)؛ "
  r"\(H\) \(g=7,h=0,f=7\).\n"
  r"توسيع \(B\) \((f=4)\): \(D\) \(g=5,h=2,f=7\)؛ \(E\) \(g=7,h=6,f=13\).\n"
  r"توسيع \(C\) \((f=6)\): \(F\) \(g=5,h=3,f=8\)؛ \(G\) \(g=4,h=1,f=5\).\n"
  r"توسيع \(G\) \((f=5)\): تتحسن \(H\) إلى \(g=4+2=6\)، إذن \(f=6+0=6\)، أفضل من \(7\).\n"
  r"توسيع \(H\) \((f=6)\): الهدف.\n\n"
  r"ترتيب التوسيع: \(A,\ B,\ C,\ G,\ H\). والمسار \(A\rightarrow C\rightarrow G\rightarrow H\) بكلفة \(6\).\n\n"
  r"إذن A* يجد المسار الأمثل بكلفة \(6\)، بينما greedy يعطي \(A\rightarrow H\) بكلفة \(7\): "
  r"الـheuristic وحدها مضللة.",
  image='assets/papers/ds-2025-astar.svg')

q('2.d',
  r"(d) Give Example of any two equation and their Five asymptotic notation (Big Oh, Big omega,....etc).",
  r"(د) أعطِ مثالًا لمعادلتين وخمس رمزيات asymptotic لكل منهما (Big Oh، Big omega، ... إلخ).",
  r"The five notations are \(O\) (at most), \(\Omega\) (at least), \(\Theta\) (exactly the same order), "
  r"\(o\) (strictly smaller) and \(\omega\) (strictly larger).\n\n"
  r"**First function: \(f(n)=3n^{2}+5n+2\).** Its dominant term is \(n^{2}\), so the comparisons are made "
  r"against \(n^{2}\).\n"
  r"\(O(n^{2})\): \(n^{2}\), \(n^{3}\), \(n^{4}\), \(5n^{2}+7\), \(n^{2}\log n\).\n"
  r"\(\Omega(n^{2})\): \(n^{2}\), \(n\), \(\sqrt{n}\), \(\log n\), \(1\).\n"
  r"\(\Theta(n^{2})\): \(n^{2}\), \(n^{2}+5\), \(3n^{2}+5n+2\), \(n^{2}+n\).\n"
  r"\(o(n^{2})\): \(n\), \(\log n\), \(1\), \(n^{3/2}\).\n"
  r"\(\omega(n^{2})\): \(n^{3}\), \(n^{4}\), \(2^{n}\).\n\n"
  r"**Second function: \(g(n)=n\log n\).**\n"
  r"\(O(n\log n)\): \(n\log n\), \(n^{2}\), \(n^{3}\), \(n\log^{2}n\).\n"
  r"\(\Omega(n\log n)\): \(n\log n\), \(n\), \(\sqrt{n}\), \(\log n\), \(1\).\n"
  r"\(\Theta(n\log n)\): \(n\log n\), \(2n\log n+5\), \(n\log n+n\), \(n\log n+\log n\).\n"
  r"\(o(n\log n)\): \(n\), \(\sqrt{n}\), \(\log n\), \(1\).\n"
  r"\(\omega(n\log n)\): \(n^{2}\), \(n^{2}\log n\), \(n^{3}\).\n\n"
  r"To prove one of them, the fast method is to take \(C\) and \(n_{0}\): for \(3n^{2}+5n+2=O(n^{2})\), add the "
  r"coefficients and take \(n_{0}=1\), giving \(C=3+5+2=10\), since each term is at most its coefficient times "
  r"\(n^{2}\) for \(n\ge 1\).",
  r"الرمزيات الخمس هي \(O\) (على الأكثر)، \(\Omega\) (على الأقل)، \(\Theta\) (نفس الرتبة بالضبط)، "
  r"\(o\) (أصغر تمامًا)، \(\omega\) (أكبر تمامًا).\n\n"
  r"**الدالة الأولى: \(f(n)=3n^{2}+5n+2\).** الحد الغالب \(n^{2}\)، فالمقارنة مع \(n^{2}\).\n"
  r"\(O(n^{2})\): \(n^{2}\)، \(n^{3}\)، \(n^{4}\)، \(5n^{2}+7\)، \(n^{2}\log n\).\n"
  r"\(\Omega(n^{2})\): \(n^{2}\)، \(n\)، \(\sqrt{n}\)، \(\log n\)، \(1\).\n"
  r"\(\Theta(n^{2})\): \(n^{2}\)، \(n^{2}+5\)، \(3n^{2}+5n+2\)، \(n^{2}+n\).\n"
  r"\(o(n^{2})\): \(n\)، \(\log n\)، \(1\)، \(n^{3/2}\).\n"
  r"\(\omega(n^{2})\): \(n^{3}\)، \(n^{4}\)، \(2^{n}\).\n\n"
  r"**الدالة الثانية: \(g(n)=n\log n\).**\n"
  r"\(O(n\log n)\): \(n\log n\)، \(n^{2}\)، \(n^{3}\)، \(n\log^{2}n\).\n"
  r"\(\Omega(n\log n)\): \(n\log n\)، \(n\)، \(\sqrt{n}\)، \(\log n\)، \(1\).\n"
  r"\(\Theta(n\log n)\): \(n\log n\)، \(2n\log n+5\)، \(n\log n+n\)، \(n\log n+\log n\).\n"
  r"\(o(n\log n)\): \(n\)، \(\sqrt{n}\)، \(\log n\)، \(1\).\n"
  r"\(\omega(n\log n)\): \(n^{2}\)، \(n^{2}\log n\)، \(n^{3}\).\n\n"
  r"ولإثبات أي منها بالطريقة السريعة نأخذ \(C\) و\(n_{0}\): ففي \(3n^{2}+5n+2=O(n^{2})\) نجمع المعاملات "
  r"ونأخذ \(n_{0}=1\)، فيكون \(C=3+5+2=10\)، لأن كل حد لا يزيد على معامله مضروبًا في \(n^{2}\) عند "
  r"\(n\ge 1\).")


def main():
    assert len(Q) == 10, len(Q)

    def norm(t):
        return t.replace('\\n', '\n')

    paper = {
        'id': 'ds-2025',
        'year': 2025,
        'tagAr': 'امتحان ٢٠٢٥',
        'tagEn': '2025 paper',
        'titleAr': 'امتحان ٢٠٢٥ — هياكل متقطعة',
        'titleEn': 'Discrete Structures — Final Exam 2025',
        'metaAr': ('الورقة الأصلية: امتحان نهائي — ٦٠ درجة — ١٨٠ دقيقة — كلية الحاسبات والمعلومات، '
                   'جامعة كفر الشيخ — المستوى ٢ — كود CS-201 — واضع الامتحان: د. مصطفى الباز — '
                   'تاريخ الامتحان: 5-1-2025'),
        'metaEn': ('Original paper: final exam — 60 points — 180 minutes — Faculty of Computers and Informatics, '
                   'Kafr El-Sheikh University — Level 2 — code CS-201 — examiner: Dr. Mustapha Elbaz — '
                   'exam date: 5-1-2025'),
        'noteAr': 'ورقة واحدة — وجهان — أجب عن كل الأسئلة',
        'noteEn': 'One page exam — two sides — answer all questions',
        'questions': [],
    }
    for i, item in enumerate(Q, 1):
        qq = {
            'key': 'discrete-structure/ds-2025/q%d' % i,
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
