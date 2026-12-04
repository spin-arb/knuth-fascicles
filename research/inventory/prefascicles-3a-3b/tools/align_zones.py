#!/usr/bin/env python3
"""Classify errata_align.py rows against zone offsets (printed page range -> draft, offset).

Usage: align_zones.py ALIGN_TSV ZONE [ZONE ...] > classified.tsv
ZONE is FIRST-LAST:WORK:OFFSET:LABEL, e.g. 1-37:pf3a:0:7.2.1.3-text. A row is exact if one of
its candidates in the zone's draft lies at printed - offset, off-by-k otherwise; no-draft-item
when the draft has no such item. Summary counts go to stderr.
"""
import collections
import csv
import sys


def main(path, *zones):
    Z = []
    for z in zones:
        rng, w, off, label = z.split(":", 3)
        a, b = rng.split("-")
        Z.append((int(a), int(b), w, int(off), label))
    c = collections.Counter()
    print("id\tprinted_key\tprinted_page\tlocator\tnumber\tzone\tdraft\toffset\tverdict")
    for r in csv.DictReader(open(path), delimiter="\t"):
        p = int(r["page"])
        z = next((x for x in Z if x[0] <= p <= x[1]), None)
        if not z:
            v, z = "outside-zones", (0, 0, "", 0, "none")
        else:
            cands = [x for x in r["candidates"].split(";") if x.startswith(z[2] + ":p")]
            ds = [abs(p - z[3] - int(x.split(":p")[1])) for x in cands if x.split(":p")[1].isdigit()]
            v = "no-draft-item" if not ds else ("exact" if min(ds) == 0 else "off-by-%d" % min(ds))
        c[(z[4], v)] += 1
        print("\t".join([r["id"], r["printed_key"], r["page"], r["locator"], r["number"], z[4], z[2], str(z[3]), v]))
    for k, n in sorted(c.items()):
        print(k, n, file=sys.stderr)


if __name__ == "__main__":
    main(*sys.argv[1:])
