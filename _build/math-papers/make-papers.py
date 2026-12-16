#!/usr/bin/env python3
"""Write the three Mathematics III past papers and put them into content.js.

They publish the way the Discrete Structures papers do: subject.papers, every
question essay with «عرض الحل» behind it, no marks and no leaderboard.
Run: python3 _build/math-papers/make-papers.py
"""
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
SITE = '/tmp/site'
CONTENT = os.path.join(SITE, 'assets/js/content.js')

import papers_data as D  # noqa: E402


def q1_2026():
    return [
        {
            'no': '1(a)(i)',
            'en': r"(a) Find the Laplace transform of each the following function:" "\n" r"(i) \(f(t)=t^{2}\sin 2t\)",
            'ar': r"(أ) أوجد تحويل لابلاس لكل من الدوال الآتية:" "\n" r"(i) \(f(t)=t^{2}\sin 2t\)",
            'ansEn': (
                r"Use \(\mathcal{L}\{t\,g(t)\}=-\dfrac{d}{ds}\mathcal{L}\{g(t)\}\) twice." "\n"
                r"\[\mathcal{L}\{\sin 2t\}=\frac{2}{s^{2}+4},\qquad "
                r"\mathcal{L}\{t\sin 2t\}=-\frac{d}{ds}\frac{2}{s^{2}+4}=\frac{4s}{(s^{2}+4)^{2}}.\]" "\n"
                r"\[\mathcal{L}\{t^{2}\sin 2t\}=-\frac{d}{ds}\frac{4s}{(s^{2}+4)^{2}}"
                r"=-\frac{4(s^{2}+4)^{2}-4s\cdot 2(s^{2}+4)\cdot 2s}{(s^{2}+4)^{4}}"
                r"=\frac{12s^{2}-16}{(s^{2}+4)^{3}}.\]" "\n"
                r"The same answer comes from the standard form "
                r"\(\mathcal{L}\{t^{2}\sin at\}=\dfrac{2a(3s^{2}-a^{2})}{(s^{2}+a^{2})^{3}}\) with \(a=2\)."
            ),
            'ansAr': (
                r"نستخدم \(\mathcal{L}\{t\,g(t)\}=-\dfrac{d}{ds}\mathcal{L}\{g(t)\}\) مرتين." "\n"
                r"\[\mathcal{L}\{\sin 2t\}=\frac{2}{s^{2}+4},\qquad "
                r"\mathcal{L}\{t\sin 2t\}=-\frac{d}{ds}\frac{2}{s^{2}+4}=\frac{4s}{(s^{2}+4)^{2}}.\]" "\n"
                r"\[\mathcal{L}\{t^{2}\sin 2t\}=-\frac{d}{ds}\frac{4s}{(s^{2}+4)^{2}}"
                r"=\frac{12s^{2}-16}{(s^{2}+4)^{3}}.\]" "\n"
                r"ونفس الناتج من الصيغة الجاهزة "
                r"\(\mathcal{L}\{t^{2}\sin at\}=\dfrac{2a(3s^{2}-a^{2})}{(s^{2}+a^{2})^{3}}\) عند \(a=2\)."
            ),
        },
        {
            'no': '1(a)(ii)',
            'en': r"(ii) \(h(t)=e^{3t}+\cos(2t)+3\sin(3t)\).",
            'ar': r"(ii) \(h(t)=e^{3t}+\cos(2t)+3\sin(3t)\).",
            'ansEn': (
                r"Take the three transforms one by one:" "\n"
                r"\[\mathcal{L}\{e^{3t}\}=\frac{1}{s-3},\qquad \mathcal{L}\{\cos 2t\}=\frac{s}{s^{2}+4},"
                r"\qquad \mathcal{L}\{\sin 3t\}=\frac{3}{s^{2}+9}.\]" "\n"
                r"The constant \(3\) multiplies the last one, so" "\n"
                r"\[\mathcal{L}\{h(t)\}=\frac{1}{s-3}+\frac{s}{s^{2}+4}+\frac{9}{s^{2}+9},\qquad s>3.\]"
            ),
            'ansAr': (
                r"نأخذ التحويلات الثلاثة واحدًا واحدًا:" "\n"
                r"\[\mathcal{L}\{e^{3t}\}=\frac{1}{s-3},\qquad \mathcal{L}\{\cos 2t\}=\frac{s}{s^{2}+4},"
                r"\qquad \mathcal{L}\{\sin 3t\}=\frac{3}{s^{2}+9}.\]" "\n"
                r"والثابت \(3\) يضرب الأخير، إذن" "\n"
                r"\[\mathcal{L}\{h(t)\}=\frac{1}{s-3}+\frac{s}{s^{2}+4}+\frac{9}{s^{2}+9},\qquad s>3.\]"
            ),
        },
        {
            'no': '1(b)',
            'en': (r"(b) If \(F(s)=\dfrac{2-5s}{(s-6)(s^{2}+11)}\) Find the inverse Laplace transform of the "
                   r"function \(F(s)\)."),
            'ar': (r"(ب) إذا كانت \(F(s)=\dfrac{2-5s}{(s-6)(s^{2}+11)}\) أوجد تحويل لابلاس العكسى للدالة \(F(s)\)."),
            'ansEn': (
                r"Split into partial fractions:" "\n"
                r"\[\frac{2-5s}{(s-6)(s^{2}+11)}=\frac{A}{s-6}+\frac{Bs+C}{s^{2}+11}.\]" "\n"
                r"Multiplying out gives \(2-5s=A(s^{2}+11)+(Bs+C)(s-6)\)." "\n"
                r"At \(s=6\): \(2-30=47A\), so \(A=-\frac{28}{47}\). Comparing \(s^{2}\): \(A+B=0\), so "
                r"\(B=\frac{28}{47}\). Comparing constants: \(11A-6C=2\), so \(C=-\frac{67}{47}\)." "\n"
                r"Each piece inverts directly:" "\n"
                r"\[\mathcal{L}^{-1}\left\{\frac{1}{s-6}\right\}=e^{6t},\qquad "
                r"\mathcal{L}^{-1}\left\{\frac{s}{s^{2}+11}\right\}=\cos(\sqrt{11}\,t),\qquad "
                r"\mathcal{L}^{-1}\left\{\frac{1}{s^{2}+11}\right\}=\frac{1}{\sqrt{11}}\sin(\sqrt{11}\,t).\]" "\n"
                r"\[f(t)=-\frac{28}{47}e^{6t}+\frac{28}{47}\cos(\sqrt{11}\,t)"
                r"-\frac{67}{47\sqrt{11}}\sin(\sqrt{11}\,t).\]"
            ),
            'ansAr': (
                r"نفصل إلى كسور جزئية:" "\n"
                r"\[\frac{2-5s}{(s-6)(s^{2}+11)}=\frac{A}{s-6}+\frac{Bs+C}{s^{2}+11}.\]" "\n"
                r"وبالضرب فى المقام المشترك: \(2-5s=A(s^{2}+11)+(Bs+C)(s-6)\)." "\n"
                r"عند \(s=6\): \(2-30=47A\)، إذن \(A=-\frac{28}{47}\). وبمقارنة معامل \(s^{2}\): \(A+B=0\)، "
                r"إذن \(B=\frac{28}{47}\). وبمقارنة الحد الثابت: \(11A-6C=2\)، إذن \(C=-\frac{67}{47}\)." "\n"
                r"وكل جزء له تحويل عكسى مباشر:" "\n"
                r"\[\mathcal{L}^{-1}\left\{\frac{1}{s-6}\right\}=e^{6t},\qquad "
                r"\mathcal{L}^{-1}\left\{\frac{s}{s^{2}+11}\right\}=\cos(\sqrt{11}\,t),\qquad "
                r"\mathcal{L}^{-1}\left\{\frac{1}{s^{2}+11}\right\}=\frac{1}{\sqrt{11}}\sin(\sqrt{11}\,t).\]" "\n"
                r"\[f(t)=-\frac{28}{47}e^{6t}+\frac{28}{47}\cos(\sqrt{11}\,t)"
                r"-\frac{67}{47\sqrt{11}}\sin(\sqrt{11}\,t).\]"
            ),
        },
        {
            'no': '1(c)',
            'en': r"(c) Find the Laplace transform of the function \(f(t)=t^{n}\), where \(n\) is positive integer",
            'ar': r"(ج) أوجد تحويل لابلاس للدالة \(f(t)=t^{n}\)، حيث \(n\) عدد صحيح موجب.",
            'ansEn': D.LN_EN, 'ansAr': D.LN_AR,
        },
        {
            'no': '2',
            'en': r"2- Find the Fourier sine series of \(f(x)=\cos x\) for \(x\in[0,\pi]\)",
            'ar': r"٢- أوجد متسلسلة الجيوب (Fourier sine series) للدالة \(f(x)=\cos x\) عندما \(x\in[0,\pi]\).",
            'ansEn': D.SINE26_EN, 'ansAr': D.SINE26_AR,
        },
        {
            'no': '3(a)',
            'en': (r"3- (a) Prove that \(F_{s}[f^{(n)}(x)](k)=(2\pi ik)^{n}F_{s}[f(x)](k)\), where the Fourier "
                   r"transform \(F_{s}[f(x)](k)=\int_{-\infty}^{\infty}f(x)e^{-2\pi ikx}\,dx\)"),
            'ar': (r"٣- (أ) أثبت أن \(F_{s}[f^{(n)}(x)](k)=(2\pi ik)^{n}F_{s}[f(x)](k)\)، حيث تحويل فورييه "
                   r"\(F_{s}[f(x)](k)=\int_{-\infty}^{\infty}f(x)e^{-2\pi ikx}\,dx\)."),
            'ansEn': D.PROOF_EN, 'ansAr': D.PROOF_AR,
        },
        {
            'no': '3(b)',
            'en': r"(b) Find the Fourier series coefficients \(C_{n}\).",
            'ar': r"(ب) أوجد معاملات متسلسلة فورييه \(C_{n}\).",
            'ansEn': D.CN_EN, 'ansAr': D.CN_AR,
        },
        {
            'no': '4',
            'en': (r"4- Find Z-transform of unit step sequence \(u(n)\): "
                   r"\(x(nT)=\begin{cases}1,&n\ge0\\0,&n<0\end{cases}\)"),
            'ar': (r"٤- أوجد تحويل Z لدالة الدرجة \(u(n)\): "
                   r"\(x(nT)=\begin{cases}1,&n\ge0\\0,&n<0\end{cases}\)"),
            'ansEn': D.STEPZ_EN, 'ansAr': D.STEPZ_AR,
        },
        {
            'no': '5',
            'en': r"5- Find Z-transform using symbolic tool box \(X(nT)=a^{n}\cos\left(\dfrac{n\pi}{2}\right)\).",
            'ar': r"٥- أوجد تحويل Z باستخدام symbolic tool box للدالة \(X(nT)=a^{n}\cos\left(\dfrac{n\pi}{2}\right)\).",
            'ansEn': D.COSN_EN, 'ansAr': D.COSN_AR,
        },
    ]


