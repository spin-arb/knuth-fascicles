#!/usr/bin/env python3
"""Align the err4f4 rows located in v4f4:7.2.1.7 with the pf4b draft.

Zones (printed Fascicle 4 page -> draft page): text and exercises 50-75 = pf4b + 48; answers
106-111 = pf4b + 78 (both inferred from the item-bearing rows, then tested on every row). A row
naming an item (eq, fig, ex, ans) is `exact` when the draft prints that item on printed - offset,
`off-by-k` otherwise. A row naming only a page and line is checked by a short reading the erratum
replaces (BEFORE, which should appear on the mapped draft page) and, where the erratum supplies
new words, a reading it introduces (AFTER, which should appear nowhere in the draft). Keywords are
single words or short phrases chosen from the row's own summary, not transcriptions.

Usage: align_err4f4.py RAW.txt REPO_ROOT > data/errata-align-4f4.tsv
"""
import csv
import glob
import json
import re
import sys

ZONES = [(50, 75, 48, "7.2.1.7-text-and-exercises"), (106, 111, 78, "7.2.1.7-answers")]
CHECKS = {  # row -> (BEFORE regex on the mapped page or None, AFTER regex absent from the draft or None)
    "err4f4.textxt:28": (r"code-\s*names", None),
    "err4f4.textxt:30": (r"Bh\W?\s*askara", None),  # the macron is a control byte in the text layer
    "err4f4.textxt:33": (r"radix-2\s+arithmetic", r"radix-2\s+numbers"),
    "err4f4.textxt:34": (r"Bishop\s+Wibold", r"We\s+saw\s+above"),
    "err4f4.textxt:35": (r"dice", r"Harriot"),
    "err4f4.textxt:36": (r"J\.\s*C\.\s*Burkhardt", r"Burckhardt"),
    "err4f4.textxt:37": (r"Archiv", None),
    "err4f4.textxt:38": (r"Erd", r"Erdos"),
    "err4f4.textxt:40": (r"algorithm\s+of\s+exercise\s+15", None),
    "err4f4.textxt:68": (r"1975", r"1963"),
    "err4f4.textxt:72": (None, r"and\s+add\s+2"),
    "err4f4.textxt:73": (r"exercise\s+20\(c\)", None),
    "err4f4.textxt:75": (None, r"Harpo|Marceau"),
}


def main():
    pages = open(sys.argv[1], encoding="utf-8").read().split("\f")
    root = sys.argv[2]
    draft = lambda p: pages[p + 5 - 1].replace("\n", " ")  # noqa: E731
    alltext = " ".join(pages).replace("\n", " ")
    st = json.load(open(root + "/research/inventory/pf4b-history/data/structure.json"))
    item_page = {"ex": {str(e["n"]): e["page"] for e in st["exercises"]}, "ans": st["answers"],
                 "eq": st["equations"], "fig": st["figures"]}
    rows = []
    for fn in sorted(glob.glob(root + "/inventory/errata/err4f4.textxt/*.tsv")):
        rows += [r for r in csv.DictReader(open(fn), delimiter="\t") if r["unit"] == "v4f4:7.2.1.7" or r["item"] == "v4f4:p111"]
    rows.sort(key=lambda r: int(r["id"].split(":")[1]))
    print("id\tprinted_key\tprinted_page\tlocator\tnumber\tzone\tdraft\toffset\tdraft_page\tverdict\tbefore_in_draft\tafter_absent_from_draft")
    for r in rows:
        p = int(r["page"])
        lo, hi, off, label = next(z for z in ZONES if z[0] <= p <= z[1])
        m = re.match(r"v4f4:7\.2\.1\.7:(ex|ans|eq|fig)-(\d+)$", r["item"])
        if m:
            loc, num = m[1], m[2]
            d = item_page[loc][num]
            verdict = "exact" if p - off == d else "off-by-%d" % abs(p - off - d)
        else:
            loc, num, d, verdict = "page", r["location"], p - off, "page-only"
        before, after = CHECKS.get(r["id"], (None, None))
        b = "" if before is None else ("yes" if re.search(before, draft(p - off)) else "no")
        a = "" if after is None else ("yes" if not re.search(after, alltext) else "no")
        if verdict == "page-only" and b == "yes":
            verdict = "exact (page reading)"
        print("\t".join([r["id"], r["printed_key"], str(p), loc, num, label, "pf4b", str(off), str(d), verdict, b, a]))


if __name__ == "__main__":
    main()
