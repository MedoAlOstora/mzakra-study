# -*- coding: utf-8 -*-
"""The three Mathematics III papers, transcribed from the printed scans.

Source: his Drive, «2 year frist term final → رياضيات 3 → old finals & midterm &
oral & practical Exams»: 2026.pdf (exam 2025-2026, date 28-12-2025), 2025.pdf
(exam 2024-2025, date 1-1-2025), 2024.pdf (exam 2023-2024, date 31-12-2023).
Each is one printed page of five questions. The questions are copied as printed;
the model answers are worked from the subject material, never from the handwriting
on the scans. No marks are printed on any of them, so nothing is graded.
"""

PROOF_EN = (
    r"Integrate by parts with \(u=e^{-2\pi ikx}\) and \(dv=f'(x)\,dx\), so \(du=-2\pi ik\,e^{-2\pi ikx}dx\) "
    r"and \(v=f(x)\):" "\n"
    r"\[F_{s}[f'(x)](k)=\Big[f(x)e^{-2\pi ikx}\Big]_{-\infty}^{\infty}+2\pi ik\int_{-\infty}^{\infty}f(x)e^{-2\pi ikx}dx.\]" "\n"
    r"The boundary term is zero because \(f(x)\to0\) as \(x\to\pm\infty\), so" "\n"
    r"\[F_{s}[f'(x)](k)=2\pi ik\,F_{s}[f(x)](k).\]" "\n"
    r"Now assume the formula holds for \(n-1\), that is \(F_{s}[f^{(n-1)}](k)=(2\pi ik)^{n-1}F_{s}[f](k)\), "
    r"and apply the \(n=1\) result to \(g=f^{(n-1)}\):" "\n"
    r"\[F_{s}[f^{(n)}](k)=F_{s}[g'](k)=2\pi ik\,F_{s}[g](k)=(2\pi ik)^{n}F_{s}[f](k).\]" "\n"
    r"By induction the formula holds for every \(n\ge1\)."
)

PROOF_AR = (
    r"نكامل بالأجزاء مع \(u=e^{-2\pi ikx}\) و\(dv=f'(x)\,dx\)، فيكون \(du=-2\pi ik\,e^{-2\pi ikx}dx\) "
    r"و\(v=f(x)\):" "\n"
    r"\[F_{s}[f'(x)](k)=\Big[f(x)e^{-2\pi ikx}\Big]_{-\infty}^{\infty}+2\pi ik\int_{-\infty}^{\infty}f(x)e^{-2\pi ikx}dx.\]" "\n"
    r"حد النهايات يساوى صفر لأن \(f(x)\to0\) عند \(x\to\pm\infty\)، إذن" "\n"
    r"\[F_{s}[f'(x)](k)=2\pi ik\,F_{s}[f(x)](k).\]" "\n"
    r"نفرض صحة الصيغة عند \(n-1\)، أى \(F_{s}[f^{(n-1)}](k)=(2\pi ik)^{n-1}F_{s}[f](k)\)، ونطبق نتيجة \(n=1\) "
    r"على \(g=f^{(n-1)}\):" "\n"
    r"\[F_{s}[f^{(n)}](k)=F_{s}[g'](k)=2\pi ik\,F_{s}[g](k)=(2\pi ik)^{n}F_{s}[f](k).\]" "\n"
    r"وبالاستقراء تصح الصيغة لكل \(n\ge1\)."
)

CN_EN = (
    r"The paper prints this part without naming a function, so the coefficients are written from their definition. "
    r"For a function \(f\) of period \(T\), with \(f(x)=\sum_{n}C_{n}e^{2\pi inx/T}\)," "\n"
    r"\[C_{n}=\frac{1}{T}\int_{0}^{T}f(x)\,e^{-2\pi inx/T}dx.\]" "\n"
    r"For period \(2\pi\) this reads \(C_{n}=\frac{1}{2\pi}\int_{0}^{2\pi}f(x)e^{-inx}dx\), and the complex "
    r"coefficients relate to the real ones by" "\n"
    r"\[C_{0}=\frac{a_{0}}{2},\qquad C_{n}=\frac{a_{n}-ib_{n}}{2},\qquad C_{-n}=\frac{a_{n}+ib_{n}}{2}\quad(n\ge1).\]"
)

CN_AR = (
    r"الورقة تكتب هذا الجزء من غير تحديد دالة، فتُكتب المعاملات من تعريفها. لدالة \(f\) دورتها \(T\)، "
    r"حيث \(f(x)=\sum_{n}C_{n}e^{2\pi inx/T}\)،" "\n"
    r"\[C_{n}=\frac{1}{T}\int_{0}^{T}f(x)\,e^{-2\pi inx/T}dx.\]" "\n"
    r"وعندما تكون الدورة \(2\pi\) تصبح \(C_{n}=\frac{1}{2\pi}\int_{0}^{2\pi}f(x)e^{-inx}dx\)، وترتبط المعاملات "
    r"المركبة بالحقيقية كالآتى:" "\n"
    r"\[C_{0}=\frac{a_{0}}{2},\qquad C_{n}=\frac{a_{n}-ib_{n}}{2},\qquad C_{-n}=\frac{a_{n}+ib_{n}}{2}\quad(n\ge1).\]"
)

