#!/bin/bash
sleep 65
CH="google-chrome --headless=new --no-sandbox --disable-gpu --disable-dev-shm-usage --hide-scrollbars"
BASE="https://medoalostora.github.io/mzakra-study/"
url="lecture.html?subject=business-administration&lecture=1&kind=summary"
for i in 1 2 3 4 5 6 7 8; do
  timeout 35 $CH --virtual-time-budget=9000 --dump-dom "${BASE}${url}&_cb=$RANDOM" 2>/dev/null > /tmp/w_$i.html
  out=$(python3 - "$i" <<'PY'
import re, sys
n = sys.argv[1]
s = open('/tmp/w_%s.html' % n, encoding='utf-8').read()
t = re.search(r'<h1[^>]*id="sum-title"[^>]*>(.*?)</h1>', s, re.S)
title = ' '.join(re.sub('<[^>]+>', '', t.group(1)).split()) if t else '(comprehensive / doctor page)'
h1 = re.search(r'<h1[^>]*dir="auto"[^>]*>(.*?)</h1>', s, re.S)
if not t and h1: title = ' '.join(re.sub('<[^>]+>', '', h1.group(1)).split())
navs = re.findall(r'<nav class="sum-nav[^"]*"[^>]*>.*?</nav>', s, re.S)
links = []
for nav in navs:
    for h, lab in re.findall(r'<a class="btn[^"]*" href="([^"]+)"[^>]*>([^<]*)</a>', nav):
        h = h.replace('&amp;', '&')
        if 'اختبر نفسك' in lab: continue
        links.append((lab.strip(), h))
print('STEP %s | %s' % (n, title))
for lab, h in links:
    short = h.split('?')[1] if '?' in h else h
    print('      %-30s -> %s' % (lab, short))
nxt = [h for lab, h in links if 'التالى' in lab or 'الشامل' in lab and 'السابق' not in lab]
nxt = [h for lab, h in links if '‹' in lab]
print('NEXT ' + (nxt[0] if nxt else 'NONE'))
PY
)
  echo "$out"
  nxt=$(echo "$out" | sed -n 's/^NEXT //p')
  if [ "$nxt" = "NONE" ] || [ -z "$nxt" ]; then echo "chain ends after step $i"; break; fi
  url="$nxt"
done
