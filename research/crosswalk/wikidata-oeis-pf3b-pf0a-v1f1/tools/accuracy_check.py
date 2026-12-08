#!/usr/bin/env python3
"""Accuracy check (frozen rule): re-fetch a seeded sample of written facets and compare.

Usage: accuracy_check.py REPO_ROOT data/placements.tsv N SEED > data/accuracy-check.tsv
For each sampled placement: fetch Special:EntityData/<QID>.json afresh, and confirm that the
record's wikidata facet carries the placement's match, that its evidence quotes the fetched English
label, and that the fetched enwiki sitelink is the record's Wikipedia facet (when the item has one).
Also re-fetches every OEIS entry written (data/oeis-placements.tsv) by id and confirms that the
record's facet quotes its name and that its first 8 terms are the ones pinned in data/oeis-20261208.json.
"""
import csv
import json
import random
import sys
import time
import tomllib
import urllib.request

sys.path.insert(0, __file__.rsplit("/", 1)[0])
from lookup_pages import entity, retry  # noqa: E402

UA = "kf-crosswalk/0.1 (research inventory; low volume)"


def main(root, ppath, n, seed):
    rows = list(csv.DictReader(open(ppath), delimiter="\t"))
    sample = random.Random(int(seed)).sample(rows, int(n))
    w = csv.writer(sys.stdout, delimiter="\t", lineterminator="\n")
    w.writerow(["concept", "qid", "fetched_label", "fetched_enwiki", "label_in_evidence", "match_ok", "enwiki_facet_ok"])
    ok = 0
    for r in sample:
        e = retry(entity, r["qid"])
        rec = tomllib.load(open(f"{root}/inventory/concepts/{r['concept']}.toml", "rb"))
        f = [x for x in rec["facets"] if x["scheme"] == "wikidata" and x["code"] == r["qid"]][0]
        wp = {x["code"].split("#")[0] for x in rec["facets"] if x["scheme"] == "wikipedia"}
        art = "en:" + e["enwiki"].replace(" ", "_")
        a, b, c = f"'{e['label']}'" in f["evidence"], f["match"] == r["match"], (not e["enwiki"]) or art in wp
        ok += a and b and c
        w.writerow([r["concept"], r["qid"], e["label"], e["enwiki"], a, b, c])
        time.sleep(3)
    d = __file__.rsplit("/tools/", 1)[0] + "/data/"
    pinned = {h["A"]: h for q in json.load(open(d + "oeis-20261208.json"))["queries"] for h in q["hits"]}
    orows = list(csv.DictReader(open(d + "oeis-placements.tsv"), delimiter="\t"))
    for r in orows:
        A = r["A"]
        url = f"https://oeis.org/search?q=id:{A}&fmt=json"
        res = json.load(urllib.request.urlopen(urllib.request.Request(url, headers={"User-Agent": UA}), timeout=60))
        res = res if isinstance(res, list) else res.get("results", [])
        h = res[0]
        rec = tomllib.load(open(f"{root}/inventory/concepts/{r['concept']}.toml", "rb"))
        f = [x for x in rec["facets"] if x["scheme"] == "oeis" and x["code"] == A][0]
        a = h["name"] in f["evidence"] and h["data"].split(",")[:8] == pinned[A]["data"].split(",")[:8]
        ok += a
        w.writerow([r["concept"], A, h["name"][:60], "", a, f["match"] == r["match"], True])
        time.sleep(5)
    n = int(n) + len(orows)
    print(f"{ok}/{n} agree; {time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime())}", file=sys.stderr)


if __name__ == "__main__":
    main(*sys.argv[1:])
