#!/usr/bin/env python3
"""Apply the printed locators, MSC2020 second reading and ACM CCS placements to the concept records.

Usage: apply.py CACHE_DIR [--check]
CACHE_DIR holds MSC_2020.csv and acm_ccs2012.xml, digest-checked against their pins. Edits the
records' lines in place (no TOML re-serialisation), then re-parses every record. --check only
verifies that each record already carries what the tables say.
"""
import csv, hashlib, io, pathlib, re, sys, tomllib
import xml.etree.ElementTree as ET

ROOT = pathlib.Path(__file__).resolve().parents[4]
HERE = pathlib.Path(__file__).resolve().parents[1]
PINS = {"MSC_2020.csv": "f7c889354c202551fe01f89bad2ae95ccadec4c57ac1f6f9de38bbd658d3c78c",
        "acm_ccs2012.xml": "49f7911725537408517d00a3a7fef2ab5600777a9e1c1b79d9a0925b868dc045"}
REL = "research/inventory/v4f3-concepts-printed/data"

def tsv(name):
    with open(HERE / "data" / name) as fh:
        return list(csv.DictReader(fh, delimiter="\t"))

def main(cache, check):
    cache = pathlib.Path(cache)
    for f, h in PINS.items():
        assert hashlib.sha256((cache / f).read_bytes()).hexdigest() == h, f
    msc = {r["code"]: r["text"].replace("\\(", "").replace("\\)", "") for r in csv.DictReader(io.StringIO((cache / "MSC_2020.csv").read_text(encoding="latin-1")), delimiter="\t")}
    ns = {"skos": "http://www.w3.org/2004/02/skos/core#", "rdf": "http://www.w3.org/1999/02/22-rdf-syntax-ns#"}
    lab, up = {}, {}
    for c in ET.parse(cache / "acm_ccs2012.xml").getroot().findall("skos:Concept", ns):
        i = c.get("{%s}about" % ns["rdf"])
        lab[i] = c.find("skos:prefLabel", ns).text
        b = c.findall("skos:broader", ns)
        up[i] = b[0].get("{%s}resource" % ns["rdf"]) if b else None
    def path(i):
        p = []
        while i:
            p.insert(0, lab[i]); i = up[i]
        return " → ".join(p)

    loc = {r["concept"]: r for r in tsv("printed-locators.tsv")}
    review = tsv("facet-review.tsv")
    ccs = tsv("ccs-placements.tsv")
    bad = 0
    for c, L in loc.items():
        p = ROOT / f"inventory/concepts/{c}.toml"
        text = p.read_text()
        rec = tomllib.loads(text)
        # every provisional MSC facet must have a verdict
        mine = {(r["code"], r["match"]): r for r in review if r["concept"] == c}
        for f in rec["facets"]:
            if f["scheme"] == "msc2020" and (f["standing"] == "provisional" or (f["code"], f["match"]) in mine):
                if (f["code"], f["match"]) not in mine:
                    print(f"{c}: no verdict for {f['code']}"); bad += 1
        want = [x for x in (L["printed_item"], L["printed_unit"]) if x]
        if check:
            for x in want:
                if x not in rec["defined_in"]:
                    print(f"{c}: defined_in lacks {x}"); bad += 1
            for r in mine.values():
                st = [f["standing"] for f in rec["facets"] if f["scheme"] == "msc2020" and f["code"] == r["code"] and f["match"] == r["match"]]
                if st != [r["verdict"]]:
                    print(f"{c}: {r['code']} standing {st} != {r['verdict']}"); bad += 1
            for r in (r for r in ccs if r["concept"] == c):
                if not any(f["scheme"] == "acm-ccs-2012" and f["code"] == r["ccs_id"] for f in rec["facets"]):
                    print(f"{c}: missing CCS {r['ccs_id']}"); bad += 1
            continue
        # defined_in: printed ids first
        new = want + [x for x in rec["defined_in"] if x not in want]
        text = re.sub(r"^defined_in = \[.*\]$", "defined_in = [" + ", ".join(f'"{x}"' for x in new) + "]", text, count=1, flags=re.M)
        # MSC verdicts
        for r in mine.values():
            assert r["code"] in msc, r["code"]
            if r["verdict"] != "observed":
                continue
            pat = re.compile(r'(\{ scheme = "msc2020", code = "%s", match = "%s", standing = )"provisional"(, evidence = ")([^"]*)(" \})' % (re.escape(r["code"]), r["match"]))
            ev = f"; second reading 2026-12-07 ({REL}/facet-review.tsv): scope '{msc[r['code']]}' covers it, {r['match']} confirmed"
            text, n = pat.subn(lambda m: m.group(1) + '"observed"' + m.group(2) + m.group(3) + ev + m.group(4), text)
            assert n == 1, (c, r["code"], n)
        # CCS placements, appended to the facets array
        add = []
        for r in (r for r in ccs if r["concept"] == c):
            i = r["ccs_id"]; assert i in lab, i
            add.append(f'  {{ scheme = "acm-ccs-2012", code = "{i}", match = "{r["match"]}", standing = "provisional", '
                       f'evidence = "concept \'{path(i)}\' read in the ACM CCS 2012 SKOS file (dl.acm.org, sha256 49f791172553…, 2026-12-07); first placement ({REL}/ccs-placements.tsv): {r["reason"]}; match strength is a classification judgement" }}')
        if add:
            m = re.search(r"^facets = \[\n(.*?)\n\]$", text, flags=re.M | re.S)
            assert m, c
            body = m.group(1).rstrip()
            if not body.endswith(","):
                body += ","
            text = text[:m.start(1)] + body + "\n" + ",\n".join(add) + text[m.end(1):]
        tomllib.loads(text)
        p.write_text(text)
    print("problems:", bad)
    return bad

if __name__ == "__main__":
    sys.exit(1 if main(sys.argv[1], "--check" in sys.argv) else 0)