def q1_2025():
    return [
        {
            'no': '1(a)(i)',
            'en': r"(a) Find the Laplace transform of each of the following function:" "\n" r"(i) \(f(t)=t\cosh t\)",
            'ar': r"(أ) أوجد تحويل لابلاس لكل من الدوال الآتية:" "\n" r"(i) \(f(t)=t\cosh t\)",
            'ansEn': (
                r"\(\mathcal{L}\{\cosh t\}=\frac{s}{s^{2}-1}\), and multiplying by \(t\) differentiates the "
                r"transform with a minus sign:" "\n"
                r"\[\mathcal{L}\{t\cosh t\}=-\frac{d}{ds}\frac{s}{s^{2}-1}"
                r"=-\frac{(s^{2}-1)-2s^{2}}{(s^{2}-1)^{2}}=\frac{s^{2}+1}{(s^{2}-1)^{2}},\qquad s>1.\]"
            ),
            'ansAr': (
                r"\(\mathcal{L}\{\cosh t\}=\frac{s}{s^{2}-1}\)، والضرب فى \(t\) يعنى الاشتقاق فى \(s\) بإشارة سالبة:" "\n"
                r"\[\mathcal{L}\{t\cosh t\}=-\frac{d}{ds}\frac{s}{s^{2}-1}"
                r"=-\frac{(s^{2}-1)-2s^{2}}{(s^{2}-1)^{2}}=\frac{s^{2}+1}{(s^{2}-1)^{2}},\qquad s>1.\]"
            ),
        },
        {
            'no': '1(a)(ii)',
            'en': r"(ii) \(h(t)=3\sinh(3t)+3\sin(3t)\).",
            'ar': r"(ii) \(h(t)=3\sinh(3t)+3\sin(3t)\).",
            'ansEn': (
                r"\(\mathcal{L}\{\sinh 3t\}=\frac{3}{s^{2}-9}\) and \(\mathcal{L}\{\sin 3t\}=\frac{3}{s^{2}+9}\), so" "\n"
                r"\[\mathcal{L}\{h(t)\}=\frac{9}{s^{2}-9}+\frac{9}{s^{2}+9},\qquad s>3.\]"
            ),
            'ansAr': (
                r"\(\mathcal{L}\{\sinh 3t\}=\frac{3}{s^{2}-9}\) و\(\mathcal{L}\{\sin 3t\}=\frac{3}{s^{2}+9}\)، إذن" "\n"
                r"\[\mathcal{L}\{h(t)\}=\frac{9}{s^{2}-9}+\frac{9}{s^{2}+9},\qquad s>3.\]"
            ),
        },
        {
            'no': '1(b)',
            'en': (r"(b) If \(F(s)=\dfrac{25}{s^{3}(s^{2}+4s+5)}\) Find the inverse Laplace transform of the "
                   r"function \(F(s)\)."),
            'ar': (r"(ب) إذا كانت \(F(s)=\dfrac{25}{s^{3}(s^{2}+4s+5)}\) أوجد تحويل لابلاس العكسى للدالة \(F(s)\)."),
            'ansEn': (
                r"Write" "\n"
                r"\[\frac{25}{s^{3}(s^{2}+4s+5)}=\frac{A}{s}+\frac{B}{s^{2}}+\frac{C}{s^{3}}"
                r"+\frac{Ds+E}{s^{2}+4s+5}.\]" "\n"
                r"Clearing denominators gives "
                r"\(25=As^{2}(s^{2}+4s+5)+Bs(s^{2}+4s+5)+C(s^{2}+4s+5)+(Ds+E)s^{3}\), so" "\n"
                r"\[5C=25\Rightarrow C=5,\qquad 5B+4C=0\Rightarrow B=-4,\qquad "
                r"5A+4B+C=0\Rightarrow A=\frac{11}{5},\]" "\n"
                r"\[A+D=0\Rightarrow D=-\frac{11}{5},\qquad 4A+B+E=0\Rightarrow E=-\frac{24}{5}.\]" "\n"
                r"Now \(s^{2}+4s+5=(s+2)^{2}+1\) and \(-\frac{11s+24}{5}=-\frac{11}{5}(s+2)-\frac{2}{5}\), so" "\n"
                r"\[f(t)=\frac{11}{5}-4t+\frac{5}{2}t^{2}-\frac{11}{5}e^{-2t}\cos t-\frac{2}{5}e^{-2t}\sin t.\]" "\n"
                r"Check at \(t=0\): \(f(0)=\frac{11}{5}-\frac{11}{5}=0\), which matches "
                r"\(\lim_{s\to\infty}sF(s)=0\)."
            ),
            'ansAr': (
                r"نكتب" "\n"
                r"\[\frac{25}{s^{3}(s^{2}+4s+5)}=\frac{A}{s}+\frac{B}{s^{2}}+\frac{C}{s^{3}}"
                r"+\frac{Ds+E}{s^{2}+4s+5}.\]" "\n"
                r"وبالضرب فى المقام المشترك: "
                r"\(25=As^{2}(s^{2}+4s+5)+Bs(s^{2}+4s+5)+C(s^{2}+4s+5)+(Ds+E)s^{3}\)، ومنه" "\n"
                r"\[5C=25\Rightarrow C=5,\qquad 5B+4C=0\Rightarrow B=-4,\qquad "
                r"5A+4B+C=0\Rightarrow A=\frac{11}{5},\]" "\n"
                r"\[A+D=0\Rightarrow D=-\frac{11}{5},\qquad 4A+B+E=0\Rightarrow E=-\frac{24}{5}.\]" "\n"
                r"وحيث \(s^{2}+4s+5=(s+2)^{2}+1\) و\(-\frac{11s+24}{5}=-\frac{11}{5}(s+2)-\frac{2}{5}\)، إذن" "\n"
                r"\[f(t)=\frac{11}{5}-4t+\frac{5}{2}t^{2}-\frac{11}{5}e^{-2t}\cos t-\frac{2}{5}e^{-2t}\sin t.\]" "\n"
                r"وللتحقق عند \(t=0\): \(f(0)=\frac{11}{5}-\frac{11}{5}=0\)، وهو ما يطابق \(\lim_{s\to\infty}sF(s)=0\)."
            ),
        },
        {
            'no': '1(c)',
            'en': r"(c) Find the Laplace transform of the function \(f(t)=t^{n}\), where \(n\) is positive integer",
            'ar': r"(ج) أوجد تحويل لابلاس للدالة \(f(t)=t^{n}\)، حيث \(n\) عدد صحيح موجب.",
            'ansEn': D.LN_EN, 'ansAr': D.LN_AR,
        },
        {
            'no': '2',
            'en': r"2- Find the Fourier Cosine series of \(f(x)=x\) for \(x\in[0,\pi]\)",
            'ar': r"٢- أوجد متسلسلة الجيوب التمام (Fourier Cosine series) للدالة \(f(x)=x\) عندما \(x\in[0,\pi]\).",
            'ansEn': D.COS_EN, 'ansAr': D.COS_AR,
        },
        {
            'no': '3(a)',
            'en': (r"3- (a) Prove that \(F_{s}[f^{(n)}(x)](k)=(2\pi ik)^{n}F_{s}[f(x)](k)\), where the Fourier "
                   r"transform \(F_{s}[f(x)](k)=\int_{-\infty}^{\infty}f(x)e^{-2\pi ikx}\,dx\)"),
            'ar': (r"٣- (أ) أثبت أن \(F_{s}[f^{(n)}(x)](k)=(2\pi ik)^{n}F_{s}[f(x)](k)\)، حيث تحويل فورييه "
                   r"\(F_{s}[f(x)](k)=\int_{-\infty}^{\infty}f(x)e^{-2\pi ikx}\,dx\)."),
            'ansEn': D.PROOF_EN, 'ansAr': D.PROOF_AR,
        },
        {
            'no': '3(b)',
            'en': r"(b) Find the Fourier series coefficients \(C_{n}\).",
            'ar': r"(ب) أوجد معاملات متسلسلة فورييه \(C_{n}\).",
            'ansEn': D.CN_EN, 'ansAr': D.CN_AR,
        },
        {
            'no': '4',
            'en': (r"4- Find Z-transform of unit exponential sequence "
                   r"\(X(nT)=e^{-at}\big|_{t=nT}=e^{-anT}=(e^{-aT})^{n}=K^{n}\), where \((a>0)\) and "
                   r"\((K=e^{-aT})\)"),
            'ar': (r"٤- أوجد تحويل Z لمتتابعة الأُسّية \(X(nT)=e^{-at}\big|_{t=nT}=e^{-anT}=(e^{-aT})^{n}=K^{n}\)، "
                   r"حيث \((a>0)\) و\((K=e^{-aT})\)."),
            'ansEn': D.EXPZ_EN, 'ansAr': D.EXPZ_AR,
        },
        {
            'no': '5',
            'en': r"5- Find Z-transform using symbolic tool box \(X(nT)=a^{n}\cos\left(\dfrac{n\pi}{2}\right)\).",
            'ar': r"٥- أوجد تحويل Z باستخدام symbolic tool box للدالة \(X(nT)=a^{n}\cos\left(\dfrac{n\pi}{2}\right)\).",
            'ansEn': D.COSN_EN, 'ansAr': D.COSN_AR,
        },
    ]


