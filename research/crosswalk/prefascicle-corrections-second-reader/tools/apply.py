"""Check and write this reading's verdicts on pre-fascicle facets kept provisional with one reader.

usage: python3 -I tools/apply.py REPO MSC_2020.csv ACM_CCS.xml
Check (a): every facet in data/facet-verdicts.tsv is provisional in its record with the listed match;
its code (and any new code) is found in the pinned MSC2020 file, the pinned ACM CCS 2012 SKOS file,
this reading's saved Special:EntityData answer, or (Wikipedia) the saved raw-wikitext headings and
anchors, the section anchor included. Writes data/check-a.tsv.
Then: agree -> observed; disagree -> match and/or code corrected, kept provisional; unconfirmed ->
kept provisional. Evidence is extended, never replaced. Each edit is a whole-line replacement of one
inline table; the result is re-parsed and compared field by field.
Adapted from research/crosswalk/pf5b-pf9c-facets-second-reader/tools/apply.py.
"""
import csv, hashlib, json, os, re, sys, tomllib
import xml.etree.ElementTree as ET

RUN = "further reading 2026-12-08, research/crosswalk/prefascicle-corrections-second-reader"
MSC_SHA = "f7c889354c202551fe01f89bad2ae95ccadec4c57ac1f6f9de38bbd658d3c78c"
CCS_SHA = "49f7911725537408517d00a3a7fef2ab5600777a9e1c1b79d9a0925b868dc045"
MSC = "MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, fetched 2026-12-08, digest checked)"
CCS = "the ACM CCS 2012 SKOS file (dl.acm.org, sha256 49f791172553…, fetched 2026-12-08, digest checked)"
HERE_REL = "research/crosswalk/prefascicle-corrections-second-reader/data"
NS = {"rdf": "http://www.w3.org/1999/02/22-rdf-syntax-ns#", "skos": "http://www.w3.org/2004/02/skos/core#"}

def q(s):
    return '"' + s.replace("\\", "\\\\").replace('"', '\\"') + '"'

def facet_line(f):
    return ("  { scheme = %s, code = %s, match = %s, standing = %s, evidence = %s }"
            % tuple(q(f[k]) for k in ("scheme", "code", "match", "standing", "evidence")))

def anchor_ok(heads, anchors, frag):
    want = frag.replace("_", " ")
    names = [re.sub(r"\{\{[^}]*\}\}", "", h).strip("= ").strip() for h in heads] + anchors
    return want in names

