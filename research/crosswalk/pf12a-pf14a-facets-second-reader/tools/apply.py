"""Write the second reading's verdicts into the pf12a/pf14a concept records.

usage: python3 -I tools/apply.py REPO MSC_2020.csv acm_ccs2012.xml
Facets (data/facet-verdicts.tsv, provisional facets only): agree -> observed with the checked
evidence; correct-code -> code replaced by the verified form, standing left provisional, evidence
naming the correction. Relations (data/relation-verdicts.tsv): promote -> observed with the read
basis; kept-provisional -> evidence extended with the reason; agree -> unchanged. Every edit is a
whole-line replacement of one inline table; the result is re-parsed and compared field by field.
Adapted from research/crosswalk/pf7a-facets-second-reader/tools/apply.py.
"""
import csv, hashlib, os, sys, tomllib
import xml.etree.ElementTree as ET

RUN = "second reading 2026-12-08, research/crosswalk/pf12a-pf14a-facets-second-reader"
PIN = {"pf12a": "pf12a (sources/registry.tsv:fasc12a.ps.gz, sha256 95e0d43e…)",
       "pf14a": "pf14a (sources/registry.tsv:fasc14a.ps.gz, sha256 02a85abb…)"}
MSC = "MSC_2020.csv (msc2020.org, sha256 f7c889354c20…)"
CCS = "the ACM CCS 2012 SKOS file (dl.acm.org, sha256 49f791172553…)"
CCS_SHA = "49f7911725537408517d00a3a7fef2ab5600777a9e1c1b79d9a0925b868dc045"

def q(s):
    return '"' + s.replace("\\", "\\\\").replace('"', '\\"') + '"'

def facet_line(f):
    return ("  { scheme = %s, code = %s, match = %s, standing = %s, evidence = %s }"
            % tuple(q(f[k]) for k in ("scheme", "code", "match", "standing", "evidence")))

def rel_line(r):
    return ("  { rel = %s, to = %s, standing = %s, evidence = %s }"
            % tuple(q(r[k]) for k in ("rel", "to", "standing", "evidence")))

def pages(p):
    work = p.split()[0]
    return f"{PIN[work]} {p[len(work) + 1:]}"

def authority(scheme, code, reads):
    if scheme == "msc2020":
        return f"code and label '{reads}' read in {MSC}"
    if scheme == "acm-ccs-2012":
        return f"concept '{reads}' read in {CCS}"
    return f"item {code} labelled {reads} in the saved Wikidata entity answer"

def ccs_path(ccs_p, code):
    assert hashlib.sha256(open(ccs_p, "rb").read()).hexdigest() == CCS_SHA
    ns = {"skos": "http://www.w3.org/2004/02/skos/core#",
          "rdf": "http://www.w3.org/1999/02/22-rdf-syntax-ns#"}
    lab, broader = {}, {}
    for c in ET.parse(ccs_p).getroot().findall("skos:Concept", ns):
        i = c.get("{%s}about" % ns["rdf"])
        lab[i] = c.find("skos:prefLabel", ns).text
        b = c.find("skos:broader", ns)
        broader[i] = b.get("{%s}resource" % ns["rdf"]) if b is not None else None
    assert code in lab, code
    out, i = [], code
    while i:
        out.append(lab[i])
        i = broader.get(i)
    return " → ".join(reversed(out))

def main(repo, msc_p, ccs_p):
    here = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    reads = {(r["concept"], r["scheme"], r["code"]): r["authority_reads"]
             for r in csv.DictReader(open(os.path.join(here, "data/check-a.tsv")), delimiter="\t")}
    fv = list(csv.DictReader(open(os.path.join(here, "data/facet-verdicts.tsv")), delimiter="\t"))
    rv = list(csv.DictReader(open(os.path.join(here, "data/relation-verdicts.tsv")), delimiter="\t"))
    concepts = sorted({r["concept"] for r in fv} | {r["concept"] for r in rv})
    n = {"observed": 0, "corrected": 0, "rel_obs": 0, "rel_kept": 0}
    for c in concepts:
        path = os.path.join(repo, "inventory/concepts", c + ".toml")
        text = open(path).read()
        before = tomllib.loads(text)
        lines = text.split("\n")
        expect_f = []
        for f in before["facets"]:
            if f["standing"] != "provisional":
                expect_f.append(f)
                continue
            v = next(r for r in fv if (r["concept"], r["scheme"], r["code"]) == (c, f["scheme"], f["code"]))
            assert v["match"] == f["match"], (c, f["code"])
            nf = dict(f)
            if v["verdict"] == "agree":
                auth = authority(f["scheme"], f["code"], reads[(c, f["scheme"], f["code"])])
                nf["standing"] = "observed"
                nf["evidence"] = (f"{auth}; basis read on {pages(v['page'])}: {v['note']}; match strength is a "
                                  f"classification judgement, agreed by a second reader ({RUN})")
                n["observed"] += 1
            elif v["verdict"] == "correct-code":
                nf["code"] = v["new_code"]
                nf["evidence"] = (f"concept '{ccs_path(ccs_p, v['new_code'])}' read in {CCS} under the identifier "
                                  f"{v['new_code']}; the earlier code {f['code']} came from Wikidata P2179 "
                                  f"({f['evidence']}) and is not an identifier in the file; basis read on "
                                  f"{pages(v['page'])}; code corrected by {RUN}; match strength is a classification "
                                  f"judgement, one reader since the correction")
                n["corrected"] += 1
            else:
                raise ValueError(v)
            expect_f.append(nf)
            key = f'scheme = {q(f["scheme"])}, code = {q(f["code"])},'
            idx = [i for i, l in enumerate(lines) if key in l]
            assert len(idx) == 1, (c, key, idx)
            comma = "," if lines[idx[0]].rstrip().endswith(",") else ""
            lines[idx[0]] = facet_line(nf) + comma
        expect_r = []
        for r in before["relations"]:
            v = next(x for x in rv if (x["concept"], x["rel"], x["to"]) == (c, r["rel"], r["to"]))
            nr = dict(r)
            if v["verdict"] in ("kept-provisional", "promote"):
                assert r["standing"] == "provisional"
                if v["verdict"] == "promote":
                    nr["standing"] = "observed"
                    nr["evidence"] = f"{r['evidence']}; {RUN}, read on {pages(v['page'])}: {v['note']}"
                    n["rel_obs"] += 1
                else:
                    nr["evidence"] = f"{r['evidence']}; {RUN}, {pages(v['page'])}: kept provisional: {v['note']}"
                    n["rel_kept"] += 1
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
    print(f"{len(concepts)} records; {n}")

if __name__ == "__main__":
    main(*sys.argv[1:4])
