"""Candidates by exact English label or alias, humans only, via the Wikidata SPARQL endpoint. Read-only.
(The wbsearchentities API answered 429 throughout this session.)"""
import csv, json, sys, time, urllib.parse, urllib.request
EP = "https://query.wikidata.org/sparql"
UA = {"User-Agent": "inventory-research-client/0.1", "Accept": "application/sparql-results+json"}
rows = list(csv.DictReader(open(sys.argv[1]), delimiter="\t"))
out = csv.writer(sys.stdout, delimiter="\t", lineterminator="\n")
out.writerow(["id", "query", "qid", "label", "description", "born", "died"])
for i in range(0, len(rows), 70):
    chunk = rows[i:i + 70]
    values = " ".join('("%s" "%s"@en)' % (r["id"], r["query"].replace('"', '')) for r in chunk)
    q = """SELECT ?id ?name ?item ?label ?desc (YEAR(MIN(?b)) AS ?born) (YEAR(MIN(?d)) AS ?died) WHERE {
      VALUES (?id ?name) { %s }
      { ?item rdfs:label ?name } UNION { ?item skos:altLabel ?name }
      ?item wdt:P31 wd:Q5 .
      OPTIONAL { ?item rdfs:label ?label FILTER(LANG(?label)="en") }
      OPTIONAL { ?item schema:description ?desc FILTER(LANG(?desc)="en") }
      OPTIONAL { ?item wdt:P569 ?b } OPTIONAL { ?item wdt:P570 ?d }
    } GROUP BY ?id ?name ?item ?label ?desc""" % values
    req = urllib.request.Request(EP + "?" + urllib.parse.urlencode({"query": q}), headers=UA)
    with urllib.request.urlopen(req, timeout=90) as r:
        res = json.load(r)["results"]["bindings"]
    got = set()
    for b in sorted(res, key=lambda b: b["id"]["value"]):
        g = lambda k: b.get(k, {}).get("value", "")
        got.add(g("id"))
        out.writerow([g("id"), g("name"), g("item").rsplit("/", 1)[-1], g("label"), g("desc"), g("born"), g("died")])
    for r in chunk:
        if r["id"] not in got:
            out.writerow([r["id"], r["query"], "", "", "", "", ""])
    time.sleep(2)
