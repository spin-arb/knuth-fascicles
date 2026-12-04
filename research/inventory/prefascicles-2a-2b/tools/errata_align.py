#!/usr/bin/env python3
"""Align a draft's pagination with a printed fascicle through Knuth's errata heads.

For every head of the given errata file that names an exercise, an answer or an algorithm step,
list the draft locations (work, page) where that item's head occurs, and the page offset
printed - draft. A consistent offset over many heads shows the draft and the printing share a
page map (up to that offset); scattered offsets show they do not. Reads only heads (locators),
never errata bodies.

Usage: errata_align.py ERRATA_HEADS_TSV ERRATA_FILE WORK=STRUCTURE.json [WORK=...] > out.tsv
"""
import collections
import json
import re
import sys


def main(heads, efile, *specs):
    S = {}
    for spec in specs:
        w, path = spec.split("=", 1)
        S[w] = json.load(open(path))
    print("id\tprinted_key\tpage\tlocator\tnumber\tcandidates\toffsets")
    offs = collections.Counter()
    for line in open(heads):
        f = line.rstrip("\n").split("\t")
        if f[1] != efile or f[11] == "example" or not f[8].isdigit():
            continue
        key, page = f[3], int(f[8])
        loc = re.sub(r"\{\\it\s*|\\/\}|\$", "", key)
        kind = n = None
        for pat, k in ((r"exercise (\d+)", "exercise"), (r"answer (\d+)", "answer"),
                       (r"step ([A-Z]\d+)", "step")):
            m = re.search(pat, loc)
            if m:
                kind, n = k, m.group(1)
                break
        if not kind:
            continue
        cands = []
        for w, d in S.items():
            if kind == "exercise":
                cands += [(w, e["page"]) for e in d["exercises"] if e["n"] == int(n)]
            elif kind == "answer":
                cands += [(w, a["first_page"][n]) for a in d["answers"].values() if n in a["first_page"]]
            else:
                for a in d["algorithms"]:
                    cands += [(w, s["page"]) for s in a["steps"] if s["step"] == n]
        o = sorted({page - int(p) for w, p in cands if p.isdigit()})
        for x in o:
            offs[x] += 1
        print("\t".join([f[0], key, str(page), kind, n, ";".join("%s:p%s" % c for c in cands), ",".join(map(str, o))]))
    print("offset counts:", dict(offs.most_common(8)), file=sys.stderr)


if __name__ == "__main__":
    main(*sys.argv[1:])
