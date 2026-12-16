#!/usr/bin/env python3
"""Publish Muse's Discrete Structure content: chapter summaries and lecture quizzes.

Source: Muse's JSON, committed in this repo under content/discrete-structure/lectures
(0N-summary.json, 0N-quiz.json). Blocks are converted from his snake_case keys
to the site's camelCase shapes; diagrams pass through untouched because
diagram.js reads both spellings.

Multiple-choice items keep their marks and are graded. His short, essay and code
items become written items with «عرض الحل» and no marks, the same rule the rest
of the site follows (only auto-graded items carry marks).
"""
import json
import os
import sys

SITE = '/tmp/site'
CONTENT = os.path.join(SITE, 'assets/js/content.js')
SUBJECT = 'discrete-structure'
SRC = os.path.join(SITE, 'content/discrete-structure/lectures')
QUIZ_SRC = os.path.join(SITE, '_build/ds-quiz-pdf')

# The seven sections of his Drive «ملخصات» folder. These titles are the section
# PDFs' own headings; the JSON chapters are no longer the source.
SECTION_TITLES = {
    1: ('المجموعات', 'Sets'),
    2: ('العلاقات', 'Relations'),
    3: ('العلاقة المتعدية بالمصفوفة والشجرة الممتدة الصغرى',
        'Transitive Relations by Matrix and MST'),
    4: ('الأشجار وأنواعها واجتيازها وشجرة البحث الثنائية',
        'Trees, Types and Traversals, and the BST'),
    5: ('الشجرة الممتدة الصغرى وأقصر مسار', 'Minimum Spanning Tree & Shortest Path'),
    6: ('الاستقراء الرياضي وتعقيد الوقت', 'Mathematical Induction & Time Complexity'),
    7: ('التحليل الأولي والـGCD ودالة أويلر وRSA',
        'Prime Factorization, GCD, Euler φ & RSA'),
}
# Each lecture PDF is its own chapter, and it prints its own title on page 1.
# The cards carry that printed heading, not the section's summary title.
LECTURE_TITLES = {
    1: ('المجموعات والمجموعات الجزئية', 'Sets and Subsets'),
    2: ('العلاقات وخواصها', 'Relations and Their Properties'),
    3: ('الأشجار والاجتياز والبحث', 'Trees, Traversal and Search'),
    4: ('الاستقراء الرياضي', 'Mathematical Induction'),
    5: ('المنطق القضوي', 'Propositional Logic'),
    6: ('الشجرة الممتدة الصغرى وأقصر المسارات',
        'Minimum Spanning Trees and Shortest Paths'),
    7: ('الدوال في علوم الحاسب', 'Functions in Computer Science'),
}
CHAPTERS = [int(x) for x in os.environ.get('DS_CHAPTERS', '1,2,3,4,5,6,7').split(',')]


def _load_summary_pdfs():
    """Group the rendered page images per summary: ds-l1-ar.pdf -> ds-l1 {ar, en, pagesAr, pagesEn}."""
    import json as _json
    path = os.path.join(SITE, '_build/ds-papers/summary-pages.json')
    if not os.path.exists(path):
        return {}
    raw = _json.load(open(path, encoding='utf-8'))
    out = {}
    for name, pages in raw.items():
        lang = 'ar' if name.endswith('-ar.pdf') else 'en' if name.endswith('-en.pdf') else None
        if not lang:
            continue
        base = name[:-(len(lang) + 5)]
        item = out.setdefault(base, {'ar': None, 'en': None, 'pagesAr': [], 'pagesEn': []})
        item[lang] = 'assets/summaries/%s.pdf' % name[:-4]
        item['pages' + ('Ar' if lang == 'ar' else 'En')] = pages
    return out


SUMMARY_PDF = _load_summary_pdfs()


