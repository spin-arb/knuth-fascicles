#!/usr/bin/env python3
"""Supplement to test 3 (not in the frozen rule): every v4b sidecar row against the second reader's own draft
locations and the region offsets.

Usage: sample.py UNITS_DIR DRAFT_ITEMS_TSV ANCHORS_TSV OUT_TSV
"""
import csv
import random
import sys

SIDECARS = [("mpr", "pf5a", 0, 343), ("7.2.2", "pf5b", 28, 362), ("7.2.2.1", "pf5c", 64, 296),
            ("7.2.2.2", "pf6a", 184, 364)]


def within(page, rec):
    if rec in ("", "unknown", "none"):
        return None
    if "-" in rec:
        lo, hi = map(int, rec.split("-"))
        return lo <= page <= hi
    return page == int(rec)


def main():
    units, items, anchors, out = sys.argv[1:5]
    loc = {}
    for r in csv.DictReader(open(items), delimiter="\t"):
        loc[(r["draft"], r["kind"], int(r["n"]))] = int(r["folio_first"])
    named = set()
    for r in csv.DictReader(open(anchors), delimiter="\t"):
        named.add((r["section"], r["kind"], int(r["n"]), int(r["printed_page"])))
    rng = random.Random(20261207)
    rows = []
    for sec, d, eoff, aoff in SIDECARS:
        recs = list(csv.DictReader(open(f"{units}/{sec}.exercises.tsv"), delimiter="\t"))
        for r in sorted(recs, key=lambda r: int(r["n"])):
            n = int(r["n"])
            ef, af = loc.get((d, "exercise", n)), loc.get((d, "answer", n))
            ep = None if ef is None else ef + eoff
            ap = None if af is None else af + aoff
            pe = None if ep is None else within(ep, r["page"])
            pa = None if ap is None else within(ap, r["answer_page"])
            di = r["draft_item"].rsplit("-", 1)[-1] if r["draft_item"] not in ("", "none") else ""
            fi = r["fascicle_item"].rsplit("-", 1)[-1] if r["fascicle_item"] not in ("", "none") else ""
            num_ok = (di in ("", str(n))) and (fi in ("", str(n)))
            obs_ok = True
            if r["standing"] == "observed":
                obs_ok = any((sec, k, n, int(p)) in named for k, p in
                             (("exercise", r["page"]), ("answer", r["answer_page"]))
                             if p.isdigit())
            verdict = "agrees" if (pe is not False and pa is not False and num_ok and obs_ok) else "DISAGREES"
            rows.append((sec, n, r["page"], ef, ep, pe, r["answer_page"], af, ap, pa,
                         r["draft_item"], r["fascicle_item"], num_ok, r["standing"], obs_ok, verdict))
    with open(out, "w") as fh:
        fh.write("section\tn\trec_page\tmy_draft_ex_folio\tmy_page\tpage_ok\trec_answer_page\t"
                 "my_draft_ans_folio\tmy_answer_page\tanswer_ok\tdraft_item\tfascicle_item\t"
                 "numbering_ok\tstanding\tstanding_ok\tverdict\n")
        for r in rows:
            fh.write("\t".join("" if x is None else str(x) for x in r) + "\n")


if __name__ == "__main__":
    main()
