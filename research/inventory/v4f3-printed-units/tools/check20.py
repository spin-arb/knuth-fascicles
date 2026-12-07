#!/usr/bin/env python3
"""Recompute 20 seeded item-alignment rows directly from the rendered drafts (not the sidecars).
Adapted from research/inventory/v4f2-printed-units/tools/check20.py.

Exercises: the folio whose text has a line beginning 'n. [' inside the section's exercise pages.
Answers: the first folio in the section's answer pages with a line beginning 'n. '.
Subsections/algorithms/theorems/tables/figures: the first folio in the section containing the label.
printed = recomputed folio + the zone offset for that folio; agreement with item-alignment.tsv.
"""
import csv, random, re, sys
sys.path.insert(0, "research/inventory/v4f3-printed-units/tools")
import align  # noqa: E402  (zone tables only)

FRONT = align.FRONT
EXR = {"7.2.1.3": (25, 35), "7.2.1.4": (17, 25), "7.2.1.5": (41, 50)}
ANR = {"7.2.1.3": (36, 58), "7.2.1.4": (51, 65), "7.2.1.5": (65, 84)}
TXR = {"7.2.1.3": (1, 35), "7.2.1.4": (0, 25), "7.2.1.5": (25, 50)}
pages = {}
for d in FRONT:
    raw = open(f"sources/cache/fasc{d[2:]}.txt", errors="replace").read().split("\f")
    pages[d] = {i + 1 - FRONT[d]: raw[i] for i in range(len(raw))}


def offset(sec, region, folio):
    name = f"{sec}:{region}"
    for q0, q1, off in align.ZONE_SPLITS.get(name, []):
        if q0 <= folio <= q1:
            return off
    return align.OFFSETS[(align.SECTIONS[sec], region)]


def first(d, lo, hi, pat):
    for f in range(lo, hi + 1):
        if re.search(pat, pages[d].get(f, ""), re.M):
            return f


rows = list(csv.DictReader(open("research/inventory/v4f3-printed-units/data/item-alignment.tsv"), delimiter="\t"))
random.seed(20261207)
sample = random.sample(rows, 20)
agree = 0
for r in sample:
    d, k, sec = r["draft"], r["kind"], r["section"]
    if k == "exercise":
        n = r["v4f3_item"].split("-")[-1]
        f = first(d, *EXR[sec], rf"^\s*(?:[xI] ?)?{n}\.(\s+\[|\s*$)")  # rating may render off the line
        reg = "text"
    elif k == "answer":
        n = r["v4f3_item"].split("-")[-1]
        f = first(d, *ANR[sec], rf"^\s*{n}\. ")
        reg = "answers"
    else:
        lab = r["draft_item"]
        if k in ("algorithm", "theorem"):
            t = lab.split(":")[-1]
            lab = {"alg": "Algorithm ", "thm": "Theorem ", "lem": "Lemma ", "cor": "Corollary "}.get(t.split("-")[0], "") + t.split("-")[1]
        elif k in ("table", "figure"):
            lab = ("Table " if k == "table" else "Fig. ") + lab.split("-")[-1]
            if k == "table":  # the table's own heading line, not a reference in the text
                lab = "^\\s*" + lab + "\\s*$"
        lab = lab.replace(" (starred)", "")
        if not lab.startswith("^"):
            lab = re.escape(lab.lstrip("*").replace("’", "'")).replace("'", "['’]").replace(r"\ ", r"\s+")
        f = first(d, *TXR[sec], lab)
        reg = r["region"]
    pr = None if f is None else str(f + offset(sec, reg, f))
    ok = pr is not None and r["printed_page"].split("-")[0] == pr
    agree += ok
    print("\t".join([r["v4f3_item"] or r["draft_item"], k, r["printed_page"], str(pr), "agree" if ok else "DISAGREE"]))
print(f"{agree}/20 agree")
