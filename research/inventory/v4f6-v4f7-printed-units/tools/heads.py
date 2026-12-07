#!/usr/bin/env python3
"""Map form-feed pages of a pdftotext -layout rendering to the draft's printed folios.

Reads the running head (first non-empty line) of each page and takes an arabic folio at either
end of it. Prints the offset (form-feed index minus folio) for every page that shows a folio, so
a constant offset can be checked rather than assumed.

    python3 -I heads.py RENDERING.txt
"""
import re
import sys
from collections import Counter

pages = open(sys.argv[1], encoding="utf-8", errors="replace").read().split("\f")
offsets = Counter()
rows = []
for i, page in enumerate(pages):
    lines = [l.strip() for l in page.splitlines() if l.strip()]
    if not lines:
        continue
    head = lines[0]
    m = re.match(r"^(\d+)\s", head) or re.search(r"\s(\d+)$", head)
    if not m:
        continue
    folio = int(m.group(1))
    offsets[i - folio] += 1
    rows.append((i, folio))
print("offsets (form-feed index - folio):", dict(offsets.most_common()))
odd = [(i, f) for i, f in rows if i - f != offsets.most_common(1)[0][0]]
print("pages off the modal offset:", odd[:40])
