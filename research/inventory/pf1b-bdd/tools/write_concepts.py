#!/usr/bin/env python3
"""Write the Section 7.1.4 concept records from concept_data.py.

Every MSC2020 code is looked up in the pinned MSC_2020.csv and every ACM CCS code in the pinned
SKOS file (its breadcrumb is rebuilt from skos:broader); an unknown code stops the run. OEIS names
come from data/oeis-entries-2026-12-04.tsv, Wikidata/Wikipedia from the Wikidata Query Service
answer in data/wikidata-enwiki-titles-2026-12-04.json. For the two records that already existed
(binary-decision-diagram, zero-suppressed-decision-diagram) earlier defined_in/occurs_in entries and
relations are kept; their unverified title-judgement Wikipedia facet is replaced by the checked one.

Usage: write_concepts.py MSC_2020.csv CCS.xml REPO_ROOT
"""
import csv
import json
import os
import re
import sys
import tomllib

sys.path.insert(0, os.path.dirname(__file__))
from concept_data import CONCEPTS, W, V  # noqa: E402

SRC = "sources/registry.tsv:fasc1b.ps.gz"
HERE = os.path.dirname(os.path.abspath(__file__))
DATA = os.path.join(HERE, "..", "data")
MSC_EV = "code and label '{}' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, 2026-12-04); match strength is a classification judgement"
CCS_EV = "concept '{}' read in the ACM CCS 2012 SKOS file (dl.acm.org, sha256 49f791172553…, 2026-12-04); match strength is a classification judgement"
WD_JSON = "research/inventory/pf1b-bdd/data/wikidata-enwiki-titles-2026-12-04.json"
OEIS_TSV = "research/inventory/pf1b-bdd/data/oeis-entries-2026-12-04.tsv"


def q(s):
    return json.dumps(s, ensure_ascii=False)


def load_msc(path):
    with open(path, encoding="latin-1") as f:  # the pinned file is Latin-1, tab-separated
        return {r["code"]: r["text"] for r in csv.DictReader(f, delimiter="\t")}


def load_ccs(path):
    x = open(path, encoding="utf-8").read()
    label, broader = {}, {}
    for m in re.finditer(r'<skos:Concept rdf:about="([^"]+)">(.*?)</skos:Concept>', x, re.S):
        cid, body = m.group(1), m.group(2)
        lab = re.search(r"<skos:prefLabel[^>]*>([^<]+)</skos:prefLabel>", body)
        label[cid] = lab.group(1) if lab else cid
        b = re.search(r'<skos:broader rdf:resource="([^"]+)"', body)
        if b:
            broader[cid] = b.group(1)
    def path(cid):
        out = []
        while cid in label:
            out.append(label[cid])
            cid = broader.get(cid, None)
        return " → ".join(reversed(out))
    return label, path


