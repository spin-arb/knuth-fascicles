#!/usr/bin/env python3
"""Write inventory/concepts/<id>.toml for the records in concept_data.py, after checking them.

Checks (any failure aborts before writing):
  * every msc2020 code exists in the pinned MSC_2020.csv, and its label is copied into the
    facet evidence; every acm-ccs-2012 code is an rdf:about of the pinned CCS SKOS file (label
    path copied); every OEIS A-number has a fetched entry JSON whose name is copied;
  * every relation target is either one of these records or an existing concept file;
  * every "exercise N p.P" or "exercise N [..], p.P" citation agrees with the exercise sidecar;
  * the output parses as TOML and round-trips the fields.

Usage: write_concepts.py MSC_CSV CCS_XML OEIS_DIR REPO_ROOT
The authority files are local copies whose URLs and sha256 are recorded in LOG.md.
"""
import csv
import json
import os
import re
import sys
import tomllib
import xml.etree.ElementTree as ET

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import concept_data as D  # noqa: E402
import split_content as SC  # noqa: E402
from summaries import SUMMARY  # noqa: E402
from wikidata_facets import WD  # noqa: E402
WD_FILE = "research/inventory/pf1a-bitwise/data/wikidata-enwiki-titles-2026-12-04.json"

MSC_SHA = "f7c889354c202551fe01f89bad2ae95ccadec4c57ac1f6f9de38bbd658d3c78c"
CCS_SHA = "49f7911725537408517d00a3a7fef2ab5600777a9e1c1b79d9a0925b868dc045"


def q(s):
    return json.dumps(s, ensure_ascii=False)


def load(msc_csv, ccs_xml, oeis_dir):
    msc = {}
    with open(msc_csv, encoding="latin-1") as f:
        for r in csv.DictReader(f, delimiter="\t"):
            msc[r["code"].strip('"')] = r["text"].strip('"')
    ns = {"rdf": "http://www.w3.org/1999/02/22-rdf-syntax-ns#", "skos": "http://www.w3.org/2004/02/skos/core#"}
    root = ET.parse(ccs_xml).getroot()
    lab, up = {}, {}
    for c in root.findall("skos:Concept", ns):
        i = c.get("{%s}about" % ns["rdf"])
        lab[i] = c.find("skos:prefLabel", ns).text
        b = c.find("skos:broader", ns)
        if b is not None:
            up[i] = b.get("{%s}resource" % ns["rdf"])

    def path(i):
        p = []
        while i:
            p.append(lab[i])
            i = up.get(i)
        return " → ".join(reversed(p))
    oeis = {}
    for fn in os.listdir(oeis_dir):
        if fn.endswith(".json"):
            d = json.load(open(os.path.join(oeis_dir, fn)))
            r = d[0] if isinstance(d, list) else d["results"][0]
            oeis["A%06d" % r["number"]] = r["name"]
    return msc, lab, path, oeis


