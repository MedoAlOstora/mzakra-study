#!/bin/bash
sleep 65
CH="google-chrome --headless=new --no-sandbox --disable-gpu --disable-dev-shm-usage --hide-scrollbars"
timeout 35 $CH --window-size=1280,1400 --virtual-time-budget=10000 --dump-dom "https://medoalostora.github.io/mzakra-study/full-summary.html?subject=math-3&lang=en" 2>/dev/null > /tmp/live_fs_en.html
timeout 35 $CH --window-size=1280,1400 --virtual-time-budget=10000 --screenshot=/tmp/live_fs_en.png "https://medoalostora.github.io/mzakra-study/full-summary.html?subject=math-3&lang=en" >/dev/null 2>&1
curl -s --max-time 25 "https://medoalostora.github.io/mzakra-study/assets/js/full-summary.js?v=20261216-1629" -o /tmp/live_fs.js
diff -q /tmp/live_fs.js /tmp/site/assets/js/full-summary.js && echo "full-summary.js LIVE==LOCAL"
python3 - <<'PY'
import re
s=open('/tmp/live_fs_en.html',encoding='utf-8').read()
m=re.search(r'<html[^>]*>', s); r=re.search(r'id="reader-root"[^>]*>', s)
print('live full-summary EN | html:', m.group(0) if m else '?')
print('                       reader:', r.group(0) if r else '?')
print('download button is a button asking:', 'id="full-download"' in s)
PY
cp /tmp/live_fs_en.png /downloads/
ls -l /downloads/live_fs_en.png | awk '{print $5,$9}'
