#!/usr/bin/env python3
"""Verify data/proposals.tsv against the authorities and write the facets into the concept records.

Usage (from the repository root):
  python3 -I research/crosswalk/facetless-first-placements/tools/apply.py [--check]

MSC2020 and ACM CCS are read from the digest-checked files in sources/cache/ (see LOG.md);
Wikidata and OEIS from the saved answers in data/. A proposal whose code is not found is an
error and nothing is written. --check verifies only.
"""
import csv, hashlib, json, os, re, sys
import xml.etree.ElementTree as ET

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(HERE)))
REL = os.path.relpath(HERE, ROOT)
DATE = "2026-12-07"
MSC_SHA = "f7c889354c202551fe01f89bad2ae95ccadec4c57ac1f6f9de38bbd658d3c78c"
CCS_SHA = "49f7911725537408517d00a3a7fef2ab5600777a9e1c1b79d9a0925b868dc045"
WD_FILES = ["wikidata-enwiki-titles-2026-12-07.json", "wikidata-enwiki-titles-2-2026-12-07.json"]
# numbers a pinned TAOCP source prints, which the OEIS entry must list (see proposals basis)
OEIS_TERMS = {"A023052": [153, 370, 371, 407, 8208], "A001147": [7905853580625]}


def sha(p):
    return hashlib.sha256(open(p, "rb").read()).hexdigest()


def load():
    msc_p = os.path.join(ROOT, "sources/cache/MSC_2020.csv")
    ccs_p = os.path.join(ROOT, "sources/cache/acm_ccs2012.xml")
    assert sha(msc_p) == MSC_SHA, "MSC2020 digest mismatch"
    assert sha(ccs_p) == CCS_SHA, "ACM CCS digest mismatch"
    msc = {}
    with open(msc_p, encoding="latin-1") as f:
        for r in csv.DictReader(f, delimiter="\t"):
            msc[r["code"].strip('"')] = r["text"].strip('"')
    R = "http://www.w3.org/1999/02/22-rdf-syntax-ns#"
    ns = {"skos": "http://www.w3.org/2004/02/skos/core#"}
    lab, up = {}, {}
    for c in ET.parse(ccs_p).getroot().findall("skos:Concept", ns):
        i = c.get("{%s}about" % R)
        lab[i] = c.find("skos:prefLabel", ns).text
        b = c.find("skos:broader", ns)
        if b is not None:
            up[i] = b.get("{%s}resource" % R)

    def path(i):
        p = []
        while i:
            p.append(lab[i]); i = up.get(i)
        return " → ".join(reversed(p))
    wd = {}
    for fn in WD_FILES:
        for b in json.load(open(os.path.join(HERE, "data", fn)))["results"]["bindings"]:
            wd[b["item"]["value"].rsplit("/", 1)[1]] = (b["itemLabel"]["value"], b["title"]["value"], fn)
    fn = "wikidata-entitysearch-2026-12-07.json"
    for b in json.load(open(os.path.join(HERE, "data", fn)))["results"]["bindings"]:
        q_ = b["item"]["value"].rsplit("/", 1)[1]
        if q_ not in wd and "enwiki" in b:
            from urllib.parse import unquote
            title = unquote(b["enwiki"]["value"].rsplit("/wiki/", 1)[1]).replace("_", " ")
            wd[q_] = (b["itemLabel"]["value"], title, fn)
    oeis = {}
    for fn in os.listdir(os.path.join(HERE, "data/oeis")):
        d = json.load(open(os.path.join(HERE, "data/oeis", fn)))
        r = d[0] if isinstance(d, list) else d["results"][0]
        oeis["A%06d" % r["number"]] = (r["name"], [int(x) for x in r["data"].split(",")])
    return msc, lab, path, wd, oeis


def evidence(row, msc, lab, path, wd, oeis):
    s, c, basis = row["scheme"], row["code"], row["basis"]
    if s == "msc2020":
        if c not in msc:
            raise KeyError(c)
        return f"code and label '{msc[c]}' read in MSC_2020.csv (msc2020.org, sha256 {MSC_SHA[:12]}…, {DATE}); placement is a classification judgement: {basis}"
    if s == "acm-ccs-2012":
        if c not in lab:
            raise KeyError(c)
        return f"concept '{path(c)}' read in the ACM CCS 2012 SKOS file (dl.acm.org, sha256 {CCS_SHA[:12]}…, {DATE}); match strength is a classification judgement: {basis}"
    if s == "wikidata":
        if c not in wd:
            raise KeyError(c)
        label, title, fn = wd[c]
        return f"Wikidata Query Service {DATE}: the English Wikipedia article '{title}' is about {c} ('{label}') ({REL}/data/{fn}); match strength is a judgement: {basis}"
    if s == "wikipedia":
        title = c[3:]
        hits = [q for q, (l, t, fn) in wd.items() if t == title]
        if not hits:
            raise KeyError(c)
        return f"article title confirmed as the enwiki sitelink of {hits[0]} by the Wikidata Query Service, {DATE} ({REL}/data/{wd[hits[0]][2]}); match strength is a judgement: {basis}"
    if s == "oeis":
        if c not in oeis:
            raise KeyError(c)
        name, terms = oeis[c]
        missing = [t for t in OEIS_TERMS[c] if t not in terms]
        if missing:
            raise KeyError(f"{c} lacks {missing}")
        return f"OEIS {c} name read {DATE}: '{name}' ({REL}/data/oeis/{c}.json); {basis}"
    raise KeyError(s)


def q(s):
    return json.dumps(s, ensure_ascii=False)


def main():
    check = "--check" in sys.argv
    auth = load()
    rows = list(csv.DictReader(open(os.path.join(HERE, "data/proposals.tsv")), delimiter="\t"))
    by = {}
    errors = 0
    for r in rows:
        try:
            ev = evidence(r, *auth)
        except KeyError as e:
            print("NOT FOUND", r["concept"], r["scheme"], r["code"], e); errors += 1; continue
        by.setdefault(r["concept"], []).append((r, ev))
    if errors:
        sys.exit(f"{errors} proposal(s) not verified; nothing written")
    print(f"{len(rows)} facets verified for {len(by)} concepts")
    if check:
        return
    for cid, facs in by.items():
        p = os.path.join(ROOT, "inventory/concepts", cid + ".toml")
        t = open(p, encoding="utf-8").read()
        body = "facets = [\n" + ",\n".join(
            f'  {{ scheme = {q(r["scheme"])}, code = {q(r["code"])}, match = {q(r["match"])}, standing = "provisional", evidence = {q(ev)} }}'
            for r, ev in facs) + "\n]"
        n_t, n = re.subn(r"^facets = \[\s*\]", lambda m: body, t, count=1, flags=re.M)
        if n != 1:
            sys.exit(f"{cid}: no empty facets array to fill")
        open(p, "w", encoding="utf-8").write(n_t)
    print("written")


if __name__ == "__main__":
    main()
