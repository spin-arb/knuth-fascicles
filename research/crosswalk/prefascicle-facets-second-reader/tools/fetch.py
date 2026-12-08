"""Fetch (copied from printed-facets-second-reader) the Wikidata, Wikipedia and OEIS responses the second reading checks against.

usage: python3 -I fetch.py REPO OUTDIR
Reads data/population.txt, batches ids (Wikidata 50/request, Wikipedia 50 titles/request, OEIS one
per A-number, spaced 3 s) and writes raw JSON to OUTDIR (wd-N.json, wp-N.json, A......json).
"""
import json, os, subprocess, sys, time, tomllib, urllib.parse

repo, out = sys.argv[1:3]
os.makedirs(out, exist_ok=True)
pop = open(os.path.join(repo, "research/crosswalk/prefascicle-facets-second-reader/data/population.txt")).read().split()
q, w, o = set(), set(), set()
for f in pop:
    d = tomllib.load(open(os.path.join(repo, f), "rb"))
    for x in d.get("facets", []):
        if x["scheme"] == "wikidata":
            q.add(x["code"])
        if x["standing"] != "provisional":
            continue
        if x["scheme"] == "wikipedia":
            w.add(x["code"].removeprefix("en:").split("#")[0])
        if x["scheme"] == "oeis":
            o.add(x["code"])

UA = "knuth-fascicles-inventory/0.1 (research crosswalk; batch facet check)"
def get(url, path):
    if os.path.exists(path):
        return
    subprocess.run(["curl", "-sS", "-A", UA, "-o", path, url], check=True)
    time.sleep(3)

q = sorted(q); w = sorted(w)
for i in range(0, len(q), 50):
    ids = "|".join(q[i:i + 50])
    get("https://www.wikidata.org/w/api.php?action=wbgetentities&format=json&props=labels|descriptions|sitelinks&languages=en&sitefilter=enwiki&ids="
        + urllib.parse.quote(ids, safe="|"), os.path.join(out, f"wd-{i // 50}.json"))
for i in range(0, len(w), 50):
    ts = "|".join(t.replace("_", " ") for t in w[i:i + 50])
    get("https://en.wikipedia.org/w/api.php?action=query&format=json&prop=pageprops&ppprop=wikibase_item&redirects=1&titles="
        + urllib.parse.quote(ts, safe="|"), os.path.join(out, f"wp-{i // 50}.json"))
for a in sorted(o):
    get(f"https://oeis.org/search?q=id:{a}&fmt=json", os.path.join(out, a + ".json"))
print(len(q), len(w), len(o))
