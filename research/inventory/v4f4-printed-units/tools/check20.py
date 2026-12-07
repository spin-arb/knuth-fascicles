#!/usr/bin/env python3
"""Recompute 20 seeded item-alignment rows directly from the rendered drafts (not the sidecars).

Exercises: the folio whose text has a line beginning 'n. [' inside the draft's exercise pages.
Answers: the first folio in the answer pages with a line beginning 'n. ' after answer n-1's folio.
Answer algorithms (untitled): the first answer folio with a line opening with step 1's label.
Subsections: the first folio whose letters (ligatures and diacritics folded) contain the heading's.
Algorithms/theorems: the first folio containing the heading or label text;
tables and figures: the first folio with the caption line ('Table n' alone, 'Fig. n.' opening it).
Arguments: SEED (default 20261207) or --all (every row).
printed = recomputed folio + zone offset; agreement with item-alignment.tsv's printed_page.
"""
import csv, random, re, sys, unicodedata


def letters(t):
    """letters and digits only, ligatures and diacritics folded (the pdf text layer renders the n-dot of
    Narayana as 'n.' and fi as a ligature)"""
    return re.sub(r"[^A-Za-z0-9]", "", unicodedata.normalize("NFKD", t))
FRONT = {"pf4a": 6, "pf4b": 5}
OFF = {("pf4a", "text"): 2, ("pf4a", "answers"): 30, ("pf4b", "text"): 48,
       ("pf4b", "answers"): 78}
EXR = {"pf4a": (31, 45), "pf4b": (25, 27)}
ANR = {"pf4a": (46, 75), "pf4b": (28, 33)}
pages = {}
for d in FRONT:
    raw = open(f"sources/cache/fasc{d[2:]}.txt", errors="replace").read().split("\f")
    pages[d] = {i + 1 - FRONT[d]: raw[i] for i in range(len(raw))}
def first(d, lo, hi, pat):
    for f in range(lo, hi + 1):
        if re.search(pat, pages[d].get(f, ""), re.M):
            return f
rows = list(csv.DictReader(open("research/inventory/v4f4-printed-units/data/item-alignment.tsv"), delimiter="\t"))
random.seed(int(sys.argv[1]) if len(sys.argv) > 1 and sys.argv[1].isdigit() else 20261207)
sample = rows if "--all" in sys.argv else random.sample(rows, 20)
agree = 0
for r in sample:
    d, k = r["draft"], r["kind"]
    if k == "exercise":
        n = r["v4f4_item"].split("-")[-1]
        f = first(d, *EXR[d], rf"^\s*(?:[xI] )?{n}\.\s+\[")
        reg = "text"
    elif k == "answer":
        n = int(r["v4f4_item"].split("-")[-1])
        f = None
        for g in range(ANR[d][0], ANR[d][1] + 1):
            if re.search(rf"^\s*{n}\.(\s|[A-Z])", pages[d].get(g, ""), re.M):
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
        if k == "table":  # the caption line itself, not a text reference ('Table 3 shows ...')
            lab = r"^\s*" + lab + r"\s*$"
        if k == "figure":  # the caption 'Fig. n.' opening a line, not a reference '(See Fig. n.)'
            lab = r"^\s*" + lab + r"\."
        if k == "subsection" and lab == "Exercises":  # set as a caps heading
            lab = r"^\s*EXERCISES\s*$"
        lo = 0
        if k == "algorithm" and r["region"] == "answers":  # untitled: its first step label 'G1. ['
            lab = r"^\s*(\d+\.\s*)?" + r["draft_item"].split("-")[-1] + r"1\.\s*\["
            lo = ANR[d][0]
        if k == "subsection" and lab != r"^\s*EXERCISES\s*$":  # run-in head: letters only
            key = letters(r["draft_item"])
            f = next((g for g in range(0, 261) if key in letters(pages[d].get(g, ""))), None)
        else:
            f = first(d, lo, 260, lab)
        reg = r["region"]
    pr = None if f is None else str(f + OFF[(d, reg)])
    ok = pr is not None and r["printed_page"].split("-")[0] == pr
    agree += ok
    print("\t".join([r["v4f4_item"] or r["draft_item"], k, r["printed_page"], str(pr), "agree" if ok else "DISAGREE"]))
print(f"{agree}/{len(sample)} agree")
