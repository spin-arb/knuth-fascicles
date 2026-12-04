#!/usr/bin/env python3
"""Re-read recorded locators in the independent `pdftotext -layout` text (frozen rule: >= 20
seeded assertions). Population: exercise heads (page and rating), answer start pages, named
items (algorithm head or first step on the recorded page; Theorem S), and every equation cited
by a concept content statement (the equation number printed on its indexed page).

Usage: accuracy_check.py LAYOUT.txt REPO_ROOT SEED [K]   (K omitted: whole population)
"""
import random
import re
import sys
import tomllib


def main():
    layout, root, seed = sys.argv[1], sys.argv[2], int(sys.argv[3])
    k = int(sys.argv[4]) if len(sys.argv) > 4 else None
    pages = open(layout, encoding="utf-8").read().split("\f")
    page = lambda p: pages[p + 6 - 1]  # noqa: E731
    unit = tomllib.load(open(root + "/inventory/units/pf4a/7.2.1.6.toml", "rb"))
    rows = [ln.split("\t") for ln in open(root + "/inventory/units/pf4a/7.2.1.6.exercises.tsv").read().splitlines()[1:]]
    pop = []
    for r in rows:
        n, pg, rating, ans = r[1], int(r[2]), r[3], r[6]
        rt = rating[:-2] + r"\s*" + rating[-2:]
        pop.append(("exercise %s p.%d [%s]" % (n, pg, rating), lambda n=n, pg=pg, rt=rt: re.search(r"(^|\s)%s\.\s+\[\s*%s\s*\]" % (n, rt), page(pg), re.M)))
        if ans != "none printed":
            pop.append(("answer %s p.%s" % (n, ans), lambda n=n, a=int(ans): re.search(r"^\s*%s\.(\s|$)" % n, page(a), re.M)))
    for a in unit["algorithms"]:
        L = a["id"][-1]
        first = int(a["page"].split("-")[0])
        pop.append(("algorithm %s p.%d" % (L, first), lambda L=L, p=first: re.search(r"Algorithm %s \(|^\s*%s1\.\s*\[" % (L, L), page(p), re.M)))
    pop.append(("Theorem S p.30", lambda: re.search(r"Theorem S\.", page(30))))
    import glob
    seen = set()
    for fn in sorted(glob.glob(root + "/inventory/concepts/*.toml")):
        rec = tomllib.load(open(fn, "rb"))
        if rec.get("defined_in") != ["pf4a:7.2.1.6"]:
            continue
        for it in rec.get("content", []):
            for m in re.finditer(r"eqs?\. \((\d+)\)(?:-\((\d+)\))?", it["evidence"]):
                for e in range(int(m[1]), int(m[2] or m[1]) + 1):
                    if e in seen:
                        continue
                    seen.add(e)
                    pass
    import json
    eqp = json.load(open(root + "/research/inventory/pf4a-trees/data/structure.json"))["equations"]
    for e in sorted(seen):
        p = eqp[str(e)]
        pop.append(("eq. (%d) p.%d" % (e, p), lambda e=e, p=p: re.search(r"\(\s*%d\s*\)\s*$" % e, page(p), re.M)))
    sample = pop if k is None else random.Random(seed).sample(pop, k)
    bad = [name for name, test in sample if not test()]
    print("population %d, checked %d, agree %d" % (len(pop), len(sample), len(sample) - len(bad)))
    for b in bad:
        print("DISAGREE", b)


if __name__ == "__main__":
    main()
