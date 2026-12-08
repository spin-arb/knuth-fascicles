"""Mechanical check (part a) of the facets on the pf0b- and pf9b-located concept records.

usage: python3 -I tools/check.py REPO MSC_2020.csv acm_ccs2012.xml > data/check-a.tsv
Checks digests, then looks up every facet's code in the pinned authority file or a saved
Wikidata answer in the repository.
"""
import csv, glob, hashlib, json, os, sys, tomllib, urllib.parse
import xml.etree.ElementTree as ET

MSC_SHA = "f7c889354c202551fe01f89bad2ae95ccadec4c57ac1f6f9de38bbd658d3c78c"
CCS_SHA = "49f7911725537408517d00a3a7fef2ab5600777a9e1c1b79d9a0925b868dc045"
CONCEPTS = ['algorithm-7-1-1e','corollary-7-1-1f','corollary-7-1-1q','lemma-7-1-1m','multilinear-representation','prime-implicant','subcube','theorem-7-1-1g','theorem-7-1-1q','algorithm-7-2-2-8p','delta-tree','fullswap','rookwise-connectivity','union-find']
OLD = ['algorithm-7-1-2l',
            'binary-decoder',
            'boolean-chain',
            'boolean-complexity-lower-bounds',
            'cost-seven-s-box',
            'footprint-heuristic',
            'full-adder',
            'functional-decomposition',
            'minimum-memory-computation',
            'partial-boolean-function',
            'theorem-7-1-2l',
            'theorem-7-1-2s',
            'tic-tac-toe-boolean-player',
            'top-down-bottom-up-chain-search']
WD_SAVED = ["research/inventory/pf1b-bdd/data/wikidata-enwiki-titles-2026-12-04.json", "research/crosswalk/facetless-first-placements/data/wikidata-enwiki-titles-2026-12-07.json"]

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
    wd = {}  # qid -> (label, enwiki title)
    for p in WD_SAVED:
        j = json.load(open(os.path.join(repo, p)))
        if "rows" in j:  # compact saved answer: [title, qid, label]
            for t, q, l in j["rows"]:
                wd[q] = (l, t, p)
            continue
        for b in j["results"]["bindings"]:
            if "title" in b:
                t = b["title"]["value"]
            elif "enwiki" in b:  # entity-search answer: enwiki article URI
                t = urllib.parse.unquote(b["enwiki"]["value"].rsplit("/", 1)[1]).replace("_", " ")
            else:
                continue
            wd[b["item"]["value"].rsplit("/", 1)[1]] = (b["itemLabel"]["value"], t, p)
    titles = {t.replace(" ", "_"): q for q, (_, t, _) in wd.items()}
    w = csv.writer(sys.stdout, delimiter="\t", lineterminator="\n")
    w.writerow(["concept", "scheme", "code", "match", "found", "authority_reads"])
    for c in CONCEPTS:
        d = tomllib.load(open(os.path.join(repo, "inventory/concepts", c + ".toml"), "rb"))
        for f in d["facets"]:
            s, code = f["scheme"], f["code"]
            if s == "msc2020":
                ok, reads = code in msc, msc.get(code, "")
            elif s == "acm-ccs-2012":
                ok, reads = code in lab, path(code) if code in lab else ""
            elif s == "wikidata":
                ok = code in wd
                reads = f"{wd[code][0]} (enwiki '{wd[code][1]}'; {wd[code][2]})" if ok else ""
            elif s == "wikipedia":
                t = code.split(":", 1)[1].replace(" ", "_")
                ok = t in titles
                reads = f"enwiki sitelink of {titles[t]} ({wd[titles[t]][2]})" if ok else ""
            else:
                ok, reads = False, "scheme not checked"
            w.writerow([c, s, code, f["match"], "yes" if ok else "no", reads])

if __name__ == "__main__":
    main(*sys.argv[1:4])
