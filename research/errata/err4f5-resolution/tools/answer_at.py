#!/usr/bin/env python3
"""Print the answer/exercise numbers whose run-in heads ('NNN. ') open lines on a draft folio,
in order, to identify which answer a page-and-line erratum falls in.
Usage: answer_at.py DRAFT FOLIO [LINE]  (LINE counts non-blank text lines, negative from bottom)"""
import re
import sys
FRONT = {"5a": 6, "5b": 5, "5c": 6}
d, folio = sys.argv[1], int(sys.argv[2])
p = open("sources/cache/fasc%s.txt" % d, encoding="utf-8", errors="replace").read().split("\f")[folio - 1 + FRONT[d]]
lines = [l for l in p.split("\n") if l.strip()][1:]  # drop running head
heads = [(i + 1, int(m.group(1))) for i, l in enumerate(lines) for m in [re.match(r"\s{0,12}(\d{1,3})\.\s", l)] if m]
print("heads (line, n):", heads)
if len(sys.argv) > 3:
    k = int(sys.argv[3]); k = k if k > 0 else len(lines) + 1 + k
    prev = [n for i, n in heads if i <= k]
    print("line", k, "falls after head", prev[-1] if prev else "(continued from previous page)")
