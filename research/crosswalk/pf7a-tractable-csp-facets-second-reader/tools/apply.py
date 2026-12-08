"""Write the second reading's facet verdicts into the 21 pf7a pp.79-106 concept records.

usage: python3 -I tools/apply.py REPO
data/facet-verdicts.tsv: agree -> observed, with evidence naming the checked authority file and the
page read; the first reader's evidence is kept in front. Every edit is a whole-line replacement of
one inline table; the result is re-parsed and compared field by field. Adapted from
research/crosswalk/pf7a-facets-second-reader/tools/apply.py (relations are outside this claim).
"""
import csv, os, sys, tomllib

RUN = "second reading 2026-12-08, research/crosswalk/pf7a-tractable-csp-facets-second-reader"
PIN = "pf7a (sources/registry.tsv:fasc7a.ps.gz, sha256 24ab2d89…, fetched afresh, digest checked)"
MSC = "MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, fetched afresh, digest checked)"
CCS = "the ACM CCS 2012 SKOS file (dl.acm.org, sha256 49f791172553…, fetched afresh, digest checked)"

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
    fv = list(csv.DictReader(open(os.path.join(here, "data/facet-verdicts.tsv")), delimiter="\t"))
    n = 0
    for c in sorted({r["concept"] for r in fv}):
        path = os.path.join(repo, "inventory/concepts", c + ".toml")
        text = open(path).read()
        before = tomllib.loads(text)
        lines = text.split("\n")
        expect = []
        for f in before["facets"]:
            v = next(r for r in fv if (r["concept"], r["scheme"], r["code"]) == (c, f["scheme"], f["code"]))
            assert v["match"] == f["match"] and v["verdict"] == "agree" and f["standing"] == "provisional", v
            r = reads[(c, f["scheme"], f["code"])]
            auth = (f"code and label '{r}' re-read in {MSC}" if f["scheme"] == "msc2020"
                    else f"concept '{r}' re-read in {CCS}")
            old = f["evidence"].removesuffix(", no second reader yet")
            nf = dict(f, standing="observed",
                      evidence=f"{old}; {RUN}: {auth}; read on {PIN} {v['page']}: {v['note']}; "
                               f"match judged agree (match strength remains a classification judgement)")
            expect.append(nf)
            key = f'scheme = {q(f["scheme"])}, code = {q(f["code"])},'
            idx = [i for i, l in enumerate(lines) if key in l]
            assert len(idx) == 1, (c, key, idx)
            comma = "," if lines[idx[0]].rstrip().endswith(",") else ""
            lines[idx[0]] = facet_line(nf) + comma
            n += 1
        out = "\n".join(lines)
        after = tomllib.loads(out)
        assert after["facets"] == expect, c
        for k in before:
            if k != "facets":
                assert after[k] == before[k], (c, k)
        open(path, "w").write(out)
    print(f"{n} facets observed")

if __name__ == "__main__":
    main(sys.argv[1])
