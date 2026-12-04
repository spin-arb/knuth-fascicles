#!/usr/bin/env python3
"""Write the pf1b 7.1.4 unit record and its exercise sidecar from located structure.

Inputs are local derived files (never committed) made from the pinned, digest-checked
fasc1b.ps.gz as LOG.md describes:
  STRUCT  initial-research-surface/tools/prefascicle.py JSON, with printed folios repaired
          (folio = pdf page - 8 for pdf pages 9-86; pdf page 65 is the first exercise page)
  HEADS   prefascicles-5-7/tools/ex_heads.py JSON over that STRUCT (all 264 exercise heads)
Hand-located facts (run-in headings from psbold.py, theorem pages, answer-algorithm owners,
the answers the line grouper missed) are constants below, each read on the printed page named.

Usage: build_unit.py STRUCT HEADS OUTDIR
Transcribes nothing beyond Knuth's labels, titles and step names.
"""
import json
import os
import sys

SRC = "sources/registry.tsv:fasc1b.ps.gz"

SUBSECTIONS = [  # (title, printed page): bold run-in headings (psbold.py, pdf page - 8)
    ("BDD virtues", 4), ("Boolean programming and beyond", 7), ("*A sweeping generalization", 10),
    ("Friendly functions", 11), ("Shared BDDs", 13), ("Operations on BDDs", 14),
    ("Synthesis of BDDs", 16), ("Synthesis in a BDD base", 22), ("*Ternary operations", 27),
    ("*Quantifiers", 28), ("*Functional composition", 30), ("Nasty functions", 31),
    ("*Optimizing the order", 37), ("*Local reordering", 38), ("*Dynamic reordering", 41),
    ("*Read-once functions", 44), ("*Multiplication", 45),
    ("Zero-suppressed BDDs: A combinatorial alternative", 47), ("ZDDs as dictionaries", 50),
    ("ZDDs to represent simple paths", 51), ("*ZDDs and prime implicants", 53),
    ("A brief history", 55), ("Caveat", 56),
]

ALGORITHMS = [  # main text: (label, title, page(s), steps)
    ("C", "Count solutions", "5", "C1, C2"),
    ("B", "Solutions of maximum weight", "7", "B1, B2, B3, B4"),
    ("R", "Reduction to a BDD", "14-15", "R1, R2, R3, R4, R5, R6, R7, R8, R9"),
    ("S", "Breadth-first synthesis of BDDs", "20-21", "S1, S2, S3, S4, S5, S6, S7, S8, S9, S10, S11, S12"),
    ("U", "Unique table lookup", "25", "U1, U2, U3"),
    ("J", "Sifting a variable", "41-42", "J1, J2, J3, J4, J5, J6, J7"),
]

ANSWER_ALGS = [  # (label, page, steps, owning answer, note): the answer head precedes the block
    ("I", "80", "I1, I2, I3, I4", 10, "untitled, stated in the answer; tests whether two BDDs in sequential form define the same function"),
    ("A", "82", "A1, A2, A3, A4", 30, "untitled, stated in the answer; analogue of Algorithm B for the solution of maximum reliability contribution"),
    ("K", "83", "K1, K2, K3", 38, "untitled, stated in the answer; computes the status variables t1..tn (canalizing tests) from the BDD"),
    ("N", "94", "N1, N2, N3, N4, N5", 102, "untitled, stated in the answer; caching scheme for functional composition with NEWG"),
    ("H", "97", "H1, H2, H3, H4, H5, H6, H7", 124, "untitled, stated in the answer; profile and quasi-profile of the permuted hidden weighted bit function via slates"),
    ("E", "103", "E1, E2, E3", 138, "untitled, stated in the answer; packing a QDD level (ELIM), used for jump-up in master-profile-chart computation"),
    ("T", "105", "T1, T2, T3, T4, T5", 147, "untitled, stated in the answer; Rudell's swap in place of two adjacent levels"),
]

