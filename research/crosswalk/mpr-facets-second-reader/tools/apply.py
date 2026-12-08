"""Write the second reading's facet verdicts into the 37 pf5a (MPR) concept records.

usage: python3 -I tools/apply.py REPO
data/facet-verdicts.tsv: agree -> observed; disagree -> match corrected, stays provisional;
hold -> stays provisional with a note. Evidence names the checked authority file or this reader's
Wikidata answer and the page read; the first reader's evidence is kept in front. Every edit is a
whole-line replacement of one inline table; the result is re-parsed and compared field by field.
Adapted from research/crosswalk/pf7a-tractable-csp-facets-second-reader/tools/apply.py.
"""
import csv, os, sys, tomllib

RUN = "second reading 2026-12-08, research/crosswalk/mpr-facets-second-reader"
PIN = "pf5a (sources/registry.tsv:fasc5a.ps.gz, sha256 81293c62…, fetched afresh, digest checked)"
MSC = "MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, fetched afresh, digest checked)"
CCS = "the ACM CCS 2012 SKOS file (dl.acm.org, sha256 49f791172553…, fetched afresh, digest checked)"
WD = "this reader's Wikidata Query Service answer (research/crosswalk/mpr-facets-second-reader/data/wikidata-items-2026-12-08.json)"

def q(s):
    return '"' + s.replace("\\", "\\\\").replace('"', '\\"') + '"'

def facet_line(f):
    return ("  { scheme = %s, code = %s, match = %s, standing = %s, evidence = %s }"
            % tuple(q(f[k]) for k in ("scheme", "code", "match", "standing", "evidence")))

def main(repo):
    here = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    reads = {(r["concept"], r["scheme"], r["code"]): r["authority_reads"]
             for r in csv.DictReader(open(os.path.join(here, "data/check-a.tsv")), delimiter="\t")
             if r["found"] == "yes"}
    fv = {(r["concept"], r["scheme"], r["code"]): r
          for r in csv.DictReader(open(os.path.join(here, "data/facet-verdicts.tsv")), delimiter="\t")}
    n = {"agree": 0, "disagree": 0, "hold": 0}
    for c in sorted({k[0] for k in fv}):
        path = os.path.join(repo, "inventory/concepts", c + ".toml")
        text = open(path).read()
        before = tomllib.loads(text)
        lines = text.split("\n")
        expect = []
        for f in before["facets"]:
            k = (c, f["scheme"], f["code"])
            v = fv[k]
            assert v["match"] == f["match"] and f["standing"] == "provisional", v
            r = reads[k]
            s = f["scheme"]
            auth = (f"code and label '{r}' re-read in {MSC}" if s == "msc2020"
                    else f"concept '{r}' re-read in {CCS}" if s == "acm-ccs-2012"
                    else f"item {f['code']} returned as {r} in {WD}" if s == "wikidata"
                    else f"title confirmed as the {r.split(' (')[0]} in {WD}")
            read = f"read on {PIN} {v['page']}: {v['note']}"
            if v["verdict"] == "agree":
                nf = dict(f, standing="observed",
                          evidence=f"{f['evidence']}; {RUN}: {auth}; {read}; match judged agree "
                                   f"(match strength remains a classification judgement)")
            elif v["verdict"] == "disagree":
                nf = dict(f, match=v["new_match"],
                          evidence=f"{f['evidence']}; {RUN}: {auth}; {read}; match corrected from "
                                   f"{f['match']} to {v['new_match']}, so a further reader is needed "
                                   f"(match strength is a classification judgement)")
            else:
                assert v["verdict"] == "hold", v
                nf = dict(f, evidence=f"{f['evidence']}; {RUN}: {auth}; {read}; not raised: the "
                                      f"placement's basis is not on the pages read (match strength is "
                                      f"a classification judgement)")
            n[v["verdict"]] += 1
            expect.append(nf)
            key = f'scheme = {q(f["scheme"])}, code = {q(f["code"])},'
            idx = [i for i, l in enumerate(lines) if key in l]
            assert len(idx) == 1, (c, key, idx)
            comma = "," if lines[idx[0]].rstrip().endswith(",") else ""
            lines[idx[0]] = facet_line(nf) + comma
        out = "\n".join(lines)
        after = tomllib.loads(out)
        assert after["facets"] == expect, c
        for k2 in before:
            if k2 != "facets":
                assert after[k2] == before[k2], (c, k2)
        open(path, "w").write(out)
    assert sum(n.values()) == len(fv), (n, len(fv))
    print(n)

if __name__ == "__main__":
    main(sys.argv[1])
