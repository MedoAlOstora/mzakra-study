#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Download buttons for a registered exam's original paper, on its exam page.

Registered exams (the ones with a board) render their intro in site.js, not in
paper.js: title, start button, rules, then the leaderboard panel. Mohamed asked
for the original paper's download button there, before the exam starts — so it
goes right under «ابدأ الامتحان» and above «قواعد الامتحان».

The label and path come from the exam's `files` array in content.js, the same
shape a past paper page uses. Exams without files get nothing.
"""
import os
import sys

SITE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SITE_JS = os.path.join(SITE, 'assets/js/site.js')

OLD = 'ابدأ الامتحان</a><h2 style="font-size:16px;margin:24px 0 12px">قواعد الامتحان</h2>'
NEW = ('ابدأ الامتحان</a>' + "'"
       "+(function(fs){if(!fs||!fs.length)return '';"
       "return '<div class=\"paper-files\">'+fs.map(function(f){"
       "return '<a class=\"btn\" href=\"'+u(f.path)+'\" download>'+u(f.ar||f.en||'')+'</a>'"
       "}).join('')+'</div>'})(a.files)"
       "+'"
       '<h2 style="font-size:16px;margin:24px 0 12px">قواعد الامتحان</h2>')


def main():
    src = open(SITE_JS, encoding='utf-8').read()
    n = src.count(OLD)
    if n != 1:
        sys.exit('expected exactly one exam intro block, found %d' % n)
    if NEW in src:
        print('already patched')
        return
    open(SITE_JS, 'w', encoding='utf-8').write(src.replace(OLD, NEW))
    print('exam intro now renders paper files')


if __name__ == '__main__':
    main()
