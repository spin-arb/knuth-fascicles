#!/usr/bin/env python3
"""Author's accuracy check of the alignment tables with a second text extractor.

Draws N rows (seed fixed) from each alignment table among rows with a verdict beginning `exact`
or `renumbered`, and re-reads the claim in Poppler `pdftotext -raw` output (-layout interleaves the draft's marginal index words into text lines) of the same
rendered PDF (a different extractor from the pdfium page text the aligner used), page split at
form feeds and numbered from the draft's page 0/1 by the same index base:

* exercise / answer / rating rows: a line beginning `N.` (the item's number) on the draft page;
* equation rows: `(N)` at the end of a line on the draft page;
* figure rows: `Fig. N` on the draft page (N the draft number);
* algorithm / step rows: `Algorithm X` or the step label on the draft page;
* page-reading rows: the first distinctive OLD fragment, compared character-wise, on the mapped page.

Usage: accuracy_check.py REPO_ROOT N TABLE.tsv[,TABLE.tsv...]
"""
import csv
import json
import random
import re
import subprocess
import sys

sys.path.insert(0, __file__.rsplit("/", 1)[0])
from align import CACHE, bodies, old_new, testable  # noqa: E402
from texnorm import tokens  # noqa: E402


def layout_pages(root, w):
    pdf = f"{root}/sources/cache/{CACHE[w]}.pdf"
    txt = subprocess.run(["pdftotext", "-raw", pdf, "-"], capture_output=True, text=True).stdout
    pages = txt.split("\f")
    d = json.load(open(f"{root}/sources/cache/{CACHE[w]}.json"))
    base = next(p["index"] - int(p["printed"]) for p in d if p["printed"].isdigit()
                and int(p["printed"]) in (0, 1))
    return {i - base: pg for i, pg in enumerate(pages) if i >= base}


def main(root, n, tables):
    random.seed(20261207)
    cache, body = {}, {}
    for f in ("err4f0.textxt", "err4a.textxt"):
        body.update({f"{f}:{k}": v for k, v in bodies(f"{root}/sources/knuth/errata/{f}").items()})
    agree = total = 0
    for t in tables.split(","):
        rows = [r for r in csv.DictReader(open(t), delimiter="\t")
                if r["verdict"].startswith(("exact", "renumbered"))]
        for r in sorted(random.sample(rows, min(int(n), len(rows))), key=lambda r: r["id"]):
            w = r["draft"]
            if w not in cache:
                cache[w] = layout_pages(root, w)
            P = cache[w]
            target = int(r["printed_page"]) - int(r["offset"])
            pg = P.get(target, "")
            num, kind = r["number"], r["locator"]
            if r["verdict"].startswith("renumbered"):
                num = r["draft_item"].rsplit("-", 1)[1]
            if "page reading" in r["verdict"] or kind == "page":
                frag = next((f for o, _ in old_new(body.get(r["id"], "")) for f in o if testable(f)), [])
                s = "".join(frag)
                # Poppler drops the draft fonts' c glyph (pagetext.py's U+000D); compare without c
                pgs = "".join(tokens(re.sub(r"-\n\s*", "", pg))).replace("c", "")
                ok = bool(s) and s.replace("c", "") in pgs
                what = "OLD reading on mapped page"
            elif kind in ("exercise", "answer", "rating"):
                ok = re.search(r"^\s*(?:x\s+)?%s\.\s" % num, pg, re.M) is not None
                what = f"item {num}. begins a line (after the recommended-exercise mark, if any)"
            elif kind == "equation":
                ok = re.search(r"\(%s\)\s*$" % num, pg, re.M) is not None
                what = f"({num}) ends a line"
            elif kind == "figure":
                ok = re.search(r"Fig\.\s*%s\b" % num, pg) is not None
                what = f"Fig. {num}"
            elif kind in ("algorithm", "step"):
                lab = num.split("@")[0]
                ok = (re.search(r"Algorithm %s\b" % lab, pg) or re.search(r"\b%s\." % lab, pg)) is not None
                what = f"{lab} on page"
            else:
                ok, what = False, "no rule"
            total += 1
            agree += ok
            print("\t".join([r["id"], w, str(target), r["verdict"], what, "agree" if ok else "DISAGREE"]))
    print(f"{agree}/{total} agree", file=sys.stderr)


if __name__ == "__main__":
    main(*sys.argv[1:4])
