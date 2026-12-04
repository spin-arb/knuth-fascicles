#!/usr/bin/env python3
"""Unit records and exercise sidecars for pre-fascicles 3a and 3b (2005 drafts of Fascicle 3 material).

Adapted from research/inventory/prefascicles-2a-2b/tools/records_2.py: preface lists and
tables are per section here. Structure from tools/structure_pages.py (cached s3a.json, s3b.json).

Inputs: the cached structure JSON of tools/prefascicle2.py per draft (s8b.json ...), the cached
PDFs (for Knuth's cross-references, read section by section), and CURATED below: what each
draft's preface and heads state, read by hand from the pinned text on 2026-12-04 with the page
given. Output: inventory/units/<work>/<section>.toml (+ .exercises.tsv). Locators, Knuth's names
and labels, and our own short notes only.

Usage: records_pf.py CACHE_DIR OUT_UNITS_DIR
"""
import json
import pathlib
import re
import subprocess
import sys

REG = {"pf3a": "fasc3a.ps.gz", "pf3b": "fasc3b.ps.gz"}
PRINTING = {"pf3a": "zeroth printing (revision 11), 31 Mar 2005",
            "pf3b": "zeroth printing (revision 15), 31 Mar 2005"}
# Knuth's preface lists, read on 2026-12-04, keyed by section (complete lists, no ". . .")
LISTS = {
    ("pf3a", "7.2.1.3"): {"research-level": [53, 56, 67, 83], "unsolved-in-answer": [59, 63, 101, 105, 109],
                          "credit-wanted": [9, 18, 19, 20, 26, 27, 28, 30, 31, 32, 33, 34, 35, 36, 37, 41, 42, 43, 44, 45, 48, 51, 59, 62, 63, 64, 65, 66, 69, 79, 82, 85, 86, 87, 93, 110]},
    ("pf3b", "7.2.1.4"): {"research-level": [51, 62, 63, 71], "unsolved-in-answer": [48, 69],
                          "credit-wanted": [20, 27, 48, 49, 50, 56]},
    ("pf3b", "7.2.1.5"): {"research-level": [18, 66, 74, 77],
                          "credit-wanted": [2, 6, 8, 9, 25, 26, 35, 38, 47, 50, 52, 56, 76]},
}
TITLE_FIX = {("pf3a", "F"): "Filling a rucksack"}  # pdfium splits "Filling" as "Fil ling"
CURATED = {
    ("pf3a", "7.2.1.3"): dict(
        title="Generating all combinations", parent="pf3a:7.2.1", pages="1-35",
        subsections=[("Lexicographic generation", "4"), ("Binomial trees", "6"), ("Gray codes for combinations", "8"), ("Near-perfect schemes", "11"), ("*Analysis of Chase's sequence (starred)", "13"), ("*Near-perfect multiset permutations (starred)", "14"), ("*Perfect schemes (starred)", "15"), ("*Combinations of a multiset (starred)", "16"), ("*Shadows (starred)", "18"), ("Exercises", "25")],
        theorems=[("thm-L", "Theorem L", "6"), ("thm-N", "Theorem N", "11"), ("thm-P", "Theorem P", "15"), ("thm-K", "Theorem K", "18"), ("thm-M", "Theorem M", "19"), ("thm-W", "Theorem W", "22"), ("lemma-S", "Lemma S", "23"), ("cor-C", "Corollary C", "25")], programs=[],
        tables=[(1, "3"), (2, "12"), (3, "21")],
        notes="Lexicographic generation of combinations (Algorithms L and T, both titled lexicographic combinations), filling a rucksack (Algorithm F), binomial trees, revolving-door Gray codes (Algorithm R), near-perfect and perfect schemes with Chase's sequence (Algorithm C), multiset combinations and shadows. Tables 1-3; Figs. 26-27. Every exercise has an answer head. Pages are this 2005 draft's; they coincide with the printed Fascicle 3 (2005) for 7.2.1.3's text and exercises and are 51 pages earlier for its answers (research/inventory/prefascicles-3a-3b/data/errata-align-4f3.tsv)."),
    ("pf3b", "7.2.1.4"): dict(
        title="Generating all partitions", parent="pf3b:7.2.1", pages="0-25",
        subsections=[("Generating all partitions of an integer", "1"), ("Other representations of partitions", "3"), ("The number of partitions", "5"), ("The number of parts", "9"), ("Analysis of the algorithms", "13"), ("*A Gray code for partitions (starred)", "15"), ("Exercises", "17")],
        theorems=[("thm-D", "Theorem D", "8"), ("thm-E", "Theorem E", "10"), ("thm-C", "Theorem C", "13"), ("thm-H", "Theorem H", "14"), ("thm-S", "Theorem S", "17")], programs=[],
        tables=[(1, "0"), (2, "10"), (3, "15")],
        notes="Integer partitions: generation in reverse lexicographic order (Algorithm P) and into a fixed number of parts (Algorithm H), other representations, counting partitions and parts, analysis of the algorithms, and a Gray code for partitions. Tables 1-3; Figs. 28-31, and Fig. 32 inside the exercises. No answer head for exercises 51, 61 and 63. Pages are this draft's; the printed Fascicle 3 carries the text and exercises 36 pages later and the answers 59 pages later (data/errata-align-4f3.tsv)."),
    ("pf3b", "7.2.1.5"): dict(
        title="Generating all set partitions", parent="pf3b:7.2.1", pages="25-50",
        subsections=[("Gray codes for set partitions", "27"), ("The number of set partitions", "28"), ("*Asymptotic estimates (starred)", "29"), ("*Random set partitions (starred)", "36"), ("*Partitions of a multiset (starred)", "38"), ("Exercises", "41")],
        theorems=[], programs=[],
        tables=[(1, "41")],
        notes="Set partitions as restricted growth strings (Algorithm H, lexicographic order), Gray codes for them, the number of set partitions with starred asymptotic estimates, random set partitions, and partitions of a multiset (Algorithm M, multipartitions in decreasing lexicographic order). Table 1 (radix sorting and multipartitions, numbered within this section); Figs. 33-35. No answer head for exercises 74 and 77. Same page offsets to the printed Fascicle 3 as 7.2.1.4 (+36 text, +59 answers)."),
}
REFS = [
    ("section", re.compile(r"\bSections?\s+(\d+(?:\.\d+)+)")),
    ("algorithm", re.compile(r"\bAlgorithms?\s+(\d+(?:\.\d+)+[A-Z][′']?)")),
    ("exercise", re.compile(r"\bexercises?\s+(\d+(?:\.\d+)+|MPR)[–{-](\d+)")),
    ("theorem", re.compile(r"\b(?:Theorem|Lemma|Corollary)\s+(\d+(?:\.\d+)+[A-Z])")),
]


