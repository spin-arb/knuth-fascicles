#!/usr/bin/env python3
"""Write the pf1a 7.1.3 unit record and its exercise sidecar from located structure.

Inputs are local derived files (never committed) made from the pinned, digest-checked
fasc1a.ps.gz as LOG.md describes:
  STRUCT  initial-research-surface/tools/prefascicle.py JSON (answers, figures, tables)
  HEADS   prefascicles-5-7/tools/ex_heads.py JSON (all 217 exercise heads)
  BLOCKS  prefascicles-5-7/tools/stepblocks.py JSON (step blocks in every region)
Hand-located facts (run-in headings, theorem pages, answer-algorithm owners, figure 13/19 pages,
cross-references) are constants below, each read on the printed page named.

Usage: build_unit.py STRUCT HEADS BLOCKS OUTDIR
Transcribes nothing beyond Knuth's labels, titles and step names.
"""
import json
import os
import sys

SRC = "sources/registry.tsv:fasc1a.ps.gz"

SUBSECTIONS = [  # (title, printed page): bold run-in headings (psbold.py), pdf page - 5
    ("Enriched arithmetic", 2), ("Packing and unpacking", 4),
    ("Big-endian and little-endian conventions", 6), ("Working with the rightmost bits", 8),
    ("Working with the leftmost bits", 10), ("Sideways addition", 11), ("Bit reversal", 12),
    ("Bit swapping", 12), ("*Bit permutation in general", 13),
    ("Working with fragmented fields", 18), ("Tweaking several bytes at once", 19),
    ("Broadword computing", 21), ("*Lower bounds", 23), ("An application to directed graphs", 27),
    ("Application to data representation", 28), ("Applications to data structures", 32),
    ("*Cells in the hyperbolic plane", 35), ("Bitmap graphics", 39), ("*Filling", 44),
    ("*Branchless computation", 48), ("*More applications of MOR and MXOR", 50),
    ("For further reading", 51),
]

ANSWER_ALGS = {  # label -> (answer number owning the step block, note)
    "K": (110, "most significant bit position in O(log log n) constant-shift broadword steps"),
    "M": (132, "Moody-Hollis maximal cliques, with subroutine Q"),
    "Q": (132, "subroutine of Algorithm M"),
    "S": (149, "preprocessing for Algorithm V"),
    "C": (168, "3x3 cellular automaton on a toroidal bitmap"),
    "I": (179, "surroundedness tree, one row at a time"),
    "N": (195, "rank and null space of a binary matrix by bitwise operations"),
}

THEOREMS = [  # (kind, letter, page): bold labels on the printed page
    ("lemma", "A", 24), ("cor", "I", 24), ("cor", "W", 24), ("lemma", "B", 25), ("thm", "R", 25),
    ("cor", "L", 25), ("thm", "P", 25), ("cor", "M", 26), ("thm", "R′", 26), ("thm", "P′", 27),
]
KIND_LABEL = {"lemma": "Lemma", "thm": "Theorem", "cor": "Corollary"}

EXTRA_FIGS = {13: 35, 19: 48}  # caption read in -layout text; prefascicle.py missed them

CROSS_REFS = [
    "algorithm 2.3.5E", "algorithm 4.6.1D", "chapter 8", "eq. 4.1-(6)", "eq. 4.6.3-(6)",
    "eq. 4.6.3-(7)", "eq. 7.1.1-(10)", "eq. 7.1.1-(18)", "eq. 7.1.2-(7)", "exercise 1.2.5-11",
    "exercise 1.2.8-34", "exercise 1.3.1-37", "exercise 2.3.4.2-23", "exercise 3.2.2-17",
    "exercise 4.1-31", "exercise 4.1-34", "exercise 4.4-9", "exercise 4.5.4-8",
    "exercise 4.6.4-14", "exercise 7.1.1-30", "section 2.3.5", "section 3.3", "section 4.3.1",
    "section 5.2.3", "section 7", "section 7.1.1", "section 7.1.2", "table 1.3.1-1",
]

NO_ANSWER = {61: "82", 129: "91"}  # research problems; no answer between neighbours on that page


def q(s):
    return json.dumps(s, ensure_ascii=False)