LN_EN = (
    r"Start from \(\mathcal{L}\{1\}=\frac{1}{s}\) and use \(\mathcal{L}\{t^{n}f(t)\}=(-1)^{n}\frac{d^{n}}{ds^{n}}\mathcal{L}\{f(t)\}\):" "\n"
    r"\[\mathcal{L}\{t^{n}\}=(-1)^{n}\frac{d^{n}}{ds^{n}}\left(\frac{1}{s}\right)=(-1)^{n}(-1)^{n}\frac{n!}{s^{n+1}}=\frac{n!}{s^{n+1}},\qquad s>0.\]"
)
LN_AR = (
    r"نبدأ من \(\mathcal{L}\{1\}=\frac{1}{s}\) ونستخدم \(\mathcal{L}\{t^{n}f(t)\}=(-1)^{n}\frac{d^{n}}{ds^{n}}\mathcal{L}\{f(t)\}\):" "\n"
    r"\[\mathcal{L}\{t^{n}\}=(-1)^{n}\frac{d^{n}}{ds^{n}}\left(\frac{1}{s}\right)=(-1)^{n}(-1)^{n}\frac{n!}{s^{n+1}}=\frac{n!}{s^{n+1}},\qquad s>0.\]"
)

COS_EN = (
    r"For the cosine series \(f(x)=\frac{a_{0}}{2}+\sum_{n\ge1}a_{n}\cos nx\)," "\n"
    r"\[a_{0}=\frac{2}{\pi}\int_{0}^{\pi}x\,dx=\pi,\qquad "
    r"a_{n}=\frac{2}{\pi}\int_{0}^{\pi}x\cos nx\,dx=\frac{2}{\pi}\left[\frac{x\sin nx}{n}+\frac{\cos nx}{n^{2}}\right]_{0}^{\pi}"
    r"=\frac{2\big((-1)^{n}-1\big)}{\pi n^{2}}.\]" "\n"
    r"So \(a_{n}=0\) for even \(n\) and \(a_{n}=-\frac{4}{\pi n^{2}}\) for odd \(n\), and" "\n"
    r"\[x=\frac{\pi}{2}-\frac{4}{\pi}\sum_{k=0}^{\infty}\frac{\cos(2k+1)x}{(2k+1)^{2}},\qquad 0\le x\le\pi.\]"
)
COS_AR = (
    r"لمتسلسلة الجيوب التمام \(f(x)=\frac{a_{0}}{2}+\sum_{n\ge1}a_{n}\cos nx\):" "\n"
    r"\[a_{0}=\frac{2}{\pi}\int_{0}^{\pi}x\,dx=\pi,\qquad "
    r"a_{n}=\frac{2}{\pi}\int_{0}^{\pi}x\cos nx\,dx=\frac{2}{\pi}\left[\frac{x\sin nx}{n}+\frac{\cos nx}{n^{2}}\right]_{0}^{\pi}"
    r"=\frac{2\big((-1)^{n}-1\big)}{\pi n^{2}}.\]" "\n"
    r"إذن \(a_{n}=0\) عند \(n\) الزوجى و\(a_{n}=-\frac{4}{\pi n^{2}}\) عند \(n\) الفردى، ومنه" "\n"
    r"\[x=\frac{\pi}{2}-\frac{4}{\pi}\sum_{k=0}^{\infty}\frac{\cos(2k+1)x}{(2k+1)^{2}},\qquad 0\le x\le\pi.\]"
)

EXPZ_EN = (
    r"With \(K=e^{-aT}\)," "\n"
    r"\[X(z)=\sum_{n=0}^{\infty}K^{n}z^{-n}=1+Kz^{-1}+K^{2}z^{-2}+\dots=\frac{1}{1-Kz^{-1}}=\frac{z}{z-e^{-aT}},\qquad |z|>e^{-aT}.\]" "\n"
    r"Since \(a>0\) we have \(K=e^{-aT}<1\), so the geometric series converges for \(|z|>K\)."
)
EXPZ_AR = (
    r"بوضع \(K=e^{-aT}\)،" "\n"
    r"\[X(z)=\sum_{n=0}^{\infty}K^{n}z^{-n}=1+Kz^{-1}+K^{2}z^{-2}+\dots=\frac{1}{1-Kz^{-1}}=\frac{z}{z-e^{-aT}},\qquad |z|>e^{-aT}.\]" "\n"
    r"وبما أن \(a>0\) فإن \(K=e^{-aT}<1\)، فالمتسلسلة الهندسية تتقارب عند \(|z|>K\)."
)

