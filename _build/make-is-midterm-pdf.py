#!/usr/bin/env python3
"""The IS midterm as a printable PDF, with its model answers.

Two modes, both built from assets/js/content.js so the PDF can never drift from
the site:

  python3 _build/make-is-midterm-pdf.py ar          -> /downloads/is-midterm-with-answers.pdf
  python3 _build/make-is-midterm-pdf.py bilingual   -> /downloads/is-midterm-bilingual.pdf

`ar` prints the paper in Arabic, as the site shows it in Arabic.
`bilingual` prints each block in English with its Arabic directly beneath it,
full width, never side by side.
"""
import html
import json
import os
import re
import subprocess
import sys

REPO = '/tmp/site'
CONTENT = os.path.join(REPO, 'assets/js/content.js')
SUBJECT = 'information-systems'
PAPER = 'paper-midterm-2026'

OUT = {
    'ar': ('/tmp/is-midterm-ar.html', '/downloads/is-midterm-with-answers.pdf'),
    'bilingual': ('/tmp/is-midterm-bilingual.html', '/downloads/is-midterm-bilingual.pdf'),
}

AR_DIGITS = '٠١٢٣٤٥٦٧٨٩'
NUM_LINE = re.compile(r'^\s*\d+[.)]\s+(.*)$')
PART = re.compile(r'^\([^)]{1,3}\)$')


def ar_num(n):
    return ''.join(AR_DIGITS[int(c)] for c in str(n))


def esc(t):
    return html.escape(str(t if t is not None else ''), quote=False)


def render_text(text):
    """Same rules as the site: blank line = new block, a numbered run = a real
    list, anything else = a paragraph."""
    out = []
    for block in re.split(r'\n\s*\n', str(text or '').strip()):
        lines = [l for l in block.split('\n') if l.strip()]
        if not lines:
            continue
        if all(NUM_LINE.match(l) for l in lines) and len(lines) >= 2:
            items = ''.join('<li>%s</li>' % esc(NUM_LINE.match(l).group(1).strip()) for l in lines)
            out.append('<ol>%s</ol>' % items)
            continue
        if len(lines) == 1 and PART.match(lines[0].strip()):
            out.append('<p class="part">%s</p>' % esc(lines[0].strip()))
            continue
        out.append('<p>%s</p>' % esc(' '.join(l.strip() for l in lines)))
    return '\n'.join(out)


CSS_COMMON = """
  @page { size: A4; margin: 16mm 15mm 16mm 15mm; }
  * { box-sizing: border-box; }
  html, body { margin: 0; padding: 0; }
  body { font-size: 11pt; line-height: 1.72; color: #111; }
  header.paper { border-bottom: 2px solid #111; padding-bottom: 8pt; margin-bottom: 14pt; }
  header.paper h1 { font-size: 19pt; margin: 0 0 3pt; line-height: 1.45; }
  header.paper .sub { font-size: 13pt; margin: 0 0 6pt; }
  header.paper .meta { font-size: 9.5pt; color: #555; margin: 0; }
  section.q { margin: 0 0 14pt; }
  .qhead { break-inside: avoid; page-break-inside: avoid; }
  section.q h2 { font-size: 12.5pt; margin: 0 0 6pt; padding-bottom: 3pt;
                 border-bottom: 1px solid #d5d5d5; break-after: avoid; page-break-after: avoid; }
  section.q h2 .qn { font-weight: 800; }
  section.q p { margin: 0 0 6pt; text-align: justify; }
  section.q p.part { font-weight: 700; margin: 8pt 0 2pt; break-after: avoid; page-break-after: avoid; }
  section.q ol { margin: 4pt 0 8pt; padding-inline-start: 18pt; }
  section.q ol li { margin: 0 0 4pt; text-align: justify; }
  .ans { border-top: 1px dashed #999; margin-top: 8pt; padding-top: 6pt; }
  .ans-head { display: inline-block; font-size: 9.5pt; font-weight: 700; color: #1a5c3f;
              background: #e8f2ec; border: 1px solid #b9d6c6; border-radius: 3pt;
              padding: 1pt 8pt; margin: 0 0 6pt; }
  .ans p { margin: 0 0 6pt; text-align: justify; }
  .ans ol { margin: 4pt 0 8pt; padding-inline-start: 18pt; }
  .ans ol li { margin: 0 0 4pt; text-align: justify; }
  .ans p.part { font-weight: 700; margin: 8pt 0 2pt; break-after: avoid; page-break-after: avoid; }
"""

CSS_AR = CSS_COMMON + """
  body { direction: rtl; font-family: "Noto Sans Arabic", "Noto Naskh Arabic", sans-serif; }
  header.paper .en { font-size: 11pt; color: #444; direction: ltr; text-align: right; margin: 0 0 6pt; }
"""

