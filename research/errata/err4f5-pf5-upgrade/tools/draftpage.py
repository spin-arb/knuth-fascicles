#!/usr/bin/env python3
"""Print the pf5a/b/c draft page(s) that a printed v4f5 page maps to.

Zones and offsets: research/inventory/v4f5-printed-units/data/page-zones.tsv (all observed).
Drafts: sources/cache/fasc5{a,b,c}.txt (gs pdfwrite -> pdftotext -layout), folio = PDF page
minus 6 (5a), 5 (5b), 6 (5c), as in research/errata/err4f5-resolution/tools/draftfind.py.
Usage: draftpage.py PRINTED_PAGE [SPREAD] [--grep REGEX]
Reading aid only; prints nothing to the repository.
"""
import csv
import re
import sys

FRONT = {"pf5a": 6, "pf5b": 5, "pf5c": 6}
ZONES = "research/inventory/v4f5-printed-units/data/page-zones.tsv"


def zone_for(p):
    for z in csv.DictReader(open(ZONES), delimiter="\t"):
        lo, hi = map(int, z["printed_pages"].split("-"))
        if lo <= p <= hi:
            return z["draft"], p - int(z["offset"]), z["zone"]
    return None


def page(draft, folio, raw=False):
    f = "sources/cache/fasc%s.%s" % (draft[2:], "raw.txt" if raw else "txt")
    pages = open(f, encoding="utf-8", errors="replace").read().split("\f")
    i = folio + FRONT[draft] - 1
    return pages[i] if 0 <= i < len(pages) else ""


if __name__ == "__main__":
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    rx = sys.argv[sys.argv.index("--grep") + 1] if "--grep" in sys.argv else None
    if rx:
        args = [a for a in args if a != rx]
    p = int(args[0]); spread = int(args[1]) if len(args) > 1 else 0
    d, folio, z = zone_for(p)
    for f in range(folio - spread, folio + spread + 1):
        t = page(d, f)
        print("==== printed %d -> %s folio %d (zone %s)" % (p, d, f, z))
        if rx:
            for ln in t.split("\n"):
                if re.search(rx, ln):
                    print(ln)
        else:
            print(t)