COSN_EN = (
    r"Use \(\mathcal{Z}\{a^{n}\cos\omega n\}=\dfrac{1-az^{-1}\cos\omega}{1-2az^{-1}\cos\omega+a^{2}z^{-2}}\) with "
    r"\(\omega=\frac{\pi}{2}\), where \(\cos\frac{\pi}{2}=0\):" "\n"
    r"\[X(z)=\frac{1}{1+a^{2}z^{-2}}=\frac{z^{2}}{z^{2}+a^{2}},\qquad |z|>|a|.\]" "\n"
    r"The same answer comes term by term, because \(\cos\frac{n\pi}{2}\) is \(0\) for odd \(n\) and \((-1)^{n/2}\) for even \(n\):" "\n"
    r"\[X(z)=\sum_{k=0}^{\infty}(-1)^{k}a^{2k}z^{-2k}=\frac{1}{1+a^{2}z^{-2}}.\]"
)
COSN_AR = (
    r"نستخدم \(\mathcal{Z}\{a^{n}\cos\omega n\}=\dfrac{1-az^{-1}\cos\omega}{1-2az^{-1}\cos\omega+a^{2}z^{-2}}\) "
    r"مع \(\omega=\frac{\pi}{2}\)، حيث \(\cos\frac{\pi}{2}=0\):" "\n"
    r"\[X(z)=\frac{1}{1+a^{2}z^{-2}}=\frac{z^{2}}{z^{2}+a^{2}},\qquad |z|>|a|.\]" "\n"
    r"ونفس الناتج من الجمع حدًّا بحد، لأن \(\cos\frac{n\pi}{2}\) تساوى \(0\) عند \(n\) الفردى و\((-1)^{n/2}\) عند \(n\) الزوجى:" "\n"
    r"\[X(z)=\sum_{k=0}^{\infty}(-1)^{k}a^{2k}z^{-2k}=\frac{1}{1+a^{2}z^{-2}}.\]"
)

STEPZ_EN = (
    r"For the unit step, \(u(n)=1\) for \(n\ge0\) and \(0\) otherwise, so" "\n"
    r"\[X(z)=\sum_{n=0}^{\infty}1\cdot z^{-n}=1+z^{-1}+z^{-2}+\dots=\frac{1}{1-z^{-1}}=\frac{z}{z-1},\qquad |z|>1.\]"
)
STEPZ_AR = (
    r"دالة الدرجة \(u(n)=1\) عند \(n\ge0\) و\(0\) فيما عدا ذلك، إذن" "\n"
    r"\[X(z)=\sum_{n=0}^{\infty}1\cdot z^{-n}=1+z^{-1}+z^{-2}+\dots=\frac{1}{1-z^{-1}}=\frac{z}{z-1},\qquad |z|>1.\]"
)

SINE26_EN = (
    r"The sine series on \([0,\pi]\) is \(f(x)=\sum_{n\ge1}b_{n}\sin nx\) with" "\n"
    r"\[b_{n}=\frac{2}{\pi}\int_{0}^{\pi}\cos x\sin nx\,dx=\frac{1}{\pi}\int_{0}^{\pi}\big[\sin(n+1)x+\sin(n-1)x\big]dx.\]" "\n"
    r"For \(n=1\) the second term vanishes and \(b_{1}=0\). For \(n\ge2\)," "\n"
    r"\[b_{n}=\frac{1}{\pi}\left[\frac{1-(-1)^{n+1}}{n+1}+\frac{1-(-1)^{n-1}}{n-1}\right],\]" "\n"
    r"which is \(0\) for odd \(n\) and \(\frac{2}{\pi}\left(\frac{1}{n+1}+\frac{1}{n-1}\right)=\frac{4n}{\pi(n^{2}-1)}\) for even \(n\). Hence" "\n"
    r"\[\cos x=\frac{8}{\pi}\sum_{k=1}^{\infty}\frac{k}{4k^{2}-1}\sin 2kx,\qquad 0\le x\le\pi.\]"
)
SINE26_AR = (
    r"متسلسلة الجيوب على \([0,\pi]\) هى \(f(x)=\sum_{n\ge1}b_{n}\sin nx\) حيث" "\n"
    r"\[b_{n}=\frac{2}{\pi}\int_{0}^{\pi}\cos x\sin nx\,dx=\frac{1}{\pi}\int_{0}^{\pi}\big[\sin(n+1)x+\sin(n-1)x\big]dx.\]" "\n"
    r"عند \(n=1\) الحد الثانى يساوى صفرًا و\(b_{1}=0\). وعند \(n\ge2\):" "\n"
    r"\[b_{n}=\frac{1}{\pi}\left[\frac{1-(-1)^{n+1}}{n+1}+\frac{1-(-1)^{n-1}}{n-1}\right],\]" "\n"
    r"وهى \(0\) عند \(n\) الفردى و\(\frac{2}{\pi}\left(\frac{1}{n+1}+\frac{1}{n-1}\right)=\frac{4n}{\pi(n^{2}-1)}\) عند \(n\) الزوجى. إذن" "\n"
    r"\[\cos x=\frac{8}{\pi}\sum_{k=1}^{\infty}\frac{k}{4k^{2}-1}\sin 2kx,\qquad 0\le x\le\pi.\]"
)
