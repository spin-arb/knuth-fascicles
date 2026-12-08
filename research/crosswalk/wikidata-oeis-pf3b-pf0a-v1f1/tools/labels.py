#!/usr/bin/env python3
"""Find Wikidata items whose English label or alias equals a string exactly (case-sensitive).

Usage: labels.py LABELS.txt > data/labels.json   (one Wikidata Query Service request)
"""
import json
import sys
import time
import urllib.parse
import urllib.request

EP = "https://query.wikidata.org/sparql"
UA = "kf-crosswalk/0.1 (research inventory; low volume)"


def main(path):
    labels = [t.strip() for t in open(path) if t.strip()]
    lit = " ".join('"' + s.replace('"', '\\"') + '"@en' for s in labels)
    sparql = """SELECT ?s ?item ?label ?desc ?enwiki WHERE { VALUES ?s { %s }
      { ?item rdfs:label ?s } UNION { ?item skos:altLabel ?s }
      OPTIONAL { ?item rdfs:label ?label FILTER(lang(?label)='en') }
      OPTIONAL { ?item schema:description ?desc FILTER(lang(?desc)='en') }
      OPTIONAL { ?a schema:about ?item; schema:isPartOf <https://en.wikipedia.org/>; schema:name ?enwiki } }""" % lit
    url = EP + "?" + urllib.parse.urlencode({"query": sparql, "format": "json"})
    req = urllib.request.Request(url, headers={"User-Agent": UA, "Accept": "application/sparql-results+json"})
    with urllib.request.urlopen(req, timeout=60) as r:
        res = json.load(r)
    rows = [{k: b[k]["value"].rsplit("/", 1)[-1] if k == "item" else b[k]["value"] for k in b} for b in res["results"]["bindings"]]
    json.dump({"fetched": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()), "endpoint": EP, "labels": labels,
               "rows": rows}, sys.stdout, indent=1, ensure_ascii=False)


if __name__ == "__main__":
    main(*sys.argv[1:])
