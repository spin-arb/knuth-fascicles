"""Write the second reading's verdicts into the pf5b- and pf9c-defined concept records.

usage: python3 -I tools/apply.py REPO MSC_2020.csv
Facets: data/facet-verdicts.tsv. agree -> observed with the checked evidence; disagree -> match
(and, where new_code is given, code, verified in the pinned MSC file) corrected, kept provisional,
evidence extended with the reader's reason. Relations: data/relation-verdicts.tsv, agree ->
observed. Facets already observed, and the provisional relations in UNREAD, are left untouched. Every edit is a whole-line replacement of
one inline table; the result is re-parsed and compared field by field.
Adapted from research/crosswalk/pf5c-facets-second-reader/tools/apply.py.
"""
import csv, hashlib, os, sys, tomllib

RUN = "second reading 2026-12-08, research/crosswalk/pf5b-pf9c-facets-second-reader"
PINS = {"pf5b": "pf5b (sources/registry.tsv:fasc5b.ps.gz, sha256 0e8695be…)",
        "pf9c": "pf9c (sources/registry.tsv:fasc9c.ps.gz, sha256 db40a834…)"}
MSC = "MSC_2020.csv (msc2020.org, sha256 f7c889354c20…)"
CCS = "the ACM CCS 2012 SKOS file (dl.acm.org, sha256 49f791172553…)"
UNREAD = {("stratified-tree", "generalises", "backtrack-tree")}
MSC_SHA = "f7c889354c202551fe01f89bad2ae95ccadec4c57ac1f6f9de38bbd658d3c78c"

def q(s):
    return '"' + s.replace("\\", "\\\\").replace('"', '\\"') + '"'

def facet_line(f):
    return ("  { scheme = %s, code = %s, match = %s, standing = %s, evidence = %s }"
            % tuple(q(f[k]) for k in ("scheme", "code", "match", "standing", "evidence")))

def rel_line(r):
    return ("  { rel = %s, to = %s, standing = %s, evidence = %s }"
            % tuple(q(r[k]) for k in ("rel", "to", "standing", "evidence")))

def authority(scheme, code, reads):
    if scheme == "msc2020":
        return f"code and label '{reads}' read in {MSC}"
    if scheme == "acm-ccs-2012":
        return f"concept '{reads}' read in {CCS}"
    if scheme == "wikidata" and code == "Q1539564":
        return (f"item {code}, {reads}, in this reading's saved Special:EntityData answer "
                f"(research/crosswalk/pf5b-pf9c-facets-second-reader/data/items-Q1539564.json, 2026-12-08)")
    if scheme == "wikidata":
        return (f"item {code}, {reads}, in the saved Special:EntityData answer "
                f"(research/crosswalk/wikidata-oeis-7-2-2-backtracking/data/items-20261208.json)")
    return (f"article title is the {reads} in the saved Special:EntityData answer "
            f"(research/crosswalk/wikidata-oeis-7-2-2-backtracking/data/items-20261208.json)")

def where(page):
    work, p = page.split(" ", 1)
    return f"{PINS[work]} {p}"

