#!/usr/bin/env python3
"""Write inventory/concepts/<id>.toml for the records in mc_data.py, after checking them.

Adapted from research/inventory/concepts-satisfiability/tools/write_sat.py (range pp.77-95; existing
facets are all kept and a new facet is added only when its scheme and code are not already present;
non-MSC/CCS facets carry their own evidence).

Checks (any failure aborts before writing):
  * every msc2020 code is a row of the pinned MSC_2020.csv and every acm-ccs-2012 code an
    rdf:about of the pinned CCS SKOS file (both digests checked); their labels go into the evidence;
  * every relation target is one of these records or an existing concept file;
  * every content page lies in the frozen range pp.27-77 and every kind is in the schema;
  * the output parses as TOML and round-trips the content texts.
Existing records (stubs from Knuth's programs page) are merged: their defined_in/occurs_in
entries, relations and non-MSC facets are kept; their unverified MSC facets are replaced.

Usage: write_mc.py MSC_CSV CCS_XML REPO_ROOT
"""
import csv
import hashlib
import json
import os
import sys
import tomllib
import xml.etree.ElementTree as ET

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import mc_data as D  # noqa: E402

MSC_SHA = "f7c889354c202551fe01f89bad2ae95ccadec4c57ac1f6f9de38bbd658d3c78c"
CCS_SHA = "49f7911725537408517d00a3a7fef2ab5600777a9e1c1b79d9a0925b868dc045"
KINDS = {"definition", "contract", "method", "invariant", "formula", "theorem", "proof", "assumption",
         "cost", "data", "construction", "example", "limitation", "history"}
LO, HI = 77, 95


def q(s):
    return json.dumps(s, ensure_ascii=False)


def sha(path):
    return hashlib.sha256(open(path, "rb").read()).hexdigest()


def load(msc_csv, ccs_xml):
    if sha(msc_csv) != MSC_SHA or sha(ccs_xml) != CCS_SHA:
        sys.exit("authority file digest mismatch")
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
    return msc, lab, path


def rel_entry(rel, to, where):
    if where.startswith("judgement"):
        return {"rel": rel, "to": to, "standing": "provisional", "evidence": where}
    return {"rel": rel, "to": to, "standing": "observed", "evidence": f"{where} ({D.SRC})"}


def fmt_inline(d):
    return "{ " + ", ".join(f"{k} = {q(v)}" for k, v in d.items()) + " }"


def main():
    msc_csv, ccs_xml, root = sys.argv[1:4]
    msc, ccs_lab, ccs_path = load(msc_csv, ccs_xml)
    cdir = os.path.join(root, "inventory/concepts")
    ids = [c["id"] for c in D.CONCEPTS]
    errors = [f"duplicate id {i}" for i in set(ids) if ids.count(i) > 1]
    existing = {f[:-5] for f in os.listdir(cdir) if f.endswith(".toml")}
    for c in D.CONCEPTS:
        for rel, to, where in c["relations"]:
            if to not in ids and to not in existing:
                errors.append(f"{c['id']}: relation target {to} missing")
        for item in c["content"]:
            kind, page = item[0], item[1]
            if kind not in KINDS:
                errors.append(f"{c['id']}: content kind {kind}")
            if not LO <= page <= HI:
                errors.append(f"{c['id']}: page {page} outside the frozen range")
        for sch, code, match, *_ in c["facets"]:
            if sch == "msc2020" and code not in msc:
                errors.append(f"{c['id']}: MSC {code} not in file")
            if sch == "acm-ccs-2012" and code not in ccs_lab:
                errors.append(f"{c['id']}: CCS {code} not in file")
    if errors:
        print("\n".join(errors))
        sys.exit(1)

    for c in D.CONCEPTS:
        path = os.path.join(cdir, c["id"] + ".toml")
        old = tomllib.load(open(path, "rb")) if os.path.exists(path) else None
        defined = [D.U] + [x for x in (old or {}).get("defined_in", []) if x != D.U]
        occurs = list(dict.fromkeys(list((old or {}).get("occurs_in", [])) + c["occurs_in"]))
        prior = [old["label"]] if old and old["label"] != c["label"] else []
        aliases = list(dict.fromkeys(list((old or {}).get("aliases", [])) + prior + c["aliases"]))
        rels = [rel_entry(*r) for r in c["relations"]]
        seen = {(r["rel"], r["to"]) for r in rels}
        for r in (old or {}).get("relations", []):
            if (r["rel"], r["to"]) not in seen:
                rels.append(r)
        fac = list((old or {}).get("facets", []))
        have = {(f["scheme"], f["code"]) for f in fac}
        for sch, code, match, *extra in c["facets"]:
            if (sch, code) in have:
                continue
            if sch == "msc2020":
                ev = (f"code and label '{msc[code]}' read in MSC_2020.csv (msc2020.org, sha256 {MSC_SHA[:12]}…, "
                      f"2026-12-08); match strength is a classification judgement")
            elif sch == "acm-ccs-2012":
                ev = (f"concept '{ccs_path(code)}' read in the ACM CCS 2012 SKOS file (dl.acm.org, sha256 "
                      f"{CCS_SHA[:12]}…, 2026-12-08); match strength is a classification judgement")
            else:
                ev = extra[0]
            fac.append({"scheme": sch, "code": code, "match": match, "standing": "provisional", "evidence": ev})
            have.add((sch, code))
        content = []
        for item in c["content"]:
            kind, page, text = item[0], item[1], item[2]
            content.append({"kind": kind, "text": text, "at": f"pf6a:p{page}", "standing": "observed",
                            "evidence": f"{D.SRC} p.{page}"})
        label = c["label"]
        out = (f'id = "{c["id"]}"\nlabel = {q(label)}\naliases = [{", ".join(q(a) for a in aliases)}]\n'
               f'type = "{c["type"]}"\nsummary = """{c["summary"]}"""\n'
               f'defined_in = [{", ".join(q(d) for d in defined)}]\noccurs_in = [{", ".join(q(d) for d in occurs)}]\n'
               f'content = [\n' + ",\n".join("  " + fmt_inline(x) for x in content) + "\n]\n"
               f'relations = [\n' + ",\n".join("  " + fmt_inline(x) for x in rels) + "\n]\n"
               f'facets = [\n' + ",\n".join("  " + fmt_inline(x) for x in fac) + "\n]\n"
               f'merged_into = ""\n')
        data = tomllib.loads(out)
        assert data["id"] == c["id"] and [x["text"] for x in data["content"]] == [x["text"] for x in content]
        with open(path, "w", encoding="utf-8") as f:
            f.write(out)
    print(f"wrote {len(D.CONCEPTS)} concept records")


if __name__ == "__main__":
    main()
