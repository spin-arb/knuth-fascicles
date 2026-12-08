#!/usr/bin/env python3
"""Check (a): every v4a item locator in locators.tsv is an item of the v4a unit record with the same
draft_item and page as items.tsv; the item's letter agrees with the concept's label when the concept
is an algorithm/theorem record. Usage: check_items.py REPO_ROOT LOCATORS_TSV OUT_TSV"""
import csv, os, re, sys, tomllib
root, loc, out = sys.argv[1:4]
rows = []
for r in csv.DictReader(open(loc), delimiter="\t"):
    pl = r["printed_locator"]
    if pl.count(":") != 2:
        continue
    sec = pl.split(":")[1]
    unit = tomllib.load(open(os.path.join(root, f"inventory/units/v4a/{sec}.toml"), "rb"))
    it = next((i for k, v in unit.items() if isinstance(v, list) for i in v if isinstance(i, dict) and i.get("id") == pl), None)
    if it is None:  # exercises live in the unit's exercises table
        ex = {e["item"]: e for e in csv.DictReader(open(os.path.join(root, f"inventory/units/v4a/{sec}.exercises.tsv")), delimiter="\t")}
        if pl in ex:
            it = {"label": f"exercise {ex[pl]['n']}", "draft_item": ex[pl]["draft_item"], "page": ex[pl]["page"]}
    c = tomllib.load(open(os.path.join(root, f"inventory/concepts/{r['concept']}.toml"), "rb"))
    di = re.search(r"item alignment (\S+) ->", r["basis"]).group(1)
    pg = re.search(r"printed p\.(\S+)", r["basis"]).group(1)
    ok_unit = bool(it) and it.get("draft_item") == di and str(it.get("page")) == pg
    lab = c["label"]
    m = re.match(r"(Algorithm|Theorem|Lemma|Corollary) [0-9.]*([A-Z])\b", lab) if re.match(r"(algorithm|theorem)-", r["concept"]) else None
    tag = pl.split(":")[2]
    ok_label = "n/a (occurrence)" if not m else ("agree" if tag.split("-")[1] == m.group(2) and tag[0] == m.group(1)[0].lower() else "check")
    rows.append([r["concept"], pl, di, pg, it.get("label", "") if it else "MISSING", lab, "agree" if ok_unit else "disagree", ok_label])
with open(out, "w") as f:
    f.write("concept\tv4a_item\tdraft_item\tprinted_page\tunit_label\tconcept_label\tunit_record\tlabel\n")
    for x in rows: f.write("\t".join(x) + "\n")
from collections import Counter
print(len(rows), Counter(x[6] for x in rows), Counter(x[7] for x in rows))
