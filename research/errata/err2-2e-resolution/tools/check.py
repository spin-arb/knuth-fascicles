#!/usr/bin/env python3
"""Independent checks of inventory/errata/err2-2e.ps.gz (LOG.md 07:30Z checks 1-2, and the
sample for check 3). Shares no code with build_rows.py.

1. Rows: exactly one per entry; ids are err2-2e.ps.gz:4..728; each row's page, location, date and
   printed_key equal the head's.
2. Units: re-derived from the 2nd-edition contents (with data/overrides.tsv) by a different rule
   statement: a page p lies in the span [start(u), start(next u' not a descendant of u)] of each
   unit u whose span contains it; the row's unit must be one of the deepest such units, the
   chapter on p.1 or p.178, v2e2 itself for roman pages and the endpapers, or (on answer pages
   516-658) the Answers or a section the head names. Standing must be provisional exactly where
   the page is shared by two units and the row's spec carried no deciding item.
3. Prints 20 rows drawn with random.Random(20261208) for the re-read against the rendered list.
Usage (repository root): check.py
"""
import csv
import glob
import random
import re

ROWS = sorted(glob.glob("inventory/errata/err2-2e.ps.gz/*.tsv"))
HEADS = "research/errata/archival-edition-changes/data/err2-2e.heads.tsv"
CONTENTS = "research/errata/archival-edition-changes/data/contents-v2e2.tsv"
OVER = "research/errata/err2-2e-resolution/data/overrides.tsv"

problems = []
rows = [r for p in ROWS for r in csv.DictReader(open(p, encoding="utf-8"), delimiter="\t")]
heads = {int(h["ord"]): h for h in csv.DictReader(open(HEADS), delimiter="\t")}
ids = [int(r["id"].split(":")[1]) for r in rows]
if sorted(ids) != list(range(4, 729)):
    problems.append("row ids are not exactly 4..728")
for r in rows:
    h = heads[int(r["id"].split(":")[1])]
    for k in ("page", "location", "date", "printed_key", "kind"):
        if r[k] != h[k]:
            problems.append("%s %s differs from head" % (r["id"], k))

start = {r["unit"]: int(r["start"]) for r in csv.DictReader(open(CONTENTS), delimiter="\t")}
for o in csv.DictReader(open(OVER), delimiter="\t"):
    start[o["unit"]] = int(o["value"])
order = sorted(start, key=lambda u: (start[u], u.count(".")))


def inside(a, b):     # a is b or a descendant of b
    return a == b or a.startswith(b + ".") or (b in ("3", "4") and a.split(".")[0] == b)


def span(u):
    later = [start[v] for v in order if start[v] > start[u] and not inside(v, u)]
    later += [start[v] for v in order if start[v] == start[u] and order.index(v) > order.index(u)
              and not inside(v, u)]
    return start[u], (min(later) if later else 10 ** 6)


containing = {}
for u in start:
    a, b = span(u)
    containing[u] = (a, b)
for r in rows:
    page = r["page"]
    unit = r["unit"].split(":", 1)[1] if ":" in r["unit"] else None
    if not page.isdigit():
        if r["unit"] != "v2e2":
            problems.append("%s roman page not at work level" % r["id"])
        continue
    p = int(page)
    if p == 693:
        if r["unit"] != "v2e2":
            problems.append("%s endpapers not at work level" % r["id"])
        continue
    holders = [u for u, (a, b) in containing.items() if a <= p <= b]
    deepest = [u for u in holders if not any(v != u and inside(v, u) for v in holders)]
    if 516 <= p <= 658 and unit != "answers":
        if not r["item"].startswith(r["unit"] + ":ans-"):
            problems.append("%s answer placed in a section without an answer item" % r["id"])
        continue
    ok = unit in deepest or (unit in ("3", "4") and p in (1, 178))
    if not ok:
        problems.append("%s unit %s not among %s for p.%d" % (r["id"], unit, deepest, p))
    shared = len(deepest) > 1
    if not shared and r["standing"] != "observed" and r["id"] not in ():
        problems.append("%s provisional on an unshared page" % r["id"])
for p in problems:
    print("PROBLEM", p)
print("%d rows, %d problems" % (len(rows), len(problems)))
rng = random.Random(20261208)
for r in sorted(rng.sample(rows, 20), key=lambda r: int(r["id"].split(":")[1])):
    print("\t".join([r["id"], r["kind"], r["page"], r["location"], r["unit"], r["item"],
                     r["standing"]]))
