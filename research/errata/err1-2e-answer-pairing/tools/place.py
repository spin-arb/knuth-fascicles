#!/usr/bin/env python3
"""Part (b): place err1-2e answer rows (pp.465-606) by exercise-answer anchors (LOG.md 10:35Z).

Anchors: data/pairs.tsv (A1) and the answer rows naming their section (A2, listed below).
T1: anchors monotone in contents order as the page increases. Rule S (strict): a row on page p
goes to S, observed, if anchors of S lie on pages a < p < b and no anchor of another section lies
on [a, b]; an anchor row goes to its own section, observed. Rule P: data/provisional.tsv
(read decisions; each checked to lie among the page's candidate sections). Items: `v1e2:<S>:ans-N`
where err1-2e-resolution's annotation names the number, else the page item unchanged.
Writes data/anchors.tsv and data/changes-answers.tsv; --apply rewrites the inventory rows (unit,
item, standing only). --candidates prints unplaced rows with their candidate sections.
Usage (repository root, after place_text.py --apply): place.py [--apply] [--candidates]
"""
import csv
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from spans import order  # noqa: E402

BASE = os.path.join(HERE, "..")
INV = "inventory/errata/err1-2e.ps.gz/p465-606.tsv"
ANN = "research/errata/err1-2e-resolution/data/annotations.psv"
WORK = "v1e2"
A2 = {"err1-2e.ps.gz:282": "1.1", "err1-2e.ps.gz:287": "1.2.2", "err1-2e.ps.gz:357": "1.2.11.1",
      "err1-2e.ps.gz:358": "1.2.11.2", "err1-2e.ps.gz:360": "1.2.11.2"}


def read_rows(path):
    with open(path) as f:
        lines = f.read().split("\n")
    head = lines[0].split("\t")
    return head, [dict(zip(head, l.split("\t"))) for l in lines[1:] if l]


def tsv(path):
    with open(path) as f:
        return list(csv.DictReader(f, delimiter="\t"))


def anchors(rows):
    page = {r["id"]: int(r["page"]) for r in rows}
    out = {}
    for p in tsv(os.path.join(BASE, "data", "pairs.tsv")):
        prev = out.setdefault(p["answer_row"], p["section"])
        assert prev == p["section"], ("anchor with two sections", p["answer_row"])
    for rid, s in A2.items():
        prev = out.setdefault(rid, s)
        assert prev == s, rid
    return sorted(((page[r], s, r) for r, s in out.items()), key=lambda x: (x[0], x[2]))


def t1(anch, rank):
    bad = []
    for i, (p, s, r) in enumerate(anch):
        for q, t, u in anch[i + 1:]:
            if q > p and rank[t] < rank[s]:
                bad.append((r, s, p, u, t, q))
    return bad


def main():
    rank = {u: i for i, u in enumerate(order())}
    head, rows = read_rows(INV)
    anch = anchors(rows)
    bad = t1(anch, rank)
    with open(os.path.join(BASE, "data", "anchors.tsv"), "w") as f:
        f.write("answer_row\tpage\tsection\ttype\n")
        for p, s, r in anch:
            f.write("%s\t%d\t%s\t%s\n" % (r, p, s, "A2" if r in A2 else "A1"))
    print("anchors", len(anch), "sections", len({s for _, s, _ in anch}), "T1 violations", len(bad))
    for b in bad:
        print("  T1", b)
    assert not bad
    by_row = {r: s for _, s, r in anch}
    spec = {}
    with open(ANN) as f:
        for line in f:
            o, sp = line.split("|")[:2]
            spec["err1-2e.ps.gz:" + o] = sp
    prov = {p["id"]: p for p in tsv(os.path.join(BASE, "data", "provisional.tsv"))} \
        if os.path.exists(os.path.join(BASE, "data", "provisional.tsv")) else {}
    changes = []
    unplaced = []
    for r in rows:
        if r["unit"] != WORK + ":answers" and r["id"] not in by_row:
            continue
        p = int(r["page"])
        sec, standing, rule = None, None, None
        if r["id"] in by_row:
            sec, standing, rule = by_row[r["id"]], "observed", "anchor"
        else:
            for s in sorted({s for _, s, _ in anch}):
                a = [q for q, t, _ in anch if t == s and q < p]
                b = [q for q, t, _ in anch if t == s and q > p]
                if not a or not b:
                    continue
                lo, hi = max(a), min(b)
                if all(t == s for q, t, _ in anch if lo <= q <= hi):
                    sec, standing, rule = s, "observed", "S"
            if sec is None:
                before = [rank[t] for q, t, _ in anch if q < p]
                after = [rank[t] for q, t, _ in anch if q > p]
                lo = max(before) if before else 0
                hi = min(after) if after else len(rank) - 1
                cand = [u for u in order() if lo <= rank[u] <= hi and u[0].isdigit()]
                if r["id"] in prov:
                    d = prov[r["id"]]
                    assert d["section"] in cand, (r["id"], d["section"], cand)
                    sec, standing, rule = d["section"], "provisional", "P"
                else:
                    unplaced.append((r, cand))
                    continue
        m = re.match(r"ans-(\d+)$", spec[r["id"]])
        item = "%s:%s:ans-%s" % (WORK, sec, m.group(1)) if m else r["item"]
        new = ("%s:%s" % (WORK, sec), item, standing)
        if new != (r["unit"], r["item"], r["standing"]):
            changes.append([r["id"], r["page"], r["unit"], r["item"], r["standing"]] + list(new) + [rule])
            r["unit"], r["item"], r["standing"] = new
    with open(os.path.join(BASE, "data", "changes-answers.tsv"), "w") as f:
        f.write("id\tpage\told_unit\told_item\told_standing\tunit\titem\tstanding\trule\n")
        for c in changes:
            f.write("\t".join(c) + "\n")
    tally = {}
    for c in changes:
        tally[c[8]] = tally.get(c[8], 0) + 1
    print("changes", len(changes), tally, "left in answers", len(unplaced))
    if "--candidates" in sys.argv:
        for r, cand in unplaced:
            print("%s\tp%s\t%s\t%s" % (r["id"], r["page"], "|".join(cand), r["summary"]))
    if "--apply" in sys.argv:
        with open(INV, "w") as f:
            f.write("\t".join(head) + "\n")
            for r in rows:
                f.write("\t".join(r[h] for h in head) + "\n")


if __name__ == "__main__":
    main()
