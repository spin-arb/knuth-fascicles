#!/usr/bin/env python3
"""Upgrade err1.textxt answer-page rows that the frozen rule decides (LOG.md).

A `provisional` err1 row on an answer page (466-618) whose unit is a section becomes `observed`
when (a) data/pairs.tsv ties it to a text-page entry of err1 for the same exercise, changed in a
matching way, with the same section; or (b) rule S decides its section (anchors of that section on
pages strictly before and after). Units and items are never changed here; only standing. Every
change is written to data/err1-changes.tsv. Idempotent: it reads the rows at BASE_COMMIT to decide
and rewrites the working-tree file.

Usage (repository root): apply_err1.py BASE_COMMIT
"""
import csv
import io
import os
import subprocess
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import answer_sections as AS  # noqa: E402

F = "inventory/errata/err1.textxt/p465-616.tsv"
CHANGES = "research/errata/all1-pre-resolution/data/err1-changes.tsv"


def main():
    base = sys.argv[1]
    sp = AS.spans(AS.anchors(base))
    pairs = {r["answer_row"]: r for r in csv.DictReader(open(AS.PAIRS), delimiter="\t")}
    txt = subprocess.run(["git", "show", "%s:%s" % (base, F)], capture_output=True, text=True,
                         check=True).stdout
    lines = txt.splitlines()
    header = lines[0].split("\t")
    out, changes = [lines[0]], []
    for line in lines[1:]:
        r = dict(zip(header, line.split("\t")))
        p = int(r["page"])
        sec = r["unit"][3:] if r["unit"].startswith("v1:") else None
        why = None
        if r["standing"] == "provisional" and 466 <= p <= 618 and sec and sec != "answers":
            if r["id"] in pairs and pairs[r["id"]]["section"] == sec:
                pr = pairs[r["id"]]
                why = "pair with %s (exercise %s): %s" % (pr["text_row"], pr["exercise"], pr["match"])
            elif AS.decide(sp, sec, p):
                lo, hi = sp[sec]
                why = "rule S: %s anchored on pp.%d and %d" % (sec, lo, hi)
        if why:
            r["standing"] = "observed"
            changes.append((r["id"], r["page"], r["unit"], r["item"], "provisional", "observed", why))
        out.append("\t".join(r[k] for k in header))
    open(F, "w").write("\n".join(out) + "\n")
    with open(CHANGES, "w") as fh:
        fh.write("id\tpage\tunit\titem\told_standing\tnew_standing\tbasis\n")
        for c in changes:
            fh.write("\t".join(c) + "\n")
    print(len(changes), "rows upgraded")


if __name__ == "__main__":
    main()
