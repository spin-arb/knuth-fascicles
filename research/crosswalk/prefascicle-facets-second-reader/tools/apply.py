"""Write data/judgements.tsv and apply the disposition to the concept files (see ../README.md).

usage: python3 -I apply.py REPO
Judgements default to agree; NOTES below holds the agree-with-note cases and their reasons (no facet
of the census was judged disagree). A facet is raised only if M1 = pass and M2 in pass/pass-prefix/
no-quote; its evidence keeps the first-reader text and appends this reading.
"""
import csv, json, os, re, sys, tomllib
repo = sys.argv[1]
R = os.path.join(repo, "research/crosswalk/prefascicle-facets-second-reader")
NOTES = {
    ("algorithm-7-2-1-6n", "Q332772"): "item described as binary strings; the record's Gray code for parentheses is a combinatorial Gray code, which the article's generalisations cover, so broadMatch holds",
    ("algorithm-7-2-1-6n", "en:Gray code"): "the article covers combinatorial generalisations beyond binary strings; broadMatch holds",
    ("algorithm-7-2-2-2c", "Q17008878"): "a specific CDCL solver; broadMatch would also be defensible",
    ("algorithm-7-2-2-2c", "en:Conflict-driven_clause_learning"): "a specific CDCL solver; broadMatch would also be defensible",
    ("algorithm-7-2-2-2d", "Q2030088"): "a cyclic-scan variant of DPLL; broadMatch would also be defensible",
    ("algorithm-7-2-2-2d", "en:DPLL_algorithm"): "a cyclic-scan variant of DPLL; broadMatch would also be defensible",
    ("ballot-number", "Q5051208"): "the same numbers indexed differently (C_pq against the triangle's C(n,k)); exactMatch as a sequence family",
    ("ballot-number", "en:Catalan's triangle"): "the same numbers indexed differently; exactMatch as a sequence family",
    ("boolean-programming-problem", "10003752.10003809.10011254.10011258"): "",
    ("boolean-programming-problem", "10002950.10003714.10003716.10011141.10010045"): "linear Boolean programming is 0-1 integer programming, so broadMatch would also be defensible",
    ("forest-binary-tree-correspondence", "Q10854318"): "the item is the representation, the record the bijection it realises; closeMatch holds",
    ("forest-binary-tree-correspondence", "en:Left-child right-sibling binary tree"): "the article is the representation, the record the bijection it realises; closeMatch holds",
    ("kreweras-lattice", "Q7049245"): "the item is noncrossing partitions, whose article treats their lattice; closeMatch, not exactMatch, is right",
    ("kreweras-lattice", "en:Noncrossing partition"): "the article treats the noncrossing partition lattice in a section; closeMatch holds",
    ("matrix-tree-theorem", "Q2226691"): "the record adds Knuth's aspects of product graphs to Kirchhoff's theorem; exactMatch on the theorem itself",
    ("matrix-tree-theorem", "en:Kirchhoff's theorem"): "the record adds Knuth's aspects of product graphs; exactMatch on the theorem itself",
    ("oriented-forest", "Q272735"): "the item is the free tree; its article also treats rooted trees and forests, so broadMatch is defensible",
    ("oriented-forest", "en:Tree (graph theory)"): "the article treats rooted trees and forests in sections; broadMatch is defensible",
    ("reliability-polynomial", "Q7254398"): "the multilinear representation is a pseudo-Boolean function, so broadMatch would also be defensible",
    ("reliability-polynomial", "en:Pseudo-Boolean_function"): "the multilinear representation is a pseudo-Boolean function, so broadMatch would also be defensible",
    ("schroder-tree", "Q15264444"): "the item is the number sequence (1, 1, 3, 11, 45, 197 as recorded); the trees are what it counts, so closeMatch holds",
    ("schroder-tree", "en:Schröder–Hipparchus number"): "the article is the number sequence the trees are counted by; closeMatch holds",
    ("theorem-7-1-1f", "05C60"): "retractions are graph homomorphisms, which the class covers; association only",
    ("threshold-function", "92B20"): "threshold functions as neuron models; association only",
    ("unique-table", "Q3366087"): "the unique table is hash consing applied to BDD nodes; broadMatch would also be defensible",
    ("unique-table", "en:Hash_consing"): "the unique table is hash consing applied to BDD nodes; broadMatch would also be defensible",
}
NOTES = {k: v for k, v in NOTES.items() if v}
def esc(s):
    return s.replace("\\", "\\\\").replace('"', '\\"')
