#!/usr/bin/env python3
"""Bracket verdicts for the still-provisional all4a-pre answer rows (a logged rule extension).

Volume 4A's Answers give each section's answers as one contiguous run, in section order. So if a
section S has an observed errata row on a page below p and another on a page above p, every
answer line on page p belongs to S. Anchors: observed rows of err4a.textxt and all4a-pre.ps.gz on
answer pages 514-817. Rows on a page that is itself an anchor page of another section, or without
anchors of one section on both sides, are left alone.

Usage: bracket.py OUT_TSV   (run from the repository root after apply.py)
"""
import csv, glob, sys

def rows(src):
    for p in sorted(glob.glob(f"inventory/errata/{src}/*.tsv")):
        with open(p) as f:
            yield from csv.DictReader(f, delimiter="\t", quoting=csv.QUOTE_NONE)

anchors = {}  # unit -> list of (page, id)
for src in ("err4a.textxt", "all4a-pre.ps.gz"):
    for r in rows(src):
        if r["standing"] == "observed" and r["page"].isdigit() and 514 <= int(r["page"]) <= 817:
            anchors.setdefault(r["unit"], []).append((int(r["page"]), r["id"]))
out = []
for r in rows("all4a-pre.ps.gz"):
    if r["standing"] != "provisional" or not r["page"].isdigit():
        continue
    p = int(r["page"])
    if not 514 <= p <= 817:
        continue
    for u, a in anchors.items():
        lo = [x for x in a if x[0] < p]
        hi = [x for x in a if x[0] > p]
        if lo and hi:
            lo_a, hi_a = max(lo), min(hi)
            same_page_other = any(pg == p for v, b in anchors.items() if v != u for pg, _ in b)
            if same_page_other:
                continue
            changed = "standing" if u == r["unit"] else f"unit={u}"
            out.append((r["id"], "bracket", "", "", f"{u} has observed rows on p.{lo_a[0]} ({lo_a[1]}) and p.{hi_a[0]} ({hi_a[1]})", "observed", changed))
with open(sys.argv[1], "w") as f:
    f.write("id\trule\tdraft\tdraft_pdf_page\tread\tstanding\tchanged\n")
    for o in out:
        f.write("\t".join(o) + "\n")
print("bracketed", len(out), "unit changes", sum(o[6] != "standing" for o in out))