def main(repo, msc_p):
    assert hashlib.sha256(open(msc_p, "rb").read()).hexdigest() == MSC_SHA
    msc = {}
    with open(msc_p, encoding="latin-1") as f:
        for r in csv.DictReader(f, delimiter="\t"):
            msc[r["code"].strip('"')] = r["text"].strip('"')
    here = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    reads = {(r["concept"], r["scheme"], r["code"]): r["authority_reads"]
             for r in csv.DictReader(open(os.path.join(here, "data/check-a.tsv")), delimiter="\t")}
    fv = list(csv.DictReader(open(os.path.join(here, "data/facet-verdicts.tsv")), delimiter="\t"))
    rv = list(csv.DictReader(open(os.path.join(here, "data/relation-verdicts.tsv")), delimiter="\t"))
    concepts = sorted({r["concept"] for r in fv} | {r["concept"] for r in rv})
    n_obs = n_fix = n_rel = 0
    for c in concepts:
        path = os.path.join(repo, "inventory/concepts", c + ".toml")
        text = open(path).read()
        before = tomllib.loads(text)
        lines = text.split("\n")
        expect_f = []
        for f in before["facets"]:
            v = [r for r in fv if (r["concept"], r["scheme"], r["code"]) == (c, f["scheme"], f["code"])]
            if not v:
                assert f["standing"] != "provisional", (c, f["code"])
                expect_f.append(f)
                continue
            v = v[0]
            assert f["standing"] == "provisional" and v["match"] == f["match"], (c, f["code"])
            auth = authority(f["scheme"], f["code"], reads[(c, f["scheme"], f["code"])])
            nf = dict(f)
            if v["verdict"] == "agree":
                nf["standing"] = "observed"
                nf["evidence"] = (f"{auth}; basis read on {where(v['page'])}: {v['note']}; match strength is a "
                                  f"classification judgement, agreed by a second reader ({RUN})")
                n_obs += 1
            else:
                assert v["verdict"] == "disagree" and v["new_match"], v
                nf["match"] = v["new_match"]
                change = f"match corrected from {f['match']} to {v['new_match']}"
                if v["new_code"]:
                    assert f["scheme"] == "msc2020" and v["new_code"] in msc, v
                    nf["code"] = v["new_code"]
                    change = (f"placement corrected from {f['code']} {f['match']} to {v['new_code']} "
                              f"{v['new_match']} ('{msc[v['new_code']]}' read in {MSC})")
                first = f["evidence"]
                if v["new_code"]:
                    first = f"first reading, as {f['code']} {f['match']}: {first}"
                nf["evidence"] = (f"{first}; {RUN}: {auth}; read on {where(v['page'])}: {change}: "
                                  f"{v['note']}; kept provisional (one reader for the correction)")
                n_fix += 1
            expect_f.append(nf)
            key = f'scheme = {q(f["scheme"])}, code = {q(f["code"])},'
            idx = [i for i, l in enumerate(lines) if key in l]
            assert len(idx) == 1, (c, key, idx)
            comma = "," if lines[idx[0]].rstrip().endswith(",") else ""
            lines[idx[0]] = facet_line(nf) + comma
        expect_r = []
        for r in before.get("relations", []):
            v = [x for x in rv if (x["concept"], x["rel"], x["to"]) == (c, r["rel"], r["to"])]
            if not v:
                # a provisional relation without a verdict is one this reader did not read on a page:
                # left exactly as it was (listed in README.md)
                assert r["standing"] != "provisional" or (c, r["rel"], r["to"]) in UNREAD, (c, r)
                expect_r.append(r)
                continue
            v = v[0]
            assert v["verdict"] == "agree" and r["standing"] == "provisional", v
            nr = dict(r)
            nr["standing"] = "observed"
            nr["evidence"] = f"read on {where(v['page'])}: {v['note']} ({RUN}; first reading: {r['evidence']})"
            n_rel += 1
            expect_r.append(nr)
            key = f'rel = {q(r["rel"])}, to = {q(r["to"])},'
            idx = [i for i, l in enumerate(lines) if key in l]
            assert len(idx) == 1, (c, key, idx)
            comma = "," if lines[idx[0]].rstrip().endswith(",") else ""
            lines[idx[0]] = rel_line(nr) + comma
        out = "\n".join(lines)
        after = tomllib.loads(out)
        assert after["facets"] == expect_f, c
        assert after.get("relations", []) == expect_r, c
        for k in before:
            if k not in ("facets", "relations"):
                assert after[k] == before[k], (c, k)
        open(path, "w").write(out)
    print(f"{len(concepts)} records; {n_obs} facets observed; {n_fix} facets corrected and kept provisional; "
          f"{n_rel} relations observed")

if __name__ == "__main__":
    main(*sys.argv[1:3])