wp_file = {}
for i in (0, 1):
    for pg in json.load(open(os.path.join(R, f"data/wp-{i}.json")))["query"]["pages"].values():
        wp_file[pg["title"]] = f"data/wp-{i}.json"
mech = list(csv.DictReader(open(os.path.join(R, "data/mechanical.tsv")), delimiter="\t"))
out = open(os.path.join(R, "data/judgements.tsv"), "w")
out.write("concept\tfacet_index\tscheme\tcode\tmatch\tM1\tM2\tjudgement\tnote\tdisposition\n")
by_file = {}
for r in mech:
    note = NOTES.get((r["concept"], r["code"]), "")
    j = "agree-with-note" if note else "agree"
    ok = r["M1_code"] == "pass" and r["M2_label"] in ("pass", "pass-prefix", "no-quote")
    disp = "raised-to-observed" if ok else "left-provisional"
    out.write("\t".join([r["concept"], r["facet_index"], r["scheme"], r["code"], r["match"], r["M1_code"], r["M2_label"], j, note, disp]) + "\n")
    if ok:
        by_file.setdefault(r["concept"], []).append((r, j, note))
out.close()
TAG = "second reading 2026-12-08 (classification-crosswalk--prefascicle-facets-second-reader): "
REF = " (research/crosswalk/prefascicle-facets-second-reader/data/judgements.tsv)"
n = 0
for c, items in by_file.items():
    p = os.path.join(repo, "inventory/concepts", c + ".toml")
    lines = open(p).read().split("\n")
    for r, j, note in items:
        s, code = r["scheme"], r["code"]
        pin = r["pinned_label"]
        if s == "msc2020":
            what = f"code and label '{pin}' re-read in the pinned MSC_2020.csv (sha256 f7c889354c20…, fetched afresh, digest checked)"
        elif s == "acm-ccs-2012":
            what = f"concept and path '{pin}' re-read in the pinned acm_ccs2012-1626988337597.xml (sha256 49f791172553…, digest checked)"
        elif s == "oeis":
            what = f"entry name '{pin}' re-read in the OEIS JSON fetched 2026-12-08 (digest in research/crosswalk/prefascicle-facets-second-reader/data/pins.sha256)"
        elif s == "wikidata":
            lab, desc, en = (pin.split(" | ") + ["", ""])[:3]
            what = f"item '{lab}' ({desc}), {en.replace('enwiki=', 'enwiki sitelink ')}, not a redirect, re-read through the Wikidata Query Service 2026-12-08 (research/crosswalk/prefascicle-facets-second-reader/data/wqs.json)"
        else:
            t = code.removeprefix("en:").replace("_", " ")
            what = f"page '{t}' is an article, not a redirect, with {pin} (Wikipedia pageprops 2026-12-08, research/crosswalk/prefascicle-facets-second-reader/{wp_file[t]})"
        verdict = "match judged agree" if j == "agree" else f"match judged agree with a note: {note}"
        idx = [k for k, L in enumerate(lines) if f'scheme = "{s}", code = "{code}"' in L and 'standing = "provisional"' in L]
        assert len(idx) == 1, (c, s, code, idx)
        L = lines[idx[0]]
        assert L.rstrip().endswith('" },') or L.rstrip().endswith('" }'), L
        tail = '" },' if L.rstrip().endswith(",") else '" }'
        body = L.rstrip()[: -len(tail)]
        extra = "" if "match strength is a classification judgement" in body else "; match strength is a classification judgement"
        body = body.replace('standing = "provisional"', 'standing = "observed"', 1)
        lines[idx[0]] = body + extra + "; " + esc(TAG + what + "; " + verdict + REF) + tail
        n += 1
    open(p, "w").write("\n".join(lines))
    d = tomllib.load(open(p, "rb"))
    for r, j, note in items:
        assert d["facets"][int(r["facet_index"])]["standing"] == "observed", (c, r["facet_index"])
print("raised", n, "files", len(by_file))