def q1_2024():
    qs = q1_2025()
    qs[0] = {
        'no': '1(a)',
        'en': r"(a) Find the Laplace transform of the function" "\n" r"\(h(t)=t^{2}\sin(3t)\).",
        'ar': r"(أ) أوجد تحويل لابلاس للدالة" "\n" r"\(h(t)=t^{2}\sin(3t)\).",
        'ansEn': (
            r"\(\mathcal{L}\{\sin 3t\}=\frac{3}{s^{2}+9}\), and multiplying by \(t^{2}\) differentiates the "
            r"transform twice:" "\n"
            r"\[\frac{d}{ds}\frac{3}{s^{2}+9}=-\frac{6s}{(s^{2}+9)^{2}},\qquad "
            r"\frac{d^{2}}{ds^{2}}\frac{3}{s^{2}+9}=-\frac{6(s^{2}+9)^{2}-6s\cdot 4s(s^{2}+9)}{(s^{2}+9)^{4}}"
            r"=\frac{18s^{2}-54}{(s^{2}+9)^{3}}.\]" "\n"
            r"\[\mathcal{L}\{t^{2}\sin 3t\}=\frac{18(s^{2}-3)}{(s^{2}+9)^{3}},\]" "\n"
            r"the same as the standard form "
            r"\(\mathcal{L}\{t^{2}\sin at\}=\dfrac{2a(3s^{2}-a^{2})}{(s^{2}+a^{2})^{3}}\) with \(a=3\)."
        ),
        'ansAr': (
            r"\(\mathcal{L}\{\sin 3t\}=\frac{3}{s^{2}+9}\)، والضرب فى \(t^{2}\) يعنى الاشتقاق مرتين فى \(s\):" "\n"
            r"\[\frac{d}{ds}\frac{3}{s^{2}+9}=-\frac{6s}{(s^{2}+9)^{2}},\qquad "
            r"\frac{d^{2}}{ds^{2}}\frac{3}{s^{2}+9}=\frac{18s^{2}-54}{(s^{2}+9)^{3}}.\]" "\n"
            r"\[\mathcal{L}\{t^{2}\sin 3t\}=\frac{18(s^{2}-3)}{(s^{2}+9)^{3}},\]" "\n"
            r"وهو نفس الصيغة الجاهزة \(\mathcal{L}\{t^{2}\sin at\}=\dfrac{2a(3s^{2}-a^{2})}{(s^{2}+a^{2})^{3}}\) "
            r"عند \(a=3\)."
        ),
    }
    qs[1] = {
        'no': '1(b)',
        'en': (r"(b) If \(F(s)=\dfrac{25}{s^{2}(s^{2}+4s+5)}\) Find the inverse Laplace transform of the "
               r"function \(F(s)\)."),
        'ar': (r"(ب) إذا كانت \(F(s)=\dfrac{25}{s^{2}(s^{2}+4s+5)}\) أوجد تحويل لابلاس العكسى للدالة \(F(s)\)."),
        'ansEn': (
            r"Write" "\n"
            r"\[\frac{25}{s^{2}(s^{2}+4s+5)}=\frac{A}{s}+\frac{B}{s^{2}}+\frac{Cs+D}{s^{2}+4s+5}.\]" "\n"
            r"Clearing denominators gives \(25=As(s^{2}+4s+5)+B(s^{2}+4s+5)+(Cs+D)s^{2}\), so" "\n"
            r"\[5B=25\Rightarrow B=5,\qquad 5A+4B=0\Rightarrow A=-4,\qquad A+C=0\Rightarrow C=4,\qquad "
            r"4A+B+D=0\Rightarrow D=11.\]" "\n"
            r"With \(s^{2}+4s+5=(s+2)^{2}+1\) and \(4s+11=4(s+2)+3\)," "\n"
            r"\[f(t)=-4+5t+e^{-2t}\big(4\cos t+3\sin t\big).\]" "\n"
            r"Check at \(t=0\): \(f(0)=-4+4=0=\lim_{s\to\infty}sF(s)\)."
        ),
        'ansAr': (
            r"نكتب" "\n"
            r"\[\frac{25}{s^{2}(s^{2}+4s+5)}=\frac{A}{s}+\frac{B}{s^{2}}+\frac{Cs+D}{s^{2}+4s+5}.\]" "\n"
            r"وبالضرب فى المقام المشترك: \(25=As(s^{2}+4s+5)+B(s^{2}+4s+5)+(Cs+D)s^{2}\)، ومنه" "\n"
            r"\[5B=25\Rightarrow B=5,\qquad 5A+4B=0\Rightarrow A=-4,\qquad A+C=0\Rightarrow C=4,\qquad "
            r"4A+B+D=0\Rightarrow D=11.\]" "\n"
            r"وحيث \(s^{2}+4s+5=(s+2)^{2}+1\) و\(4s+11=4(s+2)+3\)، إذن" "\n"
            r"\[f(t)=-4+5t+e^{-2t}\big(4\cos t+3\sin t\big).\]" "\n"
            r"وللتحقق عند \(t=0\): \(f(0)=-4+4=0=\lim_{s\to\infty}sF(s)\)."
        ),
    }
    return qs


