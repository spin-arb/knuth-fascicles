"""Write the second reading's verdicts into the pf0c concept records.

usage: python3 -I tools/apply.py REPO
Facets: data/facet-verdicts.tsv (agree -> observed with the checked evidence; disagree -> match
corrected to new_match, kept provisional, evidence extended with the reader's reason). The pf0c
records carry no provisional relations, so relations are left untouched. Every edit is a whole-line replacement of one inline table; the result is re-parsed
and compared field by field. Adapted from research/crosswalk/pf7a-facets-second-reader/tools/apply.py.
"""
import csv, os, sys, tomllib

RUN = "second reading 2026-12-08, research/crosswalk/pf0c-facets-second-reader"
PIN = "pf0c (sources/registry.tsv:fasc0c.ps.gz, sha256 413e1f3b…)"
MSC = "MSC_2020.csv (msc2020.org, sha256 f7c889354c20…)"
CCS = "the ACM CCS 2012 SKOS file (dl.acm.org, sha256 49f791172553…)"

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
    concepts = sorted({r["concept"] for r in fv})
    nf_obs = nf_fix = 0
    for c in concepts:
        path = os.path.join(repo, "inventory/concepts", c + ".toml")
        text = open(path).read()
        before = tomllib.loads(text)
        lines = text.split("\n")
        expect_f = []
        for f in before["facets"]:
            v = next(r for r in fv if (r["concept"], r["scheme"], r["code"]) == (c, f["scheme"], f["code"]))
            assert v["match"] == f["match"], (c, f["code"])
            auth = authority(f["scheme"], f["code"], reads[(c, f["scheme"], f["code"])])
            nf = dict(f)
            if v["verdict"] == "agree":
                nf["standing"] = "observed"
                nf["evidence"] = (f"{auth}; basis read on {PIN} {v['page']}: {v['note']}; match strength is a "
                                  f"classification judgement, agreed by a second reader ({RUN})")
                nf_obs += 1
            else:
                assert v["verdict"] == "disagree" and v["new_match"] and v["new_match"] != f["match"], v
                nf["match"] = v["new_match"]
                nf["evidence"] = (f"{f['evidence']}; {RUN}: {auth}; read on {PIN} {v['page']}: match corrected "
                                  f"from {f['match']} to {v['new_match']}: {v['note']}; kept provisional "
                                  f"(one reader for the corrected match)")
                nf_fix += 1
            expect_f.append(nf)
            key = f'scheme = {q(f["scheme"])}, code = {q(f["code"])},'
            idx = [i for i, l in enumerate(lines) if key in l]
            assert len(idx) == 1, (c, key, idx)
            comma = "," if lines[idx[0]].rstrip().endswith(",") else ""
            lines[idx[0]] = facet_line(nf) + comma
        out = "\n".join(lines)
        after = tomllib.loads(out)
        assert after["facets"] == expect_f, c
        assert after["relations"] == before["relations"], c
        for k in before:
            if k != "facets":
                assert after[k] == before[k], (c, k)
        open(path, "w").write(out)
    print(f"{len(concepts)} records; {nf_obs} facets observed; {nf_fix} matches corrected and kept provisional")

if __name__ == "__main__":
    main(sys.argv[1])
