#!/usr/bin/env python3
"""Accuracy check (frozen rule): re-fetch a seeded sample of written facets and compare.

Usage: accuracy_check.py REPO_ROOT data/placements.tsv N SEED > data/accuracy-check.tsv
For each sampled placement: fetch Special:EntityData/<QID>.json afresh, and confirm that the
record's wikidata facet carries the placement's match, that its evidence quotes the fetched English
label, and that the fetched enwiki sitelink is the record's Wikipedia facet (when the item has one).
Re-pinned from wikidata-oeis-7-2-2-backtracking; the OEIS part is dropped (no OEIS facet written here).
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
    print(f"{ok}/{int(n)} agree; {time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime())}", file=sys.stderr)


if __name__ == "__main__":
    main(*sys.argv[1:])
