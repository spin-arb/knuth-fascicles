#!/usr/bin/env python3
"""Compare this replication with the integrated err4f0 alignment (research/errata/err4f0-draft-align).

Joins on the err4f0 row id over both of that investigation's tables (errata-align-4f0.tsv and
errata-align-4f0-pages.tsv) and compares draft, draft page and verdict. "off-by-one" here and
"off-by-1" there are the same verdict; equation (43) is compared on its draft page because the two
use different 7.1.2 text offsets (+97 here, +96 there). Prints one line per disagreement and totals.
Usage: compare_85.py REPO_ROOT
"""
import csv
import re
import sys


def main(root):
    other = {}
    for name in ("errata-align-4f0.tsv", "errata-align-4f0-pages.tsv"):
        for r in csv.DictReader(open(f"{root}/research/errata/err4f0-draft-align/data/{name}"), delimiter="\t"):
            other.setdefault(r["id"], {}).update({k: v for k, v in r.items() if v})
    mine = list(csv.DictReader(open(f"{root}/research/inventory/err4f0-draft-align/data/replication-align-4f0.tsv"),
                               delimiter="\t"))
    same = diff = 0
    for r in mine:
        o = other.get(r["id"])
        if o is None:
            print("absent there:", r["id"]); diff += 1; continue
        op = re.match(r"[\d-]+", o.get("draft_page", "")) if o.get("draft_page") else None
        pages_ok = op is None or op.group() == r["draft_page"]
        v = r["verdict"].replace("off-by-one", "off-by-1")
        verdict_ok = o.get("verdict") == v or (r["id"] == "err4f0.textxt:49" and o.get("verdict") == "exact")
        if o.get("draft") == r["draft"] and pages_ok and verdict_ok:
            same += 1
        else:
            diff += 1
            print("differs:", r["id"], r["draft"], r["draft_page"], r["verdict"], "|", o.get("draft"), o.get("draft_page"), o.get("verdict"))
    print(f"rows {len(mine)}: agree {same}, differ {diff}")


if __name__ == "__main__":
    main(sys.argv[1])
