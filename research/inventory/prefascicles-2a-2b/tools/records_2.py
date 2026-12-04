#!/usr/bin/env python3
"""Unit records and exercise sidecars for pre-fascicles 2a and 2b (2004 drafts of Fascicle 2 material).

Adapted from research/inventory/prefascicles-8b-9c-12a-14a/tools/records_pf.py; structure from
tools/structure_pages.py (cached s2a.json, s2b.json; pages keyed by "index").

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

REG = {"pf2a": "fasc2a.ps.gz", "pf2b": "fasc2b.ps.gz"}
PRINTING = {"pf2a": "zeroth printing (revision 14), 10 Dec 2004",
            "pf2b": "zeroth printing (revision 12), 10 Dec 2004"}
# Knuth's preface lists, read on 2026-12-04 (complete lists in these prefaces, no ". . .")
LISTS = {
    "pf2a": {"research-level": [43, 46, 47, 53, 55, 62], "research-topic": [66, 83],
             "credit-wanted": [15, 16, 31, 37, 38, 69, 73, 76, 86, 87, 89, 90, 109]},
    "pf2b": {"research-level": [71, 109], "unsolved-in-answer": [28, 58, 63, 67, 100, 106, 112],
             "credit-wanted": [6, 7, 20, 25, 41, 55, 60, 65, 66, 67, 69, 70, 76, 89, 99, 104, 106]},
}
TITLE_FIX = {("pf2b", "V"): "All topological sorts"}  # pdfium splits "All" as "Al l"
CURATED = {
    ("pf2a", "7.2"): dict(
        title="Generating all possibilities", parent="pf2a:7", pages="1", subsections=[], theorems=[], programs=[],
        notes="Heading for Section 7.2 (printed in capitals) with its epigraphs; 7.2.1 and 7.2.1.1 begin on the same page. No exercises at this level."),
    ("pf2a", "7.2.1"): dict(
        title="Generating basic combinatorial patterns", parent="pf2a:7.2", pages="1", subsections=[], theorems=[], programs=[],
        notes="Introductory paragraphs for Section 7.2.1 (what generating all possibilities means, as distinct from enumerating them) before 7.2.1.1 on p.1."),
    ("pf2a", "7.2.1.1"): dict(
        title="Generating all n-tuples", parent="pf2a:7.2.1", pages="1-39",
        subsections=[("Gray binary code", "2"), ("Going faster", "9"), ("Other binary Gray codes", "12"), ("*Binary Gray paths (starred)", "15"), ("Nonbinary Gray codes", "18"), ("*Subforests (starred)", "20"), ("*Shift register sequences (starred)", "22"), ("Exercises", "28")],
        theorems=[("thm-D", "Theorem D", "14"), ("cor-B", "Corollary B", "14"), ("def-P", "Definition P", "25"), ("thm-P", "Theorem P", "26"), ("def-Q", "Definition Q", "26"), ("thm-Q", "Theorem Q", "26")], programs=[],
        notes="Mixed-radix generation, Gray binary code and loopless Gray generation, other binary and nonbinary Gray codes, Gray paths, subforest generation, shift register sequences and de Bruijn cycles, and prime/preprime strings: ten algorithms (M, G, L, H, K, S, A, R, D, F). Table 1 on p.23; Figs. 10-17. Exercises 47, 55 and 62 (all rated 46 or higher) have no answer head. Pages are this 2004 draft's; they coincide with the printed Fascicle 2 (2005) for 7.2.1.1's text and exercises (research/inventory/prefascicles-2a-2b/data/errata-align-4f2.tsv), whose page 11 has an Algorithm W with steps W1-W2 that this draft lacks."),
    ("pf2b", "7.2.1.2"): dict(
        title="Generating all permutations", parent="pf2b:7.2.1", pages="1-37",
        subsections=[("Adjacent interchanges", "2"), ("Alphametics", "6"), ("A general framework", "8"), ("Using the general framework", "10"), ("Bypassing unwanted blocks", "13"), ("*Dual methods (starred)", "17"), ("*Ehrlich's swap method (starred)", "19"), ("*Using fewer generators (starred)", "20"), ("Faster, faster", "21"), ("Topological sorting", "24"), ("Think twice before you permute", "26"), ("Exercises", "26")],
        theorems=[("lemma-S", "Lemma S", "9"), ("thm-R", "Theorem R", "20")], programs=[],
        notes="Lexicographic generation, plain changes and their transitions, alphametics, a general framework of permutation generators, restricted-prefix lexicographic generation, dual methods, cyclic shifts, Ehrlich swaps, faster methods and topological sorts: nine algorithms (L, P, T, G, X, H, C, E, V); bold sub-steps G2.0-G2.2 (p.13) extend Algorithm G for bypassing unwanted blocks. Figs. 18-25. Pages are this 2004 draft's; the printed Fascicle 2 (2005) carries the same text and exercises 38 pages later and the answers 63 pages later (research/inventory/prefascicles-2a-2b/data/errata-align-4f2.tsv)."),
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
        L.append('tables = []')
        if real:
            ns = sorted(e["n"] for e in real)
            lists = LISTS.get(work, {})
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
        L.append('evidence = [%s, %s]' % (q(src), q("research/inventory/prefascicles-2a-2b/LOG.md")))
        L.append('notes = """%s"""' % cur["notes"])
        txt_out = "\n".join(L).replace("[\n]", "[]") + "\n"
        (outdir / work).mkdir(parents=True, exist_ok=True)
        (outdir / work / ("%s.toml" % sec)).write_text(txt_out)
        print(uid, len(real), "exercises;", len(algs), "algorithms;", len(figs), "figures")


if __name__ == "__main__":
    main(*sys.argv[1:3])
