"""Write the second reading's verdicts into the pf0a concept records.

usage: python3 -I tools/apply.py REPO
Facets: data/facet-verdicts.tsv (agree -> observed with the checked evidence). Only provisional
facets are touched; observed facets, relations and every other field must come back unchanged.
Every edit is a whole-line replacement of one inline table; the result is re-parsed and compared
field by field. Adapted from research/crosswalk/pf7a-facets-second-reader/tools/apply.py.
"""
import csv, os, sys, tomllib

RUN = "second reading 2026-12-08, research/crosswalk/pf0a-facets-second-reader"
PIN = "pf0a (sources/registry.tsv:fasc0a.ps.gz, sha256 3fc8eac4…)"
MSC = "MSC_2020.csv (msc2020.org, sha256 f7c889354c20…)"
FIRST = {("hamiltonian-cycle-problem", "wikidata", "Q987652"):
         "; first placed by second reading 2026-12-07, research/crosswalk/pf8a-second-reader (pf8a pp.1, 8)"}

def q(s):
    return '"' + s.replace("\\", "\\\\").replace('"', '\\"') + '"'

def facet_line(f):
    return ("  { scheme = %s, code = %s, match = %s, standing = %s, evidence = %s }"
            % tuple(q(f[k]) for k in ("scheme", "code", "match", "standing", "evidence")))

def authority(scheme, code, reads):
    if scheme == "msc2020":
        return f"code and label '{reads}' read in {MSC}"
    label, rest = reads.split(" (", 1)
    src = rest.rsplit("; ", 1)[1].rstrip(")")
    kind = ("saved Special:EntityData answer" if "items-Q" in src
            else "saved Wikidata Query Service answer")
    return f"item {code} labelled '{label}' with sitelink {rest.split(';')[0]} in the {kind} ({src})"

def main(repo):
    here = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    reads = {(r["concept"], r["scheme"], r["code"]): r["authority_reads"]
             for r in csv.DictReader(open(os.path.join(here, "data/check-a.tsv")), delimiter="\t")}
    fv = list(csv.DictReader(open(os.path.join(here, "data/facet-verdicts.tsv")), delimiter="\t"))
    concepts = sorted({r["concept"] for r in fv})
    n = 0
    for c in concepts:
        path = os.path.join(repo, "inventory/concepts", c + ".toml")
        text = open(path).read()
        before = tomllib.loads(text)
        lines = text.split("\n")
        expect = []
        for f in before["facets"]:
            if f["standing"] != "provisional":
                expect.append(f)
                continue
            v = next(r for r in fv if (r["concept"], r["scheme"], r["code"]) == (c, f["scheme"], f["code"]))
            assert v["match"] == f["match"], (c, f["code"])
            assert v["verdict"] == "agree", v
            nf = dict(f)
            nf["standing"] = "observed"
            nf["evidence"] = (f"{authority(f['scheme'], f['code'], reads[(c, f['scheme'], f['code'])])}; "
                              f"basis read on {PIN} {v['page']}: {v['note']}; match strength is a "
                              f"classification judgement, agreed by a second reader ({RUN})"
                              f"{FIRST.get((c, f['scheme'], f['code']), '')}")
            expect.append(nf)
            n += 1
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
    print(f"{len(concepts)} records; {n} facets observed")

if __name__ == "__main__":
    main(sys.argv[1])
