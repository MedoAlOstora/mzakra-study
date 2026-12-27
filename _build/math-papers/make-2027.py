#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Add the Mathematics III paper of 27-12-2026 (exam 2026-2027) to the site.

The paper is his photo of the printed sheet; the questions are copied as printed
(including "symbolic tool box" and "at the case of highest frequency"). The model
answers start from his worked-solutions PDF and are checked against the subject
material (lectures 1-8 and the book) before publishing.

Run: python3 _build/math-papers/make-2027.py
"""
import json
import os

HERE = os.path.dirname(os.path.abspath(__file__))
SITE = '/tmp/site'
CONTENT = os.path.join(SITE, 'assets/js/content.js')

Q = []

# ---------------------------------------------------------------- 1(a)
Q.append({
    'no': '1(a)',
    'en': r"(a) Find the Laplace transform of the function \(h(t)=t^{2}\sin(2t)\).",
    'ar': r"(أ) أوجد تحويل لابلاس للدالة \(h(t)=t^{2}\sin(2t)\).",
    'ansEn': (
        r"Use \(\mathcal{L}\{t^{n}f(t)\}=(-1)^{n}\dfrac{d^{n}}{ds^{n}}F(s)\) with \(n=2\), where "
        r"\(F(s)=\mathcal{L}\{\sin 2t\}=\dfrac{2}{s^{2}+4}\)." "\n"
        r"Since \((-1)^{2}=+1\) the sign does not change, so we differentiate twice:" "\n"
        r"\[\mathcal{L}\{t^{2}\sin 2t\}=\frac{d^{2}}{ds^{2}}\left[\frac{2}{s^{2}+4}\right].\]" "\n"
        r"First derivative: write \(\dfrac{2}{s^{2}+4}=2(s^{2}+4)^{-1}\) and use the chain rule, with "
        r"\(\dfrac{d}{ds}(s^{2}+4)=2s\):" "\n"
        r"\[F'(s)=2\left[-(s^{2}+4)^{-2}\right](2s)=\frac{-4s}{(s^{2}+4)^{2}}.\]" "\n"
        r"Second derivative by the quotient rule, naming the parts first: \(u=-4s\), \(u'=-4\), "
        r"\(v=(s^{2}+4)^{2}\), \(v'=2(s^{2}+4)(2s)=4s(s^{2}+4)\):" "\n"
        r"\[F''(s)=\frac{(-4)(s^{2}+4)^{2}-(-4s)\cdot 4s(s^{2}+4)}{(s^{2}+4)^{4}}.\]" "\n"
        r"Open the numerator: \(-(-4s)=+4s\) and \(4s\cdot 4s=16s^{2}\), so the numerator becomes "
        r"\(-4(s^{2}+4)^{2}+16s^{2}(s^{2}+4)\):" "\n"
        r"\[F''(s)=\frac{-4(s^{2}+4)^{2}+16s^{2}(s^{2}+4)}{(s^{2}+4)^{4}}.\]" "\n"
        r"Take \((s^{2}+4)\) out of the numerator and divide the denominator by it once:" "\n"
        r"\[F''(s)=\frac{-4(s^{2}+4)+16s^{2}}{(s^{2}+4)^{3}}=\frac{12s^{2}-16}{(s^{2}+4)^{3}}.\]" "\n"
        r"With \((-1)^{2}=+1\) the sign stays as it is, so" "\n"
        r"\[\mathcal{L}\{t^{2}\sin 2t\}=\frac{12s^{2}-16}{(s^{2}+4)^{3}}=\frac{4(3s^{2}-4)}{(s^{2}+4)^{3}}.\]" "\n"
        r"The same value comes from the ready form \(\mathcal{L}\{t^{2}\sin at\}=\dfrac{2a(3s^{2}-a^{2})}{(s^{2}+a^{2})^{3}}\) "
        r"with \(a=2\)."
    ),
    'ansAr': (
        r"نستخدم القاعدة \(\mathcal{L}\{t^{n}f(t)\}=(-1)^{n}\dfrac{d^{n}}{ds^{n}}F(s)\) وعندنا \(n=2\)، حيث "
        r"\(F(s)=\mathcal{L}\{\sin 2t\}=\dfrac{2}{s^{2}+4}\)." "\n"
        r"وبما أن \((-1)^{2}=+1\) فالإشارة لا تتغير، والمعنى أننا نشتق مرتين:" "\n"
        r"\[\mathcal{L}\{t^{2}\sin 2t\}=\frac{d^{2}}{ds^{2}}\left[\frac{2}{s^{2}+4}\right].\]" "\n"
        r"المشتقة الأولى: نكتب \(\dfrac{2}{s^{2}+4}=2(s^{2}+4)^{-1}\) ونشتق بقاعدة السلسلة، ومشتقة ما داخل القوس "
        r"\(\dfrac{d}{ds}(s^{2}+4)=2s\):" "\n"
        r"\[F'(s)=2\left[-(s^{2}+4)^{-2}\right](2s)=\frac{-4s}{(s^{2}+4)^{2}}.\]" "\n"
        r"المشتقة الثانية بقاعدة القسمة، ونسمى الأجزاء أولًا: \(u=-4s\) و\(u'=-4\)، و\(v=(s^{2}+4)^{2}\) "
        r"و\(v'=2(s^{2}+4)(2s)=4s(s^{2}+4)\):" "\n"
        r"\[F''(s)=\frac{(-4)(s^{2}+4)^{2}-(-4s)\cdot 4s(s^{2}+4)}{(s^{2}+4)^{4}}.\]" "\n"
        r"نفك البسط: \(-(-4s)=+4s\)، و\(4s\cdot 4s=16s^{2}\)، فيصير البسط \(-4(s^{2}+4)^{2}+16s^{2}(s^{2}+4)\):" "\n"
        r"\[F''(s)=\frac{-4(s^{2}+4)^{2}+16s^{2}(s^{2}+4)}{(s^{2}+4)^{4}}.\]" "\n"
        r"نأخذ \((s^{2}+4)\) عاملًا مشتركًا من البسط ونقسم المقام عليه مرة واحدة:" "\n"
        r"\[F''(s)=\frac{-4(s^{2}+4)+16s^{2}}{(s^{2}+4)^{3}}=\frac{12s^{2}-16}{(s^{2}+4)^{3}}.\]" "\n"
        r"وبما أن \((-1)^{2}=+1\) تبقى الإشارة كما هى، فالناتج:" "\n"
        r"\[\mathcal{L}\{t^{2}\sin 2t\}=\frac{12s^{2}-16}{(s^{2}+4)^{3}}=\frac{4(3s^{2}-4)}{(s^{2}+4)^{3}}.\]" "\n"
        r"ونفس الناتج من الصيغة الجاهزة \(\mathcal{L}\{t^{2}\sin at\}=\dfrac{2a(3s^{2}-a^{2})}{(s^{2}+a^{2})^{3}}\) عند \(a=2\)."
    ),
})

# ---------------------------------------------------------------- 1(b)
Q.append({
    'no': '1(b)',
    'en': r"(b) If \(F(s)=\dfrac{3s-2}{2s^{2}-6s-2}\) Find the inverse Laplace transform of the function \(F(s)\).",
    'ar': r"(ب) إذا كان \(F(s)=\dfrac{3s-2}{2s^{2}-6s-2}\)، أوجد تحويل لابلاس العكسى للدالة \(F(s)\).",
    'ansEn': (
        r"Divide the numerator and the denominator by 2 so that the coefficient of \(s^{2}\) is one:" "\n"
        r"\[F(s)=\frac{\frac{3}{2}s-1}{s^{2}-3s-1}.\]" "\n"
        r"Complete the square in the denominator:" "\n"
        r"\[s^{2}-3s-1=\left(s-\frac{3}{2}\right)^{2}-\frac{9}{4}-1=\left(s-\frac{3}{2}\right)^{2}-\frac{13}{4}.\]" "\n"
        r"Write the numerator in terms of \(\left(s-\frac{3}{2}\right)\):" "\n"
        r"\[\frac{3}{2}s-1=\frac{3}{2}\left(s-\frac{3}{2}\right)+\frac{5}{4}.\]" "\n"
        r"Split the fraction into a part whose numerator is \(\left(s-\frac{3}{2}\right)\) and a part whose numerator is constant:" "\n"
        r"\[F(s)=\frac{3}{2}\cdot\frac{s-\frac{3}{2}}{\left(s-\frac{3}{2}\right)^{2}-\frac{13}{4}}"
        r"+\frac{5}{4}\cdot\frac{1}{\left(s-\frac{3}{2}\right)^{2}-\frac{13}{4}}.\]" "\n"
        r"Use the shift rules with the hyperbolic functions:" "\n"
        r"\[\mathcal{L}^{-1}\left\{\frac{s-a}{(s-a)^{2}-b^{2}}\right\}=e^{at}\cosh bt,\qquad "
        r"\mathcal{L}^{-1}\left\{\frac{b}{(s-a)^{2}-b^{2}}\right\}=e^{at}\sinh bt.\]" "\n"
        r"Here \(a=\frac{3}{2}\) and \(b^{2}=\frac{13}{4}\), so \(b=\frac{\sqrt{13}}{2}\). The numerator of the second part "
        r"is \(\frac{5}{4}\), not \(b\), so multiply and divide by \(b\): \(\dfrac{5/4}{\sqrt{13}/2}=\dfrac{5}{2\sqrt{13}}\)." "\n"
        r"\[f(t)=e^{\frac{3}{2}t}\left[\frac{3}{2}\cosh\left(\frac{\sqrt{13}}{2}t\right)"
        r"+\frac{5}{2\sqrt{13}}\sinh\left(\frac{\sqrt{13}}{2}t\right)\right].\]" "\n"
        r"The roots of the denominator are real, which is why the answer comes out in \(\cosh\) and \(\sinh\), not in "
        r"\(\cos\) and \(\sin\)."
    ),
    'ansAr': (
        r"نقسم البسط والمقام على ٢ ليكون معامل \(s^{2}\) واحدًا:" "\n"
        r"\[F(s)=\frac{\frac{3}{2}s-1}{s^{2}-3s-1}.\]" "\n"
        r"نكمل المربع فى المقام:" "\n"
        r"\[s^{2}-3s-1=\left(s-\frac{3}{2}\right)^{2}-\frac{9}{4}-1=\left(s-\frac{3}{2}\right)^{2}-\frac{13}{4}.\]" "\n"
        r"ونكتب البسط بدلالة \(\left(s-\frac{3}{2}\right)\):" "\n"
        r"\[\frac{3}{2}s-1=\frac{3}{2}\left(s-\frac{3}{2}\right)+\frac{5}{4}.\]" "\n"
        r"فنفصل الكسر إلى جزأين، جزء بسطه \(\left(s-\frac{3}{2}\right)\) وجزء بسطه ثابت:" "\n"
        r"\[F(s)=\frac{3}{2}\cdot\frac{s-\frac{3}{2}}{\left(s-\frac{3}{2}\right)^{2}-\frac{13}{4}}"
        r"+\frac{5}{4}\cdot\frac{1}{\left(s-\frac{3}{2}\right)^{2}-\frac{13}{4}}.\]" "\n"
        r"نستخدم قانونى الإزاحة مع الدوال الزائدية:" "\n"
        r"\[\mathcal{L}^{-1}\left\{\frac{s-a}{(s-a)^{2}-b^{2}}\right\}=e^{at}\cosh bt,\qquad "
        r"\mathcal{L}^{-1}\left\{\frac{b}{(s-a)^{2}-b^{2}}\right\}=e^{at}\sinh bt.\]" "\n"
        r"هنا \(a=\frac{3}{2}\) و\(b^{2}=\frac{13}{4}\) أى \(b=\frac{\sqrt{13}}{2}\)، وبسط الجزء الثانى \(\frac{5}{4}\) "
        r"وليس \(b\)، فنضرب ونقسم على \(b\): \(\dfrac{5/4}{\sqrt{13}/2}=\dfrac{5}{2\sqrt{13}}\)." "\n"
        r"\[f(t)=e^{\frac{3}{2}t}\left[\frac{3}{2}\cosh\left(\frac{\sqrt{13}}{2}t\right)"
        r"+\frac{5}{2\sqrt{13}}\sinh\left(\frac{\sqrt{13}}{2}t\right)\right].\]" "\n"
        r"جذور المقام حقيقية، ولهذا يظهر الناتج بالزائدى \(\cosh\) و\(\sinh\) لا بالجيب وجيب التمام."
    ),
})

# ---------------------------------------------------------------- 2
Q.append({
    'no': '2',
    'en': r"2- Find the Fourier Sine series of \(f(x)=\cos x\) for \(x\in[0,\pi]\)",
    'ar': r"٢- أوجد متسلسلة فورييه الجيبية للدالة \(f(x)=\cos x\) على الفترة \(x\in[0,\pi]\).",
    'ansEn': (
        r"The series asked for is a sine series only, so the cosine coefficients \(a_{0}\) and \(a_{n}\) are zero and "
        r"only \(b_{n}\) is needed:" "\n"
        r"\[b_{n}=\frac{2}{\pi}\int_{0}^{\pi}\cos x\,\sin(nx)\,dx.\]" "\n"
        r"Turn the product into a sum:" "\n"
        r"\[\cos x\sin(nx)=\frac{1}{2}\left[\sin\left((n+1)x\right)+\sin\left((n-1)x\right)\right].\]" "\n"
        r"Integrate term by term, using \(\int_{0}^{\pi}\sin(kx)\,dx=\dfrac{1-(-1)^{k}}{k}\):" "\n"
        r"\[b_{n}=\frac{1}{\pi}\left[\frac{1-(-1)^{n+1}}{n+1}+\frac{1-(-1)^{n-1}}{n-1}\right].\]" "\n"
        r"Since \((-1)^{n+1}=(-1)^{n-1}\), we get \(1-(-1)^{n+1}=1+(-1)^{n}\), and adding the two fractions:" "\n"
        r"\[b_{n}=\frac{2n}{\pi\left(n^{2}-1\right)}\left[(-1)^{n}+1\right],\qquad n\neq1.\]" "\n"
        r"Now separate the cases:" "\n"
        r"- If \(n\) is odd then \((-1)^{n}=-1\), so \(b_{n}=0\)." "\n"
        r"- If \(n=1\) then \(\int_{0}^{\pi}\cos x\sin x\,dx=\frac{1}{2}\int_{0}^{\pi}\sin 2x\,dx=0\), so \(b_{1}=0\)." "\n"
        r"- If \(n\) is even then \((-1)^{n}=1\), so \(b_{n}=\dfrac{4n}{\pi\left(n^{2}-1\right)}\)." "\n"
        r"Write the even index as \(n=2m\):" "\n"
        r"\[b_{2m}=\frac{8m}{\pi\left(4m^{2}-1\right)}.\]" "\n"
        r"So the series is, after renaming \(2m\) back to \(n\):" "\n"
        r"\[\cos x\sim\frac{8}{\pi}\sum_{n=1}^{\infty}\frac{n\,\sin(2nx)}{4n^{2}-1},\qquad 0<x<\pi.\]" "\n"
        r"Quick check: the first term at \(n=1\) is \(\dfrac{8}{\pi}\cdot\dfrac{\sin 2x}{3}\), which is \(b_{2}\sin 2x\) "
        r"from the direct calculation."
    ),
    'ansAr': (
        r"المتسلسلة المطلوبة جيبية فقط، فمعاملا جيب التمام \(a_{0}\) و\(a_{n}\) يساويان صفرًا، والمطلوب حساب \(b_{n}\) وحده:" "\n"
        r"\[b_{n}=\frac{2}{\pi}\int_{0}^{\pi}\cos x\,\sin(nx)\,dx.\]" "\n"
        r"نحوّل حاصل الضرب إلى مجموع:" "\n"
        r"\[\cos x\sin(nx)=\frac{1}{2}\left[\sin\left((n+1)x\right)+\sin\left((n-1)x\right)\right].\]" "\n"
        r"ونكامل حدًّا حدًّا، مع \(\int_{0}^{\pi}\sin(kx)\,dx=\dfrac{1-(-1)^{k}}{k}\):" "\n"
        r"\[b_{n}=\frac{1}{\pi}\left[\frac{1-(-1)^{n+1}}{n+1}+\frac{1-(-1)^{n-1}}{n-1}\right].\]" "\n"
        r"وبما أن \((-1)^{n+1}=(-1)^{n-1}\) يصير \(1-(-1)^{n+1}=1+(-1)^{n}\)، وبجمع الكسرين:" "\n"
        r"\[b_{n}=\frac{2n}{\pi\left(n^{2}-1\right)}\left[(-1)^{n}+1\right],\qquad n\neq1.\]" "\n"
        r"ثم نفصل الحالات:" "\n"
        r"- لو كان \(n\) فرديًّا فإن \((-1)^{n}=-1\) فيكون \(b_{n}=0\)." "\n"
        r"- لو كان \(n=1\) فإن \(\int_{0}^{\pi}\cos x\sin x\,dx=\frac{1}{2}\int_{0}^{\pi}\sin 2x\,dx=0\)، إذن \(b_{1}=0\)." "\n"
        r"- لو كان \(n\) زوجيًّا فإن \((-1)^{n}=1\) فيكون \(b_{n}=\dfrac{4n}{\pi\left(n^{2}-1\right)}\)." "\n"
        r"نكتب الدليل الزوجى على الصورة \(n=2m\):" "\n"
        r"\[b_{2m}=\frac{8m}{\pi\left(4m^{2}-1\right)}.\]" "\n"
        r"فتصير المتسلسلة، بعد إعادة تسمية \(2m\) بالرمز \(n\):" "\n"
        r"\[\cos x\sim\frac{8}{\pi}\sum_{n=1}^{\infty}\frac{n\,\sin(2nx)}{4n^{2}-1},\qquad 0<x<\pi.\]" "\n"
        r"تحقق سريع: أول حد عند \(n=1\) هو \(\dfrac{8}{\pi}\cdot\dfrac{\sin 2x}{3}\)، وهو نفس \(b_{2}\sin 2x\) من الحساب المباشر."
    ),
})

# ---------------------------------------------------------------- 3(a)
Q.append({
    'no': '3(a)',
    'en': r"3- (a) Find the Laplace transform of the function \(f(t)=t^{n}\), where \(n\) is positive integer.",
    'ar': r"٣- (أ) أوجد تحويل لابلاس للدالة \(f(t)=t^{n}\) حيث \(n\) عدد صحيح موجب.",
    'ansEn': (
        r"From the definition, with \(s>0\):" "\n"
        r"\[F_{n}(s)=\int_{0}^{\infty}t^{n}e^{-st}\,dt.\]" "\n"
        r"Integrate by parts with \(u=t^{n}\) and \(dv=e^{-st}dt\), so \(du=n\,t^{n-1}dt\) and "
        r"\(v=-\dfrac{e^{-st}}{s}\):" "\n"
        r"\[F_{n}(s)=\left[-\frac{t^{n}e^{-st}}{s}\right]_{0}^{\infty}+\frac{n}{s}\int_{0}^{\infty}t^{n-1}e^{-st}\,dt.\]" "\n"
        r"The boundary term is zero at both ends because \(s>0\), so" "\n"
        r"\[F_{n}(s)=\frac{n}{s}F_{n-1}(s).\]" "\n"
        r"Repeat until the power reaches zero:" "\n"
        r"\[F_{n}(s)=\frac{n}{s}\cdot\frac{n-1}{s}\cdot\frac{n-2}{s}\cdots\frac{1}{s}\cdot F_{0}(s).\]" "\n"
        r"With \(F_{0}(s)=\mathcal{L}\{1\}=\dfrac{1}{s}\), the numerator is \(1\cdot2\cdots n=n!\) and the denominator "
        r"carries \(s\) repeated \(n+1\) times:" "\n"
        r"\[\mathcal{L}\{t^{n}\}=\frac{n!}{s^{n+1}}.\]" "\n"
        r"Check on small powers:" "\n"
        r"- \(n=0\): \(\mathcal{L}\{1\}=\dfrac{1}{s}\)." "\n"
        r"- \(n=1\): \(\mathcal{L}\{t\}=\dfrac{1}{s^{2}}\)." "\n"
        r"- \(n=2\): \(\mathcal{L}\{t^{2}\}=\dfrac{2}{s^{3}}\)." "\n"
        r"- \(n=3\): \(\mathcal{L}\{t^{3}\}=\dfrac{6}{s^{4}}\)." "\n"
        r"Every line agrees with \(n!/s^{n+1}\), and the power of \(s\) is always one higher than the power of \(t\)."
    ),
    'ansAr': (
        r"من التعريف، مع \(s>0\):" "\n"
        r"\[F_{n}(s)=\int_{0}^{\infty}t^{n}e^{-st}\,dt.\]" "\n"
        r"نكامل بالأجزاء مع \(u=t^{n}\) و\(dv=e^{-st}dt\)، فيكون \(du=n\,t^{n-1}dt\) و\(v=-\dfrac{e^{-st}}{s}\):" "\n"
        r"\[F_{n}(s)=\left[-\frac{t^{n}e^{-st}}{s}\right]_{0}^{\infty}+\frac{n}{s}\int_{0}^{\infty}t^{n-1}e^{-st}\,dt.\]" "\n"
        r"الحد الطرفى يروح لصفر عند الطرفين لأن \(s>0\)، فيتبقى:" "\n"
        r"\[F_{n}(s)=\frac{n}{s}F_{n-1}(s).\]" "\n"
        r"نكرر العلاقة حتى يصل الأس إلى صفر:" "\n"
        r"\[F_{n}(s)=\frac{n}{s}\cdot\frac{n-1}{s}\cdot\frac{n-2}{s}\cdots\frac{1}{s}\cdot F_{0}(s).\]" "\n"
        r"وحيث \(F_{0}(s)=\mathcal{L}\{1\}=\dfrac{1}{s}\)، والبسط حاصل ضرب \(1\cdot2\cdots n=n!\)، والمقام فيه \(s\) "
        r"مكررة \(n+1\) مرة:" "\n"
        r"\[\mathcal{L}\{t^{n}\}=\frac{n!}{s^{n+1}}.\]" "\n"
        r"تحقق على الأسس الصغيرة:" "\n"
        r"- \(n=0\): \(\mathcal{L}\{1\}=\dfrac{1}{s}\)." "\n"
        r"- \(n=1\): \(\mathcal{L}\{t\}=\dfrac{1}{s^{2}}\)." "\n"
        r"- \(n=2\): \(\mathcal{L}\{t^{2}\}=\dfrac{2}{s^{3}}\)." "\n"
        r"- \(n=3\): \(\mathcal{L}\{t^{3}\}=\dfrac{6}{s^{4}}\)." "\n"
        r"كل سطر يوافق \(n!/s^{n+1}\)، وأس \(s\) دائمًا أعلى من أس \(t\) بواحد."
    ),
})

# ---------------------------------------------------------------- 3(b)
Q.append({
    'no': '3(b)',
    'en': r"(b) Find the Fourier series coefficients \(C_{n}\).",
    'ar': r"(ب) أوجد معاملات متسلسلة فورييه \(C_{n}\).",
    'ansEn': (
        r"The paper does not name a particular function, so the coefficients are written from their definition. For a "
        r"periodic signal \(p(t)\) of period \(T\), with \(p(t)=\sum_{n=-\infty}^{\infty}C_{n}e^{2\pi jn f_{s}t}\) and "
        r"\(f_{s}=\dfrac{1}{T}\):" "\n"
        r"\[C_{n}=\frac{1}{T}\int_{-\frac{T}{2}}^{\frac{T}{2}}p(t)\,e^{-2\pi jn f_{s}t}\,dt.\]" "\n"
        r"Where it comes from: multiply both sides by \(e^{-2\pi jn f_{s}t}\) and integrate over one full period. Every "
        r"term vanishes because the exponents cancel only for the same index \(n\), what remains is "
        r"\(C_{n}\int dt=C_{n}T\), and dividing by \(T\) gives the formula." "\n"
        r"When the period is \(2\pi\) the same formula reads \(C_{n}=\dfrac{1}{2\pi}\int_{0}^{2\pi}p(t)e^{-jnt}dt\)." "\n"
        r"The complex coefficients relate to the real ones as follows:" "\n"
        r"\[C_{0}=\frac{a_{0}}{2},\qquad C_{n}=\frac{a_{n}-jb_{n}}{2},\qquad C_{-n}=\frac{a_{n}+jb_{n}}{2}\qquad(n\ge1).\]" "\n"
        r"Note the minus sign in the exponent of the integral against the plus sign in the series; mixing the two up is "
        r"the usual mistake here."
    ),
    'ansAr': (
        r"الورقة لا تحدد دالة بعينها، فتُكتب المعاملات من تعريفها. لدالة دورية \(p(t)\) دورتها \(T\)، حيث "
        r"\(p(t)=\sum_{n=-\infty}^{\infty}C_{n}e^{2\pi jn f_{s}t}\) و\(f_{s}=\dfrac{1}{T}\):" "\n"
        r"\[C_{n}=\frac{1}{T}\int_{-\frac{T}{2}}^{\frac{T}{2}}p(t)\,e^{-2\pi jn f_{s}t}\,dt.\]" "\n"
        r"ومن أين جاءت: نضرب الطرفين فى \(e^{-2\pi jn f_{s}t}\) ونكامل على دورة كاملة؛ كل الحدود تعطى صفرًا لأن الأس "
        r"لا يلغى إلا عند نفس الدليل \(n\)، ويتبقى \(C_{n}\int dt=C_{n}T\)، وبالقسمة على \(T\) نحصل على الصيغة." "\n"
        r"وعندما تكون الدورة \(2\pi\) تصبح الصيغة \(C_{n}=\dfrac{1}{2\pi}\int_{0}^{2\pi}p(t)e^{-jnt}dt\)." "\n"
        r"وترتبط المعاملات المركبة بالحقيقية كالآتى:" "\n"
        r"\[C_{0}=\frac{a_{0}}{2},\qquad C_{n}=\frac{a_{n}-jb_{n}}{2},\qquad C_{-n}=\frac{a_{n}+jb_{n}}{2}\qquad(n\ge1).\]" "\n"
        r"لاحظ الإشارة السالبة فى أس التكامل مقابل الموجبة فى المتسلسلة، وهذا الفرق هو أشهر خطأ فى هذا الجزء."
    ),
})

# ---------------------------------------------------------------- 4
Q.append({
    'no': '4',
    'en': r"4- Find the Real Signal \(x_{s}(f)\) at the case of highest frequency.",
    'ar': r"٤- أوجد الإشارة الحقيقية \(x_{s}(f)\) عند حالة أعلى تردد.",
    'ansEn': (
        r"The paper does not name a particular signal, so the answer is the general law. Start from sampling: the "
        r"signal \(x(t)\) is multiplied by the periodic sampling function \(p(t)\) of period \(T\):" "\n"
        r"\[x_{s}(t)=x(t)\,p(t),\qquad p(t)=\sum_{n=-\infty}^{\infty}C_{n}e^{2\pi jn f_{s}t},\qquad f_{s}=\frac{1}{T}.\]" "\n"
        r"Substitute and take the Fourier transform. Multiplying by \(e^{2\pi jn f_{s}t}\) in time shifts the spectrum in "
        r"frequency by \(n f_{s}\), so" "\n"
        r"\[X_{s}(f)=\sum_{n=-\infty}^{\infty}C_{n}\,X\left(f-n f_{s}\right).\]" "\n"
        r"So the spectrum of the sampled signal is a set of copies of \(X(f)\), one copy at every multiple of the "
        r"sampling frequency, each weighted by \(C_{n}\)." "\n"
        r"The signal is real, so its spectrum is conjugate symmetric, \(X(-f)=X^{*}(f)\): the magnitude is symmetric "
        r"about zero and the phase changes sign." "\n"
        r"Now the highest-frequency case. If the highest frequency in the signal is \(f_{max}\), each copy is "
        r"\(2f_{max}\) wide, and the copies must not overlap:" "\n"
        r"\[f_{s}\ge 2f_{max},\qquad T\le\frac{1}{2f_{max}}.\]" "\n"
        r"That is the Nyquist condition: the sampling frequency may not be less than twice the highest frequency, and "
        r"the highest frequency that can be represented is \(f_{s}/2\)." "\n"
        r"If \(f_{s}<2f_{max}\) the copies overlap, high frequencies fold back as low ones (aliasing), and the original "
        r"signal cannot be recovered correctly."
    ),
    'ansAr': (
        r"الورقة لا تحدد إشارة بعينها، فالمطلوب القانون العام. نبدأ من أخذ العينات: تُضرب الإشارة \(x(t)\) فى دالة "
        r"أخذ العينات الدورية \(p(t)\) دورتها \(T\):" "\n"
        r"\[x_{s}(t)=x(t)\,p(t),\qquad p(t)=\sum_{n=-\infty}^{\infty}C_{n}e^{2\pi jn f_{s}t},\qquad f_{s}=\frac{1}{T}.\]" "\n"
        r"نعوّض ونأخذ تحويل فورييه؛ والضرب فى \(e^{2\pi jn f_{s}t}\) فى الزمن معناه إزاحة فى التردد بمقدار \(n f_{s}\)، إذن" "\n"
        r"\[X_{s}(f)=\sum_{n=-\infty}^{\infty}C_{n}\,X\left(f-n f_{s}\right).\]" "\n"
        r"أى أن طيف الإشارة المأخوذة عيناتها نسخ من الطيف الأصلى \(X(f)\)، نسخة عند كل مضاعف لتردد أخذ العينات، ووزن كل نسخة \(C_{n}\)." "\n"
        r"والإشارة حقيقية، فطيفها مرافق متماثل \(X(-f)=X^{*}(f)\): المقدار متماثل حول الصفر، والطور إشارته تتعكس." "\n"
        r"أما حالة أعلى تردد: لو كان أعلى تردد فى الإشارة \(f_{max}\)، فعرض كل نسخة \(2f_{max}\)، ولكى لا تتداخل النسخ:" "\n"
        r"\[f_{s}\ge 2f_{max},\qquad T\le\frac{1}{2f_{max}}.\]" "\n"
        r"وهذا شرط نايكويست: تردد أخذ العينات لا يقل عن ضعف أعلى تردد، وأعلى تردد يمكن تمثيله هو \(f_{s}/2\)." "\n"
        r"ولو كان \(f_{s}<2f_{max}\) تداخلت النسخ، وانطوت الترددات العالية على هيئة ترددات منخفضة (aliasing)، "
        r"فلا تُسترجع الإشارة الأصلية صحيحة."
    ),
})

# ---------------------------------------------------------------- 5
Q.append({
    'no': '5',
    'en': r"5- Find Z-transform using symbolic tool box \(X(nT)=a^{n}\cos\left(\dfrac{n\pi}{2}\right)\).",
    'ar': r"٥- أوجد تحويل Z باستخدام symbolic tool box للدالة \(X(nT)=a^{n}\cos\left(\dfrac{n\pi}{2}\right)\).",
    'ansEn': (
        r"With the MATLAB symbolic toolbox:" "\n"
        r"syms n a z" "\n"
        r"f = a^n * cos(n*pi/2);" "\n"
        r"X = ztrans(f, n, z)" "\n"
        r"The first line declares the symbols, the second writes the sequence, and the third computes the Z-transform:" "\n"
        r"\[X(z)=\frac{z^{2}}{z^{2}+a^{2}}=\frac{1}{1+a^{2}z^{-2}},\qquad |z|>|a|.\]" "\n"
        r"By hand, from the definition:" "\n"
        r"\[X(z)=\sum_{n=0}^{\infty}a^{n}\cos\left(\frac{n\pi}{2}\right)z^{-n}.\]" "\n"
        r"The value of \(\cos\left(\frac{n\pi}{2}\right)\) repeats every four steps: \(1,0,-1,0\). So the odd terms are "
        r"zero and only the even ones survive." "\n"
        r"Write \(n=2k\), so that \(\cos(k\pi)=(-1)^{k}\):" "\n"
        r"\[X(z)=\sum_{k=0}^{\infty}a^{2k}(-1)^{k}z^{-2k}=\sum_{k=0}^{\infty}\left(-a^{2}z^{-2}\right)^{k}.\]" "\n"
        r"This is a geometric series whose first term is 1 and whose ratio is \(r=-a^{2}z^{-2}\), so its sum is "
        r"\(\dfrac{1}{1-r}\):" "\n"
        r"\[X(z)=\frac{1}{1+a^{2}z^{-2}}=\frac{z^{2}}{z^{2}+a^{2}},\qquad |z|>|a|.\]" "\n"
        r"The hand calculation gives the same result as MATLAB, with region of convergence \(|z|>|a|\)."
    ),
    'ansAr': (
        r"بأدوات MATLAB الرمزية:" "\n"
        r"syms n a z" "\n"
        r"f = a^n * cos(n*pi/2);" "\n"
        r"X = ztrans(f, n, z)" "\n"
        r"السطر الأول يعرّف الرموز، والثانى يكتب الدالة، والثالث يحسب تحويل Z:" "\n"
        r"\[X(z)=\frac{z^{2}}{z^{2}+a^{2}}=\frac{1}{1+a^{2}z^{-2}},\qquad |z|>|a|.\]" "\n"
        r"وباليد للتحقق، من التعريف:" "\n"
        r"\[X(z)=\sum_{n=0}^{\infty}a^{n}\cos\left(\frac{n\pi}{2}\right)z^{-n}.\]" "\n"
        r"قيمة \(\cos\left(\frac{n\pi}{2}\right)\) تتكرر كل أربع خطوات: \(1,0,-1,0\). فالحدود الفردية بصفر، والزوجية وحدها تبقى." "\n"
        r"نكتب \(n=2k\) فيكون \(\cos(k\pi)=(-1)^{k}\):" "\n"
        r"\[X(z)=\sum_{k=0}^{\infty}a^{2k}(-1)^{k}z^{-2k}=\sum_{k=0}^{\infty}\left(-a^{2}z^{-2}\right)^{k}.\]" "\n"
        r"وهذه متسلسلة هندسية أول حدها ١ ونسبتها \(r=-a^{2}z^{-2}\)، ومجموعها \(\dfrac{1}{1-r}\):" "\n"
        r"\[X(z)=\frac{1}{1+a^{2}z^{-2}}=\frac{z^{2}}{z^{2}+a^{2}},\qquad |z|>|a|.\]" "\n"
        r"الحساب اليدوى يعطى نفس ناتج MATLAB، ومنطقة التقارب \(|z|>|a|\)."
    ),
})

PAPER = {
    'id': 'math3-2027', 'year': 2027,
    'tagAr': 'امتحان ٢٠٢٧', 'tagEn': '2027 paper',
    'titleAr': 'امتحان ٢٠٢٧ — رياضيات ٣',
    'titleEn': 'Mathematics III — First Term Exam 2026-2027',
    'metaAr': ('الورقة الأصلية: امتحان الفصل الأول (٢٠٢٦-٢٠٢٧) — الزمن: ٣ ساعات — الفرقة الثانية — '
               'Mathematics III — كلية الحاسبات والمعلومات، جامعة كفر الشيخ — General & Bio. — واضع الامتحان: '
               'Prof. Dr. Osama Abo-Seida — التاريخ المطبوع على الورقة: 27-12-2026 — '
               'الورقة مش مطبوع عليها درجات'),
    'metaEn': ('Original paper: first term exam (2026-2027) — Time: 3 Hours — Second year — Mathematics III — '
               'Faculty of Computers & Information, Kafrelsheikh University — General & Bio. — examiner: '
               'Prof. Dr. Osama Abo-Seida — date printed on the paper: 27-12-2026 — no marks printed on the paper'),
    'noteAr': 'صفحة واحدة مطبوعة — «Answer the following questions» — خمسة أسئلة',
    'noteEn': 'One printed page — "Answer the following questions" — five questions',
    'questions': Q,
}


def build():
    items = []
    for i, q in enumerate(PAPER['questions'], 1):
        items.append({
            'key': 'math-3/%s/q%d' % (PAPER['id'], i),
            'no': q['no'],
            'type': 'essay',
            'question': {'ar': q['ar'], 'en': q['en']},
            'modelAnswer': {'ar': q['ansAr'], 'en': q['ansEn']},
        })
    paper = {k: v for k, v in PAPER.items() if k != 'questions'}
    paper['questions'] = items
    json.dump(paper, open(os.path.join(HERE, '2027.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    print('2027: %d questions' % len(items))
    return paper


def patch(paper):
    src = open(CONTENT, encoding='utf-8').read()
    i = src.find('window.MZ_CONTENT = ')
    j = src.find(';\n', i)
    doc = json.loads(src[i + len('window.MZ_CONTENT = '):j].rstrip().rstrip(';'))
    sub = [s for s in doc['subjects'] if s['id'] == 'math-3'][0]
    papers = [p for p in sub['papers'] if p['id'] != paper['id']]
    papers.insert(0, paper)
    papers.sort(key=lambda p: -int(p['year']))
    sub['papers'] = papers
    out = src[:i] + 'window.MZ_CONTENT = ' + json.dumps(doc, ensure_ascii=False, separators=(',', ':')) + src[j:]
    open(CONTENT, 'w', encoding='utf-8').write(out)
    print('content.js written, math-3 papers =', [p['id'] for p in papers])


if __name__ == '__main__':
    patch(build())
