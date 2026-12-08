"""Mechanical check (part a) of the provisional facets on the pf5c-defined concept records.

usage: python3 -I tools/check.py REPO MSC_2020.csv > data/check-a.tsv
Checks the MSC digest, then looks up every provisional facet's code in the pinned MSC2020 file or
the saved Wikidata answer in the repository. Adapted from
research/crosswalk/pf0b-pf9b-facets-second-reader/tools/check.py.
"""
import csv, hashlib, json, os, sys, tomllib

MSC_SHA = "f7c889354c202551fe01f89bad2ae95ccadec4c57ac1f6f9de38bbd658d3c78c"
CONCEPTS = ['algorithm-7-2-2-1c-dollar', 'algorithm-7-2-2-1c', 'algorithm-7-2-2-1m', 'algorithm-7-2-2-1n',
            'algorithm-7-2-2-1p', 'algorithm-7-2-2-1x-dollar', 'algorithm-7-2-2-1x', 'algorithm-7-2-2-1z',
            'dancing-links', 'exact-cover-problem', 'factoring-an-exact-cover-problem', 'lemma-7-2-2-1d',
            'local-equivalence', 'mcc-problem', 'min-cost-exact-cover', 'mrv-heuristic', 'option-preprocessing',
            'pentomino', 'polycube', 'polyomino', 'primary-and-secondary-items', 'progress-report', 'sudoku',
            'theorem-7-2-2-1e', 'theorem-7-2-2-1s', 'xcc-problem']
WD_SAVED = "research/crosswalk/wikidata-oeis-7-2-2-backtracking/data/items-20261208.json"

def main(repo, msc_p):
    assert hashlib.sha256(open(msc_p, "rb").read()).hexdigest() == MSC_SHA, "MSC2020 digest mismatch"
    msc = {}
    with open(msc_p, encoding="latin-1") as f:
        for r in csv.DictReader(f, delimiter="\t"):
            msc[r["code"].strip('"')] = r["text"].strip('"')
    items = json.load(open(os.path.join(repo, WD_SAVED)))["items"]
    titles = {v["enwiki"].replace(" ", "_"): q for q, v in items.items() if v.get("enwiki")}
    w = csv.writer(sys.stdout, delimiter="\t", lineterminator="\n")
    w.writerow(["concept", "scheme", "code", "match", "found", "authority_reads"])
    for c in CONCEPTS:
        d = tomllib.load(open(os.path.join(repo, "inventory/concepts", c + ".toml"), "rb"))
        for f in d.get("facets", []):
            if f["standing"] != "provisional":
                continue
            s, code = f["scheme"], f["code"]
            if s == "msc2020":
                ok, reads = code in msc, msc.get(code, "")
            elif s == "wikidata":
                ok = code in items
                reads = f"{items[code]['label']}: {items[code]['description']} (enwiki '{items[code].get('enwiki')}', rev {items[code]['lastrevid']})" if ok else ""
            elif s == "wikipedia":
                t = code.split(":", 1)[1].replace(" ", "_")
                ok = t in titles
                reads = f"enwiki sitelink of {titles[t]}" if ok else ""
            else:
                ok, reads = False, "scheme not checked"
            w.writerow([c, s, code, f["match"], "yes" if ok else "no", reads])

if __name__ == "__main__":
    main(*sys.argv[1:3])
