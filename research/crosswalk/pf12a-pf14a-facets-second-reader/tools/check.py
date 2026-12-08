"""Mechanical check (part a) of the provisional facets on the pf12a/pf14a-defined concept records.

usage: python3 -I tools/check.py REPO MSC_2020.csv acm_ccs2012.xml > data/check-a.tsv
Checks digests, then looks up every provisional facet's code in the pinned authority file or the
saved Wikidata entity answer in the repository. Adapted from
research/crosswalk/pf7a-facets-second-reader/tools/check.py.
"""
import csv, hashlib, json, os, sys, tomllib
import xml.etree.ElementTree as ET

MSC_SHA = "f7c889354c202551fe01f89bad2ae95ccadec4c57ac1f6f9de38bbd658d3c78c"
CCS_SHA = "49f7911725537408517d00a3a7fef2ab5600777a9e1c1b79d9a0925b868dc045"
CONCEPTS = ["algorithm-7-4-1-2d", "algorithm-7-4-1-2q", "algorithm-7-4-1-2t", "algorithm-7-4-1-2w",
            "algorithm-7-5-1h", "augmenting-path", "bipartite-matching", "connected-component",
            "corollary-7-4-1-2s", "corollary-7-5-1k", "depth-first-search", "graph-search",
            "lemma-7-4-1-2s", "lemma-7-4-1-2w", "strong-component", "theorem-7-4-1-2d",
            "theorem-7-4-1-2t", "theorem-7-5-1h", "weak-component"]
WD_SAVED = "research/inventory/concepts-graph-traversal-matching/data/wikidata-entities.json"

def sha(p):
    return hashlib.sha256(open(p, "rb").read()).hexdigest()

def main(repo, msc_p, ccs_p):
    assert sha(msc_p) == MSC_SHA, "MSC2020 digest mismatch"
    assert sha(ccs_p) == CCS_SHA, "CCS digest mismatch"
    msc = {}
    with open(msc_p, encoding="latin-1") as f:
        for r in csv.DictReader(f, delimiter="\t"):
            msc[r["code"].strip('"')] = r["text"].strip('"')
    ns = {"skos": "http://www.w3.org/2004/02/skos/core#",
          "rdf": "http://www.w3.org/1999/02/22-rdf-syntax-ns#"}
    lab, broader = {}, {}
    for c in ET.parse(ccs_p).getroot().findall("skos:Concept", ns):
        i = c.get("{%s}about" % ns["rdf"])
        lab[i] = c.find("skos:prefLabel", ns).text
        b = c.find("skos:broader", ns)
        broader[i] = b.get("{%s}resource" % ns["rdf"]) if b is not None else None
    def path(i):
        out = []
        while i:
            out.append(lab.get(i, "?"))
            i = broader.get(i)
        return " → ".join(reversed(out))
    wd = json.load(open(os.path.join(repo, WD_SAVED)))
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
            elif s == "acm-ccs-2012":
                ok, reads = code in lab, path(code) if code in lab else ""
            elif s == "wikidata":
                ok = code in wd
                reads = (f"'{wd[code]['label']}' (rev {wd[code]['lastrevid']}, enwiki '{wd[code]['enwiki']}'; "
                         f"{WD_SAVED})") if ok else ""
            else:
                ok, reads = False, "scheme not checked"
            w.writerow([c, s, code, f["match"], "yes" if ok else "no", reads])

if __name__ == "__main__":
    main(*sys.argv[1:4])
