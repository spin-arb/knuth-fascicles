"""Fetch Wikidata candidates (label, description, birth/death year) for each query. Network, read-only."""
import csv, json, sys, time, urllib.error, urllib.parse, urllib.request
API = "https://www.wikidata.org/w/api.php?"
UA = {"User-Agent": "inventory-research-client/0.1"}
def get(params):
    for wait in (5, 15, 30, 60, 120):
        try:
            with urllib.request.urlopen(urllib.request.Request(API + urllib.parse.urlencode(params), headers=UA), timeout=30) as r:
                return json.load(r)
        except urllib.error.HTTPError as e:
            if e.code != 429:
                raise
            time.sleep(wait)
    raise SystemExit("rate limited")
def year(claims, p):
    for c in claims.get(p, []):
        v = c.get("mainsnak", {}).get("datavalue", {}).get("value", {})
        if isinstance(v, dict) and "time" in v:
            return v["time"][:5].lstrip("+")
    return ""
out = csv.writer(sys.stdout, delimiter="\t", lineterminator="\n")
out.writerow(["id", "query", "rank", "qid", "label", "description", "born", "died", "human"])
for row in csv.DictReader(open(sys.argv[1]), delimiter="\t"):
    s = get({"action": "wbsearchentities", "search": row["query"], "language": "en", "format": "json", "limit": 4, "type": "item"})
    qids = [x["id"] for x in s.get("search", [])]
    if not qids:
        out.writerow([row["id"], row["query"], 0, "", "", "", "", "", ""]); continue
    e = get({"action": "wbgetentities", "ids": "|".join(qids), "props": "labels|descriptions|claims", "languages": "en", "format": "json"})["entities"]
    for i, q in enumerate(qids, 1):
        d = e[q]; cl = d.get("claims", {})
        human = any(c.get("mainsnak", {}).get("datavalue", {}).get("value", {}).get("id") == "Q5" for c in cl.get("P31", []))
        out.writerow([row["id"], row["query"], i, q, d.get("labels", {}).get("en", {}).get("value", ""),
                      d.get("descriptions", {}).get("en", {}).get("value", ""), year(cl, "P569"), year(cl, "P570"), human])
    time.sleep(2)
