#!/usr/bin/env python3
"""Add إدارة المشروعات (Project Management) to the site.

Stage 1-2: the four lecture PDFs and Muse's summary PDFs, published exactly as
they are (lecture file shown in the PDF viewer, summaries shown as rendered
page images), plus the whole-subject summary.

Source of every file is the subject's Drive folder:
  the lectures   1tjoF2AtLMxaQQc2-909q1jjzS6ZqukD1
  ملخصات         111ex454pr-AhzP9gdYN7opbrq2V3ej7X

Run from /tmp/site:  python3 _build/add-pm.py
"""
import json
import os
import shutil
import subprocess
import sys

SITE = '/tmp/site'
DL = '/downloads'
CONTENT = os.path.join(SITE, 'assets/js/content.js')
SUBJECT_ID = 'project-management'

LECTURES = [
    # n, Arabic title, English title, downloaded file, drive id
    (1, 'مقدمة في إدارة المشروعات', 'Introduction to Project Management',
     'Lecture 1 (1).pdf', '1eLP8MKlzN-WsDSiXAkocRs7YLbJ72yRe'),
    (2, 'اختيار المشروعات', 'Project Selection',
     'Lecture 2 (2).pdf', '1zb4yB3zJqYhUZ07gTzEB7a6UrDHZ7DbF'),
    (3, 'أدوات تخطيط المشروع: نطاق المشروع وهيكل تجزئة العمل',
     'Project Planning Tools: Project Scope and the WBS',
     'Lecture 3 (2).pdf', '10BWW0O6TX9YCEGh5-tcU77vSvnIRnDBq'),
    (4, 'جدولة المشروع ومخططات جانت', 'Project Scheduling and Gantt Charts',
     'Lecture 4 (2).pdf', '1LeUJ0sguOMkSB1jtglcqbxilKp64wqm2'),
]

SUMMARIES = [
    # n, arabic pdf, english pdf
    (1, 'ملخص المحاضرة الأولى - إدارة المشروعات.pdf', 'Lecture 1 Summary - Project Management.pdf'),
    (2, 'ملخص المحاضرة الثانية - إدارة المشروعات.pdf', 'Lecture 2 Summary - Project Management.pdf'),
    (3, 'ملخص المحاضرة الثالثة - إدارة المشروعات.pdf', 'Lecture 3 Summary - Project Management.pdf'),
    (4, 'ملخص المحاضرة الرابعة - إدارة المشروعات.pdf', 'Lecture 4 Summary - Project Management.pdf'),
]

FULL = ('ملخص شامل - إدارة المشروعات.pdf', 'Comprehensive Summary - Project Management.pdf')


def pages(path):
    out = subprocess.check_output(['pdfinfo', path], text=True)
    for line in out.splitlines():
        if line.startswith('Pages:'):
            return int(line.split()[1])
    raise SystemExit('no page count for %s' % path)


def render(src, prefix):
    """Render every page to assets/summaries/pages/<prefix>-<k>.jpg (120 dpi)."""
    dest_dir = os.path.join(SITE, 'assets/summaries/pages')
    out = os.path.join(dest_dir, prefix)
    for f in os.listdir(dest_dir):
        if f.startswith(prefix + '-') and f.endswith('.jpg'):
            os.remove(os.path.join(dest_dir, f))
    subprocess.check_call(['pdftoppm', '-jpeg', '-r', '120', '-jpegopt', 'quality=85',
                           src, out])
    made = sorted(f for f in os.listdir(dest_dir)
                  if f.startswith(prefix + '-') and f.endswith('.jpg'))
    made.sort(key=lambda f: int(f.rsplit('-', 1)[1].split('.')[0]))
    return ['assets/summaries/pages/' + f for f in made]


def copy(src_name, dest_rel):
    src = os.path.join(DL, src_name)
    if not os.path.exists(src):
        raise SystemExit('missing download: %s' % src)
    dest = os.path.join(SITE, dest_rel)
    os.makedirs(os.path.dirname(dest), exist_ok=True)
    shutil.copyfile(src, dest)
    return {'path': dest_rel, 'bytes': os.path.getsize(dest)}


def main():
    lectures = []
    for n, title_ar, title_en, dl_name, drive_id in LECTURES:
        rel = 'assets/lectures/pm-l%d.pdf' % n
        f = copy(dl_name, rel)
        f.update({'name': dl_name.replace(' (%d)' % n, ''), 'pages': pages(os.path.join(DL, dl_name)),
                  'driveId': drive_id})
        lectures.append({
            'n': n, 'titleAr': title_ar, 'titleEn': title_en,
            'hasSummary': False, 'hasQuiz': False, 'file': f,
        })

    for n, ar_name, en_name in SUMMARIES:
        ar_rel = 'assets/summaries/pm-l%d-ar.pdf' % n
        en_rel = 'assets/summaries/pm-l%d-en.pdf' % n
        copy(ar_name, ar_rel)
        copy(en_name, en_rel)
        L = [x for x in lectures if x['n'] == n][0]
        L['hasSummary'] = True
        L['summaryPdf'] = {
            'ar': ar_rel, 'en': en_rel,
            'pagesAr': render(os.path.join(DL, ar_name), 'pm-l%d-ar' % n),
            'pagesEn': render(os.path.join(DL, en_name), 'pm-l%d-en' % n),
        }

    full_ar = 'assets/summaries/pm-full-ar.pdf'
    full_en = 'assets/summaries/pm-full-en.pdf'
    copy(FULL[0], full_ar)
    copy(FULL[1], full_en)
    full_pdf = {
        'ar': full_ar, 'en': full_en,
        'pagesAr': render(os.path.join(DL, FULL[0]), 'pm-full-ar'),
        'pagesEn': render(os.path.join(DL, FULL[1]), 'pm-full-en'),
    }

    src = open(CONTENT, encoding='utf-8').read()
    start, end = src.find('{'), src.rfind('}')
    doc = json.loads(src[start:end + 1])
    doc['subjects'] = [s for s in doc['subjects'] if s['id'] != SUBJECT_ID]

    subject = {
        'id': SUBJECT_ID,
        'nameAr': 'إدارة المشروعات',
        'nameEn': 'Project Management',
        'lectureCount': len(lectures),
        'book': None,
        'fullSummary': {'titleAr': 'الملخص الشامل — إدارة المشروعات',
                        'titleEn': 'Comprehensive Summary — Project Management'},
        'fullSummaryPdf': full_pdf,
        'finals': [],
        'lectures': lectures,
    }
    doc['subjects'].append(subject)

    out = 'window.MZ_CONTENT = ' + json.dumps(doc, ensure_ascii=False, separators=(',', ':')) + ';\n'
    open(CONTENT, 'w', encoding='utf-8').write(out)

    print('subject:', SUBJECT_ID, 'lectures:', len(lectures))
    for L in lectures:
        sp = L['summaryPdf']
        print('  L%d %s | lecture pages %d | summary ar %d en %d'
              % (L['n'], L['titleEn'], L['file']['pages'], len(sp['pagesAr']), len(sp['pagesEn'])))
    print('  full summary ar %d en %d pages' % (len(full_pdf['pagesAr']), len(full_pdf['pagesEn'])))
    print('subjects now:', len(doc['subjects']))


if __name__ == '__main__':
    main()
