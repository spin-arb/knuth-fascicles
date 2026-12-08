"""Write the second reading's MSC2020 verdicts into the 55 concept records of data/concepts.txt.

usage: python3 -I tools/apply.py REPO
data/facet-verdicts.tsv: agree -> observed; disagree -> match corrected, stays provisional;
hold -> stays provisional with a note. Evidence names the checked authority file and the pinned
draft pages read; the first reader's evidence is kept in front. Every edit is a whole-line
replacement of one inline table; the result is re-parsed and compared field by field.
Adapted from research/crosswalk/mpr-facets-second-reader/tools/apply.py.
"""
import csv, os, re, sys, tomllib

RUN = "second reading 2026-12-08, research/crosswalk/mcr-msc-second-reader"
MSC = "MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, fetched afresh, digest checked)"
HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def q(s):
    return '"' + s.replace("\\", "\\\\").replace('"', '\\"') + '"'


def facet_line(f):
    return ("  { scheme = %s, code = %s, match = %s, standing = %s, evidence = %s }"
            % tuple(q(f[k]) for k in ("scheme", "code", "match", "standing", "evidence")))


def pages(repo, spec):
    """'pf3b p.53; pf3a p.2' -> 'sources/registry.tsv:fasc3b.ps.gz p.53 (sha256 27406c17…, ...)'."""
    reg = {r["work"]: r for r in csv.DictReader(open(os.path.join(repo, "sources/registry.tsv")),
                                               delimiter="\t") if r["kind"] == "text"}
    out = []
    for part in spec.split("; "):
        work, pg = part.split(" ")
        r = reg[work]
        out.append(f"sources/registry.tsv:{r['id']} {pg} (sha256 {r['sha256'][:8]}…, fetched afresh, digest checked)")
    return ", ".join(out)


def main(repo):
    reads = {(r["concept"], r["code"]): r["authority_reads"]
             for r in csv.DictReader(open(os.path.join(HERE, "data/check-a.tsv")), delimiter="\t")
             if r["found"] == "yes"}
    fv = {(r["concept"], r["code"]): r
          for r in csv.DictReader(open(os.path.join(HERE, "data/facet-verdicts.tsv")), delimiter="\t")}
    n = {"agree": 0, "disagree": 0, "hold": 0}
    for c in sorted({k[0] for k in fv}):
        path = os.path.join(repo, "inventory/concepts", c + ".toml")
        text = open(path).read()
        before = tomllib.loads(text)
        lines = text.split("\n")
        expect = []
        for f in before["facets"]:
            k = (c, f["code"])
            v = fv[k]
            assert v["match"] == f["match"] and f["standing"] == "provisional" and f["scheme"] == "msc2020", v
            auth = f"code and label '{reads[k]}' re-read in {MSC}"
            read = f"read on {pages(repo, v['page'])}: {v['note']}"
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
