#!/usr/bin/env python3
"""Add the إدارة المشروعات essay bank to practice-questions.js.

Questions and model answers are authored in:
  _build/pm-essays-1.json  (topics 1-2)
  _build/pm-essays-2.json  (topics 3-4)

Model answers are written as "1. ..." lines with no blank line between points,
because the site's formatter starts a new list at every blank line.
"""
import json
import os
import re
import sys

SITE = '/tmp/site'
FILE = os.path.join(SITE, 'assets/js/practice-questions.js')
SUBJECT_ID = 'project-management'


def main():
    s = open(FILE, encoding='utf-8').read()
    dec = json.JSONDecoder()

    data_at = s.index('{', s.index('var DATA'))
    data, data_end = dec.raw_decode(s, data_at)
    topics_at = s.index('[', s.index('var TOPICS'))
    topics_close = s.index('\n  ];', topics_at)
    topics_text = s[topics_at:topics_close]
    topics = [{'id': m.group(1)} for m in re.finditer(r"id: '([^']+)'", topics_text)]

    items, new_topics = [], []
    for name in ('_build/pm-essays-1.json', '_build/pm-essays-2.json'):
        spec = json.load(open(os.path.join(SITE, name), encoding='utf-8'))
        new_topics.extend(spec['topics'])
        items.extend(spec['items'])

    known = {t['id'] for t in topics}
    add_lines = []
    for t in new_topics:
        if t['id'] not in known:
            add_lines.append("    { id: '%s', ar: '%s', en: '%s' }" % (t['id'], t['ar'], t['en']))
            topics.append(t)

    topic_ids = {t['id'] for t in topics}
    entries = []
    for i, it in enumerate(items, 1):
        if it['topic'] not in topic_ids:
            sys.exit('unknown topic %s' % it['topic'])
        for k in ('qAr', 'qEn', 'aAr', 'aEn'):
            if not it.get(k):
                sys.exit('essay %d missing %s' % (i, k))
        for k in ('aAr', 'aEn'):
            if '\n\n' in it[k]:
                sys.exit('essay %d: blank line inside the answer' % i)
        entries.append({
            'key': '%s/essay/%d' % (SUBJECT_ID, i),
            'mode': 'essay', 'marks': 5, 'topic': it['topic'],
            'question': {'ar': it['qAr'], 'en': it['qEn']},
            'modelAnswer': {'ar': it['aAr'], 'en': it['aEn']},
        })
    data[SUBJECT_ID] = entries

    if add_lines:
        s = (s[:topics_close].rstrip().rstrip(',') + ',\n' + ',\n'.join(add_lines)
             + s[topics_close:])
    s = s[:data_at] + json.dumps(data, ensure_ascii=False, separators=(',', ':')) + s[data_end:]
    open(FILE, 'w', encoding='utf-8').write(s)

    per_topic = {}
    for e in entries:
        per_topic[e['topic']] = per_topic.get(e['topic'], 0) + 1
    print('essays: %d across %d topics' % (len(entries), len(per_topic)))
    for t in new_topics:
        print('  %-12s %d questions' % (t['id'], per_topic.get(t['id'], 0)))
    print('subjects in bank:', ', '.join(sorted(data)))


if __name__ == '__main__':
    main()
