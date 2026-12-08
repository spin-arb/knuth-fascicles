"""After writing: re-check every touched facet's code in the authority files and find phrases on
their stated pages of the rendered drafts.

usage: python3 -I tools/probe.py REPO MSC_2020.csv acm_ccs2012.xml fasc12a.txt fasc14a.txt
The .txt files are pdftotext -layout renderings of the pinned drafts (not committed); printed
page n is form-feed page n+3 (pf12a) and n+4 (pf14a). Whitespace is collapsed and ligatures
(fi, fl, ff) are unfolded on both sides before comparing.
"""
import csv, hashlib, os, re, sys, tomllib

PROBES = [  # (work, page, phrase)
    ("pf12a", 1, "the equivalence classes of this relation are the connected components"),
    ("pf12a", 3, "visit every vertex and every arc of a graph"),
    ("pf12a", 3, "marks every vertex and visits every arc of g"),
    ("pf12a", 4, "called depth-first search, which turns out to be far more useful"),
    ("pf12a", 4, "uses a subset of g's arcs to construct an oriented spanning forest"),
    ("pf12a", 6, "The nontree arcs can in fact be easily classified by looking at PRE and POST"),
    ("pf12a", 6, "are called the strong components of g"),
    ("pf12a", 8, "Then the leftmost element of each Sj"),
    ("pf12a", 9, "Then the vertices of Cj are"),
    ("pf12a", 9, "v is the leader of the current sink component if and only if LOW(v) = PRE(v)"),
    ("pf12a", 10, "this algorithm determines the strong components of g"),
    ("pf12a", 11, "Algorithm T makes at most 6m + 14n accesses"),
    ("pf12a", 11, "equivalence classes are called the weak components of g"),
    ("pf12a", 12, "A nonempty digraph is weakly connected if and only if"),
    ("pf12a", 14, "this algorithm extends Algorithm T by also identifying g's weak components"),
    ("pf12a", 16, "The fact that depth-first search is extremely useful for graph algorithms"),
    ("pf12a", 34, "According to Lemma S, a new strong component should be identified"),
    ("pf14a", 0, "It's the same concept as a binary relation between two sets X and Y"),
    ("pf14a", 0, "one of the great success stories of combinatorial algorithms"),
    ("pf14a", 1, "an augmenting path, because it allows us to improve"),
    ("pf14a", 4, "computes a maximum cardinality matching"),
    ("pf14a", 5, "the size of the current matching is at least"),
    ("pf14a", 5, "Every time a dag is constructed, the value of L increases"),
    ("pf14a", 7, "led to a procedure that is essentially equivalent to Algorithm H"),
]
OFF = {"pf12a": 3, "pf14a": 4}

def norm(s):
    for a, b in (("ﬁ", "fi"), ("ﬂ", "fl"), ("ﬀ", "ff"), ("’", "'"), ("−", "-")):
        s = s.replace(a, b)
    return re.sub(r"\s+", " ", s)

def main(repo, msc_p, ccs_p, t12, t14):
    here = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    msc = {r["code"].strip('"') for r in csv.DictReader(open(msc_p, encoding="latin-1"), delimiter="\t")}
    ccs = set(re.findall(r'rdf:about="([^"]+)"', open(ccs_p).read()))
    fv = list(csv.DictReader(open(os.path.join(here, "data/facet-verdicts.tsv")), delimiter="\t"))
    ok = bad = 0
    for v in fv:
        d = tomllib.load(open(os.path.join(repo, "inventory/concepts", v["concept"] + ".toml"), "rb"))
        code = v["new_code"] or v["code"]
        f = [x for x in d["facets"] if x["scheme"] == v["scheme"] and x["code"] == code]
        want = "observed" if v["verdict"] == "agree" else "provisional"
        good = len(f) == 1 and f[0]["standing"] == want and f[0]["match"] == v["match"]
        if v["scheme"] == "msc2020":
            good &= code in msc
        elif v["scheme"] == "acm-ccs-2012":
            good &= code in ccs
        ok += good; bad += not good
        if not good:
            print("FACET FAIL", v["concept"], v["scheme"], code)
    print(f"facets re-checked in records and authority files: {ok}/{ok + bad}")
    pages = {"pf12a": open(t12).read().split("\f"), "pf14a": open(t14).read().split("\f")}
    hit = 0
    for w, p, phrase in PROBES:
        text = norm(pages[w][p + OFF[w]])
        found = norm(phrase).replace("()", "").replace("  ", " ") in text.replace("()", "").replace("  ", " ")
        hit += found
        print(f"{'ok  ' if found else 'MISS'} {w} p.{p}: {phrase}")
    print(f"page probes: {hit}/{len(PROBES)}")

if __name__ == "__main__":
    main(*sys.argv[1:6])
