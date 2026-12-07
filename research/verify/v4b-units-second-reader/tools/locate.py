#!/usr/bin/env python3
"""Second reader's own locator for the pf5a/pf5b/pf5c/pf6a drafts (no code shared with the
v4b-printed-units tools).

Usage: locate.py CACHE_DIR OUT_DIR
  CACHE_DIR holds fasc5a.txt ... fasc6a.txt (pdftotext -layout of the gs pdfwrite rendering).
Writes OUT_DIR/folios.tsv (PDF page -> folio read from the running head) and
OUT_DIR/draft-items.tsv (exercise and answer numbers -> first folio, last folio).
"""
import re
import sys
from pathlib import Path

DRAFTS = {"pf5a": "fasc5a", "pf5b": "fasc5b", "pf5c": "fasc5c", "pf6a": "fasc6a"}
HEAD_L = re.compile(r"^\s*(\d{1,3})\s{2,}\S")          # even page: folio first
HEAD_R = re.compile(r"\S\s{2,}(\d{1,3})\s*$")            # odd page: folio last
EX = re.compile(r"^\s{0,8}(?:[x▶]\s+)?(\d{1,3})\.\s+\[")  # exercise: number then rating bracket
ANS = re.compile(r"^\s{0,8}(?:[x▶]\s+)?(\d{1,3})\.\s")


def head_folio(page):
    lines = [l for l in page.splitlines() if l.strip()][:3]
    for l in lines:
        if "ANSWERS" in l or l.upper() == l or re.search(r"[A-Z]{4,}", l):
            m = HEAD_L.match(l) or HEAD_R.search(l)
            if m:
                return int(m.group(1))
    return None


def scan(pages, folio_of, start, rx, numbered):
    """Walk pages from index `start`; accept N only when it continues the sequence (N > last and
    N <= last + 25), so stray numbered lines inside an exercise or answer are not taken."""
    found = {}
    last = 0
    order = []
    for i in range(start, len(pages)):
        for l in pages[i].splitlines():
            m = rx.match(l)
            if not m:
                continue
            n = int(m.group(1))
            if last < n <= last + (3 if numbered else 25):
                found[n] = [folio_of[i], folio_of[i]]
                order.append(n)
                last = n
    # extent: an item runs to the page before the next item's page (or the same page)
    for a, b in zip(order, order[1:]):
        found[a][1] = max(found[a][0], found[b][0] if found[b][0] is not None else found[a][0])
    return found


def main():
    cache, out = Path(sys.argv[1]), Path(sys.argv[2])
    out.mkdir(parents=True, exist_ok=True)
    frows, irows = [], []
    for d, f in DRAFTS.items():
        pages = (cache / f"{f}.txt").read_text().split("\f")
        folio = [head_folio(p) for p in pages]
        # fill unread heads by neighbours (only when both neighbours agree on a +1 step)
        for i in range(1, len(folio) - 1):
            if folio[i] is None and folio[i - 1] is not None and folio[i + 1] == folio[i - 1] + 2:
                folio[i] = folio[i - 1] + 1
        for i, fo in enumerate(folio, 1):
            frows.append((d, i, "" if fo is None else fo, "" if fo is None else i - fo))
        ex_start = next(i for i, p in enumerate(pages)
                        if any(re.match(r"^\s*EXERCISES(\s|$)", l) for l in p.splitlines()))
        ans_start = next(i for i, p in enumerate(pages)
                         if any("ANSWERS TO EXERCISES" in l for l in p.splitlines()))
        ex = scan(pages[:ans_start], folio, ex_start, EX, True)
        an = scan(pages, folio, ans_start, ANS, False)
        for kind, tab in (("exercise", ex), ("answer", an)):
            for n, (lo, hi) in sorted(tab.items()):
                irows.append((d, kind, n, lo, hi))
    with open(out / "folios.tsv", "w") as fh:
        fh.write("draft\tpdf_page\tfolio\tpdf_minus_folio\n")
        for r in frows:
            fh.write("\t".join(map(str, r)) + "\n")
    with open(out / "draft-items.tsv", "w") as fh:
        fh.write("draft\tkind\tn\tfolio_first\tfolio_last\n")
        for r in irows:
            fh.write("\t".join(map(str, r)) + "\n")


if __name__ == "__main__":
    main()