PAPERS = [
    {
        'id': 'math3-2026', 'year': 2026,
        'tagAr': 'امتحان ٢٠٢٦', 'tagEn': '2026 paper',
        'titleAr': 'امتحان ٢٠٢٦ — رياضيات ٣',
        'titleEn': 'Mathematics III — First Term Exam 2025-2026',
        'metaAr': ('الورقة الأصلية: امتحان الفصل الأول (٢٠٢٥-٢٠٢٦) — الزمن: ٣ ساعات — الفرقة الثانية — '
                   'Mathematics III — كلية الحاسبات والمعلومات، جامعة كفر الشيخ — واضع الامتحان: '
                   'Prof. Dr. Osama Abo-Selda — التاريخ المطبوع على الورقة: 28-12-2025 — '
                   'الورقة مش مطبوع عليها درجات'),
        'metaEn': ('Original paper: first term exam (2025-2026) — Time: 3 Hours — Second year — Mathematics III — '
                   'Faculty of Computers & Information, Kafrelsheikh University — examiner: Prof. Dr. Osama Abo-Selda '
                   '— date printed on the paper: 28-12-2025 — no marks printed on the paper'),
        'noteAr': 'صفحة واحدة مطبوعة — «Answer the following questions» — خمسة أسئلة',
        'noteEn': 'One printed page — "Answer the following questions" — five questions',
        'questions': q1_2026(),
    },
    {
        'id': 'math3-2025', 'year': 2025,
        'tagAr': 'امتحان ٢٠٢٥', 'tagEn': '2025 paper',
        'titleAr': 'امتحان ٢٠٢٥ — رياضيات ٣',
        'titleEn': 'Mathematics III — First Term Exam 2024-2025',
        'metaAr': ('الورقة الأصلية: امتحان الفصل الأول (٢٠٢٤-٢٠٢٥) — الزمن: ٣ ساعات — الفرقة الثانية — '
                   'Mathematics III — كلية الحاسبات والمعلومات، جامعة كفر الشيخ — واضع الامتحان: '
                   'Prof. Dr. Osama Abo-Selda — التاريخ المطبوع على الورقة: 1-1-2025 — '
                   'الورقة مش مطبوع عليها درجات'),
        'metaEn': ('Original paper: first term exam (2024-2025) — Time: 3 Hours — Second year — Mathematics III — '
                   'Faculty of Computers & Information, Kafrelsheikh University — examiner: Prof. Dr. Osama Abo-Selda '
                   '— date printed on the paper: 1-1-2025 — no marks printed on the paper'),
        'noteAr': 'صفحة واحدة مطبوعة — «Answer the following questions» — خمسة أسئلة',
        'noteEn': 'One printed page — "Answer the following questions" — five questions',
        'questions': q1_2025(),
    },
    {
        'id': 'math3-2024', 'year': 2024,
        'tagAr': 'امتحان ٢٠٢٤', 'tagEn': '2024 paper',
        'titleAr': 'امتحان ٢٠٢٤ — رياضيات ٣',
        'titleEn': 'Mathematics III — First Term Exam 2023-2024',
        'metaAr': ('الورقة الأصلية: امتحان الفصل الأول (٢٠٢٣-٢٠٢٤) — الزمن: ٣ ساعات — الفرقة الثانية — '
                   'Mathematics III — كلية الحاسبات والمعلومات، جامعة كفر الشيخ — واضع الامتحان: '
                   'Prof. Dr. Osama Abo-Selda — التاريخ المطبوع على الورقة: 31-12-2023 — '
                   'الورقة مش مطبوع عليها درجات'),
        'metaEn': ('Original paper: first term exam (2023-2024) — Time: 3 Hours — Second year — Mathematics III — '
                   'Faculty of Computers & Information, Kafrelsheikh University — examiner: Prof. Dr. Osama Abo-Selda '
                   '— date printed on the paper: 31-12-2023 — no marks printed on the paper'),
        'noteAr': 'صفحة واحدة مطبوعة — «Answer the following questions» — خمسة أسئلة',
        'noteEn': 'One printed page — "Answer the following questions" — five questions',
        'questions': q1_2024(),
    },
]