def _load_lecture_files():
    """The lecture PDF each section points at, from content/lecture-files.json."""
    import json as _json
    path = os.path.join(SITE, 'content/lecture-files.json')
    raw = _json.load(open(path, encoding='utf-8'))
    out = {}
    for f in raw.get('files') or []:
        if f.get('subject') != SUBJECT:
            continue
        n = int(f['lecture'])
        path = f['path']
        if not os.path.exists(os.path.join(SITE, path)):
            # lecture-files.json still names the old ds-0N.pdf files; the lecture
            # PDFs actually published are ds-chN.pdf, so fall back to those.
            alt = 'assets/lectures/ds-ch%d.pdf' % n
            if os.path.exists(os.path.join(SITE, alt)):
                path = alt
        # الأصل كان .docx وبيتنشر PDF، فاسم التحميل لازم يقول .pdf
        # وإلا المتصفح يحفظ PDF باسم Word والملف يطلع بايظ.
        name = f.get('original_name') or os.path.basename(path)
        if not name.lower().endswith('.pdf'):
            name = os.path.splitext(name)[0] + '.pdf'
        out[n] = {
            'path': path,
            'name': name,
            'bytes': f.get('bytes'),
            'pages': f.get('pages'),
            'driveId': f.get('drive_id'),
        }
    return out


LECTURE_FILES = _load_lecture_files()


def conv_block(b):
    t = b.get('type')
    out = {'type': t}
    if t in ('heading', 'text'):
        out['textAr'] = b.get('text_ar') or b.get('textAr') or ''
        out['textEn'] = b.get('text_en') or b.get('textEn') or ''
    elif t == 'steps':
        out['titleAr'] = b.get('title_ar') or b.get('titleAr') or ''
        out['titleEn'] = b.get('title_en') or b.get('titleEn') or ''
        out['stepsAr'] = b.get('steps_ar') or b.get('stepsAr') or []
        out['stepsEn'] = b.get('steps_en') or b.get('stepsEn') or []
    elif t == 'bullets':
        out['titleAr'] = b.get('title_ar') or b.get('titleAr') or ''
        out['titleEn'] = b.get('title_en') or b.get('titleEn') or ''
        out['itemsAr'] = b.get('items_ar') or b.get('itemsAr') or []
        out['itemsEn'] = b.get('items_en') or b.get('itemsEn') or []
    elif t == 'table':
        out['titleAr'] = b.get('title_ar') or b.get('titleAr') or ''
        out['titleEn'] = b.get('title_en') or b.get('titleEn') or ''
        out['columnsAr'] = b.get('columns_ar') or b.get('columnsAr') or []
        out['columnsEn'] = b.get('columns_en') or b.get('columnsEn') or []
        out['rowsAr'] = b.get('rows_ar') or b.get('rowsAr') or []
        out['rowsEn'] = b.get('rows_en') or b.get('rowsEn') or []
    elif t == 'callout':
        out['kind'] = b.get('kind') or 'note'
        out['textAr'] = b.get('text_ar') or b.get('textAr') or ''
        out['textEn'] = b.get('text_en') or b.get('textEn') or ''
    elif t == 'terms':
        out['titleAr'] = b.get('title_ar') or b.get('titleAr') or ''
        out['titleEn'] = b.get('title_en') or b.get('titleEn') or ''
        items = []
        for it in b.get('items') or []:
            items.append({
                'termAr': it.get('term_ar') or it.get('termAr') or '',
                'termEn': it.get('term_en') or it.get('termEn') or '',
                'defAr': it.get('definition_ar') or it.get('def_ar') or it.get('defAr') or '',
                'defEn': it.get('definition_en') or it.get('def_en') or it.get('defEn') or '',
            })
        out['items'] = items
    elif t == 'diagram':
        if b.get('kind') == 'set':
            # Muse gives labels and notes but no geometry, so the drawing is laid
            # out here: A and B overlapping inside the universal rectangle, C
            # inside A, with each region's elements placed in that region.
            b = dict(b)
            b['venn'] = {
                'w': 520, 'h': 360, 'universe': True, 'universeLabel': 'U',
                'circles': [
                    {'cx': 190, 'cy': 180, 'r': 110, 'label': 'A'},
                    {'cx': 330, 'cy': 180, 'r': 110, 'label': 'B'},
                    {'cx': 165, 'cy': 228, 'r': 45, 'label': 'C'},
                ],
                'regions': [
                    {'x': 225, 'y': 140, 'text': '{4}'},
                    {'x': 266, 'y': 184, 'text': '{3,7}'},
                    {'x': 372, 'y': 150, 'text': '{0,5,9}'},
                    {'x': 165, 'y': 232, 'text': '{1,2}'},
                ],
            }
        return b
    else:
        return b
    return out