THEOREMS = [  # (id suffix, label, page)
    ("thm-M", "Theorem M", "12"), ("thm-U", "Theorem U", "32"), ("thm-B", "Theorem B", "35"),
    ("thm-K", "Theorem K", "36"), ("thm-J-plus", "Theorem J+", "40"), ("thm-J-minus", "Theorem J-", "40"),
    ("thm-W", "Theorem W", "44"), ("thm-X", "Theorem X", "45"), ("thm-A", "Theorem A", "46"),
    ("thm-Y", "Theorem Y", "46"), ("cor-Y", "Corollary Y", "47"), ("thm-S", "Theorem S", "54"),
    ("cor-S", "Corollary S", "54"),
]

FIGURES = [(21, "1"), (22, "9"), (23, "13"), (24, "16"), (25, "22"), (26, "39"), (27, "39"), (28, "51"), (29, "72")]
TABLES = [(1, "46"), (2, "46")]

ANSWER_FIX = {50: "85", 134: "100", 123: "97"}  # heads the line grouper missed or doubled, read on those pages
NO_ANSWER = {179}  # [M47] research problem; no answer printed between answers 178 and 180 (p.114)
OPEN_MARKERS = {169: "conjecture (answer p.110)", 178: "not yet known (answer p.114)", 184: "conjecture (answer p.115)",
                215: "conjecture (answer p.121)", 237: "unknown (answer p.127)"}

CROSS_REFS = ["section 6.3", "section 6.4", "section 2.3.5", "section 4.3.2", "section 5.3.4", "section 7",
              "section 7.1.1", "section 7.1.2", "section 7.1.3", "section 7.2.1.6", "section 7.5.1", "chapter 8"]

USES = ["exact-cover-problem", "bitwise-boolean-operations", "sheep-and-goats-operation", "sideways-addition"]


def q(s):
    return json.dumps(s, ensure_ascii=False)


