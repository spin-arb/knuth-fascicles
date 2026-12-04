#!/usr/bin/env python3
"""Re-verify every facet of this investigation's concept records against its authority.

msc2020: code present in the pinned MSC_2020.csv (path given as argv[2]); wikipedia: title resolves
to a page with a Wikidata item, and that item is the record's wikidata facet when it has one;
wikidata: the item's current English label equals the label saved at first retrieval; mathworld
and nist-dads: the page answers 200. Output JSON rows [concept, scheme, code, verdict].
Usage: reverify_facets.py IDS_FILE MSC_CSV > out.json
"""
import csv, io, json, sys, time, tomllib, urllib.parse, urllib.request
from urllib.error import HTTPError
UA = {"User-Agent": "knuth-inventory-research/0.1 (read-only research client)"}


def fetch(url):
    for i in range(8):
        try:
            return urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=30)
        except HTTPError as e:
            if e.code != 429:
                raise
            time.sleep(15 * (i + 1))
    raise SystemExit("rate-limited: " + url)


ids = [l.strip() for l in open(sys.argv[1]) if l.strip()]
msc = {r["code"] for r in csv.DictReader(io.StringIO(open(sys.argv[2], "rb").read().decode("latin-1")), delimiter="\t")}
recs = {i: tomllib.load(open(f"inventory/concepts/{i}.toml", "rb")) for i in ids}
saved = json.load(open("research/inventory/concepts-graph-traversal-matching/data/wikidata-entities.json"))
titles = sorted({f["code"][3:].replace("_", " ") for c in recs.values() for f in c["facets"] if f["scheme"] == "wikipedia"})
r = json.load(fetch("https://en.wikipedia.org/w/api.php?action=query&format=json&prop=pageprops&ppprop=wikibase_item&titles=" + urllib.parse.quote("|".join(titles))))
wpq = {p["title"].replace(" ", "_"): p.get("pageprops", {}).get("wikibase_item") for p in r["query"]["pages"].values()}
label = {}
for q in sorted({f["code"] for c in recs.values() for f in c["facets"] if f["scheme"] == "wikidata"}):
    e = list(json.load(fetch(f"https://www.wikidata.org/wiki/Special:EntityData/{q}.json"))["entities"].values())[0]
    label[q] = e["labels"]["en"]["value"]
    time.sleep(4)
rows = []
for i, c in recs.items():
    dq = [f["code"] for f in c["facets"] if f["scheme"] == "wikidata"]
    for f in c["facets"]:
        s, code = f["scheme"], f["code"]
        if s == "msc2020":
            v = code in msc
        elif s == "wikipedia":
            v = wpq.get(code[3:]) is not None and (not dq or wpq.get(code[3:]) in dq)
        elif s == "wikidata":
            v = label[code] == saved[code]["label"]
        elif s == "mathworld":
            v = fetch(f"https://mathworld.wolfram.com/{code}.html").status == 200
        elif s == "nist-dads":
            v = fetch(f"https://xlinux.nist.gov/dads/HTML/{code}.html").status == 200
        else:
            v = "not checkable here"
        rows.append([i, s, code, v])
json.dump(rows, sys.stdout, indent=0)