def main():
    struct, heads, blocks, outdir = sys.argv[1:5]
    st = json.load(open(struct))
    hs = json.load(open(heads))
    bl = json.load(open(blocks))
    ans = {a["n"]: a["page"] for a in st["answers"] if "n" in a}
    os.makedirs(outdir, exist_ok=True)

    algs = []
    named = {a["label"]: a for a in st["algorithms"]}
    for b in bl:
        lab = b["label"]
        steps = ", ".join(f"{lab}{i}" for i in range(1, len(b["steps"]) + 1))
        page = b["first_page"] if b["first_page"] == b["last_page"] else f"{b['first_page']}-{b['last_page']}"
        if b["region"] == "main":
            hp = named[lab]["page"]
            page = hp if hp == b["last_page"] else f"{hp}-{b['last_page']}"
            title = named[lab]["title"].strip()
            algs.append(f'  {{ id = "pf1a:7.1.3:alg-{lab}", label = {q(f"Algorithm {lab} ({title})")}, page = "{page}", steps = "{steps}", standing = "observed", evidence = "{SRC} p.{page}" }}')
        else:
            n, note = ANSWER_ALGS[lab]
            algs.append(f'  {{ id = "pf1a:7.1.3:alg-{lab}", label = "Algorithm {lab}", page = "{page}", steps = "{steps}", region = "answers", answer = {n}, note = {q("untitled, stated in the answer; " + note)}, standing = "observed", evidence = "{SRC} p.{page} (answer {n})" }}')

    thms = [f'  {{ id = "pf1a:7.1.3:{k}-{L.replace("′", "-prime")}", label = "{KIND_LABEL[k]} {L}", page = "{p}", standing = "observed", evidence = "{SRC} p.{p}" }}' for k, L, p in THEOREMS]
    figs = sorted([(f["n"], f["page"]) for f in st["figures"]] + [(n, str(p)) for n, p in EXTRA_FIGS.items()])
    figl = [f'  {{ id = "pf1a:7.1.3:fig-{n}", page = "{p}", region = "main" }}' for n, p in figs]
    tabl = [f'  {{ id = "pf1a:7.1.3:table-{t["n"]}", page = "{t["page"]}" }}' for t in st["tables"]]
    subs = [f'  {{ title = {q(t)}, page = "{p}", level = 1, evidence = "{SRC} run-in heading p.{p}" }}' for t, p in SUBSECTIONS]
    subs.append(f'  {{ title = "Exercises", page = "52", level = 1, evidence = "{SRC} exercises begin p.52" }}')

    om = {}
    for m in st.get("open_markers", []):
        om.setdefault(m["n"], []).append(f"{m['region']} p.{m['page']}: {m['marker']}")
    rows = []
    rec = 0
    research = []
    for h in sorted(hs, key=lambda e: e["n"]):
        n = h["n"]
        rating = h["math"] + h["rating"][len(h["math"]):] if h["rating"].startswith(h["math"]) else h["rating"]
        a = ans.get(n, f"none printed (p.{NO_ANSWER[n]})" if n in NO_ANSWER else "unknown")
        rl = h["level"] >= 40
        if rl:
            research.append(f"{n} [{rating}]")
        rec += h["recommended"]
        ev = f"{SRC} p.{h['page']}; answer " + (f"p.{a}" if a.isdigit() else a)
        rows.append("\t".join([f"pf1a:7.1.3:ex-{n}", str(n), h["page"], rating, str(h["level"]),
                               str(h["recommended"]).lower(), a, str(rl).lower(), "", "; ".join(om.get(n, [])), "observed", ev]))
    with open(os.path.join(outdir, "7.1.3.exercises.tsv"), "w", encoding="utf-8") as f:
        f.write("\t".join(["item", "n", "page", "rating", "level", "recommended", "answer_page",
                           "research_level", "knuth_lists", "open_markers", "standing", "evidence"]) + "\n")
        f.write("\n".join(rows) + "\n")

    defines = sys.stdin.read().split() if not sys.stdin.isatty() else []
    out = f'''id = "pf1a:7.1.3"
work = "pf1a"
section = "7.1.3"
title = "Bitwise tricks and techniques"
parent = "pf1a:7.1"
pages = "1-51"
exercise_pages = "52-70"
answer_pages = "71-108"
editions = ["pf1a pre-fascicle 1a, zeroth printing (revision 6), 22 December 2008 (copyright page; copyright 2006)"]
incorporated_into = "v4a:7.1.3"  # provisional; basis: title page 'A draft of Section 7.1.3: Bitwise tricks and techniques' and section-number match; Volume 4A pagination not established
subsections = [
{",\n".join(subs)}
]
algorithms = [
{",\n".join(algs)}
]
programs = [
  {{ id = "pf1a:7.1.3:prog-R", label = "Program R (Reachability)", page = "28", language = "MMIX", standing = "observed", evidence = "{SRC} p.28" }}
]
theorems = [
{",\n".join(thms)}
]
figures = [
{",\n".join(figl)}
]
tables = [
{",\n".join(tabl)}
]
exercises = {{ count = {len(hs)}, ranges = ["1-{max(h['n'] for h in hs)}"], numbering_gaps = 0, recommended = {rec}, research_level = [{", ".join(q(r) for r in research)}], sidecar = "inventory/units/pf1a/7.1.3.exercises.tsv" }}
equations = {{ count = 183, ranges = ["1-183"], note = "displayed equation numbers (1)-(183) in the main text, located by page in the investigation's equation index; concept records cite them as pf1a:7.1.3:eq-N" }}
defines = [{", ".join(q(d) for d in defines)}]
uses = ["de-bruijn-cycle", "rookwise-connectivity"]
cross_refs = [{", ".join(q(c) for c in CROSS_REFS)}]
standing = "observed"
evidence = ["{SRC}", "rendering and extraction method: research/inventory/pf1a-bitwise/LOG.md"]
notes = """Located from the freely available pre-fascicle 1a on Knuth's site; every page is this draft's own pagination (printed page = PDF page - 5 for pages 1-108), not Volume 4A's. Lemma B, Theorems R, P, R′, P′ and their corollaries are credited in the text (p.27) to Brodnik, Miltersen and Munro. Algorithms stated in answers carry region and the answer number that states them; their labels are Knuth's step letters, with no printed title. Exercises 61 and 129 are research problems without printed answers."""
'''
    with open(os.path.join(outdir, "7.1.3.toml"), "w", encoding="utf-8") as f:
        f.write(out)


if __name__ == "__main__":
    main()
