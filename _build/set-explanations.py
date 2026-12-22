#!/usr/bin/env python3
"""Write real explanations into technical-writing/bank-02 from a JSON map.

Usage: python3 _build/set-explanations.py <map.json>
Map: {"technical-writing/bank-02/q1": {"ar": "...", "en": "..."}, ...}
Only the explanation field is touched. Everything else is left byte-identical
apart from the JSON re-serialisation of the content object.
"""
import json, re, sys, pathlib

ROOT = pathlib.Path(__file__).resolve().parent.parent
P = ROOT / "assets/js/content.js"
prefix = "window.MZ_CONTENT = "
s = P.read_text(encoding="utf-8")
assert s.startswith(prefix), s[:40]
body = s[len(prefix):].strip()
if body.endswith(";"):
    body = body[:-1]
data = json.loads(body)

qmap = json.loads(pathlib.Path(sys.argv[1]).read_text(encoding="utf-8"))
applied = 0
missing = []
for sub in data["subjects"]:
    if sub["id"] != "technical-writing":
        continue
    for f in sub.get("finals", []):
        if f["id"] != "bank-02":
            continue
        for q in f["questions"]:
            if q["key"] in qmap:
                e = qmap[q["key"]]
                q["explanation"] = {"ar": e["ar"], "en": e["en"]}
                applied += 1
for k in qmap:
    if k not in {q["key"] for sub in data["subjects"] if sub["id"]=="technical-writing" for f in sub.get("finals",[]) if f["id"]=="bank-02" for q in f["questions"]}:
        missing.append(k)

out = prefix + json.dumps(data, ensure_ascii=False, separators=(",", ":")) + ";\n"
P.write_text(out, encoding="utf-8")
print(f"applied {applied} explanations; unknown keys: {len(missing)}")
for m in missing[:5]:
    print("  unknown:", m)
