#!/bin/bash
CH="google-chrome --headless=new --no-sandbox --disable-gpu --disable-dev-shm-usage --hide-scrollbars"
BASE="https://medoalostora.github.io/mzakra-study/"
for spec in "lecture=7&kind=summary" "lecture=8&kind=summary" "subject=business-administration"; do
  if [ "${spec:0:1}" = "l" ]; then
    url="lecture.html?subject=business-administration&${spec}"
  else
    url="full-summary.html?${spec}"
  fi
  timeout 35 $CH --virtual-time-budget=9000 --dump-dom "${BASE}${url}&_cb=$RANDOM" 2>/dev/null > /tmp/re_$(echo "$spec" | tr '=&' '__').html
  echo "== $url"
  python3 - "/tmp/re_$(echo "$spec" | tr '=&' '__').html" <<'PY'
import re, sys
s = open(sys.argv[1], encoding='utf-8').read()
for m in re.finditer(r'<nav class="sum-nav[^"]*"[^>]*>.*?</nav>', s, re.S):
    nav = re.sub(r'\s+', ' ', m.group(0))
    links = re.findall(r'<a class="btn[^"]*" href="([^"]+)"[^>]*>([^<]*)</a>', nav)
    print('   ', [(lab, h.replace('&amp;','&').split('?')[1] if '?' in h else h) for h, lab in links])
PY
done
