#!/usr/bin/env python3
"""Part (a): place err1-2e's text-page and back-matter rows by the Volume 1 2nd-edition contents.

Rule: LOG.md 10:35Z (contents-span rules R1/R2 of research/errata/v1-v3-contents-units) with the
10:55Z amendments (R2P, items). Inputs: inventory/errata/err1-2e.ps.gz/ at the base revision,
data/contents-v1e2.tsv, data/shared.tsv (R2P decisions), err1-2e-resolution's annotations (items).
Writes data/changes-text.tsv; with --apply also rewrites the inventory rows (unit, item, standing
only). Usage (repository root): place_text.py [--apply]
"""
import csv
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from spans import candidates  # noqa: E402

BASE = os.path.join(HERE, "..")
INV = "inventory/errata/err1-2e.ps.gz/"
ANN = "research/errata/err1-2e-resolution/data/annotations.psv"
WORK = "v1e2"
LAST_PAGE = 634  # extent "XXI, 634 S." in all four HeBIS records; later pages are endpapers
EXERCISE = re.compile(r"\bexercises?\b", re.I)


def read_rows(path):
    with open(path) as f:
        lines = f.read().split("\n")
    head = lines[0].split("\t")
    rows = [dict(zip(head, l.split("\t"))) for l in lines[1:] if l]
    return head, rows


def write_rows(path, head, rows):
    with open(path, "w") as f:
        f.write("\t".join(head) + "\n")
        for r in rows:
            f.write("\t".join(r[h] for h in head) + "\n")


def annotations():
    out = {}
    with open(ANN) as f:
        for line in f:
            o, spec = line.split("|")[:2]
            out["err1-2e.ps.gz:" + o] = spec
    return out


def shared_decisions():
    with open(os.path.join(BASE, "data", "shared.tsv")) as f:
        return {r["id"]: r for r in csv.DictReader(f, delimiter="\t")}


def decide(r, ann, shared):
    """Return (unit, item, standing, rule) or None for unchanged."""
    page = r["page"]
    if not page.isdigit():
        return None
    p = int(page)
    if r["unit"] not in (WORK, WORK + ":2.3"):
        return None
    cand, is_shared = candidates(p)
    spec = ann[r["id"]]
    if p <= 463:
        if not is_shared:
            sec = cand[0]
            item = r["item"] if spec in ("p", "@p") else "%s:%s:%s" % (WORK, sec, spec)
            return ("%s:%s" % (WORK, sec), item, "observed", "R1")
        names_ex = spec.startswith("ex-") or EXERCISE.search(r["printed_key"]) or EXERCISE.search(
            r["summary"].split(":")[0])
        if names_ex:
            sec = cand[0]
            item = "%s:%s:%s" % (WORK, sec, spec) if spec.startswith("ex-") else r["item"]
            return ("%s:%s" % (WORK, sec), item, "observed", "R2 exercise")
        d = shared.get(r["id"])
        assert d is not None, ("shared page row without a decision", r["id"])
        assert d["candidates"].split("|") == cand, (r["id"], cand)
        if d["standing"] == "unchanged":
            return None
        assert d["unit"] in cand
        return ("%s:%s" % (WORK, d["unit"]), r["item"], "provisional", "R2P")
    if 607 <= p <= LAST_PAGE:
        sec = {"appendix-a": "app-a", "appendix-b": "app-b", "index": "index"}[cand[0]]
        return ("%s:%s" % (WORK, sec), r["item"], "observed", "R3 back matter")
    return None


def main():
    ann = annotations()
    shared = shared_decisions()
    changes = []
    for fn in ("p1-463.tsv", "p608-637.tsv"):
        head, rows = read_rows(INV + fn)
        for r in rows:
            d = decide(r, ann, shared)
            if d is None:
                continue
            unit, item, standing, rule = d
            if (unit, item, standing) == (r["unit"], r["item"], r["standing"]):
                continue
            changes.append([r["id"], r["page"], r["unit"], r["item"], r["standing"],
                            unit, item, standing, rule])
            r["unit"], r["item"], r["standing"] = unit, item, standing
        if "--apply" in sys.argv:
            write_rows(INV + fn, head, rows)
    with open(os.path.join(BASE, "data", "changes-text.tsv"), "w") as f:
        f.write("id\tpage\told_unit\told_item\told_standing\tunit\titem\tstanding\trule\n")
        for c in changes:
            f.write("\t".join(c) + "\n")
    tally = {}
    for c in changes:
        tally[(c[8], c[7])] = tally.get((c[8], c[7]), 0) + 1
    print(len(changes), "changes", sorted(tally.items()))


if __name__ == "__main__":
    main()
