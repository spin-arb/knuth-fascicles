#!/usr/bin/env python3
"""Append the second reading's dated notes to the evidence of the pf1b multiplication items.

Each note is appended to exactly one item, found by a unique prefix of its text; standing is left
as it is (the frozen rule: our own computations stay provisional; printed values already observed).

Usage: add_notes.py REPO_ROOT
"""
import sys

R = "research/verify/pf1b-bdd-optima-second-reader"
TAG = "second reading 2026-12-08 (reproduce-and-verify--pf1b-bdd-optima-second-reader, %s)" % R

NOTES = {
    "inventory/concepts/theorem-7-1-4x.toml": [
        ("Bmin(Z_n) for n = 1..12: 4, 8, 14,",
         "n = 1..9 recomputed exactly over all orderings by an independent subset programme "
         "(tools/fs_dp.py, itself checked against apply-built BDDs of every ordering for n <= 4), "
         "agreeing; n = 12's 21931 attained by Table 1's ordering under apply-built BDDs; the "
         "2^(6n/5) row equals round(2^(6n/5)) for n = 1..12"),
        ("Table 1 prints a best and a worst ordering for Z_8",
         "orderings re-read on a 220 dpi render; all four sizes attained by apply-built BDDs "
         "(tools/robdd.c) and by a truth-table count (tools/profile_eval.py), and only under this "
         "convention among the six readings tried (data/eval-printed.tsv)"),
        ("Computed here, not printed: each of Table 1's four orderings attains",
         "Bmin, Bmax and the number of optimal orderings reproduced exactly for n = 1..9 by an "
         "independent programme (data/dp-mid.txt), so 756 and 6791 are the extremes of Z_8 under "
         "two exact programmes; Table 1's attainment reproduced; n = 10, 11 and the bottom-variable "
         "remark not re-run"),
    ],
    "inventory/concepts/master-profile-chart.toml": [
        ("Hidden weighted bit, n = 25: Bmin = 2090",
         "orderings re-read on a 200 dpi render; 2090 and 35441 attained by them under apply-built "
         "BDDs (data/eval-printed.tsv); their optimality not re-checked"),
        ("Ordering notation: in (pi_1..pi_n) data",
         "reproduced: of six readings of Tables 1-2 and four of h25 evaluated with apply-built BDDs, "
         "only this one attains any printed size, and it attains all but the two rows of the "
         "limitation item (data/eval-printed.tsv)"),
        ("Table 2 prints best and worst orderings for the whole product BDD base",
         "sizes and orderings re-read on a 220 dpi render"),
        ("Executed here, two of Table 2's six printed orderings do not attain",
         "reproduced under two methods sharing no code with the first reading (apply-built BDDs, "
         "tools/robdd.c; truth-table count, tools/profile_eval.py): 9944 and 4209095, the other "
         "four exact; both repairs attain 9700 and 4224195 under both; the transposition search "
         "(tools/repairs.py, data/repairs.txt) gives REPAIRS_RESULT"),
        ("Computed here, not printed: exact Bmin and Bmax of the n x n product base",
         "BASE_RESULT"),
    ],
}


def main():
    root = sys.argv[1]
    subst = dict(a.split("=", 1) for a in sys.argv[2:])
    for path, notes in NOTES.items():
        lines = open("%s/%s" % (root, path)).read().split("\n")
        for prefix, note in notes:
            for k, v in subst.items():
                note = note.replace(k, v)
            hits = [i for i, l in enumerate(lines) if ('text = "' + prefix) in l]
            assert len(hits) == 1, (path, prefix, hits)
            line = lines[hits[0]]
            assert TAG not in line
            tail = '" }'
            assert line.rstrip(",").endswith(tail), line[-40:]
            comma = "," if line.endswith(",") else ""
            body = line.rstrip(",")[: -len(tail)]
            lines[hits[0]] = body + "; " + TAG + ": " + note + tail + comma
        open("%s/%s" % (root, path), "w").write("\n".join(lines))


if __name__ == "__main__":
    main()
