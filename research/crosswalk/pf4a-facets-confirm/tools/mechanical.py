"""Mechanical checks M1-M3 for the pf4a concept facets (see ../README.md).

usage: python3 -I mechanical.py REPO MSC_CSV CCS_XML OEIS_DIR OUT_TSV
OEIS_DIR holds A......json files (fetched separately); missing files make M3 'unfetched'.
"""
import csv, glob, json, os, re, sys, tomllib
import xml.etree.ElementTree as ET

repo, msc_path, ccs_path, oeis_dir, out = sys.argv[1:6]

def norm(s):
    s = s.replace("$", "").replace("\\", "")
    s = re.sub(r"\s+", " ", s).strip()
    return s

msc = {}
with open(msc_path, encoding="iso-8859-1", newline="") as f:
    r = csv.reader(f, delimiter="\t")
    head = next(r)
    for row in r:
        if row:
            msc[row[0].strip()] = (row[1], row[2] if len(row) > 2 else "")

NS = {"rdf": "http://www.w3.org/1999/02/22-rdf-syntax-ns#", "skos": "http://www.w3.org/2004/02/skos/core#"}
RDF_ABOUT = "{%s}about" % NS["rdf"]
RDF_RES = "{%s}resource" % NS["rdf"]
ccs_label, ccs_broader = {}, {}
for c in ET.parse(ccs_path).getroot().iter("{%s}Concept" % NS["skos"]):
    about = c.get(RDF_ABOUT)
    lab = c.find("skos:prefLabel", NS)
    ccs_label[about] = lab.text if lab is not None else None
    ccs_broader[about] = [b.get(RDF_RES) for b in c.findall("skos:broader", NS)]

def ccs_paths(code, depth=0):
    if depth > 12:
        return []
    bs = ccs_broader.get(code, [])
    if not bs:
        return [[ccs_label[code]]]
    return [p + [ccs_label[code]] for b in bs for p in ccs_paths(b, depth + 1)]

rows = []
for f in sorted(glob.glob(os.path.join(repo, "inventory/concepts/*.toml"))):
    d = tomllib.load(open(f, "rb"))
    if not (d.get("defined_in") or [""])[0].startswith("pf4a"):
        continue
    for i, x in enumerate(d.get("facets", [])):
        sch, code, ev = x["scheme"], x["code"], x.get("evidence", "")
        m1 = m2 = "n/a"; pinned = ""
        if sch == "msc2020":
            m1 = "pass" if code in msc else "FAIL"
            if code in msc:
                pinned = msc[code][0]
                q = re.search(r"label '([^']*)'", ev)
                m2 = "pass" if q and norm(q.group(1)) == norm(pinned) else "FAIL"
        elif sch == "acm-ccs-2012":
            m1 = "pass" if code in ccs_label else "FAIL"
            if code in ccs_label:
                paths = [" → ".join(p) for p in ccs_paths(code)]
                pinned = " | ".join(paths)
                q = re.search(r"concept '([^']*)'", ev)
                m2 = "pass" if q and q.group(1) in paths else "FAIL"
        elif sch == "oeis":
            p = os.path.join(oeis_dir, code + ".json")
            if os.path.exists(p):
                j = json.load(open(p))
                res = j if isinstance(j, list) else j.get("results") or []
                hit = [e for e in res if "A%06d" % e.get("number", -1) == code]
                m1 = "pass" if hit else "FAIL"
                if hit:
                    pinned = hit[0].get("name", "")
                    q = re.search(r"entry name '(.*?)'(?: read|;)", ev)
                    qt = q.group(1) if q else None
                    if qt == pinned:
                        m2 = "pass"
                    elif qt and pinned.startswith(qt.removesuffix("...").rstrip()):
                        m2 = "pass-prefix"  # the evidence quotes a truncated name
                    else:
                        m2 = "FAIL"
            else:
                m1 = m2 = "unfetched"
        else:
            continue
        rows.append([d["id"], str(i), sch, code, x["match"], x["standing"], m1, m2, pinned])

with open(out, "w") as f:
    f.write("concept\tfacet_index\tscheme\tcode\tmatch\tstanding\tM1_code\tM2_label\tpinned_label\n")
    for r in rows:
        f.write("\t".join(r) + "\n")
from collections import Counter
print(Counter((r[2], r[6], r[7]) for r in rows))