def main():
    struct, heads, outdir = sys.argv[1:4]
    st = json.load(open(struct))
    ans = {}
    for a in st["answers"]:
        if "n" in a and a["n"] not in ans:
            ans[a["n"]] = a["page"]
    ans.update(ANSWER_FIX)
    hs = sorted(json.load(open(heads)), key=lambda x: x["n"])
    assert [h["n"] for h in hs] == list(range(1, 265)), "exercise heads incomplete"
    prev = 0
    for n in range(1, 265):
        if n in NO_ANSWER:
            continue
        p = int(ans[n])
        assert p >= prev, (n, p, prev)
        prev = p
    defines = sorted(l.strip() for l in sys.stdin if l.strip())
    os.makedirs(outdir, exist_ok=True)
    L = [
        'id = "pf1b:7.1.4"', 'work = "pf1b"', 'section = "7.1.4"', 'title = "Binary decision diagrams"',
        'parent = "pf1b:7.1"', 'pages = "0-56"', 'exercise_pages = "57-78"', 'answer_pages = "79-135"',
        'editions = ["pf1b pre-fascicle 1b, zeroth printing (revision 6), 22 December 2008 (copyright page; copyright 2008)"]',
        'incorporated_into = "v4a:7.1.4"  # provisional; basis: title page \'A draft of Section 7.1.4: Binary decision diagrams\' and section-number match; Volume 4A and Fascicle 1 pagination not established',
        "subsections = [",
    ]
    subs = [("Section heading 7.1.4 and opening epigraph", 0)] + SUBSECTIONS + [("Exercises", 57)]
    L.append(",\n".join(f"  {{ title = {q(t)}, page = {q(str(p))}, level = 1, evidence = {q(f'{SRC} run-in heading p.{p}' if t not in ('Exercises',) and not t.startswith('Section heading') else f'{SRC} p.{p}')} }}" for t, p in subs))
    L.append("]")
    L.append("algorithms = [")
    items = [f"  {{ id = {q(f'pf1b:7.1.4:alg-{l}')}, label = {q(f'Algorithm {l} ({t})')}, page = {q(p)}, steps = {q(s)}, standing = \"observed\", evidence = {q(f'{SRC} p.{p}')} }}" for l, t, p, s in ALGORITHMS]
    items += [f"  {{ id = {q(f'pf1b:7.1.4:alg-{l}')}, label = {q(f'Algorithm {l}')}, page = {q(p)}, steps = {q(s)}, region = \"answers\", answer = {a}, note = {q(note)}, standing = \"observed\", evidence = {q(f'{SRC} p.{p} (answer {a})')} }}" for l, p, s, a, note in ANSWER_ALGS]
    L.append(",\n".join(items))
    L.append("]")
    L.append("programs = []  # no MMIX program in the section; Knuth's BDD14/BDD15 CWEB programs are not cited by name in the main text")
    L.append("theorems = [")
    L.append(",\n".join(f"  {{ id = {q(f'pf1b:7.1.4:{i}')}, label = {q(lab)}, page = {q(p)}, standing = \"observed\", evidence = {q(f'{SRC} p.{p}')} }}" for i, lab, p in THEOREMS))
    L.append("]")
    L.append("figures = [")
    L.append(",\n".join(f"  {{ id = {q(f'pf1b:7.1.4:fig-{n}')}, page = {q(p)}, region = {q('exercises' if int(p) >= 57 else 'main')} }}" for n, p in FIGURES))
    L.append("]")
    L.append("tables = [")
    L.append(",\n".join(f"  {{ id = {q(f'pf1b:7.1.4:table-{n}')}, page = {q(p)} }}" for n, p in TABLES))
    L.append("]")
    rec = sum(1 for h in hs if h["recommended"])
    rl = [f"{h['n']} [{h['rating']}]" for h in hs if h["level"] >= 40]
    L.append(f'exercises = {{ count = 264, ranges = ["1-264"], numbering_gaps = 0, recommended = {rec}, research_level = {q(rl)}, no_answer_printed = [179], sidecar = "inventory/units/pf1b/7.1.4.exercises.tsv" }}')
    L.append('equations = { count = 137, ranges = ["1-137"], note = "displayed equation numbers (1)-(137) in the main text; concept records cite them as eq. (N) with the page" }')
    L.append(f"defines = {q(defines)}")
    L.append(f"uses = {q(USES)}")
    L.append(f"cross_refs = {q(CROSS_REFS)}")
    L.append('standing = "observed"')
    L.append(f'evidence = ["{SRC}", "research/inventory/pf1b-bdd/LOG.md"]')
    L.append('notes = """Pre-fascicle 1b (2008 draft) of Section 7.1.4: BDDs as canonical reduced ordered decision dags (beads), bottom-up counting, optimisation and the semiring view, reduction (Algorithm R), breadth-first synthesis (Algorithm S), BDD bases with unique tables and memo caches (Algorithm U), ternary operations, quantifiers and composition, worst and average sizes and quasi-BDDs, size theorems for hidden weighted bit, permutation matrices and multiplication, variable ordering (master profile charts, level swaps, jump theorems, sifting), read-once functions, ZDDs (exact cover, dictionaries, simple paths, prime implicants), history. Page 0 holds the section heading and the start of the text; the 2008 pages differ from Volume 4A (2011)."""')
    text = "\n".join(L) + "\n"
    import tomllib
    tomllib.loads(text)
    open(os.path.join(outdir, "7.1.4.toml"), "w", encoding="utf-8").write(text)
    with open(os.path.join(outdir, "7.1.4.exercises.tsv"), "w", encoding="utf-8") as f:
        f.write("item\tn\tpage\trating\tlevel\trecommended\tanswer_page\tresearch_level\tknuth_lists\topen_markers\tstanding\tevidence\n")
        for h in hs:
            n = h["n"]
            ap = "none printed" if n in NO_ANSWER else ans[n]
            ev = f"{SRC} p.{h['page']}; " + ("no answer printed (answers 178 and 180 adjacent on p.114)" if n in NO_ANSWER else f"answer p.{ap}")
            f.write("\t".join([f"pf1b:7.1.4:ex-{n}", str(n), h["page"], h["rating"], str(h["level"]),
                               "true" if h["recommended"] else "false", ap, "true" if h["level"] >= 40 else "false",
                               "", OPEN_MARKERS.get(n, ""), "observed", ev]) + "\n")
    print("unit and sidecar written;", len(defines), "concepts defined")


if __name__ == "__main__":
    main()
