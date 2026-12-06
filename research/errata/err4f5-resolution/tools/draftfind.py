#!/usr/bin/env python3
"""Find a plain phrase in the rendered pf5a/pf5b/pf5c drafts; report draft folios.

The drafts are fetched into sources/cache/ (digest-checked against sources/registry.tsv),
converted gs pdfwrite -> pdftotext -layout. Folio = PDF page minus the front-matter count
(5a: 6, 5b: 5, 5c: 6), verified against printed running-head folios.
Matching is case-insensitive over whitespace-normalised text of each page; hyphenation at
line ends is joined. Usage: draftfind.py DRAFT PHRASE  (DRAFT in 5a, 5b, 5c)
"""
import re
import sys

FRONT = {"5a": 6, "5b": 5, "5c": 6}


def pages(d):
    txt = open("sources/cache/fasc%s.txt" % d, encoding="utf-8", errors="replace").read()
    out = []
    for p in txt.split("\f"):
        p = re.sub(r"-\n\s*", "", p)
        out.append(re.sub(r"\s+", " ", p).lower())
    return out


def find(d, phrase):
    ph = re.sub(r"\s+", " ", phrase).lower()
    return [i + 1 - FRONT[d] for i, p in enumerate(pages(d)) if ph in p]


if __name__ == "__main__":
    print(find(sys.argv[1], sys.argv[2]))
