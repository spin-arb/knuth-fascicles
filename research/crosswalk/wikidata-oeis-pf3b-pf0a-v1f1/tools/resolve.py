#!/usr/bin/env python3
"""Resolve enwiki titles (following redirects) to their Wikidata items, then fetch each item.

Usage: resolve.py TITLES.txt > data/resolved.json
Step 1: Wikidata Query Service, one SPARQL request: items whose enwiki sitelink is exactly the title
(sitelinks are never redirects), with English label, description and P31 values.
Step 2: titles with no exact sitelink go through Special:ItemByTitle/enwiki/<title>, which follows
enwiki redirects; the item it lands on is fetched and its sitelink kept, so a redirect is visible as
title != sitelink. (The enwiki Action API answered HTTP 429 on 2026-12-08T13:05Z.)
"""
import json
import sys
import time
import urllib.parse
import urllib.request

UA = "kf-crosswalk/0.1 (research inventory; low volume)"
WP = "https://en.wikipedia.org/w/api.php"
EP = "https://query.wikidata.org/sparql"


def get(url, accept="application/json"):
    req = urllib.request.Request(url, headers={"User-Agent": UA, "Accept": accept})
    with urllib.request.urlopen(req, timeout=60) as r:
        return json.load(r)


def main(tpath):
    sys.path.insert(0, __file__.rsplit("/", 1)[0])
    import lookup_pages
    titles = [t.strip() for t in open(tpath) if t.strip()]
    out = {"fetched": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()), "endpoints": [EP,
           "https://www.wikidata.org/wiki/Special:ItemByTitle/enwiki/", "https://www.wikidata.org/wiki/Special:EntityData/"],
           "titles": {}, "items": {}}
    lit = lambda t: '"' + t.replace("\\", "\\\\").replace('"', '\\"') + '"@en'
    sparql = """SELECT ?title ?item ?label ?desc (GROUP_CONCAT(DISTINCT ?inst; separator='|') AS ?p31) WHERE {
      VALUES ?title { %s }
      ?a schema:name ?title; schema:isPartOf <https://en.wikipedia.org/>; schema:about ?item .
      OPTIONAL { ?item rdfs:label ?label FILTER(lang(?label)='en') }
      OPTIONAL { ?item schema:description ?desc FILTER(lang(?desc)='en') }
      OPTIONAL { ?item wdt:P31 ?inst } } GROUP BY ?title ?item ?label ?desc""" % " ".join(lit(t) for t in titles)
    res = get(EP + "?" + urllib.parse.urlencode({"query": sparql, "format": "json"}), "application/sparql-results+json")
    for b in res["results"]["bindings"]:
        q = b["item"]["value"].rsplit("/", 1)[-1]
        t = b["title"]["value"]
        out["titles"][t] = {"item": q, "via": "sitelink"}
        out["items"][q] = {"label": b.get("label", {}).get("value", ""), "desc": b.get("desc", {}).get("value", ""),
                           "enwiki": t, "p31": [x.rsplit("/", 1)[-1] for x in b.get("p31", {}).get("value", "").split("|") if x]}
    for t in titles:
        if t in out["titles"]:
            continue
        q = lookup_pages.retry(lookup_pages.item_by_title, t)
        time.sleep(3)
        out["titles"][t] = {"item": q or "", "via": "ItemByTitle"}
        if q and q not in out["items"]:
            e = lookup_pages.retry(lookup_pages.entity, q)
            time.sleep(3)
            out["items"][q] = {"label": e["label"], "desc": e["description"], "enwiki": e["enwiki"], "p31": [],
                               "lastrevid": e["lastrevid"]}
    json.dump(out, sys.stdout, indent=1, ensure_ascii=False, sort_keys=True)


if __name__ == "__main__":
    main(*sys.argv[1:])
