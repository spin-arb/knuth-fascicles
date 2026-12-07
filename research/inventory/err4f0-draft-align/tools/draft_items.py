#!/usr/bin/env python3
"""Draft pages of the items err4f0 heads name that no unit record carries a page for.

Input: per-page JSON from research/inventory/v1f1-mmix-draft/tools/pagetext.py (unchanged), run on
PDFs rendered locally (gs pdfwrite) from the pinned, digest-checked fasc0a/fasc0b/fasc0c.ps.gz.
Page numbers are taken from the page index with one constant offset per draft (the mode of the
index minus every running-head page number that reads as a number): pf0a 9, pf0b 3, pf0c 5.
Patterns, all at line start or line end in the extracted text:
  equation N   a display number "(N)" ending a line;
  exercise N   "N. [" (optionally preceded by the recommended-exercise mark "x ") on a page of the
               exercise range, the first such page;
  answer N     "N. " on a page of the answer range, the first such page after answer N-1's page;
  Algorithm H  the line "Algorithm H (" naming it.
A reading aid; records cite the pinned PostScript by draft page. pf0a has no unit record, so its
exercise and answer pages come only from here.
Usage: draft_items.py PF0A.json PF0B.json PF0C.json > data/draft-item-pages.tsv
"""
import json
import re
import sys

OFF = {"pf0a": 9, "pf0b": 3, "pf0c": 5}
SRC = {"pf0a": "fasc0a.ps.gz", "pf0b": "fasc0b.ps.gz", "pf0c": "fasc0c.ps.gz"}
# (draft, kind, number) as named by err4f0 heads in zones whose draft page no record carries
WANT = [("pf0a", "equation", n) for n in (51, 57, 60)] + [
    ("pf0b", "equation", 42), ("pf0c", "equation", 43), ("pf0a", "algorithm", "H")] + [
    ("pf0a", "exercise", n) for n in (2, 18, 23, 43, 72, 75, 78, 105, 119)] + [
    ("pf0a", "answer", n) for n in (7, 43, 60, 78, 104, 105, 108, 133)]
EXR = {"pf0a": (36, 47)}
ANR = {"pf0a": (48, 66)}


def pages(path, w):
    return {x["index"] - OFF[w]: x["text"] for x in json.load(open(path))}


def find(P, w, kind, n):
    if kind == "equation":
        return [p for p, t in P.items() if p >= 0 and re.search(r"\(%d\)\s*$" % n, t, re.M)]
    if kind == "algorithm":
        return [p for p, t in P.items() if re.search(r"^Algorithm %s \(" % n, t, re.M)]
    lo, hi = (EXR if kind == "exercise" else ANR)[w]
    pat = r"^(x )?%d\. \[" % n if kind == "exercise" else r"^(x )?%d\. " % n
    return [p for p in range(lo, hi + 1) if re.search(pat, P.get(p, ""), re.M)]


def main(a, b, c):
    P = {"pf0a": pages(a, "pf0a"), "pf0b": pages(b, "pf0b"), "pf0c": pages(c, "pf0c")}
    print("draft\tkind\tnumber\tdraft_page\tstanding\tevidence")
    for w, kind, n in WANT:
        hits = find(P[w], w, kind, n)
        page = str(hits[0]) if len(hits) == 1 else "unknown"
        why = f"{len(hits)} hit(s){': ' + ','.join(map(str, hits)) if len(hits) > 1 else ''}"
        print(f"{w}\t{kind}\t{n}\t{page}\t{'observed' if len(hits) == 1 else 'unknown'}\t"
              f"sources/registry.tsv:{SRC[w]} p.{page} ({why})")


if __name__ == "__main__":
    main(*sys.argv[1:])
