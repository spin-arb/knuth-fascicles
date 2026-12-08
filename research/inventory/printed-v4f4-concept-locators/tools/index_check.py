#!/usr/bin/env python3
"""Sample re-check of the page rule against err4f4.textxt's index amendments (printed v4f4 pages).

For each index line of sources/knuth/errata/err4f4.textxt ("Head, ..., p, p--q. % nth"), take the
head word (first alphabetic token of 4+ letters); for each located concept record whose text
contains that word, compare the printed pages predicted from its pf4a/pf4b content pages (observed
zone offsets) with the pages the index line prints. Agreement = at least one predicted page is an
index page. Usage: index_check.py REPO_ROOT LOCATORS_TSV OUT_TSV
"""
import csv, re, sys, tomllib, os

root, loc, out = sys.argv[1:4]
zones = list(csv.DictReader(open(os.path.join(root, "research/inventory/v4f4-printed-units/data/page-zones.tsv")), delimiter="\t"))
def carry(draft, pg):
    for z in zones:
        lo, hi = map(int, z["draft_pages"].split("-"))
        if z["draft"] == draft and lo <= pg <= hi:
            return pg + int(z["offset"])
concepts = sorted({r["concept"] for r in csv.DictReader(open(loc), delimiter="\t")})
recs = {}
for c in concepts:
    p = os.path.join(root, "inventory/concepts", c + ".toml")
    d = tomllib.load(open(p, "rb"))
    pages = set()
    for x in d.get("content", []):
        m = re.match(r"(pf4[ab]):p(\d+)", x.get("at", ""))
        if m:
            q = carry(m.group(1), int(m.group(2)))
            if q: pages.add(q)
    recs[c] = (open(p, encoding="utf-8").read(), pages)
rows = []
for n, line in enumerate(open(os.path.join(root, "sources/knuth/errata/err4f4.textxt"), encoding="latin-1"), 1):
    m = re.match(r"^([A-Z][^,(]*?)[ ,(].*?((?:\d+(?:--\d+)?, )*\d+(?:--\d+)?)\. *%", line)
    if not m: continue
    head = re.findall(r"[A-Za-z]{4,}", m.group(1))
    if not head: continue
    w = head[0]
    idx = set()
    for t in m.group(2).split(", "):
        a, _, b = t.partition("--"); idx |= set(range(int(a), int(b or a) + 1))
    for c, (txt, pages) in recs.items():
        if re.search(rf"\b{w}\b", txt) and pages:
            rows.append((c, f"err4f4.textxt:{n}", w, ",".join(map(str, sorted(idx))), ",".join(map(str, sorted(pages))), "agree" if pages & idx else "disagree"))
with open(out, "w") as f:
    f.write("concept\tindex_row\thead\tindex_pages\tpredicted_pages\tverdict\n")
    for r in rows: f.write("\t".join(r) + "\n")
for r in rows: print(*r, sep="  ")
