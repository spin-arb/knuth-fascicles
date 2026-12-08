#!/usr/bin/env python3
"""Fetch Wikidata items by English Wikipedia title and by exact English label/alias.

Usage: lookup.py TITLES.txt LABELS.txt > data/wikidata-lookup.json
TITLES.txt: one enwiki title per line (spaces, not underscores). LABELS.txt: one string per line,
matched case-sensitively against rdfs:label@en and skos:altLabel@en.
One SPARQL request per file (Wikidata Query Service); prints the raw JSON results together.
Re-pinned from wikidata-oeis-7-2-2-backtracking: retries HTTP 429 (1 req/min outage rule) after 75 s, at most 4 tries.
"""
import json
import sys
import time
import urllib.error
import urllib.parse
import urllib.request

EP = "https://query.wikidata.org/sparql"
UA = "kf-crosswalk/0.1 (research inventory; low volume)"


def q(sparql):
    for k in range(4):
        try:
            return q1(sparql)
        except urllib.error.HTTPError as e:
            if e.code != 429 or k == 3:
                raise
            time.sleep(75)


def q1(sparql):
    url = EP + "?" + urllib.parse.urlencode({"query": sparql, "format": "json"})
    req = urllib.request.Request(url, headers={"User-Agent": UA, "Accept": "application/sparql-results+json"})
    with urllib.request.urlopen(req, timeout=60) as r:
        return json.load(r)


def lit(s):
    return '"' + s.replace("\\", "\\\\").replace('"', '\\"') + '"@en'


def main(tpath, lpath):
    titles = [t.strip() for t in open(tpath) if t.strip()]
    labels = [t.strip() for t in open(lpath) if t.strip()]
    by_title = q("""SELECT ?title ?item ?itemLabel ?desc ?redirectNote WHERE {
      VALUES ?title { %s }
      ?art schema:name ?title; schema:isPartOf <https://en.wikipedia.org/>; schema:about ?item .
      OPTIONAL { ?item schema:description ?desc FILTER(lang(?desc)='en') }
      SERVICE wikibase:label { bd:serviceParam wikibase:language "en". }
    }""" % " ".join(lit(t) for t in titles))
    time.sleep(65)
    by_label = q("""SELECT ?s ?item ?itemLabel ?desc ?enwiki WHERE {
      VALUES ?s { %s }
      { ?item rdfs:label ?s } UNION { ?item skos:altLabel ?s }
      OPTIONAL { ?item schema:description ?desc FILTER(lang(?desc)='en') }
      OPTIONAL { ?enwiki schema:about ?item; schema:isPartOf <https://en.wikipedia.org/> }
      SERVICE wikibase:label { bd:serviceParam wikibase:language "en". }
    }""" % " ".join(lit(t) for t in labels))
    json.dump({"fetched": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()), "endpoint": EP,
               "by_title": by_title, "by_label": by_label}, sys.stdout, indent=1, ensure_ascii=False)


if __name__ == "__main__":
    main(*sys.argv[1:])
