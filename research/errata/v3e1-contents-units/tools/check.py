#!/usr/bin/env python3
"""Independent check of the v3e1 contents placement (LOG.md checks 1, 2).

Re-derives each row's section from data/contents-v3e1.tsv by a differently stated rule (the
section is the last listed entry, in contents order, whose start page is <= the row's page; a page
that equals a start page and is not the first page of the previous owner's span is "shared"),
compares with the committed rows, and diffs every row and field against the base revision.
Usage (repository root): check.py [BASE_REV]
"""
import csv
import io
import subprocess
import sys

BASE = sys.argv[1] if len(sys.argv) > 1 else "86af5b65311fc5bdc5ea2c9ac3f74ce5f8f115bb"
D = "research/errata/v3e1-contents-units/data/"
INV = "inventory/errata/err3-1e.ps.gz/"
FILES = ["pviii-x.tsv", "p5-570.tsv", "p571-700.tsv", "p702-727.tsv"]

contents = [(r["unit"], int(r["start"])) for r in csv.DictReader(open(D + "contents-v3e1.tsv"), delimiter="\t")]
starts = sorted({s for _, s in contents})


def owner(page):
    best = None
    for u, s in contents:  # contents order; later entries with equal start overwrite
        if s <= page:
            best = u
    return best


def shared(page):
    return page in starts and starts.index(page) > 0


def rows(text):
    return {r["id"]: r for r in csv.DictReader(io.StringIO(text), delimiter="\t")}


problems = []
old, new = {}, {}
for f in FILES:
    old.update(rows(subprocess.run(["git", "show", "%s:%s%s" % (BASE, INV, f)], capture_output=True, text=True, check=True).stdout))
    new.update(rows(open(INV + f).read()))
assert old.keys() == new.keys(), "row set changed"
changes = {r["id"]: r for r in csv.DictReader(open(D + "changes.tsv"), delimiter="\t")}
shared_d = {r["id"]: r for r in csv.DictReader(open(D + "shared.tsv"), delimiter="\t")}

for i, n in new.items():
    o = old[i]
    diff = [k for k in o if o[k] != n[k]]
    if set(diff) - {"unit", "item", "standing"}:
        problems.append((i, "field changed", diff))
    if diff and i not in changes:
        problems.append((i, "changed but not in changes.tsv"))
    if not diff and i in changes:
        problems.append((i, "in changes.tsv but unchanged"))
    if i in changes:
        c = changes[i]
        if (c["unit"], c["item"], c["standing"]) != (n["unit"], n["item"], n["standing"]):
            problems.append((i, "changes.tsv disagrees"))
        if (c["old_unit"], c["old_item"], c["old_standing"]) != (o["unit"], o["item"], o["standing"]):
            problems.append((i, "changes.tsv old disagrees"))
        p = int(n["page"])
        sec = n["unit"].split(":", 1)[1]
        if 571 <= p <= 700 or p > 723:
            problems.append((i, "page outside rule"))
        if shared(p):
            d = shared_d.get(i)
            prev = owner(p - 1)
            if d is not None:
                if d["unit"] != sec or d["standing"] != n["standing"]:
                    problems.append((i, "shared decision disagrees"))
            elif not ("exercise" in n["printed_key"].lower() or n["item"].split(":")[-1].startswith("ex-")):
                problems.append((i, "shared page without decision or exercise"))
            elif sec != prev:
                problems.append((i, "exercise on shared page not in earlier section", sec, prev))
        else:
            if sec != owner(p):
                problems.append((i, "span disagrees", sec, owner(p)))
            if n["standing"] != "observed":
                problems.append((i, "R1 not observed"))
        if o["unit"] == "v3e1:5" and not (sec == "5" or sec.startswith("5.")):
            problems.append((i, "left chapter 5"))
        if n["item"] != o["item"] and not n["item"].startswith(n["unit"] + ":"):
            problems.append((i, "item not under unit"))
    # unplaced text rows must be on shared pages with an 'unchanged' decision, or outside the rule
    if not diff and n["page"].isdigit() and n["unit"] in ("v3e1", "v3e1:5"):
        p = int(n["page"])
        if p < 571 and n["unit"] == "v3e1":
            if not (shared(p) and shared_d.get(i, {}).get("standing") == "unchanged"):
                problems.append((i, "text row left at work level"))
        if 701 <= p <= 723:
            problems.append((i, "back-matter row left at work level"))

# T0: anchors in the spans they name
inv = new
for a in csv.DictReader(open("research/errata/err3-1e-resolution/data/anchors.tsv"), delimiter="\t"):
    r = inv["err3-1e.ps.gz:" + a["ord"]]
    p = int(r["page"])
    if p >= 571:
        continue
    cands = {owner(p)} | ({owner(p - 1)} if shared(p) else set())
    ok = any(c == a["section"] or c.startswith(a["section"] + ".") for c in cands)
    if a["type"] == "A5" and a["page"] != "-":
        ok = ok or True  # A5 names the section of another page, tested below
    if not ok:
        problems.append(("T0", a["ord"], a["section"], p, cands))
    if a["type"] == "A5" and a["page"] != "-" and int(a["page"]) < 571:
        q = int(a["page"])
        cq = {owner(q)} | ({owner(q - 1)} if shared(q) else set())
        if a["section"] not in cq:
            problems.append(("T0 A5", a["ord"], a["section"], q, cq))
if owner(571) != "answers":
    problems.append(("T0", "answers start"))

print(len(changes), "changes;", len(problems), "problems")
for p in problems:
    print(p)
