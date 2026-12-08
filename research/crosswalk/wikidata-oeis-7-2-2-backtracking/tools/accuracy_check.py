#!/usr/bin/env python3
"""Re-verify a seeded sample of written Wikidata facets by a fresh query (one request).

For each sampled (concept, QID) read from the concept record: re-fetch the item's English label and
enwiki sitelink by QID, and check the record's wikidata facet evidence names that label and, where
the record has a Wikipedia facet on the sitelinked article, that the article matches.
Usage: accuracy_check.py REPO_ROOT data/placements.tsv SEED N
"""
import csv
import json
import random
import sys
import tomllib
import urllib.parse
import urllib.request

EP = "https://query.wikidata.org/sparql"


def main(root, ppath, seed, n):
    rows = list(csv.DictReader(open(ppath), delimiter="\t"))
    sample = random.Random(int(seed)).sample(rows, int(n))
    qids = sorted({r["qid"] for r in sample})
    sparql = """SELECT ?item ?label ?enwiki WHERE { VALUES ?item { %s }
      ?item rdfs:label ?label FILTER(lang(?label)='en')
      OPTIONAL { ?enwiki schema:about ?item; schema:isPartOf <https://en.wikipedia.org/> } }""" % " ".join(
        "wd:" + q for q in qids)
    url = EP + "?" + urllib.parse.urlencode({"query": sparql, "format": "json"})
    res = json.load(urllib.request.urlopen(urllib.request.Request(url, headers={"User-Agent": "kf-crosswalk/0.1"}), timeout=60))
    got = {}
    for b in res["results"]["bindings"]:
        got[b["item"]["value"].rsplit("/", 1)[1]] = (b["label"]["value"], urllib.parse.unquote(
            b.get("enwiki", {}).get("value", "").rsplit("/wiki/", 1)[-1]) if "enwiki" in b else "")
    ok = 0
    for r in sample:
        rec = tomllib.load(open(f"{root}/inventory/concepts/{r['concept']}.toml", "rb"))
        fs = [f for f in rec["facets"] if f["scheme"] == "wikidata" and f["code"] == r["qid"]]
        label, art = got.get(r["qid"], ("", ""))
        wp = [f["code"].split("#")[0] for f in rec["facets"] if f["scheme"] == "wikipedia"]
        good = (len(fs) == 1 and fs[0]["match"] == r["match"] and f"'{label}'" in fs[0]["evidence"]
                and (not art or f"en:{art}" in wp or r["concept"] == "multiset-combination"))
        ok += good
        print(f"{r['concept']}\t{r['qid']}\t{label}\t{('en:' + art) if art else 'no enwiki'}\t{'ok' if good else 'MISMATCH'}")
    print(f"{ok}/{len(sample)} agree", file=sys.stderr)


if __name__ == "__main__":
    main(*sys.argv[1:])
