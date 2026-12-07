#!/usr/bin/env python3
"""Draft pages of the displayed equation numbers that err4f1 heads name.

Input: per-page JSON from research/inventory/v1f1-mmix-draft/tools/pagetext.py (unchanged), run on
PDFs rendered locally (gs pdfwrite) from the pinned, digest-checked fasc1a.ps.gz / fasc1b.ps.gz.
A display number "(N)" ending a text line marks equation N on that draft page. A reading aid;
records cite the pinned PostScript by draft page.
Usage: eq_pages.py PF1A.json PF1B.json > data/draft-equation-pages.tsv
"""
import json
import re
import sys

WANT = {"pf1a": [53, 81, 97], "pf1b": [12, 26, 67, 99, 107]}
SRC = {"pf1a": "fasc1a.ps.gz", "pf1b": "fasc1b.ps.gz"}


def main(a, b):
    print("draft\tequation\tdraft_page\tstanding\tevidence")
    for w, path in (("pf1a", a), ("pf1b", b)):
        pages = json.load(open(path))
        for n in WANT[w]:
            hits = [p["printed"] for p in pages if re.search(r"\(%d\)\s*$" % n, p["text"], re.M)]
            page = hits[0] if len(hits) == 1 else "unknown"
            print(f"{w}\t{n}\t{page}\t{'observed' if len(hits) == 1 else 'unknown'}\t"
                  f"sources/registry.tsv:{SRC[w]} p.{page} (display number at line end; {len(hits)} hit(s))")


if __name__ == "__main__":
    main(*sys.argv[1:])