CSS_BI = CSS_COMMON + """
  @page { size: A4; margin: 14mm 14mm 14mm 14mm; }
  body { direction: ltr; text-align: left; line-height: 1.62;
         font-family: "Noto Sans", "Noto Sans Arabic", sans-serif; }
  header.paper .ar-title { direction: rtl; text-align: right;
         font-family: "Noto Sans Arabic", sans-serif; font-size: 16pt; margin: 0 0 2pt; }
  .ar { direction: rtl; text-align: right;
        font-family: "Noto Sans Arabic", sans-serif; }
  .ar p, .ar li { text-align: justify; }
  .ar-block { direction: rtl; text-align: right; font-family: "Noto Sans Arabic", sans-serif;
              background: #f7f8fa; border-right: 3pt solid #dfe4ea;
              padding: 6pt 9pt 1pt; margin: 2pt 0 8pt; }
  section.q { margin: 0 0 12pt; }
  section.q ol, .ans ol { margin: 3pt 0 6pt; }
  section.q p, .ans p { margin: 0 0 5pt; }
  .en-block { margin: 0 0 4pt; }
  .pair .ar { background: #f7f8fa; border-right: 3pt solid #dfe4ea;
              padding: 6pt 9pt 1pt; margin: 2pt 0 8pt; }
"""


def build_ar(paper):
    parts = []
    for i, q in enumerate(paper['questions'], 1):
        question = (q.get('question') or {}).get('ar') or ''
        answer = (q.get('modelAnswer') or {}).get('ar') or ''
        parts.append(
            '<section class="q"><div class="qhead">'
            '<h2><span class="qn">السؤال %s</span></h2>%s</div>'
            '<div class="ans"><div class="ans-head">الإجابة النموذجية</div>%s</div></section>'
            % (ar_num(i), render_text(question), render_text(answer))
        )
    return """<!doctype html>
<html dir="rtl" lang="ar">
<head><meta charset="utf-8"><title>%(title_ar)s</title><style>%(css)s</style></head>
<body>
<header class="paper">
  <h1>%(title_ar)s</h1>
  <p class="en">%(title_en)s</p>
  <p class="meta">%(meta_ar)s</p>
</header>
%(parts)s
</body></html>
""" % {
        'css': CSS_AR,
        'title_ar': esc(paper.get('titleAr')),
        'title_en': esc(paper.get('titleEn')),
        'meta_ar': esc(paper.get('metaAr')),
        'parts': '\n'.join(parts),
    }


def build_bilingual(paper):
    parts = []
    for i, q in enumerate(paper['questions'], 1):
        qq = q.get('question') or {}
        ma = q.get('modelAnswer') or {}
        parts.append(
            '<section class="q"><div class="qhead">'
            '<h2><span class="qn">Question %d</span></h2>'
            '<div class="pair"><div class="en-block">%s</div>'
            '<div class="ar">%s</div></div></div>'
            '<div class="ans"><div class="ans-head">Model answer</div>'
            '<div class="en-block">%s</div>'
            '<div class="ar-block">%s</div></div></section>'
            % (i, render_text(qq.get('en')), render_text(qq.get('ar')),
               render_text(ma.get('en')), render_text(ma.get('ar')))
        )
    return """<!doctype html>
<html lang="en">
<head><meta charset="utf-8"><title>%(title_en)s</title><style>%(css)s</style></head>
<body>
<header class="paper">
  <h1>%(title_en)s</h1>
  <p class="ar-title">%(title_ar)s</p>
  <p class="meta">%(meta_en)s</p>
  <p class="meta ar">%(meta_ar)s</p>
</header>
%(parts)s
</body></html>
""" % {
        'css': CSS_BI,
        'title_en': esc(paper.get('titleEn')),
        'title_ar': esc(paper.get('titleAr')),
        'meta_en': esc(paper.get('metaEn')),
        'meta_ar': esc(paper.get('metaAr')),
        'parts': '\n'.join(parts),
    }


def main():
    mode = sys.argv[1] if len(sys.argv) > 1 else 'ar'
    if mode not in OUT:
        print('mode must be one of', ', '.join(OUT))
        sys.exit(2)
    html_out, pdf_out = OUT[mode]

    src = open(CONTENT, encoding='utf-8').read()
    doc = json.loads(src[src.find('{'):src.rfind('}') + 1])
    subject = [s for s in doc['subjects'] if s['id'] == SUBJECT][0]
    paper = [p for p in subject['papers'] if p['id'] == PAPER][0]

    page = build_ar(paper) if mode == 'ar' else build_bilingual(paper)
    open(html_out, 'w', encoding='utf-8').write(page)
    subprocess.run([
        'google-chrome', '--headless=new', '--no-sandbox', '--disable-gpu',
        '--no-pdf-header-footer', '--print-to-pdf=' + pdf_out,
        '--virtual-time-budget=8000', 'file://' + html_out,
    ], check=True, stdout=subprocess.PIPE, stderr=subprocess.STDOUT)
    print(mode, 'html', html_out)
    print(mode, 'pdf', pdf_out, os.path.getsize(pdf_out), 'bytes')


if __name__ == '__main__':
    main()
