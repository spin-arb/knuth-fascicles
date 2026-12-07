#!/usr/bin/env python3
"""Re-read every recorded locator of pf4b:7.2.1.7 in the independent `pdftotext -layout` text.

Population: exercise heads (page and rating), answer start pages, Algorithm N's first step, run-in
heads, figure captions, Table 1, every equation number, and the page each `uses` link cites in
LOG.md (a keyword on that page). Usage: accuracy_check.py LAYOUT.txt REPO_ROOT [SEED K]
"""
import json
import random
import re
import sys
import tomllib

USES_EVIDENCE = {  # concept -> (page, keyword on that page), the basis recorded in LOG.md
    "de-bruijn-cycle": (3, r"de\s+Bruijn\s+cycle"), "plain-changes": (5, r"plain\s+changes"),
    "combination": (6, r"Lists\s+of\s+combinations"), "multiset-combination": (13, r"multicombinations"),
    "set-partition": (17, r"Set\s+partitions"), "stirling-subset-number": (18, r"Stirling"),
    "integer-partition": (19, r"Integer\s+partitions"), "catalan-number": (23, r"Catalan\s+numbers"),
    "nested-parentheses": (23, r"nested\s+parentheses"), "restricted-growth-string": (32, r"restricted\s+growth"),
}


def exercise_head(text, n, rating, rt, mark):
    """The head `n. [rating]` with the recommended mark; `-layout` sometimes prints the rating next to
    (just above or below) an empty `[ ]`, accepted when the token begins that line."""
    if re.search(r"(^|\s)%s%s\.\s+\[\s*%s\s*\]" % (mark, n, rt), text, re.M):
        return True
    lines = text.splitlines()
    for i, ln in enumerate(lines):
        if re.search(r"(^|\s)%s%s\.\s+\[\s*\]" % (mark, n), ln):
            return any(lines[j].split()[:1] == [rating] for j in range(max(0, i - 2), min(len(lines), i + 3)) if j != i)
    return False


def main():
    layout, root = sys.argv[1], sys.argv[2]
    pages = open(layout, encoding="utf-8").read().split("\f")
    page = lambda p: pages[p + 5 - 1]  # noqa: E731
    unit = tomllib.load(open(root + "/inventory/units/pf4b/7.2.1.7.toml", "rb"))
    st = json.load(open(root + "/research/inventory/pf4b-history/data/structure.json"))
    rows = [ln.split("\t") for ln in open(root + "/inventory/units/pf4b/7.2.1.7.exercises.tsv").read().splitlines()[1:]]
    pop = []
    for r in rows:
        n, pg, rating, rec, ans = r[1], int(r[2]), r[3], r[5], r[6]
        rt = rating[:-2] + r"\s*" + rating[-2:]
        mark = r"x\s+" if rec == "true" else r"(?<!x )"
        pop.append(("exercise %s p.%d [%s] rec=%s" % (n, pg, rating, rec), lambda n=n, pg=pg, rating=rating, rt=rt, mark=mark: exercise_head(page(pg), n, rating, rt, mark)))
        pop.append(("answer %s p.%s" % (n, ans), lambda n=n, a=int(ans): re.search(r"^\s*%s\.(\s|$|[A-Z])" % n, page(a), re.M)))
    for a in unit["algorithms"]:
        L, p = a["id"][-1], int(a["page"])
        pop.append(("algorithm %s p.%d" % (L, p), lambda L=L, p=p: re.search(r"%s1\.\s*\[" % L, page(p))))
    for s in unit["subsections"]:
        words = re.escape(s["title"].split(".")[-1].strip().split()[0].rstrip("'s"))
        p = int(s["page"])
        pop.append(("run-in %r p.%d" % (s["title"], p), lambda w=words, p=p: re.search(r"(^|\n)\s*(7\.2\.1\.7\.\s+)?%s" % w, page(p), re.I)))
    for f in unit["figures"]:
        n, p = f["id"].split("-")[-1], int(f["page"])
        pop.append(("fig %s p.%d" % (n, p), lambda n=n, p=p: re.search(r"Fig\.\s+%s\." % n, page(p))))
    for t in unit["tables"]:
        n, p = t["id"].split("-")[-1], int(t["page"])
        pop.append(("table %s p.%d" % (n, p), lambda n=n, p=p: re.search(r"^\s*Table\s+%s\s*$" % n, page(p), re.M)))
    for e, p in st["equations"].items():
        pop.append(("eq. (%s) p.%d" % (e, p), lambda e=e, p=p: re.search(r"\(\s*%s\s*\)\s*$" % e, page(p), re.M)))
    for c in unit["uses"]:
        p, kw = USES_EVIDENCE[c]
        pop.append(("uses %s p.%d" % (c, p), lambda p=p, kw=kw: re.search(kw, page(p))))
    sample = pop if len(sys.argv) < 5 else random.Random(int(sys.argv[3])).sample(pop, int(sys.argv[4]))
    bad = [name for name, test in sample if not test()]
    print("population %d, checked %d, agree %d" % (len(pop), len(sample), len(sample) - len(bad)))
    for b in bad:
        print("DISAGREE", b)


if __name__ == "__main__":
    main()