def main(repo, msc_p, ccs_p):
    assert hashlib.sha256(open(msc_p, "rb").read()).hexdigest() == MSC_SHA, "MSC digest"
    assert hashlib.sha256(open(ccs_p, "rb").read()).hexdigest() == CCS_SHA, "CCS digest"
    here = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    msc = {}
    with open(msc_p, encoding="latin-1") as f:
        for r in csv.DictReader(f, delimiter="\t"):
            msc[r["code"].strip('"')] = r["text"].strip('"')
    ccs, up = {}, {}
    for c in ET.parse(ccs_p).getroot().iter("{%s}Concept" % NS["skos"]):
        a = c.get("{%s}about" % NS["rdf"])
        ccs[a] = c.find("skos:prefLabel", NS).text
        up[a] = [b.get("{%s}resource" % NS["rdf"]) for b in c.findall("skos:broader", NS)]
    def ccs_path(a):
        p = [a]
        while up.get(p[0]):
            p.insert(0, up[p[0]][0])
        return " > ".join(ccs[x] for x in p)
    wd = json.load(open(os.path.join(here, "data/wikidata-items.json")))["items"]
    wp = {r["title"]: r for r in csv.DictReader(open(os.path.join(here, "data/wikipedia-structure.tsv")), delimiter="\t")}
    redirects = {r["title"]: r["raw_wikitext"] for r in csv.DictReader(
        open(os.path.join(here, "data/wikipedia-redirects.tsv")), delimiter="\t")}
    reg = {r["work"]: r for r in csv.DictReader(open(os.path.join(repo, "sources/registry.tsv")), delimiter="\t")
           if r["kind"] == "text"}

    def authority(scheme, code, must=True):
        if scheme == "msc2020":
            assert code in msc, code
            return f"code and label '{msc[code]}' read in {MSC}"
        if scheme == "acm-ccs-2012":
            assert code in ccs, code
            return f"concept '{ccs_path(code)}' read in {CCS}"
        if scheme == "wikidata":
            it = wd[code]
            return (f"item {code} '{it['label_en']}' ({it['description_en']}; aliases {', '.join(it['aliases_en']) or 'none'}; "
                    f"enwiki '{it['enwiki']}', rev {it['lastrevid']}) in this reading's Special:EntityData answer "
                    f"({HERE_REL}/wikidata-items.json)")
        assert scheme == "wikipedia"
        t, _, frag = code[3:].partition("#")
        if t.replace(" ", "_") in redirects and t.replace(" ", "_") not in wp:
            return (f"'{t}' is a redirect page, not an article: raw wikitext '{redirects[t.replace(' ', '_')]}' "
                    f"(2026-12-08; {HERE_REL}/wikipedia-redirects.tsv)")
        r = wp[t.replace(" ", "_")]
        found = not frag or anchor_ok(r["section_headings"].split(" / "), [a for a in r["anchors"].split(" / ") if a], frag)
        assert found or not must, code
        rev = f"rev {r['rev']}" if r["rev"] != "unknown" else "revision id not obtained (REST API rate-limited)"
        where = (f"heading or anchor '{frag.replace('_', ' ')}' {'found' if found else 'NOT found'} in" if frag
                 else "body read in")
        return (f"article '{t.replace('_', ' ')}' {where} its raw wikitext ({rev}, sha256 {r['raw_wikitext_sha256'][:12]}…, "
                f"2026-12-08; {HERE_REL}/wikipedia-structure.tsv)")

    def where(page):
        work, p = page.split(" ", 1)
        g = reg[work]
        return f"{work} (sources/registry.tsv:{g['id']}, sha256 {g['sha256'][:8]}…, digest checked) {p}"

    fv = list(csv.DictReader(open(os.path.join(here, "data/facet-verdicts.tsv")), delimiter="\t"))
    chk = open(os.path.join(here, "data/check-a.tsv"), "w")
    chk.write("concept\tscheme\tcode\tauthority_reads\n")
    counts = {"agree": 0, "disagree": 0, "unconfirmed": 0}
    for c in sorted({r["concept"] for r in fv}):
        path = os.path.join(repo, "inventory/concepts", c + ".toml")
        text = open(path).read()
        before = tomllib.loads(text)
        lines = text.split("\n")
        expect = []
        for f in before["facets"]:
            v = [r for r in fv if (r["concept"], r["scheme"], r["code"]) == (c, f["scheme"], f["code"])]
            if not v:
                expect.append(f)
                continue
            v = v[0]
            assert f["standing"] == "provisional" and f["match"] == v["match"], (c, f["code"])
            auth = authority(f["scheme"], f["code"], must=not v["new_code"])
            chk.write(f"{c}\t{f['scheme']}\t{f['code']}\t{auth}\n")
            nf = dict(f)
            loc = where(v["page"])
            if v["verdict"] == "agree":
                assert "redirect page" not in auth, (c, f["code"])
                nf["standing"] = "observed"
                nf["evidence"] = (f"{f['evidence']}; {RUN}: {auth}; read on {loc}: {v['note']}; match agreed by this "
                                  f"further reader, so the placement now has two readers; match strength is a classification judgement")
            elif v["verdict"] == "disagree":
                change = []
                if v["new_code"]:
                    nauth = authority(f["scheme"], v["new_code"])
                    chk.write(f"{c}\t{f['scheme']}\t{v['new_code']}\t{nauth}\n")
                    nf["code"] = v["new_code"]
                    change.append(f"code corrected from {f['code']} to {v['new_code']} ({nauth})")
                if v["new_match"] != f["match"]:
                    nf["match"] = v["new_match"]
                    change.append(f"match corrected from {f['match']} to {v['new_match']}")
                nf["evidence"] = (f"{f['evidence']}; {RUN}: {auth}; read on {loc}: {'; '.join(change)}: {v['note']}; "
                                  f"kept provisional (one reader for this correction)")
            else:
                assert v["verdict"] == "unconfirmed", v
                nf["evidence"] = (f"{f['evidence']}; {RUN}: {auth}; read on {loc}: not confirmed: {v['note']}; "
                                  f"left provisional")
            counts[v["verdict"]] += 1
            expect.append(nf)
            key = f'scheme = {q(f["scheme"])}, code = {q(f["code"])},'
            idx = [i for i, l in enumerate(lines) if key in l]
            assert len(idx) == 1, (c, key, idx)
            comma = "," if lines[idx[0]].rstrip().endswith(",") else ""
            lines[idx[0]] = facet_line(nf) + comma
        out = "\n".join(lines)
        after = tomllib.loads(out)
        assert after["facets"] == expect, c
        for k in before:
            if k != "facets":
                assert after[k] == before[k], (c, k)
        open(path, "w").write(out)
    assert sum(counts.values()) == len(fv)
    print(f"{len(fv)} facets: {counts['agree']} observed, {counts['disagree']} corrected and kept provisional, "
          f"{counts['unconfirmed']} not confirmed and left provisional")

if __name__ == "__main__":
    main(*sys.argv[1:4])
