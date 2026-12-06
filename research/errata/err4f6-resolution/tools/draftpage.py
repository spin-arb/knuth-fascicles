#!/usr/bin/env python3
"""Text of one page of the pf6a draft, by the draft's own page number.

Reads a local layout-text rendering of the digest-checked fasc6a.ps.gz (glyph names repaired with
research/inventory/pf1a-bitwise/tools/repair_glyphs.py, then gs -sDEVICE=pdfwrite and
pdftotext -layout); the rendering is a reading aid in the scratchpad and is never committed.
Arabic page p is form-feed page p+7 (checked against every running head, pages 1-310); roman
pages i-viii are form-feed pages 0-7.
Usage: draftpage.py RENDER.txt PAGE [LINE]   (LINE negative counts from the bottom; the running
head is line 0). Prints numbered non-blank lines, marking the requested one.
"""
import sys

ROMAN = ["i", "ii", "iii", "iv", "v", "vi", "vii", "viii"]


def page(render, p):
    pages = open(render).read().split("\f")
    k = ROMAN.index(p) if p in ROMAN else int(p) + 7
    return [ln for ln in pages[k].split("\n") if ln.strip()]


if __name__ == "__main__":
    lines = page(sys.argv[1], sys.argv[2])
    want = int(sys.argv[3]) if len(sys.argv) > 3 else None
    if want is not None and want < 0:
        want = len(lines) + want
    for i, ln in enumerate(lines):
        print("%s%3d %s" % (">" if i == want else " ", i, ln.rstrip()))
