"""Write data/facet-verdicts.tsv: one row per #161 facet with this reader's verdict.

usage: python3 -I tools/verdicts.py REPO_ROOT > data/facet-verdicts.tsv
Verdicts: agree (-> observed), correct (match changed, stays provisional), held (stays provisional
with a note). Judgements are the reader's, listed in JUDGED below; every other facet that passed
data/check-a.tsv and has a found probe for its concept in data/probe.txt is `agree`.
"""
import csv, os, sys
root = sys.argv[1]
here = os.path.join(root, "research/crosswalk/wikidata-oeis-7-1-boolean-second-reader")
# (concept, wikidata QID) -> (verdict, new match or '', note). Applies to the QID's enwiki mirror too.
JUDGED = {
 ("median-graph", "Q7140363"): ("correct", "broadMatch", "every median graph is a partial cube but not conversely: pf0b exercise 76 (p.44) treats median graphs as partial cubes (margin 'partial cube'), and answer 80(b) (p.65) shows the cycle C2m is a partial cube whose vertices lack a median for m > 2; so the item is a superclass the record names, and broadMatch holds where relatedMatch was written"),
 ("truth-table-bead", "Q219079"): ("correct", "broadMatch", "the record defines a bead as a truth table of order n that is not a square (pf1b p.2), so truth tables are a superclass the record names; broadMatch holds where relatedMatch was written"),
 ("boolean-normal-forms", "Q903789"): ("correct", "narrowMatch", "the record covers DNF and CNF (pf0b pp.7-9); the item is the DNF half, which the first reader's own note calls narrower than the record; SKOS narrowMatch states that, relatedMatch does not"),
 ("boolean-normal-forms", "Q846564"): ("correct", "narrowMatch", "the record covers DNF and CNF (pf0b pp.7-9); the item is the CNF half, which the first reader's own note calls narrower than the record; SKOS narrowMatch states that"),
 ("boolean-normal-forms", "Q2719417"): ("correct", "narrowMatch", "the item's canonical forms are the full DNF of minterms and full CNF of maxterms, which the record contains as special cases (pf0b pp.7-8); narrowMatch"),
 ("boolean-normal-forms", "Q16843005"): ("correct", "narrowMatch", "the item is the disjunctive prime form (OR of all prime implicants), one form the record contains (pf0b p.8; Blake named p.78); narrowMatch"),
 ("permutation-network", "Q4418086"): ("held", "", "held: a Benes network is a recursively built rearrangeable Clos network in the literature, so broadMatch is plausible, but neither the record nor pf1a (p.13 names Duguid, Le Corre, Slepian and Benes; no 'Clos') names the Clos network; the placement rests on the enwiki redirect alone, outside the first reader's frozen broadMatch licence; a further reader with a Clos-network source should settle it"),
 ("bit-permutation-by-delta-swaps", "Q4418086"): ("held", "", "held: the record and pf1a p.13 name the Benes network, not the Clos network; the association rests on the enwiki redirect 'Benes network' -> 'Clos network' alone; a further reader with a Clos-network source should settle it"),
}
NOTES = {
 ("sideways-heap", "Q16707838"): "agree; note: the record's 'implicit binary tree' (pf1a pp.32-33) could license broadMatch to implicit data structures, but the sideways heap is a numbering of an infinite tree rather than stored data, so relatedMatch stands",
 ("boolean-programming-problem", "Q6042592"): "agree; note: linear Boolean programming (pf1b p.4) allows an arbitrary Boolean constraint f rather than linear inequalities, so integer programming is associated rather than a stated superclass",
 ("horn-function", "Q933932"): "agree; the record's label names Horn clauses with Horn functions, so closeMatch rather than exactMatch",
}
first = "research/crosswalk/wikidata-oeis-7-1-boolean/"
probes = {}
for line in open(os.path.join(here, "data/probe.txt")):
    if line.startswith("found"):
        _, c, loc, _ = line.rstrip("\n").split("\t")
        probes.setdefault(c, []).append(loc.replace("fasc", "pf"))
checks = {(r["concept"], r["scheme"], r["code"]): r for r in csv.DictReader(open(os.path.join(here, "data/check-a.tsv")), delimiter="\t")}
pl = list(csv.DictReader(open(os.path.join(root, first, "data/placements.tsv")), delimiter="\t"))
import json, urllib.parse
wd = {b["item"]["value"].rsplit("/", 1)[1]: b for b in json.load(open(os.path.join(here, "data/wikidata-items-2026-12-08.json")))["results"]["bindings"]}
def wptitle(q):
    a = wd[q].get("article", {}).get("value")
    return "en:" + urllib.parse.unquote(a.rsplit("/wiki/", 1)[1]) if a else None
w = csv.writer(sys.stdout, delimiter="\t", lineterminator="\n")
w.writerow(["concept", "scheme", "code", "match", "verdict", "new_match", "pages", "note"])
for r in pl:
    c, q = r["concept"], r["qid"]
    v, nm, note = JUDGED.get((c, q), ("agree", "", NOTES.get((c, q), "agree")))
    pages = ", ".join(sorted(set(probes.get(c, []))))
    if v == "agree" and not pages:
        v, note = "held", "held: no page probe found for this concept"
    for scheme, code in (("wikidata", q), ("wikipedia", wptitle(q))):
        k = (c, scheme, code)
        assert k in checks and checks[k]["check"] == "found", k
        w.writerow([c, scheme, code, r["match"], v, nm, pages, note])
for r in csv.DictReader(open(os.path.join(root, first, "data/oeis-placements.tsv")), delimiter="\t"):
    k = (r["concept"], "oeis", r["A"])
    assert checks[k]["check"] == "found", k
    w.writerow([r["concept"], "oeis", r["A"], checks[k]["match"], "agree", "", "pf0b p.33",
                "agree: this reader's fetch and own comparison match the terms printed in pf0b p.33 (Tables 3-5)"])
