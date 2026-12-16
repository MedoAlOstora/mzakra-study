#!/bin/bash
CH="google-chrome --headless=new --no-sandbox --disable-gpu --disable-dev-shm-usage --hide-scrollbars"
BASE="https://medoalostora.github.io/mzakra-study/"
url="lecture.html?subject=business-administration&lecture=1&kind=summary"
for i in 1 2 3 4 5 6 7 8; do
  timeout 35 $CH --virtual-time-budget=9000 --dump-dom "${BASE}${url}&_cb=$RANDOM" 2>/dev/null > /tmp/step_$i.html
  out=$(python3 - "$i" "$url" <<'PY'
import re, sys
n, url = sys.argv[1], sys.argv[2]
s = open('/tmp/step_%s.html' % n, encoding='utf-8').read()
title = re.search(r'<h1[^>]*id="sum-title"[^>]*>(.*?)</h1>', s, re.S)
t = ' '.join(re.sub('<[^>]+>', '', title.group(1)).split()) if title else '?'
nav = re.search(r'<nav class="sum-nav".*?</nav>', s, re.S)
links = re.findall(r'<a class="btn[^"]*" href="([^"]+)"[^>]*>([^<]*)</a>', nav.group(0)) if nav else []
links = [(h.replace('&amp;', '&'), lab) for h, lab in links]
print('STEP %s | %s' % (n, t))
for h, lab in links:
    print('      %-22s -> %s' % (lab, h))
nxt = [h for h, lab in links if 'التالى' in lab or 'الشامل' in lab]
print('NEXT ' + (nxt[0] if nxt else 'NONE'))
PY
)
  echo "$out"
  nxt=$(echo "$out" | sed -n 's/^NEXT //p')
  if [ "$nxt" = "NONE" ] || [ -z "$nxt" ]; then echo "chain ends after step $i"; break; fi
  url="$nxt"
done
