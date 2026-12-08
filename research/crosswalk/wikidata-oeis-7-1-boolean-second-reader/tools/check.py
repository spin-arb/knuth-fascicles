"""Mechanical second-reader check of the #161 Wikidata, Wikipedia and OEIS facets.

usage: python3 -I tools/check.py REPO_ROOT > data/check-a.tsv
Reads every facet in the concept files of data/concepts.txt whose evidence cites
research/crosswalk/wikidata-oeis-7-1-boolean/ and compares it with this reader's own answers:
data/wikidata-items-2026-12-08.json (Query Service) and data/oeis/A*.json (OEIS JSON).
OEIS terms are compared with the record's stated values from the first reader's placements file
(which quotes the record), with the stated shift, by this script, not by the first reader's tool.
"""
import json, sys, tomllib, os, csv
root = sys.argv[1]
here = os.path.join(root, "research/crosswalk/wikidata-oeis-7-1-boolean-second-reader")
first = "research/crosswalk/wikidata-oeis-7-1-boolean/"
wd = {}
for b in json.load(open(os.path.join(here, "data/wikidata-items-2026-12-08.json")))["results"]["bindings"]:
    q = b["item"]["value"].rsplit("/", 1)[1]
    art = b.get("article", {}).get("value")
    title = None
    if art:
        from urllib.parse import unquote
        title = "en:" + unquote(art.rsplit("/wiki/", 1)[1])
    wd[q] = dict(label=b.get("label", {}).get("value"), desc=b.get("desc", {}).get("value"), enwiki=title)
oeis_place = {(r["concept"], r["A"]): r for r in csv.DictReader(open(os.path.join(root, first, "data/oeis-placements.tsv")), delimiter="\t")}
print("concept\tscheme\tcode\tmatch\tcheck\tdetail")
n = ok = 0
for c in open(os.path.join(here, "data/concepts.txt")).read().split():
    rec = tomllib.load(open(os.path.join(root, "inventory/concepts", c + ".toml"), "rb"))
    for f in rec.get("facets", []):
        if first not in f.get("evidence", ""):
            continue
        n += 1
        s, code = f["scheme"], f["code"]
        if s == "wikidata":
            e = wd.get(code)
            good = bool(e and e["label"])
            detail = f"label={e and e['label']!r}; desc={e and e['desc']!r}"
        elif s == "wikipedia":
            hits = [q for q, e in wd.items() if e["enwiki"] and e["enwiki"].replace("_", " ") == code.replace("_", " ")]
            mates = [g["code"] for g in rec["facets"] if g["scheme"] == "wikidata" and first in g.get("evidence", "")]
            good = any(q in mates for q in hits)
            detail = f"sitelink of {hits}; record's #161 QIDs {mates}"
        elif s == "oeis":
            j = json.load(open(os.path.join(here, "data/oeis", code + ".json")))
            j = j[0] if isinstance(j, list) else j["results"][0]
            terms = [int(t) for t in j["data"].split(",")]
            off = int(str(j["offset"]).split(",")[0])
            p = oeis_place[(c, code)]
            want = [int(t) for t in p["terms"].split(",")]
            n0, shift = int(p["n0"]), int(p["shift"])
            start = n0 + shift - off
            got = terms[start:start + len(want)]
            good = got == want and start >= 0 and j["number"] == int(code[1:])
            detail = f"name={j['name']!r}; offset={off}; record n0={n0} shift={shift}; entry terms {got} vs record {want}"
        else:
            good, detail = False, "unexpected scheme"
        ok += good
        print(f"{c}\t{s}\t{code}\t{f['match']}\t{'found' if good else 'MISMATCH'}\t{detail}")
print(f"# {ok}/{n} found", file=sys.stderr)
