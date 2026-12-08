#!/usr/bin/env python3
"""Upgrade all1-pre and err1 answer-page rows that the new anchors decide (LOG.md 05:07Z, (b)).

The all1-pre investigation's apply_err1.py, extended to two files: a `provisional` row on an
answer page (466-618) whose unit is a section becomes `observed` when rule S decides that section
from the anchors at BASE_COMMIT plus this investigation's pairs (anchors of the section strictly
before and after the page). Units and items are never changed; only standing. The 2.3.1 Program C
anchors (pp.572-573) are excluded as in build_rows.py. Every change is written to
data/upgrades.tsv. Reads each file at BASE_COMMIT and rewrites the working-tree file.

Usage (repository root): apply_upgrades.py BASE_COMMIT
"""
import os
import subprocess
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import answer_sections as AS  # noqa: E402
from build_rows import DROP  # noqa: E402

FILES = ["inventory/errata/all1-pre.ps.gz/p465-618.tsv", "inventory/errata/err1.textxt/p465-616.tsv"]
CHANGES = "research/errata/all1-prepre-resolution/data/upgrades.tsv"


def main():
    base = sys.argv[1]
    old = AS.spans([a for a in AS.anchors(base)
                    if (a[1], a[0]) not in DROP and "all1-prepre" not in a[3]])
    sp = AS.spans([a for a in AS.anchors(base) if (a[1], a[0]) not in DROP])
    changes = []
    for f in FILES:
        txt = subprocess.run(["git", "show", "%s:%s" % (base, f)], capture_output=True, text=True,
                             check=True).stdout
        lines = txt.splitlines()
        header = lines[0].split("\t")
        out = [lines[0]]
        for line in lines[1:]:
            r = dict(zip(header, line.split("\t")))
            p = int(r["page"])
            sec = r["unit"][3:] if r["unit"].startswith("v1:") else None
            if (r["standing"] == "provisional" and 466 <= p <= 618 and sec and sec != "answers"
                    and AS.decide(sp, sec, p)):
                lo, hi = sp[sec]
                r["standing"] = "observed"
                changes.append((r["id"], r["page"], r["unit"], r["item"], "provisional", "observed",
                                "rule S: %s anchored on pp.%d and %d (was %s before this list's pairs)"
                                % (sec, lo, hi, "%d-%d" % old[sec] if sec in old else "none")))
            out.append("\t".join(r[k] for k in header))
        open(f, "w").write("\n".join(out) + "\n")
    with open(CHANGES, "w") as fh:
        fh.write("id\tpage\tunit\titem\told_standing\tnew_standing\tbasis\n")
        for c in changes:
            fh.write("\t".join(c) + "\n")
    print(len(changes), "rows upgraded")


if __name__ == "__main__":
    main()