def q(s):
    return json.dumps(s, ensure_ascii=False)


def section_text(pages_json, pages, sec):
    """Repaired text of the pages assigned to sec (body and its exercises) by the structure."""
    P = {p["index"]: p["text"] for p in json.load(open(pages_json))}
    return "\n".join(P[p["index"]] for p in pages if p["section"] == sec and p["region"] in ("body", "exercises"))


def main(cache, outdir):
    cache, outdir = pathlib.Path(cache), pathlib.Path(outdir)
    for (work, sec), cur in CURATED.items():
        d = json.load(open(cache / ("s%s.json" % work[2:])))
        src = "sources/registry.tsv:" + REG[work]
        E = [e for e in d["exercises"] if e["section"] == sec]
        real = [e for e in E if not e["dummy"]]
        ans = d["answers"].get(sec, {}).get("first_page", {})
        algs = [a for a in d["algorithms"] if a["section"] == sec]
        figs, seen = [], set()
        for f in d["figures"]:
            if f["section"] == sec and f["n"] not in seen:
                seen.add(f["n"])
                figs.append(f)
        ex_pages = sorted({int(e["page"]) for e in E}) if E else []
        ans_pages = sorted({int(v) for v in ans.values()}) if ans else []
        uid = "%s:%s" % (work, sec)
        L = ['id = %s' % q(uid), 'work = %s' % q(work), 'section = %s' % q(sec),
             'title = %s' % q(cur["title"]), 'parent = %s' % q(cur["parent"]),
             'pages = %s' % q(cur["pages"])]
        if ex_pages:
            L.append('exercise_pages = %s' % q("%d-%d" % (ex_pages[0], ex_pages[-1]) if len(ex_pages) > 1 else str(ex_pages[0])))
            L.append('answer_pages = %s' % q("%d-%d" % (ans_pages[0], ans_pages[-1]) if len(ans_pages) > 1 else str(ans_pages[0])))
        L.append('editions = [%s]' % q("%s %s" % (work, PRINTING[work])))
        L.append('incorporated_into = "unknown"  # a pre-fascicle precedes its hardcover volume; not yet incorporated')
        L.append('subsections = [%s]' % ", ".join('{ title = %s, page = %s }' % (q(t), q(p)) for t, p in cur["subsections"]))
        L.append('algorithms = [')
        L.append(",\n".join('  { id = %s, label = %s, page = %s, steps = %s, standing = "observed", evidence = %s }' % (
            q("%s:alg-%s" % (uid, a["letter"])), q("Algorithm %s (%s)" % (a["letter"], TITLE_FIX.get((work, a["letter"]), a["title"]))), q(a["page"]),
            q(", ".join(s["step"] for s in a["steps"])), q("%s p.%s" % (src, a["page"]))) for a in algs))
        L.append(']')
        L.append('programs = [')
        L.append(",\n".join('  { program = %s, url_path = %s, implements = %s, standing = "observed", evidence = %s }' % (
            q(p), q(u), q("%s:alg-T and %s:alg-W (jointly, as the preface states)" % (uid, uid)),
            q("%s preface p.iv" % src)) for p, u in cur["programs"]))
        L.append(']')
        L.append('theorems = [')
        L.append(",\n".join('  { id = %s, label = %s, page = %s, standing = "observed", evidence = %s }' % (
            q("%s:%s" % (uid, k)), q(lbl), q(p), q("%s p.%s" % (src, p))) for k, lbl, p in cur["theorems"]))
        L.append(']')
        L.append('figures = [%s]' % ", ".join('{ id = %s, page = %s }' % (q("%s:fig-%d" % (uid, f["n"])), q(f["page"])) for f in figs))
        L.append('tables = [%s]' % ", ".join('{ id = %s, page = %s }' % (q("%s:table-%d" % (uid, n)), q(p)) for n, p in cur.get("tables", [])))
        if real:
            ns = sorted(e["n"] for e in real)
            lists = LISTS.get((work, sec), {})
            rl = [e for e in real if e["level"] >= 46]
            L.append('exercises = { count = %d, ranges = [%s], numbering_gaps = %d, recommended = %d, research_level = [%s], dummies_not_counted = [%s], sidecar = %s }' % (
                len(real), q("%d-%d" % (ns[0], ns[-1])), ns[-1] - ns[0] + 1 - len(ns),
                sum(e["recommended"] for e in real), ", ".join(q("%d [%s]" % (e["n"], e["rating"])) for e in rl),
                ", ".join(str(e["n"]) for e in E if e["dummy"]),
                q("inventory/units/%s/%s.exercises.tsv" % (work, sec))))
            with open(outdir / work / ("%s.exercises.tsv" % sec), "w") as f:
                f.write("item\tn\tpage\trating\tlevel\trecommended\tanswer_page\tresearch_level\tknuth_lists\tstanding\tevidence\n")
                for e in real:
                    kl = ",".join(k for k, v in lists.items() if e["n"] in v)
                    ap = ans.get(str(e["n"]), "unknown")
                    f.write("%s:ex-%d\t%d\t%s\t%s\t%d\t%s\t%s\t%s\t%s\tobserved\t%s p.%s; answer p.%s\n" % (
                        uid, e["n"], e["n"], e["page"], e["rating"], e["level"], str(e["recommended"]).lower(),
                        ap, str(e["level"] >= 46).lower(), kl, src, e["page"], ap))
        else:
            L.append('exercises = { count = 0, ranges = [] }  # none printed at this level')
        L.append('defines = []  # concept records for this draft not yet written (see the investigation findings)')
        L.append('uses = []')
        txt = section_text(str(cache / ("fasc%s.pages.json" % work[2:])), d["pages"], sec)
        refs = set()
        for kind, rx in REFS:
            for m in rx.finditer(txt):
                g = m.groups()
                if kind == "section" and g[0] == sec:
                    continue
                refs.add("%s %s" % (kind, "-".join(g)))
        L.append('cross_refs = [%s]' % ", ".join(q(r) for r in sorted(refs)))
        L.append('standing = "observed"')
        L.append('evidence = [%s, %s]' % (q(src), q("research/inventory/prefascicles-3a-3b/LOG.md")))
        L.append('notes = """%s"""' % cur["notes"])
        txt_out = "\n".join(L).replace("[\n]", "[]") + "\n"
        (outdir / work).mkdir(parents=True, exist_ok=True)
        (outdir / work / ("%s.toml" % sec)).write_text(txt_out)
        print(uid, len(real), "exercises;", len(algs), "algorithms;", len(figs), "figures")


if __name__ == "__main__":
    main(*sys.argv[1:3])
