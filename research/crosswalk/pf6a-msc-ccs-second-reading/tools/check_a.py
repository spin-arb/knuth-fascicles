"""Check A: every MSC2020 and ACM CCS 2012 facet of the pf6a concepts against the pinned files.

usage: check_a.py CONCEPT_LIST MSC_2020.csv acm_ccs2012.xml > data/check-a.tsv
CONCEPT_LIST names the concept record files, one per line. The two authority files' digests are
checked against the pins in inventory/vocabularies/msc2020/README.md and the CCS evidence strings
before anything else. For MSC: the code is a row, the quoted label equals the row's text (TeX
markup removed), and the description field is printed for the scope reading of check B. For CCS:
every dotted prefix is a skos:Concept, each a skos:narrower child of the one before, and the
quoted path equals the chain of prefLabels; the scopeNote (if any) and the narrower children
are printed for check B."""
import csv, hashlib, re, sys, tomllib, xml.etree.ElementTree as ET
lst, msc_p, ccs_p = sys.argv[1:4]
PIN = {msc_p: "f7c889354c202551fe01f89bad2ae95ccadec4c57ac1f6f9de38bbd658d3c78c",
       ccs_p: "49f7911725537408517d00a3a7fef2ab5600777a9e1c1b79d9a0925b868dc045"}
for p, h in PIN.items():
    got = hashlib.sha256(open(p, "rb").read()).hexdigest()
    if got != h:
        sys.exit(f"digest mismatch {p}: {got}")
def detex(s):
    s = re.sub(r"\$([^$]*)\$", r"\1", s)
    return re.sub(r"\\[a-z]+\{?|[{}]", "", s).strip()
msc = {r["code"]: r for r in csv.DictReader(open(msc_p, encoding="latin-1"), delimiter="\t")}
NS = {"skos": "http://www.w3.org/2004/02/skos/core#", "rdf": "http://www.w3.org/1999/02/22-rdf-syntax-ns#"}
A = "{%s}about" % NS["rdf"]; R = "{%s}resource" % NS["rdf"]
ccs, narrower = {}, {}
for c in ET.parse(ccs_p).getroot().iter("{%s}Concept" % NS["skos"]):
    i = c.get(A)
    ccs[i] = c.find("skos:prefLabel", NS).text
    narrower[i] = {n.get(R) for n in c.findall("skos:narrower", NS)}
w = csv.writer(sys.stdout, delimiter="\t", lineterminator="\n")
w.writerow(["concept", "scheme", "code", "match", "standing", "check_a", "authority_label", "scope"])
for f in open(lst).read().split():
    d = tomllib.load(open(f, "rb"))
    for x in d.get("facets", []):
        s, code, ev = x["scheme"], x["code"], x.get("evidence", "")
        if s not in ("msc2020", "acm-ccs-2012"):
            continue
        q = re.findall(r"'([^']*)'", ev)
        probs, label, scope = [], "", ""
        if s == "msc2020":
            if code not in msc:
                probs.append("code absent")
            else:
                label = detex(msc[code]["text"]); scope = detex(msc[code].get("description") or "")
                if not q or label != q[0]:
                    probs.append(f"label vs quoted {q[:1]}")
        else:
            parts = code.split(".")
            ids = [".".join(parts[:k]) for k in range(1, len(parts) + 1)]
            if any(i not in ccs for i in ids):
                probs.append("id absent")
            else:
                if any(ids[k + 1] not in narrower[ids[k]] for k in range(len(ids) - 1)):
                    probs.append("not a narrower chain")
                label = " → ".join(ccs[i] for i in ids)
                if not q or q[0] != label:
                    probs.append(f"path vs quoted {q[:1]}")
                scope = "narrower: " + "; ".join(sorted(ccs[n] for n in narrower[ids[-1]] if n in ccs))
        if x["match"] == "exactMatch":
            probs.append("exactMatch to " + s)
        w.writerow([d["id"], s, code, x["match"], x["standing"], "; ".join(probs) or "ok", label, scope[:400]])
