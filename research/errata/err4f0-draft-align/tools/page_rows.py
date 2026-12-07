#!/usr/bin/env python3
"""Zone rows for err4f0 heads that name no exercise, answer, step or algorithm.

Each remaining non-example head gets the zone of its printed page (same zones as align_zones.py)
and the draft page printed - offset. Where the head names a displayed equation ({\\eq(N)}) or a
table (Table N), the draft's pages are searched for that item (a line ending "(N)" for an
equation, a line "Table N" for a table) and the verdict is exact / off-by-k / no-draft-item as
in align_zones.py; otherwise the verdict is 'page-only' (draft page computed from the zone
offset, no item to check). Pages outside every zone (cover, front matter, index) are
'outside-zones'. Reads only heads (locators) and the drafts' page text, never errata bodies.
Usage: page_rows.py HEADS_TSV ERRATA_FILE ALIGN_TSV WORK=PAGES_JSON[@INDEX_OFFSET] ... -- ZONE ...
"""
import csv
import json
import re
import sys


def pages_of(spec):
    w, p = spec.split("=", 1)
    p, _, k = p.partition("@")
    pages = json.load(open(p))
    for pg in pages:
        if k and pg["index"] > int(k):
            pg["printed"] = str(pg["index"] - int(k))
    return w, pages


def main(heads, efile, align, *rest):
    i = rest.index("--")
    P = dict(pages_of(s) for s in rest[:i])
    Z = []
    for z in rest[i + 1:]:
        rng, w, off, label = z.split(":", 3)
        a, b = rng.split("-")
        Z.append((int(a), int(b), w, int(off), label))
    done = {r["id"] for r in csv.DictReader(open(align), delimiter="\t")}
    print("id\tprinted_key\tprinted_page\tlocator\tnumber\tzone\tdraft\toffset\tdraft_page\tverdict")
    for line in open(heads):
        f = line.rstrip("\n").split("\t")
        if f[1] != efile or f[0] in done or f[11] == "example":
            continue
        key, page = f[3], f[8]
        z = next((x for x in Z if page.isdigit() and x[0] <= int(page) <= x[1]), None)
        if not z:
            print("\t".join([f[0], key, page, "page", "", "none", "", "", "", "outside-zones"]))
            continue
        dp = int(page) - z[3]
        m = re.search(r"\\eq\((\d+)\)", key) or re.search(r"Table (\d+)", key)
        if not m:
            print("\t".join([f[0], key, page, "page", "", z[4], z[2], str(z[3]), str(dp), "page-only"]))
            continue
        kind = "equation" if "eq(" in m.group(0) else "table"
        pat = re.compile(r"\(%s\)\s*$" % m.group(1)) if kind == "equation" else re.compile(r"^Table %s\s*$" % m.group(1))
        hits = sorted({int(pg["printed"]) for pg in P[z[2]] if pg["printed"].isdigit()
                       for l in pg["text"].splitlines() if pat.search(l.strip())})
        ds = [abs(dp - h) for h in hits]
        v = "no-draft-item" if not ds else ("exact" if min(ds) == 0 else "off-by-%d" % min(ds))
        print("\t".join([f[0], key, page, kind, m.group(1), z[4], z[2], str(z[3]),
                         str(dp) + ("" if not hits else " (item on %s)" % ",".join("p%d" % h for h in hits)), v]))


if __name__ == "__main__":
    main(*sys.argv[1:])
