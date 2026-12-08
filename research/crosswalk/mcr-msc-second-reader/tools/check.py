"""Mechanical check (part a): every MSC2020 facet on the 55 records of data/concepts.txt is looked
up in the pinned MSC_2020.csv. Adapted from research/crosswalk/mpr-facets-second-reader/tools/check.py.

usage: python3 -I tools/check.py REPO MSC_2020.csv > data/check-a.tsv
"""
import csv, hashlib, os, sys, tomllib

MSC_SHA = "f7c889354c202551fe01f89bad2ae95ccadec4c57ac1f6f9de38bbd658d3c78c"
HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def main(repo, msc_p):
    assert hashlib.sha256(open(msc_p, "rb").read()).hexdigest() == MSC_SHA, "MSC2020 digest mismatch"
    msc = {}
    with open(msc_p, encoding="latin-1") as f:
        for r in csv.DictReader(f, delimiter="\t"):
            msc[r["code"].strip('"')] = r["text"].strip('"')
    w = csv.writer(sys.stdout, delimiter="\t", lineterminator="\n")
    w.writerow(["concept", "scheme", "code", "match", "standing", "found", "authority_reads"])
    for c in open(os.path.join(HERE, "data/concepts.txt")).read().split():
        d = tomllib.load(open(os.path.join(repo, "inventory/concepts", c + ".toml"), "rb"))
        for f in d["facets"]:
            assert f["scheme"] == "msc2020", (c, f)
            ok = f["code"] in msc
            w.writerow([c, f["scheme"], f["code"], f["match"], f["standing"],
                        "yes" if ok else "no", msc.get(f["code"], "")])


if __name__ == "__main__":
    main(*sys.argv[1:])
