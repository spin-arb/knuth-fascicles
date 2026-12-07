#!/usr/bin/env python3
"""Recompute 20 seeded item-alignment rows directly from the rendered drafts (not the sidecars).

Exercises: the folio whose text has a line beginning 'n. [' inside the draft's exercise pages.
Answers: the first folio in the answer pages with a line beginning 'n. ' after answer n-1's folio.
Subsections/algorithms/theorems/tables/figures: the first folio containing the heading or label text.
printed = recomputed folio + zone offset; agreement with item-alignment.tsv's printed_page.
"""
import csv, random, re, sys
FRONT = {"pf2a": 4, "pf2b": 4}
OFF = {("pf2a", "text"): 0, ("pf2a", "answers"): 36, ("pf2b", "text"): 38,
       ("pf2b", "answers"): 63}
EXR = {"pf2a": (28, 39), "pf2b": (26, 37)}
ANR = {"pf2a": (40, 64), "pf2b": (38, 57)}
pages = {}
for d in FRONT:
    raw = open(f"sources/cache/fasc{d[2:]}.txt", errors="replace").read().split("\f")
    pages[d] = {i + 1 - FRONT[d]: raw[i] for i in range(len(raw))}
def first(d, lo, hi, pat):
    for f in range(lo, hi + 1):
        if re.search(pat, pages[d].get(f, ""), re.M):
            return f
rows = list(csv.DictReader(open("research/inventory/v4f2-printed-units/data/item-alignment.tsv"), delimiter="\t"))
random.seed(20261207)
sample = random.sample(rows, 20)
agree = 0
for r in sample:
    d, k = r["draft"], r["kind"]
    if k == "exercise":
        n = r["v4f2_item"].split("-")[-1]
        f = first(d, *EXR[d], rf"^\s*(?:[xI] )?{n}\.\s+\[")
        reg = "text"
    elif k == "answer":
        n = int(r["v4f2_item"].split("-")[-1])
        f = None
        for g in range(ANR[d][0], ANR[d][1] + 1):
            if re.search(rf"^\s*{n}\. ", pages[d].get(g, ""), re.M):
                f = g; break
        reg = "answers"
    else:
        lab = r["draft_item"]
        if k in ("algorithm", "theorem"):
            lab = lab.split(":")[-1].split("-")[1]
            lab = {"algorithm": "Algorithm ", "theorem": "Theorem "}[k] + lab
        elif k in ("table", "figure"):
            lab = ("Table " if k == "table" else "Fig. ") + lab.split("-")[-1]
        lab = re.escape(lab.lstrip("*").replace("’", "'")).replace("'", "['’]")
        f = first(d, 1, 260, lab)
        reg = r["region"]
    pr = None if f is None else str(f + OFF[(d, reg)])
    ok = pr is not None and r["printed_page"].split("-")[0] == pr
    agree += ok
    print("\t".join([r["v4f2_item"] or r["draft_item"], k, r["printed_page"], str(pr), "agree" if ok else "DISAGREE"]))
print(f"{agree}/20 agree")
