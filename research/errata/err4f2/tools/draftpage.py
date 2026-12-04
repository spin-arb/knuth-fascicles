#!/usr/bin/env python3
"""Print the pf2a/pf2b draft page text that corresponds to a printed v4f2 page.

Zone offsets from research/inventory/prefascicles-2a-2b/data/errata-align-4f2.tsv (printed 1-38 =
pf2a +0; 39-75 = pf2b +38; 76-100 = pf2a answers +36; 101-121 = pf2b answers +63). Page 39 is
shared (end of 7.2.1.1's exercises, start of 7.2.1.2), so both drafts are shown for it.
Reads the gitignored sources/cache/fasc2{a,b}.pages.json made by
research/inventory/v1f1-mmix-draft/tools/pagetext.py. A reading aid only.
Usage: draftpage.py PRINTED_PAGE [REGEX]
"""
import json
import re
import sys

ZONES = [(1, 39, "fasc2a", 0), (39, 75, "fasc2b", 38), (76, 100, "fasc2a", 36),
         (101, 121, "fasc2b", 63)]


def pages(p):
    for lo, hi, f, off in ZONES:
        if lo <= p <= hi:
            P = json.load(open("sources/cache/%s.pages.json" % f))
            for q in P:
                if q["printed"] == str(p - off):
                    yield f, p - off, q["text"]


if __name__ == "__main__":
    p = int(sys.argv[1])
    for f, d, t in pages(p):
        print("=== v4f2 p.%d = %s p.%d" % (p, f, d))
        for n, l in enumerate(t.split("\n"), 1):
            if len(sys.argv) < 3 or re.search(sys.argv[2], l, re.I):
                print("%3d %s" % (n, l))
