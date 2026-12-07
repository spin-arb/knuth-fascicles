"""Write the second reading's verdicts into the pf8a concept records.

usage: python3 -I tools/apply.py REPO
Facets: data/facet-verdicts.tsv (agree -> observed with the checked evidence; correct -> new
match, provisional) and NEW_FACETS (provisional). Relations: data/relation-verdicts.tsv plus the
explicit evidence strings below. Every edit is a whole-line replacement of one inline table; the
result is re-parsed and compared field by field.
"""
import csv, os, re, sys, tomllib

PIN = "pf8a (sources/registry.tsv:fasc8a.ps.gz, sha256 edf5e819…)"
RUN = "second reading 2026-12-07, research/crosswalk/pf8a-second-reader"
MSC = "MSC_2020.csv (msc2020.org, sha256 f7c889354c20…)"
CCS = "the ACM CCS 2012 SKOS file (dl.acm.org, sha256 49f791172553…)"
WD = "research/crosswalk/facetless-first-placements/data/wikidata-enwiki-titles-2026-12-07.json"
WD2 = "research/crosswalk/facetless-first-placements/data/wikidata-enwiki-titles-2-2026-12-07.json"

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

NEW_FACETS = {
    "algorithm-7-2-2-4e": [
        ("msc2020", "05C45", "broadMatch", "Eulerian and Hamiltonian graphs", "counts the Hamiltonian cycles of each induced subgraph (pf8a p.26)"),
        ("msc2020", "05C30", "relatedMatch", "Enumeration in graph theory", "a counting algorithm (pf8a p.26)"),
        ("acm-ccs-2012", "10002950.10003624.10003633.10003641", "relatedMatch", "Mathematics of computing → Discrete mathematics → Graph theory → Graph enumeration", "counting cycles in a graph (pf8a p.26)"),
        ("wikidata", "Q9197353", "relatedMatch", f"Hamiltonian cycle (enwiki 'Hamiltonian cycle'; {WD})", "the object counted (pf8a p.26)"),
        ("wikipedia", "en:Hamiltonian cycle", "relatedMatch", f"enwiki sitelink of Q9197353 ({WD})", "the object counted"),
    ],
    "knights-tour": [
        ("wikidata", "Q12524", "exactMatch", f"knight's tour (enwiki 'Knight's tour'; {WD})", "the same puzzle (pf8a p.3)"),
        ("msc2020", "05C45", "relatedMatch", "Eulerian and Hamiltonian graphs", "a knight's tour is a Hamiltonian path or cycle of the knight graph (pf8a p.3)"),
    ],
    "hamiltonian-cycle-problem": [
        ("wikidata", "Q987652", "closeMatch", f"Hamiltonian path problem (enwiki 'Hamiltonian path problem'; {WD})", "the item is the decision problem; the record also covers listing and counting (pf8a pp.1, 8)"),
    ],
}

REL_EVIDENCE = {
    ("algorithm-7-2-2-4b", "variant-of", "algorithm-7-2-2-4h"):
        f"{PIN} p.32 calls Algorithm B 'a variant of Algorithm H'; steps B1-B16 (p.34) parallel H1-H16; {RUN}",
    ("algorithm-7-2-2-4c", "implements", "cycle-cover"):
        f"{PIN} p.37 (the solver is asked only for a cycle cover), p.40 step C2 (clauses specifying a cycle cover), Fig. 127 p.38; {RUN}",
    ("algorithm-7-2-2-4e-plus", "variant-of", "algorithm-7-2-2-4e"):
        "programs.html entry DYNAHAMP (sources/registry.tsv:programs.html); pf8a:7.2.2.4 p.iv and p.29 (E+ obtained from E by a few changes) (sources/registry.tsv:fasc8a.ps.gz)",
    ("algorithm-7-2-2-4e-plus", "applied-to", "knights-tour"):
        f"pf8a:7.2.2.4:ex-210 p.61 (open m x n knight's tours counted through Algorithm E+) (sources/registry.tsv:fasc8a.ps.gz); {RUN}",
    ("algorithm-7-2-2-4f", "solves", "hamiltonian-cycle-problem"):
        "pf8a:7.2.2.4 pp.9-11 (sources/registry.tsv:fasc8a.ps.gz): F extends a path until no flip helps and finds Hamiltonian paths in practice (p.11), but does not decide whether one exists; 'solves' is our reading",
    ("algorithm-7-2-2-4w", "solves", "hamiltonian-cycle-problem"):
        "pf8a:7.2.2.4 pp.7-8 (sources/registry.tsv:fasc8a.ps.gz): a heuristic whose path is only 'hopefully' Hamiltonian (p.7) and which can fail (p.8); 'solves' is our reading",
    ("algorithm-7-2-2-4w", "implements", "backtracking"):
        "programs.html entry BACK-WARNSDORF (sources/registry.tsv:programs.html) and pf8a:7.2.2.4 p.iv pair W with that program; but the printed steps W1-W7 (p.7) make one greedy pass in linear time with no backtracking, so the relation holds of the program's name, not of Algorithm W as printed (second reading 2026-12-07)",
    ("knights-tour", "exemplifies", "hamiltonian-cycle-problem", "p.2"):
        "pf8a:7.2.2.4 p.3 (sources/registry.tsv:fasc8a.ps.gz) subsection 'Hamiltonian paths in antiquity' (from p.2): the knight's tour as a Hamiltonian cycle of the chessboard",
    ("shift-and-save-or-bump-digraph", "exemplifies", "hamiltonian-cycle-problem"):
        "pf8a:7.2.2.4:ex-223 to ex-225 p.63, answers p.109 (sources/registry.tsv:fasc8a.ps.gz)",
}