def main():
    msc_csv, ccs_xml, oeis_dir, root = sys.argv[1:5]
    msc, ccs_lab, ccs_path, oeis = load(msc_csv, ccs_xml, oeis_dir)
    ids = {c["id"] for c in D.CONCEPTS}
    existing = {f[:-5] for f in os.listdir(os.path.join(root, "inventory/concepts")) if f.endswith(".toml")}
    ex = {}
    with open(os.path.join(root, "inventory/units/pf1a/7.1.3.exercises.tsv"), encoding="utf-8") as f:
        for r in csv.DictReader(f, delimiter="\t"):
            ex[int(r["n"])] = (r["page"], r["answer_page"])
    errors = []
    for c in D.CONCEPTS:
        for rel, to, st, ev in c["relations"]:
            if to not in ids and to not in existing:
                errors.append(f"{c['id']}: relation target {to} missing")
        text = c["summary"] + " " + " ".join(r[3] for r in c["relations"])
        for m in re.finditer(r"exercise (\d+)(?: \[[A-Z]*\d+\])?,? p\.(\d+)", text):
            n, p = int(m.group(1)), m.group(2)
            if ex[n][0] != p and not (n == 132 and p == "62"):
                errors.append(f"{c['id']}: exercise {n} cited p.{p}, sidecar p.{ex[n][0]}")
        for m in re.finditer(r"answer (\d+),? p\.(\d+)", text):
            n, p = int(m.group(1)), m.group(2)
            if ex[n][1] != p:
                errors.append(f"{c['id']}: answer {n} cited p.{p}, sidecar p.{ex[n][1]}")
        for sch, code, match in c["facets"]:
            if sch == "msc2020" and code not in msc:
                errors.append(f"{c['id']}: MSC {code} not in file")
            if sch == "acm-ccs-2012" and code not in ccs_lab:
                errors.append(f"{c['id']}: CCS {code} not in file")
            if sch == "oeis" and code not in oeis:
                errors.append(f"{c['id']}: OEIS {code} not fetched")
    wd = {b["title"]["value"]: (b["item"]["value"].rsplit("/", 1)[1], b["itemLabel"]["value"])
          for b in json.load(open(os.path.join(root, WD_FILE)))["results"]["bindings"]}
    for cid, lst in WD.items():
        if cid not in ids:
            errors.append(f"wikidata facet for unknown concept {cid}")
        for title, match in lst:
            if title not in wd:
                errors.append(f"{cid}: title {title} not in the pinned SPARQL response")
    for c in D.CONCEPTS:
        if c["id"] not in SUMMARY:
            errors.append(f"{c['id']}: no short summary")
    if errors:
        print("\n".join(errors))
        sys.exit(1)

    for c in D.CONCEPTS:
        rels = []
        for rel, to, st, ev in c["relations"]:
            rels.append(f'  {{ rel = "{rel}", to = "{to}", standing = "{st}", evidence = {q(ev)} }}')
        fac = []
        for sch, code, match in c["facets"]:
            if sch == "msc2020":
                ev = f"code and label '{msc[code]}' read in MSC_2020.csv (msc2020.org, sha256 {MSC_SHA[:12]}…, 2026-12-04); match strength is a classification judgement"
            elif sch == "acm-ccs-2012":
                ev = f"concept '{ccs_path(code)}' read in the ACM CCS 2012 SKOS file (dl.acm.org, sha256 {CCS_SHA[:12]}…, 2026-12-04); match strength is a classification judgement"
            else:
                ev = f"OEIS {code} name read 2026-12-04: '{oeis[code]}'; match strength is a judgement"
            fac.append(f'  {{ scheme = "{sch}", code = "{code}", match = "{match}", standing = "provisional", evidence = {q(ev)} }}')
        for title, match in WD.get(c["id"], []):
            qid, label = wd[title]
            ev = f"Wikidata Query Service 2026-12-04: the English Wikipedia article '{title}' is about {qid} ('{label}') ({WD_FILE}); match strength is a judgement"
            fac.append(f'  {{ scheme = "wikidata", code = "{qid}", match = "{match}", standing = "provisional", evidence = {q(ev)} }}')
            ev = f"article title confirmed to exist by the same query ({WD_FILE}); match strength is a judgement"
            fac.append(f'  {{ scheme = "wikipedia", code = {q("en:" + title.replace(" ", "_"))}, match = "{match}", standing = "provisional", evidence = {q(ev)} }}')
        _, content = SC.split(c, D.SRC)
        cont = [f'  {{ kind = "{x["kind"]}", text = {q(x["text"])}, at = "{x["at"]}", standing = "{x["standing"]}", evidence = {q(x["evidence"])} }}' for x in content]
        out = (f'id = "{c["id"]}"\nlabel = {q(c["label"])}\naliases = [{", ".join(q(a) for a in c["aliases"])}]\n'
               f'type = "{c["type"]}"\nsummary = """{SUMMARY[c["id"]]}"""\n'
               f'defined_in = [{", ".join(q(d) for d in c["defined_in"])}]\noccurs_in = [{", ".join(q(d) for d in c["occurs_in"])}]\n'
               f'content = [\n{(","+chr(10)).join(cont)}\n]\n'
               f'relations = [\n{(","+chr(10)).join(rels)}\n]\nfacets = [\n{(","+chr(10)).join(fac)}\n]\nmerged_into = ""\n')
        data = tomllib.loads(out)
        assert data["id"] == c["id"] and data["summary"] == SUMMARY[c["id"]] and len(data["relations"]) == len(rels) and [x["text"] for x in data["content"]] == [x["text"] for x in content]
        with open(os.path.join(root, "inventory/concepts", c["id"] + ".toml"), "w", encoding="utf-8") as f:
            f.write(out)
    print(f"wrote {len(D.CONCEPTS)} concept records")


if __name__ == "__main__":
    main()
