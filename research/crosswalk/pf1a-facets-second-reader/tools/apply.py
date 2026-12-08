"""Write the second reading's verdicts into the pf1a concept records.

usage: python3 -I tools/apply.py REPO FETCH_DIR
Facets (data/facet-verdicts.tsv): agree -> observed, evidence = authority read + page basis; disagree ->
stays provisional, evidence extended with the reason. Relations (data/relation-verdicts.tsv):
kept-provisional -> evidence extended; agree -> observed with the located pages. Each edit replaces one
inline-table line; the result is re-parsed and compared field by field.
Adapted from research/crosswalk/pf7a-facets-second-reader/tools/apply.py.
"""
import csv, glob, json, os, sys, tomllib

RUN = "second reading 2026-12-08, research/crosswalk/pf1a-facets-second-reader"
PIN = "pf1a (sources/registry.tsv:fasc1a.ps.gz, sha256 9c86bfde…)"
MSC = "MSC_2020.csv (msc2020.org, sha256 f7c889354c20…)"
CCS = "the ACM CCS 2012 SKOS file (dl.acm.org, sha256 49f791172553…)"
WD = "the Wikidata wbgetentities answer of 2026-12-08 (research/crosswalk/pf1a-facets-second-reader/data/wd-0.json)"

def q(s):
    return '"' + s.replace("\\", "\\\\").replace('"', '\\"') + '"'

def facet_line(f):
    return ("  { scheme = %s, code = %s, match = %s, standing = %s, evidence = %s }"
            % tuple(q(f[k]) for k in ("scheme", "code", "match", "standing", "evidence")))

def rel_line(r):
    return ("  { rel = %s, to = %s, standing = %s, evidence = %s }"
            % tuple(q(r[k]) for k in ("rel", "to", "standing", "evidence")))

def main(repo, fdir):
    here = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    mech = {(r["concept"], r["code"]): r for r in
            csv.DictReader(open(os.path.join(here, "data/mechanical.tsv")), delimiter="\t")}
    wd = json.load(open(os.path.join(here, "data/wd-0.json")))["entities"]
    def authority(scheme, code, c):
        m = mech[(c, code)]
        assert m["M1_code"] == "pass" and m["M2_label"] in ("pass", "pass-prefix", "no-quote"), m
        if scheme == "msc2020":
            return f"code and label '{m['pinned_label']}' read in {MSC}"
        if scheme == "acm-ccs-2012":
            return f"concept '{m['claimed_label']}' read in {CCS}"
        if scheme == "oeis":
            src = "oeis.org JSON" if os.path.exists(os.path.join(fdir, code + ".json")) else "oeis/oeisdata seq file (the JSON API refused)"
            return f"OEIS {code} name '{m['pinned_label']}' read 2026-12-08 ({src})"
        if scheme == "wikidata":
            e = wd[code]
            return (f"item {code} '{e['labels']['en']['value']}', enwiki sitelink "
                    f"'{e['sitelinks']['enwiki']['title']}', read in {WD}")
        title = code.removeprefix("en:").replace("_", " ")
        qid = m["pinned_label"].split("=", 1)[1]
        return f"'{title}' is the enwiki sitelink of {qid} in {WD} (the Wikipedia API refused this run)"
    fv = list(csv.DictReader(open(os.path.join(here, "data/facet-verdicts.tsv")), delimiter="\t"))
    rv = list(csv.DictReader(open(os.path.join(here, "data/relation-verdicts.tsv")), delimiter="\t"))
    concepts = sorted({r["concept"] for r in fv} | {r["concept"] for r in rv})
    n_obs = n_dis = n_rk = n_ro = 0
    for c in concepts:
        path = os.path.join(repo, "inventory/concepts", c + ".toml")
        text = open(path).read()
        before = tomllib.loads(text)
        lines = text.split("\n")
        expect_f = []
        for f in before["facets"]:
            vs = [r for r in fv if (r["concept"], r["scheme"], r["code"]) == (c, f["scheme"], f["code"])]
            if f["standing"] != "provisional":
                assert not vs; expect_f.append(f); continue
            assert len(vs) == 1 and vs[0]["match"] == f["match"], (c, f["code"])
            v = vs[0]
            nf = dict(f)
            if v["verdict"] == "agree":
                nf["standing"] = "observed"
                nf["evidence"] = (f"{authority(f['scheme'], f['code'], c)}; basis read on {PIN} {v['page']}: "
                                  f"{v['note']}; match strength is a classification judgement, agreed by a second "
                                  f"reader ({RUN}); first reading: {f['evidence']}")
                n_obs += 1
            else:
                assert v["verdict"] == "disagree"
                nf["evidence"] = (f"{f['evidence']}; {RUN}, {PIN} {v['page']}: second reader disagrees, kept "
                                  f"provisional: {v['note']}")
                n_dis += 1
            key = f'scheme = {q(f["scheme"])}, code = {q(f["code"])},'
            idx = [i for i, l in enumerate(lines) if key in l]
            assert len(idx) == 1, (c, key, idx)
            comma = "," if lines[idx[0]].rstrip().endswith(",") else ""
            lines[idx[0]] = facet_line(nf) + comma
            expect_f.append(nf)
        expect_r = []
        for r in before.get("relations", []):
            vs = [x for x in rv if (x["concept"], x["rel"], x["to"]) == (c, r["rel"], r["to"])]
            if not vs:
                expect_r.append(r); continue
            v = vs[0]; nr = dict(r)
            assert r["standing"] == "provisional"
            if v["verdict"] == "kept-provisional":
                nr["evidence"] = f"{r['evidence']}; {RUN}, {v['page']}: kept provisional: {v['note']}"
                n_rk += 1
            else:
                nr["standing"] = "observed"
                nr["evidence"] = f"{PIN} {v['page']}: {v['note']} ({RUN}); first reading: {r['evidence']}"
                n_ro += 1
            key = rel_line(r)
            idx = [i for i, l in enumerate(lines) if l.rstrip().rstrip(",") == key]
            assert len(idx) == 1, (c, key)
            comma = "," if lines[idx[0]].rstrip().endswith(",") else ""
            lines[idx[0]] = rel_line(nr) + comma
            expect_r.append(nr)
        out = "\n".join(lines)
        after = tomllib.loads(out)
        assert after["facets"] == expect_f, c
        assert after.get("relations", []) == expect_r, c
        for k in before:
            if k not in ("facets", "relations"):
                assert after[k] == before[k], (c, k)
        open(path, "w").write(out)
    print(f"{len(concepts)} records; {n_obs} facets observed; {n_dis} kept provisional on disagreement; "
          f"{n_ro} relations observed; {n_rk} kept provisional with reasons")

if __name__ == "__main__":
    main(*sys.argv[1:3])
