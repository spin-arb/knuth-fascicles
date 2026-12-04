#!/usr/bin/env python3
"""Regenerate inventory/vocabularies/msc2020/codes.tsv from every concept record.

Lists each MSC2020 code that any inventory/concepts/*.toml facet uses, its `text` copied from the
pinned MSC_2020.csv (sha256 f7c88935...d3c78c), and the concepts using it. A code missing from
the pinned file is an error, not an entry.

Usage: msc_codes.py MSC_2020.csv REPO_ROOT
"""
import csv
import glob
import os
import sys
import tomllib


def main():
    msc_csv, root = sys.argv[1:3]
    text = {}
    with open(msc_csv, encoding="latin-1") as f:
        for r in csv.DictReader(f, delimiter="\t"):
            text[r["code"].strip('"')] = r["text"].strip('"')
    used = {}
    for p in sorted(glob.glob(os.path.join(root, "inventory/concepts/*.toml"))):
        d = tomllib.load(open(p, "rb"))
        for x in d.get("facets", []):
            if x.get("scheme") == "msc2020":
                used.setdefault(x["code"], set()).add(d["id"])
    missing = sorted(c for c in used if c not in text)
    if missing:
        sys.exit("codes not in the pinned file: " + ", ".join(missing))
    out = os.path.join(root, "inventory/vocabularies/msc2020/codes.tsv")
    with open(out, "w", encoding="utf-8") as f:
        f.write("code\ttext\tconcepts_using\n")
        for c in sorted(used):
            f.write(f"{c}\t{text[c]}\t{','.join(sorted(used[c]))}\n")
    print(f"{len(used)} codes, all present in the pinned file")


if __name__ == "__main__":
    main()