def conv_summary(spec, n):
    blocks = [conv_block(b) for b in spec.get('blocks') or []]
    kinds = [b['type'] for b in blocks]
    return {
        'titleAr': spec.get('title_ar') or spec.get('titleAr') or '',
        'titleEn': spec.get('title_en') or spec.get('titleEn') or '',
        'keyPointsAr': [],
        'keyPointsEn': [],
        'terms': [],
        'image': None,
        'comparisons': [],
        'sequences': [],
        'blocks': blocks,
        'schemaVersion': 2,
        'sections': kinds.count('heading'),
        'termCount': sum(len(b.get('items') or []) for b in blocks if b['type'] == 'terms'),
        'blockCount': len(blocks),
        'figureCount': kinds.count('diagram'),
        'tableCount': kinds.count('table'),
    }


EXTRA = json.load(open(os.path.join(SITE, '_build/ds-quiz-extra.json'), encoding='utf-8'))


def conv_quiz(spec, n):
    questions = list(spec.get('questions') or [])
    qs = []
    for i, q in enumerate(questions, 1):
        typ = q.get('type')
        key = '%s/lecture-%d/q%d' % (SUBJECT, n, i)
        item = {
            'id': 'q%d' % i,
            'key': key,
            'question': {'ar': q.get('question_ar') or '', 'en': q.get('question_en') or ''},
        }
        if q.get('image'):
            item['image'] = q['image']
        if typ == 'mcq':
            item['mode'] = 'mcq'
            item['type'] = 'mcq'
            item['marks'] = q.get('marks') or 1
            item['choices'] = {'ar': q.get('choices_ar') or [], 'en': q.get('choices_en') or []}
            item['correctIndex'] = q.get('correct_index')
            item['explanation'] = {'ar': q.get('explanation_ar') or '', 'en': q.get('explanation_en') or ''}
            if not isinstance(item['correctIndex'], int) or not 0 <= item['correctIndex'] < len(item['choices']['ar']):
                sys.exit('%s: bad correct_index' % key)
            if len(item['choices']['ar']) != len(item['choices']['en']):
                sys.exit('%s: choice count differs ar/en' % key)
        else:
            item['mode'] = 'essay'
            item['type'] = 'essay'
            ans_ar = q.get('model_answer_ar') or q.get('explanation_ar') or ''
            ans_en = q.get('model_answer_en') or q.get('explanation_en') or ''
            item['modelAnswer'] = {'ar': ans_ar, 'en': ans_en}
        qs.append(item)
    marks = sum(q.get('marks', 0) for q in qs)
    return {
        'key': '%s/lecture-%d' % (SUBJECT, n),
        'titleAr': 'كويز %s' % (spec.get('title_ar') or ''),
        'titleEn': 'Quiz: %s' % (spec.get('title_en') or ''),
        'totalMarks': marks,
        'questions': qs,
    }


