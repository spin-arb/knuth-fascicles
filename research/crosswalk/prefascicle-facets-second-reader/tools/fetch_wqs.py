"""Fetch Wikidata items (Query Service), Wikipedia pageprops and OEIS entries for the population.

usage: python3 -I fetch_wqs.py REPO OUTDIR
Writes wqs.json (label, English description, enwiki sitelink, owl:sameAs redirect for every Wikidata
id on the population files), wp-N.json (pageprops, 50 titles per request) and A......json.
"""
import json, os, subprocess, sys, time, tomllib, urllib.parse
repo, out = sys.argv[1:3]
os.makedirs(out, exist_ok=True)
pop = open(os.path.join(repo, "research/crosswalk/prefascicle-facets-second-reader/data/population.txt")).read().split()
q, w, o = set(), set(), set()
for f in pop:
    for x in tomllib.load(open(os.path.join(repo, f), "rb")).get("facets", []):
        if x["scheme"] == "wikidata":
            q.add(x["code"])
        if x["standing"] != "provisional":
            continue
        if x["scheme"] == "wikipedia":
            w.add(x["code"].removeprefix("en:").split("#")[0])
        if x["scheme"] == "oeis":
            o.add(x["code"])
UA = "knuth-fascicles-inventory/0.1 (research crosswalk; batch facet check)"
def get(url, path, data=None):
    if os.path.exists(path):
        return
    cmd = ["curl", "-sS", "-A", UA, "-o", path]
    if data:
        cmd += ["-H", "Accept: application/sparql-results+json", "--data-urlencode", "query=" + data]
    subprocess.run(cmd + [url], check=True)
    time.sleep(3)
vals = " ".join("wd:" + x for x in sorted(q))
sparql = ("SELECT ?item ?label ?desc ?article ?redir WHERE { VALUES ?item { %s } "
          "OPTIONAL { ?item rdfs:label ?label FILTER(LANG(?label)='en') } "
          "OPTIONAL { ?item schema:description ?desc FILTER(LANG(?desc)='en') } "
          "OPTIONAL { ?article schema:about ?item ; schema:isPartOf <https://en.wikipedia.org/> } "
          "OPTIONAL { ?item owl:sameAs ?redir } }") % vals
get("https://query.wikidata.org/sparql", os.path.join(out, "wqs.json"), sparql)
w = sorted(w)
for i in range(0, len(w), 50):
    ts = "|".join(t.replace("_", " ") for t in w[i:i + 50])
    get("https://en.wikipedia.org/w/api.php?action=query&format=json&prop=pageprops&ppprop=wikibase_item&redirects=1&titles="
        + urllib.parse.quote(ts, safe="|"), os.path.join(out, f"wp-{i // 50}.json"))
for a in sorted(o):
    get(f"https://oeis.org/search?q=id:{a}&fmt=json", os.path.join(out, a + ".json"))
print(len(q), len(w), len(o))