def main():
    msc_csv, ccs_xml, root = sys.argv[1:4]
    msc = load_msc(msc_csv)
    ccs_label, ccs_path = load_ccs(ccs_xml)
    oeis = {}
    with open(os.path.join(DATA, "oeis-entries-2026-12-04.tsv"), encoding="utf-8") as f:
        next(f)
        for line in f:
            a, name, vals = line.rstrip("\n").split("\t")
            oeis[a] = (name, vals)
    wd = {t: (qid, lab) for t, qid, lab in json.load(open(os.path.join(DATA, "wikidata-enwiki-titles-2026-12-04.json")))["rows"]}
    ids = {c["id"] for c in CONCEPTS}
    existing = {p[:-5] for p in os.listdir(os.path.join(root, "inventory", "concepts"))}
    for c in CONCEPTS:
        out = os.path.join(root, "inventory", "concepts", c["id"] + ".toml")
        old = tomllib.load(open(out, "rb")) if os.path.exists(out) else None
        defined_in = [W] + [d for d in (old or {}).get("defined_in", []) if d != W]
        occurs_in = list((old or {}).get("occurs_in", []))
        rels = []
        for r in (old or {}).get("relations", []):
            rels.append(r)
        for rel, to, page in c["rel"]:
            if to not in ids and to not in existing:
                sys.exit(f"{c['id']}: relation target {to} is not a concept")
            if any(r["rel"] == rel and r["to"] == to for r in rels):
                continue
            rels.append(dict(rel=rel, to=to, standing="observed", evidence=f"pf1b p.{page} ({SRC})"))
        facets = []
        for scheme, code, match in c["fac"]:
            if scheme == "msc2020":
                if code not in msc:
                    sys.exit(f"{c['id']}: MSC code {code} not in the pinned file")
                ev = MSC_EV.format(msc[code])
            elif scheme == "acm-ccs-2012":
                if code not in ccs_label:
                    sys.exit(f"{c['id']}: CCS concept {code} not in the pinned file")
                ev = CCS_EV.format(ccs_path(code))
            elif scheme == "oeis":
                name, vals = oeis[code]
                ev = f"OEIS {code} name read 2026-12-04: '{name}'; draft values among its terms: {vals} ({OEIS_TSV}); match strength is a judgement"
            else:
                sys.exit(f"unknown scheme {scheme}")
            facets.append(dict(scheme=scheme, code=code, match=match, standing="provisional", evidence=ev))
        if c["wiki"]:
            title, qid, match = c["wiki"]
            got = wd.get(title)
            if not got or got[0] != qid:
                sys.exit(f"{c['id']}: {title} -> {qid} not confirmed by {WD_JSON}")
            facets.append(dict(scheme="wikidata", code=qid, match=match, standing="provisional",
                               evidence=f"Wikidata Query Service 2026-12-04: the English Wikipedia article '{title}' is about {qid} ('{got[1]}') ({WD_JSON}); match strength is a judgement"))
            facets.append(dict(scheme="wikipedia", code="en:" + title.replace(" ", "_"), match=match, standing="provisional",
                               evidence=f"article title confirmed to exist by the same query ({WD_JSON}); match strength is a judgement"))
        aliases = list(dict.fromkeys((old or {}).get("aliases", []) + c["aliases"]))
        lines = [f"id = {q(c['id'])}", f"label = {q(c['label'])}", f"aliases = {q(aliases)}",
                 f"type = {q(c['type'])}", f'summary = """{c["summary"]}"""',
                 f"defined_in = {q(defined_in)}", f"occurs_in = {q(occurs_in)}", "content = ["]
        items = []
        for item in c["content"]:
            kind, page, text = item[:3]
            check = item[3] if len(item) > 3 else None
            err = item[4] if len(item) > 4 else None
            ev = f"{SRC} p.{page}" + (f"; {V} (line '{check}')" if check else "")
            if err:
                ev += f"; sources/knuth/errata/err4f1.textxt line {err[0]} (page 4f1.{err[1]})"
            items.append("  { " + ", ".join([f"kind = {q(kind)}", f"text = {q(text)}", f"at = {q(f'pf1b:p{page}')}",
                                              f"standing = {q('observed')}", f"evidence = {q(ev)}"]) + " }")
        lines.append(",\n".join(items))
        lines.append("]")
        lines.append("relations = [")
        lines.append(",\n".join("  { " + ", ".join(f"{k} = {q(r[k])}" for k in ("rel", "to", "standing", "evidence")) + " }" for r in rels))
        lines.append("]")
        lines.append("facets = [")
        lines.append(",\n".join("  { " + ", ".join(f"{k} = {q(f[k])}" for k in ("scheme", "code", "match", "standing", "evidence")) + " }" for f in facets))
        lines.append("]")
        lines.append(f"merged_into = {q((old or {}).get('merged_into', ''))}")
        text = "\n".join(lines) + "\n"
        tomllib.loads(text)
        open(out, "w", encoding="utf-8").write(text)
    print(f"wrote {len(CONCEPTS)} concept records")


if __name__ == "__main__":
    main()
