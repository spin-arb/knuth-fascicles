#!/usr/bin/env python3
"""Place err3-1e's text-page and back-matter rows by the Volume 3 1st-edition contents.

Rule: LOG.md 11:53Z (contents-span rules R1/R2/R2P of research/errata/err1-2e-answer-pairing,
work v3e1). Inputs: inventory/errata/err3-1e.ps.gz/ at the base revision,
data/contents-v3e1.tsv, data/shared.tsv (R2P decisions), err3-1e-resolution's annotations
(items). Writes data/changes.tsv; with --apply rewrites the inventory rows (unit, item, standing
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
INV = "inventory/errata/err3-1e.ps.gz/"
ANN = "research/errata/err3-1e-resolution/data/annotations.psv"
WORK = "v3e1"
ANSWERS = 571
APP_A = 701
LAST_PAGE = 723  # extent "XI, 723 S." in the HeBIS record of the scanned copy; later: endpapers
EXERCISE = re.compile(r"\b(exercises?|answers?)\b", re.I)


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
            out["err3-1e.ps.gz:" + o] = spec
    return out


def shared_decisions():
    p = os.path.join(BASE, "data", "shared.tsv")
    if not os.path.exists(p):
        return {}
    with open(p) as f:
        return {r["id"]: r for r in csv.DictReader(f, delimiter="\t")}


def item_for(r, sec, spec):
    if spec in ("p", "@p") or spec.startswith("fig-p"):
        return r["item"]
    return "%s:%s:%s" % (WORK, sec, spec)


def decide(r, ann, shared, pending):
    """Return (unit, item, standing, rule) or None for unchanged."""
    page = r["page"]
    if not page.isdigit():
        return None
    p = int(page)
    if r["unit"] not in (WORK, WORK + ":5"):
        return None
    cand, is_shared = candidates(p)
    spec = ann[r["id"]]
    if p < ANSWERS:
        if r["unit"] == WORK + ":5":
            assert all(c == "5" or c.startswith("5.") for c in cand), ("outside chapter 5", r["id"], cand)
        if not is_shared:
            sec = cand[0]
            return ("%s:%s" % (WORK, sec), item_for(r, sec, spec), "observed", "R1")
        names_ex = spec.startswith("ex-") or EXERCISE.search(r["printed_key"])
        if names_ex:
            sec = cand[0]
            return ("%s:%s" % (WORK, sec), item_for(r, sec, spec), "observed", "R2 exercise")
        d = shared.get(r["id"])
        if d is None:
            pending.append((r["id"], p, "|".join(cand), r["printed_key"], r["summary"]))
            return None
        assert d["candidates"].split("|") == cand, (r["id"], cand)
        if d["standing"] == "unchanged":
            return None
        assert d["unit"] in cand
        std = d["standing"]
        it = item_for(r, d["unit"], spec) if std == "observed" else r["item"]
        return ("%s:%s" % (WORK, d["unit"]), it, std, "R2 named" if std == "observed" else "R2P")
    if APP_A <= p <= LAST_PAGE:
        sec = cand[0]
        rule = "R3 back matter"
        if is_shared:
            d = shared.get(r["id"])
            if d is None:
                pending.append((r["id"], p, "|".join(cand), r["printed_key"], r["summary"]))
                return None
            assert d["candidates"].split("|") == cand and d["standing"] == "observed", r["id"]
            sec, rule = d["unit"], "R3 back matter, R2 named"
        assert sec in ("app-a", "app-b", "index"), (r["id"], cand)
        if r["unit"] == WORK + ":" + sec:
            return None
        return ("%s:%s" % (WORK, sec), r["item"], "observed", rule)
    return None


def main():
    ann = annotations()
    shared = shared_decisions()
    changes, pending = [], []
    for fn in ("p5-570.tsv", "p702-727.tsv"):
        head, rows = read_rows(INV + fn)
        for r in rows:
            d = decide(r, ann, shared, pending)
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
    with open(os.path.join(BASE, "data", "changes.tsv"), "w") as f:
        f.write("id\tpage\told_unit\told_item\told_standing\tunit\titem\tstanding\trule\n")
        for c in changes:
            f.write("\t".join(c) + "\n")
    if pending:
        print("shared-page rows needing a decision:", len(pending))
        for x in pending:
            print("\t".join(map(str, x)))
    tally = {}
    for c in changes:
        tally[(c[8], c[7])] = tally.get((c[8], c[7]), 0) + 1
    print(len(changes), "changes", sorted(tally.items()))


if __name__ == "__main__":
    main()