def main(repo):
    here = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    reads = {(r["concept"], r["scheme"], r["code"]): r["authority_reads"]
             for r in csv.DictReader(open(os.path.join(here, "data/check-a.tsv")), delimiter="\t")}
    fv = list(csv.DictReader(open(os.path.join(here, "data/facet-verdicts.tsv")), delimiter="\t"))
    rv = list(csv.DictReader(open(os.path.join(here, "data/relation-verdicts.tsv")), delimiter="\t"))
    concepts = sorted({r["concept"] for r in fv} | {r["concept"] for r in rv})
    for c in concepts:
        path = os.path.join(repo, "inventory/concepts", c + ".toml")
        text = open(path).read()
        before = tomllib.loads(text)
        lines = text.split("\n")
        expect_f = []
        for f in before["facets"]:
            v = next(r for r in fv if (r["concept"], r["scheme"], r["code"]) == (c, f["scheme"], f["code"]))
            auth = authority(f["scheme"], f["code"], reads[(c, f["scheme"], f["code"])])
            nf = dict(f)
            if v["verdict"] == "agree":
                nf["standing"] = "observed"
                nf["evidence"] = (f"{auth}; basis read on pf8a {v['page']}: {v['note']}; match strength is a "
                                  f"classification judgement, agreed by a second reader ({RUN})")
            elif v["verdict"] == "correct":
                nf["match"] = v["new_match"]
                nf["standing"] = "provisional"
                nf["evidence"] = (f"{auth}; {RUN}: match corrected from {f['match']} to {v['new_match']}: {v['note']}; "
                                  "classification judgement")
            else:
                raise SystemExit("unknown verdict " + v["verdict"])
            expect_f.append(nf)
            key = f'scheme = {q(f["scheme"])}, code = {q(f["code"])},'
            idx = [i for i, l in enumerate(lines) if key in l]
            assert len(idx) == 1, (c, key, idx)
            comma = "," if lines[idx[0]].rstrip().endswith(",") else ""
            lines[idx[0]] = facet_line(nf) + comma
        for (s, code, match, rd, basis) in NEW_FACETS.get(c, []):
            assert (c, s, code) not in reads, ("already present", c, code)
            nf = {"scheme": s, "code": code, "match": match, "standing": "provisional",
                  "evidence": f"{authority(s, code, rd)}; added by {RUN}; placement is a classification judgement (one reader): {basis}"}
            expect_f.append(nf)
            # insert before the closing ']' of facets
            start = next(i for i, l in enumerate(lines) if l.startswith("facets = ["))
            end = next(i for i in range(start, len(lines)) if lines[i].startswith("]"))
            if not lines[end - 1].rstrip().endswith(","):
                lines[end - 1] = lines[end - 1] + ","
            lines.insert(end, facet_line(nf))
        expect_r = []
        used = set()
        for r in before["relations"]:
            cand = [v for v in rv if (v["concept"], v["rel"], v["to"]) == (c, r["rel"], r["to"])
                    and id(v) not in used]
            v = cand[0]
            used.add(id(v))
            nr = dict(r)
            nr["standing"] = v["standing_after"]
            k3 = (c, r["rel"], r["to"])
            k4 = k3 + ("p.2",)
            if k4 in REL_EVIDENCE and "p.2 " in r["evidence"]:
                nr["evidence"] = REL_EVIDENCE[k4]
            elif k3 in REL_EVIDENCE and k4 not in REL_EVIDENCE:
                nr["evidence"] = REL_EVIDENCE[k3]
            expect_r.append(nr)
            if nr != r:
                key = rel_line(r)
                idx = [i for i, l in enumerate(lines) if l.rstrip().rstrip(",") == key]
                assert len(idx) == 1, (c, key)
                comma = "," if lines[idx[0]].rstrip().endswith(",") else ""
                lines[idx[0]] = rel_line(nr) + comma
        for v in rv:
            if v["concept"] == c and v["verdict"] == "add":
                nr = {"rel": v["rel"], "to": v["to"], "standing": v["standing_after"],
                      "evidence": REL_EVIDENCE[(c, v["rel"], v["to"])]}
                expect_r.append(nr)
                start = next(i for i, l in enumerate(lines) if l.startswith("relations = ["))
                end = next(i for i in range(start, len(lines)) if lines[i].startswith("]"))
                if not lines[end - 1].rstrip().endswith(","):
                    lines[end - 1] = lines[end - 1] + ","
                lines.insert(end, rel_line(nr))
        out = "\n".join(lines)
        after = tomllib.loads(out)
        assert after["facets"] == expect_f, c
        assert after["relations"] == expect_r, c
        for k in before:
            if k not in ("facets", "relations"):
                assert after[k] == before[k], (c, k)
        open(path, "w").write(out)
        print(c, "facets", len(after["facets"]), "relations", len(after["relations"]))

if __name__ == "__main__":
    main(sys.argv[1])
