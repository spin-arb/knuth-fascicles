"""Write the second reading's verdicts into the pf7a concept records.

usage: python3 -I tools/apply.py REPO
Facets: data/facet-verdicts.tsv (agree -> observed with the checked evidence). Relations:
data/relation-verdicts.tsv (kept-provisional -> evidence extended with the reader's reason; agree
-> unchanged). Every edit is a whole-line replacement of one inline table; the result is re-parsed
and compared field by field. Adapted from research/crosswalk/pf8a-second-reader/tools/apply.py.
"""
import csv, os, sys, tomllib

RUN = "second reading 2026-12-08, research/crosswalk/pf7a-facets-second-reader"
PIN = "pf7a (sources/registry.tsv:fasc7a.ps.gz, sha256 24ab2d89…)"
MSC = "MSC_2020.csv (msc2020.org, sha256 f7c889354c20…)"
CCS = "the ACM CCS 2012 SKOS file (dl.acm.org, sha256 49f791172553…)"
EARLIER = "research/verify/facetless-placements-second-reader/data/verdicts.tsv"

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
    if scheme == "wikidata":
        return f"item {code} labelled {reads} in the saved Wikidata Query Service answer"
    return f"article title is the {reads}"

def main(repo):
    here = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    reads = {(r["concept"], r["scheme"], r["code"]): r["authority_reads"]
             for r in csv.DictReader(open(os.path.join(here, "data/check-a.tsv")), delimiter="\t")}
    fv = list(csv.DictReader(open(os.path.join(here, "data/facet-verdicts.tsv")), delimiter="\t"))
    rv = list(csv.DictReader(open(os.path.join(here, "data/relation-verdicts.tsv")), delimiter="\t"))
    earlier = set()
    for r in csv.DictReader(open(os.path.join(repo, EARLIER)), delimiter="\t"):
        vals = list(r.values())
        if "agree" in vals:
            earlier.add(tuple(vals[:3]))
    concepts = sorted({r["concept"] for r in fv} | {r["concept"] for r in rv})
    nf_obs = nr_kept = 0
    for c in concepts:
        path = os.path.join(repo, "inventory/concepts", c + ".toml")
        text = open(path).read()
        before = tomllib.loads(text)
        lines = text.split("\n")
        expect_f = []
        for f in before["facets"]:
            v = next(r for r in fv if (r["concept"], r["scheme"], r["code"]) == (c, f["scheme"], f["code"]))
            assert v["match"] == f["match"], (c, f["code"])
            assert v["verdict"] == "agree", v
            auth = authority(f["scheme"], f["code"], reads[(c, f["scheme"], f["code"])])
            also = (f"; the same placement was agreed earlier by {EARLIER}"
                    if (c, f["scheme"], f["code"]) in earlier else "")
            nf = dict(f)
            nf["standing"] = "observed"
            nf["evidence"] = (f"{auth}; basis read on {PIN} {v['page']}: {v['note']}; match strength is a "
                              f"classification judgement, agreed by a second reader ({RUN}){also}")
            expect_f.append(nf)
            nf_obs += 1
            key = f'scheme = {q(f["scheme"])}, code = {q(f["code"])},'
            idx = [i for i, l in enumerate(lines) if key in l]
            assert len(idx) == 1, (c, key, idx)
            comma = "," if lines[idx[0]].rstrip().endswith(",") else ""
            lines[idx[0]] = facet_line(nf) + comma
        expect_r = []
        for r in before["relations"]:
            v = next(x for x in rv if (x["concept"], x["rel"], x["to"]) == (c, r["rel"], r["to"]))
            nr = dict(r)
            if v["verdict"] == "kept-provisional":
                assert r["standing"] == "provisional"
                nr["evidence"] = f"{r['evidence']}; {RUN}, {v['page']}: kept provisional: {v['note']}"
                nr_kept += 1
                key = rel_line(r)
                idx = [i for i, l in enumerate(lines) if l.rstrip().rstrip(",") == key]
                assert len(idx) == 1, (c, key)
                comma = "," if lines[idx[0]].rstrip().endswith(",") else ""
                lines[idx[0]] = rel_line(nr) + comma
            else:
                assert v["verdict"] == "agree" and v["standing_after"] == r["standing"]
            expect_r.append(nr)
        out = "\n".join(lines)
        after = tomllib.loads(out)
        assert after["facets"] == expect_f, c
        assert after["relations"] == expect_r, c
        for k in before:
            if k not in ("facets", "relations"):
                assert after[k] == before[k], (c, k)
        open(path, "w").write(out)
    print(f"{len(concepts)} records; {nf_obs} facets observed; {nr_kept} relations kept provisional with reasons")

if __name__ == "__main__":
    main(sys.argv[1])
