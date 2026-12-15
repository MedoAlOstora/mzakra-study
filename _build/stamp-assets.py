#!/usr/bin/env python3
"""Stamp a cache-busting version onto the site's local js/css references.

GitHub Pages serves assets with `Cache-Control: max-age=600`, so a browser can
keep running last week's content.js / site.js for up to ten minutes after a
deploy. That looks like "the update didn't land" to whoever checks the site
right after a push.

Run this after any change to assets/js or assets/css, then commit both the
change and the stamped HTML:

    python3 _build/stamp-assets.py            # version = now, YYYYMMDD-HHMM
    python3 _build/stamp-assets.py 20261215b  # or pass a version by hand

It rewrites `src="assets/....js"` / `href="assets/....css"` to carry
`?v=<version>` in every top-level .html file, replacing any version already
there, so running it twice is safe.
"""
import datetime
import glob
import io
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PAT = re.compile(r'(src|href)="(assets/[^"?#]+\.(?:js|css))(?:\?v=[^"]*)?"')


def main():
    version = sys.argv[1] if len(sys.argv) > 1 else datetime.datetime.now().strftime("%Y%m%d-%H%M")
    total = 0
    for path in sorted(glob.glob(os.path.join(ROOT, "*.html"))):
        src = io.open(path, encoding="utf-8").read()
        new, n = PAT.subn(lambda m: '%s="%s?v=%s"' % (m.group(1), m.group(2), version), src)
        if n and new != src:
            io.open(path, "w", encoding="utf-8").write(new)
            total += n
        print("%-24s %d" % (os.path.basename(path), n))
    print("version %s on %d references" % (version, total))


if __name__ == "__main__":
    main()