def main():
    src = open(CONTENT, encoding='utf-8').read()
    start, end = src.find('{'), src.rfind('}')
    doc = json.loads(src[start:end + 1])
    sub = [s for s in doc['subjects'] if s['id'] == SUBJECT][0]
    by_n = {L['n']: L for L in sub['lectures']}

    # ---- the seven sections of Muse's «ملخصات» PDFs: summary PDF + our quiz
    sub['lectures'] = []
    for n in CHAPTERS:
        title_ar, title_en = SECTION_TITLES[n]
        lec_ar, lec_en = LECTURE_TITLES[n]
        spec_pdf = SUMMARY_PDF.get('ds-l%d' % n)
        if not spec_pdf:
            sys.exit('section %d: no summary PDF in _build/ds-papers/summary-pages.json' % n)
        lec_file = next((L for L in sub['lectures'] if False), None)
        qpath = os.path.join(QUIZ_SRC, '%02d.json' % n)
        if not os.path.exists(qpath):
            sys.exit('section %d: no quiz file at %s' % (n, qpath))
        qspec = {'title_ar': title_ar, 'title_en': title_en,
                 'questions': json.load(open(qpath, encoding='utf-8'))}
        L = {
            'n': n,
            'hasSummary': True,
            'hasQuiz': True,
            'summary': {
                'titleAr': title_ar,
                'titleEn': title_en,
                'keyPointsAr': [], 'keyPointsEn': [], 'terms': [], 'image': None,
                'comparisons': [], 'sequences': [], 'blocks': [],
                'schemaVersion': 2, 'sections': 0, 'termCount': 0,
                'blockCount': 0, 'figureCount': 0, 'tableCount': 0,
            },
            'quiz': conv_quiz(qspec, n),
            'titleAr': lec_ar,
            'titleEn': lec_en,
            'file': LECTURE_FILES.get(n),
            'summaryPdf': spec_pdf,
        }
        sub['lectures'].append(L)
        print('L%d %-58s | quiz %d q, %d marks | summary %d pages ar / %d en'
              % (n, lec_en[:58], len(L['quiz']['questions']), L['quiz']['totalMarks'],
                 len(spec_pdf['pagesAr']), len(spec_pdf['pagesEn'])))

    # ---- the comprehensive exam: 50 MCQs written from the chapter summaries
    comp = json.load(open(os.path.join(SITE, '_build/ds-exam/comp.json'), encoding='utf-8'))
    cqs = []
    for i, item in enumerate(comp, 1):
        if len(item['choices_ar']) != len(item['choices_en']):
            sys.exit('comp q%d: choice count differs ar/en' % i)
        if not 0 <= item['correct_index'] < len(item['choices_en']):
            sys.exit('comp q%d: bad correct_index' % i)
        cqs.append({
            'id': 'q%d' % i,
            'key': '%s/final-01/q%d' % (SUBJECT, i),
            'mode': 'mcq',
            'type': 'mcq',
            'marks': item.get('marks', 1),
            'question': {'ar': item['question_ar'], 'en': item['question_en']},
            'choices': {'ar': item['choices_ar'], 'en': item['choices_en']},
            'correctIndex': item['correct_index'],
            'explanation': {'ar': item['explanation_ar'], 'en': item['explanation_en']},
        })
    sub['finals'] = [{
        'id': 'final-01',
        'key': '%s/final-01' % SUBJECT,
        'titleAr': 'هياكل متقطعة — الامتحان الشامل',
        'titleEn': 'Discrete Structures — Comprehensive Exam',
        'totalMarks': sum(q['marks'] for q in cqs),
        'questions': cqs,
    }]
    print('final-01: %d MCQs, %d marks' % (len(cqs), sub['finals'][0]['totalMarks']))

    # ---- the 2025 and 2026 past papers, transcribed as printed, all essay, no marks
    papers = []
    for name in ('2026', '2025'):
        paper = json.load(open(os.path.join(SITE, '_build/ds-papers/%s.json' % name), encoding='utf-8'))
        for qq in paper['questions']:
            if qq.get('marks') is not None:
                sys.exit('%s %s: a past-paper item must carry no marks' % (name, qq['no']))
            if not qq['modelAnswer']['ar'] or not qq['modelAnswer']['en']:
                sys.exit('%s %s: missing model answer' % (name, qq['no']))
            img = qq.get('image')
            if img and not os.path.exists(os.path.join(SITE, img)):
                sys.exit('%s %s: missing figure %s' % (name, qq['no'], img))
        papers.append(paper)
        print('paper %s: %d essay questions' % (name, len(paper['questions'])))
    sub['papers'] = papers

    # ---- the comprehensive summary PDF, as a card of its own
    if SUMMARY_PDF.get('ds-full'):
        sub['fullSummaryPdf'] = SUMMARY_PDF['ds-full']
        sub['fullSummary'] = {
            'titleAr': 'الملخص الشامل — هياكل متقطعة',
            'titleEn': 'Comprehensive Summary — Discrete Structures',
            'blocks': [], 'schemaVersion': 2, 'sections': 0, 'termCount': 0,
            'blockCount': 0, 'figureCount': 0, 'tableCount': 0,
        }
        print('full summary: %d pages ar, %d pages en'
              % (len(sub['fullSummaryPdf']['pagesAr']), len(sub['fullSummaryPdf']['pagesEn'])))

    sub['lectureCount'] = len(sub['lectures'])
    out = 'window.MZ_CONTENT = ' + json.dumps(doc, ensure_ascii=False, separators=(',', ':')) + ';\n'
    open(CONTENT, 'w', encoding='utf-8').write(out)
    print('content.js written', len(out), 'bytes')


if __name__ == '__main__':
    main()
