"""Check A of the frozen rule: every facet against freshly fetched authorities.

usage: check.py FACETS.tsv MSC_2020.csv acm_ccs2012.xml WIKIDATA.json OEIS_DIR > check-a.tsv
Digests of the two files are checked against the pins before anything else."""
import csv, hashlib, json, re, sys, xml.etree.ElementTree as ET
facets, msc_p, ccs_p, wd_p, oeis_dir = sys.argv[1:6]
PIN = {msc_p: "f7c889354c202551fe01f89bad2ae95ccadec4c57ac1f6f9de38bbd658d3c78c",
       ccs_p: "49f7911725537408517d00a3a7fef2ab5600777a9e1c1b79d9a0925b868dc045"}
for p, h in PIN.items():
    got = hashlib.sha256(open(p, "rb").read()).hexdigest()
    if got != h:
        sys.exit(f"digest mismatch {p}: {got}")
def detex(s):
    s = re.sub(r"\$([^$]*)\$", r"\1", s)
    return re.sub(r"\\[a-z]+\{?|[{}]", "", s).strip()
msc = {r["code"]: r["text"] for r in csv.DictReader(open(msc_p, encoding="latin-1"), delimiter="\t")}
NS = {"skos": "http://www.w3.org/2004/02/skos/core#", "rdf": "http://www.w3.org/1999/02/22-rdf-syntax-ns#"}
A = "{%s}about" % NS["rdf"]; R = "{%s}resource" % NS["rdf"]
ccs, narrower = {}, {}
for c in ET.parse(ccs_p).getroot().iter("{%s}Concept" % NS["skos"]):
    i = c.get(A)
    ccs[i] = c.find("skos:prefLabel", NS).text
    narrower[i] = {n.get(R) for n in c.findall("skos:narrower", NS)}
wd = json.load(open(wd_p))["items"]
rows = list(csv.DictReader(open(facets), delimiter="\t"))
w = csv.writer(sys.stdout, delimiter="\t", lineterminator="\n")
w.writerow(["concept", "scheme", "code", "match", "check_a", "detail"])
for r in rows:
    s, code, ev = r["scheme"], r["code"], r["evidence"]
    q = re.findall(r"'([^']*)'", ev)
    probs = []
    if r["standing"] != "provisional":
        probs.append("standing " + r["standing"])
    if s == "msc2020":
        if code not in msc:
            probs.append("code absent")
        elif not q or detex(msc[code]) != q[0]:
            probs.append(f"label {msc[code]!r} vs quoted {q[:1]}")
        if r["match"] == "exactMatch":
            probs.append("exactMatch to MSC")
    elif s == "acm-ccs-2012":
        parts = code.split(".")
        ids = [".".join(parts[:k]) for k in range(1, len(parts) + 1)]
        if any(i not in ccs for i in ids):
            probs.append("id absent: " + ",".join(i for i in ids if i not in ccs))
        else:
            if any(ids[k + 1] not in narrower[ids[k]] for k in range(len(ids) - 1)):
                probs.append("not a narrower chain")
            chain = " → ".join(ccs[i] for i in ids)
            if not q or q[0] != chain:
                probs.append(f"path {chain!r} vs quoted {q[:1]}")
        if r["match"] == "exactMatch":
            probs.append("exactMatch to CCS")
    elif s == "wikidata":
        it = wd.get(code)
        if not it:
            probs.append("not fetched")
        else:
            if it["returned_id"] != code:
                probs.append("redirect to " + it["returned_id"])
            if "Q4167410" in it["p31"]:
                probs.append("disambiguation page")
            ql = re.findall(r"\('(.*?)'\)", ev)  # the label quoted as (' ... ')
            if it["label_en"] not in ql:
                probs.append(f"label {it['label_en']!r} not among quoted {ql}")
            m = re.search(r"article '(.*?)' is about", ev)
            if m and m.group(1) != it["enwiki"]:
                probs.append(f"enwiki {it['enwiki']!r} vs quoted article {m.group(1)!r}")
    elif s == "wikipedia":
        qs = re.findall(r"\bQ\d+", ev)
        title = code.removeprefix("en:")
        if not qs:
            probs.append("no QID cited")
        elif not any(wd.get(x, {}).get("enwiki") == title for x in qs):
            probs.append(f"no cited QID {qs} has enwiki {title!r}")
    elif s == "oeis":
        try:
            e = json.load(open(f"{oeis_dir}/{code}.json"))
            e = e[0] if isinstance(e, list) else e.get("results", [e])[0]
            if not q or e["name"] != q[0]:
                probs.append(f"name {e['name']!r} vs quoted {q[:1]}")
        except FileNotFoundError:
            probs.append("entry not read")
    else:
        probs.append("unknown scheme")
    w.writerow([r["concept"], s, code, r["match"], "fail" if probs else "pass", "; ".join(probs)])
