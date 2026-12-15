#!/usr/bin/env python3
"""Assemble the Business Administration essay bank from the examples PDF,
translated question by question, plus the doctor's valuation question."""
import json, os, sys

SRC = '/tmp/basrc'
scen = {s['id']: s for s in json.load(open(SRC + '/scenarios.json', encoding='utf-8'))}
qs = []
for f in ('questions-a.json', 'questions-b.json', 'questions-c.json'):
    qs += json.load(open(os.path.join(SRC, f), encoding='utf-8'))
ans = {}
for i in range(1, 8):
    for a in json.load(open('%s/answers-%02d.json' % (SRC, i), encoding='utf-8')):
        ans[a['n']] = a

nums = [q['n'] for q in qs]
missing = [n for n in range(1, 149) if n not in nums]
noans = [n for n in range(1, 149) if n not in ans]
if missing or noans:
    sys.exit('missing questions %s / missing answers %s' % (missing, noans))

def topic(n):
    if n <= 15: return 'ba-business'
    if n <= 33: return 'ba-ideas'
    if n <= 53: return 'ba-market'
    if n <= 97: return 'ba-bmc'
    if n <= 124: return 'ba-funding'
    if n <= 136: return 'ba-valuation'
    return 'ba-funding'

items = []
for q in qs:
    s = scen[q['s']]
    items.append({
        'key': 'business-administration/essay/%d' % q['n'],
        'mode': 'essay',
        'marks': 5,
        'topic': topic(q['n']),
        'question': {
            'en': 'Scenario — %s: %s\n\n%s' % (s['titleEn'], s['en'], q['en']),
            'ar': 'السيناريو — %s: %s\n\n%s' % (s['titleAr'], s['ar'], q['ar']),
        },
        'modelAnswer': {'en': ans[q['n']]['en'], 'ar': ans[q['n']]['ar']},
    })

VAL_Q_EN = ('A startup has a Pre-Money Valuation of EGP 4,000,000. An investor invests EGP 1,000,000 '
            'in the Seed round. Later, during Series A, the company has a Pre-Money Valuation of '
            'EGP 8,000,000, and a new investor invests EGP 2,000,000.\n\n'
            'A. Calculate the Post-Money Valuation after the Series A investment.\n\n'
            'B. Calculate founder ownership after the Seed investment.\n\n'
            'C. Calculate founder ownership after Series A.')
VAL_Q_AR = ('شركة ناشئة تقييمها قبل الاستثمار 4,000,000 جنيه. ومستثمر حط 1,000,000 جنيه فى جولة Seed. '
            'وبعدها فى جولة Series A بقى تقييم الشركة قبل الاستثمار 8,000,000 جنيه، ومستثمر جديد حط 2,000,000 جنيه.\n\n'
            'أ. احسب التقييم بعد الاستثمار بعد جولة Series A.\n\n'
            'ب. احسب نسبة ملكية المؤسس بعد استثمار Seed.\n\n'
            'ج. احسب نسبة ملكية المؤسس بعد Series A.')
VAL_A_EN = ('A. Post-Money Valuation after Series A\n\n'
            'Post-Money Valuation = Pre-Money Valuation + Investment\n\n'
            '= EGP 8,000,000 + EGP 2,000,000\n\n= EGP 10,000,000\n\n'
            'B. Founder Ownership after Seed Investment\n\n'
            'Seed Post-Money Valuation = EGP 4,000,000 + EGP 1,000,000 = EGP 5,000,000\n\n'
            'Founder Ownership = (Pre-Money Valuation \u00f7 Seed Post-Money Valuation) \u00d7 100\n\n'
            '= (4,000,000 \u00f7 5,000,000) \u00d7 100\n\n= 80%\n\n'
            'C. Founder Ownership after Series A\n\n'
            'New Investor Ownership = (Series A Investment \u00f7 Series A Post-Money Valuation) \u00d7 100\n\n'
            '= (2,000,000 \u00f7 10,000,000) \u00d7 100 = 20%\n\n'
            'Founder Ownership after Series A = Previous Founder Ownership \u00d7 (1 \u2212 New Investor Ownership)\n\n'
            '= 80% \u00d7 (1 \u2212 0.20)\n\n= 64%')
VAL_A_AR = ('أ. التقييم بعد الاستثمار بعد Series A\n\n'
            'التقييم بعد الاستثمار = التقييم قبل الاستثمار + الاستثمار\n\n'
            '= 8,000,000 + 2,000,000\n\n= 10,000,000 جنيه\n\n'
            'ب. ملكية المؤسس بعد استثمار Seed\n\n'
            'تقييم Seed بعد الاستثمار = 4,000,000 + 1,000,000 = 5,000,000 جنيه\n\n'
            'ملكية المؤسس = (التقييم قبل الاستثمار ÷ التقييم بعد استثمار Seed) × 100\n\n'
            '= (4,000,000 ÷ 5,000,000) × 100\n\n= 80%\n\n'
            'ج. ملكية المؤسس بعد Series A\n\n'
            'ملكية المستثمر الجديد = (استثمار Series A ÷ التقييم بعد استثمار Series A) × 100\n\n'
            '= (2,000,000 ÷ 10,000,000) × 100 = 20%\n\n'
            'ملكية المؤسس بعد Series A = الملكية السابقة × (1 − ملكية المستثمر الجديد)\n\n'
            '= 80% × (1 − 0.20)\n\n= 64%')

items.append({
    'key': 'business-administration/essay/149',
    'mode': 'essay',
    'marks': 5,
    'topic': 'ba-valuation',
    'question': {'en': VAL_Q_EN, 'ar': VAL_Q_AR},
    'modelAnswer': {'en': VAL_A_EN, 'ar': VAL_A_AR},
})

json.dump(items, open(SRC + '/essays.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('essays:', len(items), 'bytes:', os.path.getsize(SRC + '/essays.json'))