def build():
    out = []
    for p in PAPERS:
        items = []
        for i, q in enumerate(p['questions'], 1):
            items.append({
                'key': 'math-3/%s/q%d' % (p['id'], i),
                'no': q['no'],
                'type': 'essay',
                'question': {'ar': q['ar'], 'en': q['en']},
                'modelAnswer': {'ar': q['ansAr'], 'en': q['ansEn']},
            })
        paper = {k: v for k, v in p.items() if k != 'questions'}
        paper['questions'] = items
        out.append(paper)
        json.dump(paper, open(os.path.join(HERE, '%d.json' % p['year']), 'w', encoding='utf-8'),
                  ensure_ascii=False, indent=1)
        print('%d: %d questions' % (p['year'], len(items)))
    return out


def patch(papers):
    src = open(CONTENT, encoding='utf-8').read()
    i = src.find('window.MZ_CONTENT = ')
    j = src.find(';\n', i)
    doc = json.loads(src[i + len('window.MZ_CONTENT = '):j].rstrip().rstrip(';'))
    sub = [s for s in doc['subjects'] if s['id'] == 'math-3'][0]
    sub['papers'] = papers
    out = src[:i] + 'window.MZ_CONTENT = ' + json.dumps(doc, ensure_ascii=False, separators=(',', ':')) + src[j:]
    open(CONTENT, 'w', encoding='utf-8').write(out)
    print('content.js written, math-3 papers =', len(papers))


if __name__ == '__main__':
    patch(build())
