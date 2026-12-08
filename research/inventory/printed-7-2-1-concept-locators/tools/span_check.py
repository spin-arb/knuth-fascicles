#!/usr/bin/env python3
"""Check (c): each section locator added by the page rule from a text page lies inside the printed
section's span as the publisher's contents give it: from the section's contents start page (the
`pages` start of inventory/units/v4a/SECTION.toml, keyed to the publisher's contents) to the next
section's contents start page (inclusive: sections share a page). Usage: span_check.py REPO_ROOT LOCATORS_TSV OUT_TSV"""
import csv, os, re, sys, tomllib
root, loc, out = sys.argv[1:4]
start = {}
for s in ("7.2.1.1", "7.2.1.2", "7.2.1.3", "7.2.1.4", "7.2.1.5", "7.2.1.6"):
    u = tomllib.load(open(os.path.join(root, f"inventory/units/v4a/{s}.toml"), "rb"))
    start[s] = int(u["pages"].split("-")[0])
ks = list(start); nxt = {k: start[n] for k, n in zip(ks[:-1], ks[1:])}
rows = []
for r in csv.DictReader(open(loc), delimiter="\t"):
    if r["printed_locator"].count(":") != 1:
        continue
    m = re.search(r"inside observed segment (\S+):(text|answers):\d+ .*printed p\.(\d+)", r["basis"])
    sec, region, pg = m.group(1), m.group(2), int(m.group(3))
    if region != "text":
        rows.append([r["concept"], r["printed_locator"], str(pg), "answers", "", "not checked (contents give no per-section answer pages)"]); continue
    lo, hi = start[sec], nxt[sec]  # a section may end on the page where the next begins
    rows.append([r["concept"], r["printed_locator"], str(pg), "text", f"{lo}-{hi}", "agree" if lo <= pg <= hi else "disagree"])
with open(out, "w") as f:
    f.write("concept\tlocator\tcarried_page\tregion\tcontents_span\tverdict\n")
    for x in rows: f.write("\t".join(x) + "\n")
from collections import Counter
print(Counter(x[5] for x in rows))
