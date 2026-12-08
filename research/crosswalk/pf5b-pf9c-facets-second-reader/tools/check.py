"""Mechanical check (part a) of the provisional facets on the pf5b- and pf9c-defined concept records.

usage: python3 -I tools/check.py REPO MSC_2020.csv ACM_CCS.xml > data/check-a.tsv
Checks the MSC and CCS digests, then looks up every provisional facet's code in the pinned MSC2020
file, the pinned ACM CCS 2012 SKOS file, the 7.2.2 first reader's saved Wikidata answer or this
investigation's saved answer for Q1539564. Adapted from
research/crosswalk/pf5c-facets-second-reader/tools/check.py.
"""
import csv, hashlib, json, os, sys, tomllib
import xml.etree.ElementTree as ET

MSC_SHA = "f7c889354c202551fe01f89bad2ae95ccadec4c57ac1f6f9de38bbd658d3c78c"
CCS_SHA = "49f7911725537408517d00a3a7fef2ab5600777a9e1c1b79d9a0925b868dc045"
CONCEPTS = ['algorithm-7-2-2-9c', 'algorithm-7-2-2-9p', 'algorithm-7-2-2b', 'algorithm-7-2-2c', 'algorithm-7-2-2l',
            'algorithm-7-2-2w', 'backtrack-cost-estimation', 'backtrack-tree', 'commafree-code', 'corollary-7-2-2-9v',
            'dynamic-variable-ordering', 'n-queens-problem', 'reversible-memory-stack', 'stratified-tree',
            'theorem-7-2-2-9v', 'theorem-7-2-2e', 'word-rectangle']
WD_SAVED = ["research/crosswalk/wikidata-oeis-7-2-2-backtracking/data/items-20261208.json",
            "research/crosswalk/pf5b-pf9c-facets-second-reader/data/items-Q1539564.json"]
NS = {"rdf": "http://www.w3.org/1999/02/22-rdf-syntax-ns#", "skos": "http://www.w3.org/2004/02/skos/core#"}

def main(repo, msc_p, ccs_p):
    assert hashlib.sha256(open(msc_p, "rb").read()).hexdigest() == MSC_SHA, "MSC2020 digest mismatch"
    assert hashlib.sha256(open(ccs_p, "rb").read()).hexdigest() == CCS_SHA, "ACM CCS digest mismatch"
    msc = {}
    with open(msc_p, encoding="latin-1") as f:
        for r in csv.DictReader(f, delimiter="\t"):
            msc[r["code"].strip('"')] = r["text"].strip('"')
    ccs, up = {}, {}
    for c in ET.parse(ccs_p).getroot().iter("{%s}Concept" % NS["skos"]):
        a = c.get("{%s}about" % NS["rdf"])
        ccs[a] = c.find("skos:prefLabel", NS).text
        up[a] = [b.get("{%s}resource" % NS["rdf"]) for b in c.findall("skos:broader", NS)]
    def path(a):
        p = [a]
        while up.get(p[0]):
            p.insert(0, up[p[0]][0])
        return " > ".join(ccs[x] for x in p)
    items = {}
    for p in WD_SAVED:
        for q, v in json.load(open(os.path.join(repo, p)))["items"].items():
            items[q] = dict(v, saved=p)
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
            elif s == "acm-ccs-2012":
                ok = code in ccs
                reads = path(code) if ok else ""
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
    main(*sys.argv[1:4])
