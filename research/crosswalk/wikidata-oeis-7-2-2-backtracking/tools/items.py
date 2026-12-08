#!/usr/bin/env python3
"""Fetch label, description and enwiki sitelink for every QID in data/placements.tsv.

Usage: items.py data/placements.tsv > data/items-YYYYMMDD.json  (one Wikidata Query Service request)
"""
import csv
import json
import sys
import time
import urllib.parse
import urllib.request

EP = "https://query.wikidata.org/sparql"
UA = "kf-crosswalk/0.1 (research inventory; low volume)"


def main(path):
    qids = sorted({r["qid"] for r in csv.DictReader(open(path), delimiter="\t")})
    sparql = """SELECT ?item ?label ?desc ?enwiki WHERE {
      VALUES ?item { %s }
      OPTIONAL { ?item rdfs:label ?label FILTER(lang(?label)='en') }
      OPTIONAL { ?item schema:description ?desc FILTER(lang(?desc)='en') }
      OPTIONAL { ?enwiki schema:about ?item; schema:isPartOf <https://en.wikipedia.org/> }
    }""" % " ".join("wd:" + q for q in qids)
    url = EP + "?" + urllib.parse.urlencode({"query": sparql, "format": "json"})
    req = urllib.request.Request(url, headers={"User-Agent": UA})
    res = json.load(urllib.request.urlopen(req, timeout=60))
    out = {}
    for b in res["results"]["bindings"]:
        q = b["item"]["value"].rsplit("/", 1)[1]
        out[q] = {"label": b.get("label", {}).get("value", ""), "description": b.get("desc", {}).get("value", ""),
                  "enwiki": urllib.parse.unquote(b.get("enwiki", {}).get("value", "").rsplit("/wiki/", 1)[-1]) if "enwiki" in b else ""}
    json.dump({"fetched": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()), "endpoint": EP, "items": out},
              sys.stdout, indent=1, ensure_ascii=False, sort_keys=True)
    missing = set(qids) - set(out)
    print(f"{len(out)} items fetched; missing {sorted(missing)}", file=sys.stderr)


if __name__ == "__main__":
    main(sys.argv[1])
