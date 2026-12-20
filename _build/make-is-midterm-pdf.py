#!/usr/bin/env python3
"""The IS midterm as a printable PDF: the paper's three questions, each followed
by its model answer, laid out the way the page shows them.

Reads the paper straight from assets/js/content.js so the PDF can never drift
from the site, builds an RTL HTML page, and prints it with headless Chrome.

Run:  python3 _build/make-is-midterm-pdf.py
Out:  /downloads/is-midterm-with-answers.pdf
"""
import html
import json
import os
import re
import subprocess

REPO = '/tmp/site'
CONTENT = os.path.join(REPO, 'assets/js/content.js')
HTML_OUT = '/tmp/is-midterm-with-answers.html'
PDF_OUT = '/downloads/is-midterm-with-answers.pdf'
SUBJECT = 'information-systems'
PAPER = 'paper-midterm-2026'

AR_DIGITS = '٠١٢٣٤٥٦٧٨٩'


def ar_num(n):
    return ''.join(AR_DIGITS[int(c)] for c in str(n))


def esc(t):
    return html.escape(str(t if t is not None else ''), quote=False)


NUM_LINE = re.compile(r'^\s*\d+[.)]\s+(.*)$')


def render_text(text):
    """Same rules as the site: blank line = new block, numbered run = a real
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
        # a short lone label like (أ) or (ب) stands on its own
        if len(lines) == 1 and re.fullmatch(r'\([^)]{1,3}\)', lines[0].strip()):
            out.append('<p class="part">%s</p>' % esc(lines[0].strip()))
            continue
        out.append('<p>%s</p>' % esc(' '.join(l.strip() for l in lines)))
    return '\n'.join(out)


def main():
    src = open(CONTENT, encoding='utf-8').read()
    doc = json.loads(src[src.find('{'):src.rfind('}') + 1])
    subject = [s for s in doc['subjects'] if s['id'] == SUBJECT][0]
    paper = [p for p in subject['papers'] if p['id'] == PAPER][0]

    parts = []
    for i, q in enumerate(paper['questions'], 1):
        question = (q.get('question') or {}).get('ar') or ''
        answer = (q.get('modelAnswer') or {}).get('ar') or ''
        parts.append(
            '<section class="q">'
            '<div class="qhead">'
            '<h2><span class="qn">السؤال %s</span></h2>'
            '%s'
            '</div>'
            '<div class="ans"><div class="ans-head">الإجابة النموذجية</div>%s</div>'
            '</section>' % (ar_num(i), render_text(question), render_text(answer))
        )

    title_ar = paper.get('titleAr') or ''
    title_en = paper.get('titleEn') or ''
    meta = paper.get('metaAr') or ''

    doc_html = """<!doctype html>
<html dir="rtl" lang="ar">
<head>
<meta charset="utf-8">
<title>%(title_ar)s</title>
<style>
  @page { size: A4; margin: 16mm 15mm 16mm 15mm; }
  * { box-sizing: border-box; }
  html, body { margin: 0; padding: 0; }
  body {
    font-family: "Noto Sans Arabic", "Noto Naskh Arabic", sans-serif;
    font-size: 11pt;
    line-height: 1.72;
    color: #111;
    direction: rtl;
  }
  header.paper { border-bottom: 2px solid #111; padding-bottom: 8pt; margin-bottom: 14pt; }
  header.paper h1 { font-size: 19pt; margin: 0 0 4pt; line-height: 1.5; }
  header.paper .en { font-size: 11pt; color: #444; direction: ltr; text-align: right; margin: 0 0 6pt; }
  header.paper .meta { font-size: 10pt; color: #555; margin: 0; }
  section.q { margin: 0 0 14pt; }
  .qhead { break-inside: avoid; page-break-inside: avoid; }
  section.q h2 { font-size: 12.5pt; margin: 0 0 6pt; padding-bottom: 3pt; border-bottom: 1px solid #d5d5d5; break-after: avoid; page-break-after: avoid; }
  section.q h2 .qn { font-weight: 800; color: #111; }
  section.q p { margin: 0 0 6pt; text-align: justify; }
  section.q p.part { font-weight: 700; margin: 8pt 0 2pt; break-after: avoid; page-break-after: avoid; }
  section.q ol { margin: 4pt 0 8pt; padding-inline-start: 18pt; }
  section.q ol li { margin: 0 0 4pt; text-align: justify; }
  .ans { border-top: 1px dashed #999; margin-top: 8pt; padding-top: 6pt; break-inside: auto; }
  .ans-head {
    display: inline-block; font-size: 10pt; font-weight: 700; color: #1a5c3f;
    background: #e8f2ec; border: 1px solid #b9d6c6; border-radius: 3pt;
    padding: 1pt 8pt; margin: 0 0 6pt;
  }
  .ans p { margin: 0 0 6pt; text-align: justify; }
  .ans ol { margin: 4pt 0 8pt; padding-inline-start: 18pt; }
  .ans ol li { margin: 0 0 4pt; text-align: justify; }
  .ans p.part { font-weight: 700; margin: 8pt 0 2pt; break-after: avoid; page-break-after: avoid; }
  footer.note { margin-top: 12pt; border-top: 1px solid #ccc; padding-top: 6pt; font-size: 9pt; color: #666; }
</style>
</head>
<body>
<header class="paper">
  <h1>%(title_ar)s</h1>
  <p class="en">%(title_en)s</p>
  <p class="meta">%(meta)s</p>
</header>
%(parts)s
</body>
</html>
""" % {
        'title_ar': esc(title_ar),
        'title_en': esc(title_en),
        'meta': esc(meta),
        'parts': '\n'.join(parts),
    }

    open(HTML_OUT, 'w', encoding='utf-8').write(doc_html)
    subprocess.run([
        'google-chrome', '--headless=new', '--no-sandbox', '--disable-gpu',
        '--no-pdf-header-footer', '--print-to-pdf=' + PDF_OUT,
        '--virtual-time-budget=8000', 'file://' + HTML_OUT,
    ], check=True, stdout=subprocess.PIPE, stderr=subprocess.STDOUT)
    print('html', HTML_OUT)
    print('pdf', PDF_OUT, os.path.getsize(PDF_OUT), 'bytes')


if __name__ == '__main__':
    main()
