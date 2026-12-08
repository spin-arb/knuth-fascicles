"""Mechanical check (part a) of the provisional facets on the pf0a-defined concept records.

usage: python3 -I tools/check.py REPO MSC_2020.csv > data/check-a.tsv
Checks the MSC2020 digest, then looks up every provisional facet's code in the pinned authority
file or a saved Wikidata answer in the repository. Adapted from
research/crosswalk/pf7a-facets-second-reader/tools/check.py.
"""
import csv, hashlib, json, os, sys, tomllib, urllib.parse

MSC_SHA = "f7c889354c202551fe01f89bad2ae95ccadec4c57ac1f6f9de38bbd658d3c78c"
CONCEPTS = ["algorithm-7b", "algorithm-7h", "bipartite-graph", "corollary-7h", "directed-graph",
            "graph-algebra", "graph-coloring", "graph", "graphical-degree-sequence",
            "hamiltonian-cycle-problem", "hypergraph", "independent-set", "langford-pairs",
            "lemma-7m", "majorization", "orthogonal-latin-squares", "sgb-word-graph",
            "stanford-graphbase", "theorem-7b"]
WD_SAVED = ["research/crosswalk/facetless-first-placements/data/wikidata-enwiki-titles-2026-12-07.json",
            "research/crosswalk/facetless-first-placements/data/wikidata-enwiki-titles-2-2026-12-07.json",
            "research/crosswalk/facetless-first-placements/data/wikidata-entitysearch-2026-12-07.json"]
WD_ENTITY = ["research/crosswalk/pf0a-facets-second-reader/data/items-Q3503249.json"]

def sha(p):
    return hashlib.sha256(open(p, "rb").read()).hexdigest()

def main(repo, msc_p):
    assert sha(msc_p) == MSC_SHA, "MSC2020 digest mismatch"
    msc = {}
    with open(msc_p, encoding="latin-1") as f:
        for r in csv.DictReader(f, delimiter="\t"):
            msc[r["code"].strip('"')] = r["text"].strip('"')
    wd = {}  # qid -> (label, enwiki title, file)
    for p in WD_SAVED:
        for b in json.load(open(os.path.join(repo, p)))["results"]["bindings"]:
            if "title" in b:
                t = b["title"]["value"]
            elif "enwiki" in b:
                t = urllib.parse.unquote(b["enwiki"]["value"].rsplit("/", 1)[1]).replace("_", " ")
            else:
                continue
            wd[b["item"]["value"].rsplit("/", 1)[1]] = (b["itemLabel"]["value"], t, p)
    for p in WD_ENTITY:
        for q, it in json.load(open(os.path.join(repo, p)))["items"].items():
            wd[q] = (it["label"], it["enwiki"], p)
    w = csv.writer(sys.stdout, delimiter="\t", lineterminator="\n")
    w.writerow(["concept", "scheme", "code", "match", "found", "authority_reads"])
    for c in CONCEPTS:
        d = tomllib.load(open(os.path.join(repo, "inventory/concepts", c + ".toml"), "rb"))
        for f in d["facets"]:
            if f["standing"] != "provisional":
                continue
            s, code = f["scheme"], f["code"]
            if s == "msc2020":
                ok, reads = code in msc, msc.get(code, "")
            elif s == "wikidata":
                ok = code in wd
                reads = f"{wd[code][0]} (enwiki '{wd[code][1]}'; {wd[code][2]})" if ok else ""
            else:
                ok, reads = False, "scheme not checked"
            w.writerow([c, s, code, f["match"], "yes" if ok else "no", reads])

if __name__ == "__main__":
    main(*sys.argv[1:3])
