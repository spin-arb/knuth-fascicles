#!/usr/bin/env python3
"""Unit records and exercise sidecars for pre-fascicles 8b, 9c, 12a and 14a.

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

REG = {"pf8b": "fasc8b.ps.gz", "pf9c": "fasc9c.ps.gz", "pf12a": "fasc12a.ps.gz",
       "pf14a": "fasc14a.ps.gz"}
PRINTING = {"pf8b": "zeroth printing (revision -98), 26 Mar 2020",
            "pf9c": "zeroth printing (revision -88), 31 Oct 2026",
            "pf12a": "zeroth printing (revision -76), 18 Sep 2026",
            "pf14a": "zeroth printing (revision -88), 18 Sep 2026"}
# Knuth's preface lists (each ends with ". . .", so partial by his own statement)
LISTS = {
    "pf12a": {"research-level": [47], "unsolved-in-answer": [75],
              "credit-wanted": [24, 32, 33, 34, 37, 38, 39, 61, 66, 80, 84, 85, 92, 93, 95, 96, 98]},
    "pf14a": {"research-level": [16], "credit-wanted": [12, 13, 15], "credited-unpublished": [19]},
}
CURATED = {
    ("pf8b", "7.2.2.5"): dict(
        title="Cliques", parent="pf8b:7.2.2", pages="1-2",
        subsections=[], theorems=[], programs=[],
        notes="A stub in this draft (its own description: a ridiculously preliminary draft): one page of placeholder text that defines the pi graph (an infinite graph on the nonnegative integers built from the binary digits of pi) and its order-n restrictions, then one real exercise (50) and Knuth's two temporary dummy exercises 99 and 999, which are not counted."),
    ("pf9c", "7.2.2.9"): dict(
        title="Estimating backtrack costs", parent="pf9c:7.2.2", pages="1-15",
        subsections=[("Stratified trees", "5"), ("*Theoretical considerations (starred)", "9"), ("Exercises", "13")],
        theorems=[("thm-V", "Theorem V", "12"), ("cor-V", "Corollary V", "12")], programs=[],
        notes="Estimating the size and cost of a backtrack tree by random sampling: path sampling (Algorithm P) and Chen's stratified subset sampling (Algorithm C), stratified trees, then a starred theoretical part with Theorem V and its corollary. Figures 400-406 (403 is also cited in the exercises). The preface's lists of research problems, unsolved questions and wanted credits are empty placeholders in this printing. Dummy exercises 99 and 999 are not counted."),
    ("pf12a", "7.4"): dict(
        title="Graph algorithms", parent="pf12a", pages="1", subsections=[], theorems=[], programs=[],
        notes="Chapter-level heading for Section 7.4 (printed in capitals); 7.4.1 and 7.4.1.1 begin on the same page. No exercises at this level."),
    ("pf12a", "7.4.1"): dict(
        title="Components and traversal", parent="pf12a:7.4", pages="1", subsections=[], theorems=[], programs=[],
        notes="Heading for Section 7.4.1, followed at once by 7.4.1.1 on p.1. The preface describes 7.4.1 as having two parts so far, 7.4.1.1 (barely started) and 7.4.1.2."),
    ("pf12a", "7.4.1.1"): dict(
        title="Union-find algorithms", parent="pf12a:7.4.1", pages="1-2", subsections=[], theorems=[], programs=[],
        notes="Barely started in this draft (the preface says so): a short opening and one exercise, with Knuth's dummy exercises 99 and 999 (not counted)."),
    ("pf12a", "7.4.1.2"): dict(
        title="Depth-first search", parent="pf12a:7.4.1", pages="3-24",
        subsections=[("Strong components", "6"), ("Weak components", "11"), ("Biconnected components", "15"), ("Historical notes", "16"), ("Exercises", "17")],
        theorems=[("thm-D", "Theorem D", "6"), ("lemma-S", "Lemma S", "8"), ("cor-S", "Corollary S", "9"), ("thm-T", "Theorem T", "9"), ("lemma-W", "Lemma W", "12")],
        programs=[("TARJAN-STRONG", "programs/tarjan-strong.w"), ("TARJAN-STRONG-AND-WEAK", "programs/tarjan-strong-and-weak.w")],
        notes="Searching digraphs: a quick digraph search (Algorithm Q), depth-first search (Algorithm D), strong components (Algorithm T), weak components (Algorithm W), then biconnected components and historical notes. Knuth's text also cites an Algorithm 7.4.1.2B (for bicomponents), which has no head in this draft. The preface names two CWEB programs as experimental implementations of Algorithms 7.4.1.2T and 7.4.1.2W (which program implements which is not stated separately). Exercise numbers 1-104 have 26 numbers absent (not yet written). Dummy exercise 999 not counted."),
    ("pf14a", "7.5"): dict(
        title="Graphs and optimization", parent="pf14a", pages="0", subsections=[], theorems=[], programs=[],
        notes="Chapter-level heading for Section 7.5 (printed in capitals) on the page numbered 0; 7.5.1 begins on the same page."),
    ("pf14a", "7.5.1"): dict(
        title="Bipartite matching", parent="pf14a:7.5", pages="0-10",
        subsections=[("Historical remarks", "7"), ("Exercises", "8")],
        theorems=[("thm-H", "Theorem H", "5"), ("cor-K", "Corollary K", "5")], programs=[],
        notes="Maximum bipartite matching, built around Algorithm H (17 steps: steps H2-H10 build a layered dag, H11-H17 find paths in it and augment), Theorem H and Corollary K on its result and running time, and historical remarks. The historical remarks also name Theorems 7.5.1H, 7.5.1E and 7.5.1L as labels for classical results (no separate heads); how that 7.5.1H relates to the Theorem H head on p.5 is not settled here. Exercise 6 (p.8) refers to it as Hopcroft and Karp's Algorithm H. Knuth's programs page lists a CWEB program HOPCROFT-KARP for maximum-cardinality bipartite matching; this draft does not cite it, so no implements relation is recorded. Dummy exercises 99 and 999 not counted."),
}
REFS = [
    ("section", re.compile(r"\bSections?\s+(\d+(?:\.\d+)+)")),
    ("algorithm", re.compile(r"\bAlgorithms?\s+(\d+(?:\.\d+)+[A-Z][′']?)")),
    ("exercise", re.compile(r"\bexercises?\s+(\d+(?:\.\d+)+|MPR)[–-](\d+)")),
    ("theorem", re.compile(r"\b(?:Theorem|Lemma|Corollary)\s+(\d+(?:\.\d+)+[A-Z])")),
]


def q(s):
    return json.dumps(s, ensure_ascii=False)


def section_text(pdf, pages, sec):
    """Raw text of the pages assigned to sec (body and its exercises) by the structure."""
    out = []
    for p in pages:
        if p["section"] == sec and p["region"] in ("body", "exercises"):
            out.append(subprocess.run(["pdftotext", "-raw", "-f", str(p["pdf"]), "-l", str(p["pdf"]),
                                       "-x", "0", "-y", "0", "-W", "430", "-H", "842", pdf, "-"],
                                      capture_output=True, text=True).stdout)
    return "\n".join(out)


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
            q("%s:alg-%s" % (uid, a["letter"])), q("Algorithm %s (%s)" % (a["letter"], a["title"])), q(a["page"]),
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
        txt = section_text(str(cache / ("fasc%s.pdf" % work[2:])), d["pages"], sec)
        refs = set()
        for kind, rx in REFS:
            for m in rx.finditer(txt):
                g = m.groups()
                if kind == "section" and g[0] == sec:
                    continue
                refs.add("%s %s" % (kind, "-".join(g)))
        L.append('cross_refs = [%s]' % ", ".join(q(r) for r in sorted(refs)))
        L.append('standing = "observed"')
        L.append('evidence = [%s, %s]' % (q(src), q("research/inventory/prefascicles-8b-9c-12a-14a/LOG.md")))
        L.append('notes = """%s"""' % cur["notes"])
        txt_out = "\n".join(L).replace("[\n]", "[]") + "\n"
        (outdir / work).mkdir(parents=True, exist_ok=True)
        (outdir / work / ("%s.toml" % sec)).write_text(txt_out)
        print(uid, len(real), "exercises;", len(algs), "algorithms;", len(figs), "figures")


if __name__ == "__main__":
    main(*sys.argv[1:3])
