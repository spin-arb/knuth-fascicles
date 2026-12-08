#!/usr/bin/env python3
"""Write the pf0a Section 7 unit record and its exercise sidecar from located structure.

Input: the `pdftotext -layout` text of a local PDF made from the pinned, digest-checked
fasc0a.ps.gz after glyph repair (../../pf1a-bitwise/tools/repair_glyphs.py, then gs pdfwrite);
never committed. Printed folio = PDF page - 10 (checked on every running head of pp.1-66).
Exercise heads: 'N. [rating]' with an optional leading 'x' (Knuth's recommended-exercise
triangle) on PDF pages 46-56; answer heads: 'N.' at the left margin on PDF pages 57-76.
Hand-located facts (bold run-in headings, read on page renders; algorithm, theorem and figure
pages; the program in answer 71; the preface lists) are constants below, each read on the printed
page named. Transcribes nothing beyond Knuth's labels, titles and step names.

Usage: build_unit.py LAYOUT_TXT OUTDIR
"""
import json
import os
import re
import sys
import tomllib

SRC = "sources/registry.tsv:fasc0a.ps.gz"
W, SEC = "pf0a", "7"
N_EX = 145

SUBSECTIONS = [  # (title, printed page, level); bold run-in headings read on 90-dpi page renders
    ("Chapter 7. Combinatorial searching (chapter opening, with its four epigraphs; Langford pairs and the five basic questions)", 1, 0),
    ("Orthogonal latin squares", 3, 1), ("Puzzles versus the real world", 7, 1),
    ("The five-letter words of English", 9, 1), ("Graphs from words", 11, 1),
    ("Graph theory: The basics", 13, 1), ("Paths and cycles", 15, 1), ("Coloring", 17, 1),
    ("Directed graphs", 18, 1), ("Representation of graphs and digraphs", 19, 1),
    ("A simple graph algorithm", 22, 1), ("Examples of graphs", 23, 1), ("Graph algebra", 26, 1),
    ("*Graphical degree sequences", 29, 1), ("Beyond graphs", 31, 1), ("Hypergraphs", 32, 1),
    ("Covering and independence", 34, 1), ("Exercises", 36, 1)]

ALGORITHMS = [  # (label, title, page, steps)
    ("B", "Bipartiteness testing", "22-23", "B1, B2, B3, B4, B5, B6, B7, B8"),
    ("H", "Graph generator for specified degrees", "30", "H1, H2, H3, H4"),
]

THEOREMS = [("thm-B", "Theorem B", "17"), ("lemma-M", "Lemma M", "30"), ("cor-H", "Corollary H", "30")]

FIGURES = [(1, "4", "the sixteen court cards arranged with no agreement in any line of four (Ozanam's puzzle)"),
           (2, "14", "six example graphs: P5, C5, K5, the 3-cube, the Petersen graph, Chvatal's graph"),
           (3, "19", "a digraph of order 17 and size 18 from a detective novel's berth alibis"),
           (4, "24", "a digital rendition of the Mona Lisa (SGB plane_lisa data)"),
           (5, "25", "samples of SGB board and simplex graphs")]

NO_ANSWER = set()
PREFACE = {  # preface pp.iii-iv lists (read on the page)
    "research": {15, 16, 67, 125},
    "open_in_answer": {7, 133},  # 133 as '133(m)'
    "credit_query": {3, 25, 32, 35, 72, 84, 108, 116, 135},
    "credit_query_answer": {105},
}

CROSS_REFS = ["chapter 5", "section 2.2.5", "section 2.2.6", "section 2.3.4.1", "section 2.3.4.2", "section 6.5",
              "section 7.1.2", "section 7.2.1.4", "section 7.2.2.1", "section 7.2.2.2", "section 7.2.3",
              "section 7.3.3", "section 7.4.1", "section 7.5.1", "section 7.5.5", "section 7.9",
              "algorithm 7.2.1.1L", "theorem 2.3.4.1A", "exercise 1.2.8-36", "exercise 2.3.4.2-18", "exercise 5-21",
              "exercise 7.2.1.4-55", "exercise 7.2.1.4-57", "exercise 7.2.1.6-124", "exercise 7.2.2.1-00"]

DEFINES = ["langford-pairs", "exact-cover-problem", "hamiltonian-cycle-problem", "majorization"]
USES = ["dancing-links", "depth-first-search", "cayley-graph"]


def q(s):
    return json.dumps(s, ensure_ascii=False)


def heads(text):
    pages = text.split("\f")
    ex, ans = {}, {}
    for i, p in enumerate(pages, 1):
        folio = i - 10
        for line in p.split("\n"):
            if 46 <= i <= 56:
                m = re.match(r"^\s*(x\s+)?(\d{1,3})\.\s*\[\s*(HM|M)?\s*(\d{1,2})\s*\]", line)
                if m and int(m.group(2)) not in ex:
                    ex[int(m.group(2))] = (folio, (m.group(3) or "") + m.group(4), int(m.group(4)), bool(m.group(1)))
            if 57 <= i <= 76:
                m = re.match(r"^\s{0,3}(\d{1,3})\.\s", line)
                if m and int(m.group(1)) not in ans:
                    ans[int(m.group(1))] = folio
    return ex, ans


def main():
    text = open(sys.argv[1], encoding="utf-8").read()
    outdir = sys.argv[2]
    ex, ans = heads(text)
    assert sorted(ex) == list(range(1, N_EX + 1)), sorted(set(range(1, N_EX + 1)) - set(ex))
    assert set(range(1, N_EX + 1)) - set(ans) == NO_ANSWER, sorted(set(range(1, N_EX + 1)) - set(ans))
    for d in (ans, {n: v[0] for n, v in ex.items()}):
        prev = 0
        for n in sorted(d):
            assert d[n] >= prev, (n, d[n], prev)
            prev = d[n]
    U = f"{W}:{SEC}"
    L = [f'id = "{U}"', f'work = "{W}"', f'section = "{SEC}"', 'title = "Introduction to combinatorial searching"',
         f'parent = "{W}"', 'pages = "1-35"', 'exercise_pages = "36-46"', 'answer_pages = "47-66"',
         'front_matter_pages = "i-x"  # title, copyright, preface pp.iii-iv (dated 28 April 2007), Preface to Volume 4 (draft) pp.v-ix',
         'index_pages = "67-74"  # Index and Glossary',
         'editions = ["pf0a pre-fascicle 0a, zeroth printing (revision 3), 30 January 2008 (copyright page); preface dated 28 April 2007"]',
         'incorporated_into = "v4f0:7"  # provisional; basis: title page \'A draft of Section 7: Introduction to combinatorial searching\', section-number and title match with v4f0:7, and the v4f0:7 printed zone pp.1-35 / 36-46 / answers at offset 0 equal to these draft folios for text and exercises (research/inventory/v4f0-published-unit-records)',
         "subsections = ["]
    L.append(",\n".join(f"  {{ title = {q(t)}, page = {q(str(p))}, level = {lv}, evidence = {q(f'{SRC} p.{p}' + ('' if lv == 0 or t == 'Exercises' else ' (bold run-in heading)'))} }}" for t, p, lv in SUBSECTIONS))
    L.append("]")
    L += ["algorithms = [", ",\n".join(
        f"  {{ id = {q(f'{U}:alg-{lab}')}, label = {q(f'Algorithm {lab} ({title})')}, page = {q(page)}, steps = {q(steps)}, standing = \"observed\", evidence = {q(f'{SRC} p.{page}')} }}"
        for lab, title, page, steps in ALGORITHMS), "]"]
    L += ["programs = [",
          f"  {{ id = \"unknown\", label = \"MMIX program for Algorithm B (unlettered)\", page = \"56-57\", lines = \"unknown\", implements = {q(f'{U}:alg-B')}, region = \"answers\", answer = 71, note = \"MMIXAL code in the answer to exercise 71, its lines commented with the step names B1-B8\", standing = \"observed\", evidence = {q(f'{SRC} p.56-57 (answer 71)')} }}",
          "]"]
    L += ["theorems = [", ",\n".join(f"  {{ id = {q(f'{U}:{i}')}, label = {q(lab)}, page = {q(p)}, standing = \"observed\", evidence = {q(f'{SRC} p.{p}')} }}" for i, lab, p in THEOREMS), "]"]
    L += ["figures = [", ",\n".join(f"  {{ id = {q(f'{U}:fig-{n}')}, page = {q(p)}, region = \"main\", note = {q(t)} }}" for n, p, t in FIGURES), "]"]
    L.append("tables = []  # no numbered table in this draft")
    rec = sum(1 for n in ex if ex[n][3])
    rl = [f"{n} [{ex[n][1]}]" for n in sorted(ex) if ex[n][2] >= 46]
    L.append(f'exercises = {{ count = {N_EX}, ranges = ["1-{N_EX}"], numbering_gaps = 0, recommended = {rec}, research_level = {q(rl)}, no_answer_printed = [], sidecar = "inventory/units/{W}/{SEC}.exercises.tsv" }}')
    L.append('equations = { count = 66, ranges = ["1-66"], note = "displayed equation numbers (1)-(66) in the main text, pp.2-35, no gaps" }')
    L.append(f"defines = {q(DEFINES)}")
    L.append(f"uses = {q(USES)}")
    L.append(f"cross_refs = {q(CROSS_REFS)}")
    L.append('standing = "observed"')
    L.append(f'evidence = ["{SRC}", "research/inventory/pf0a-combinatorial-intro/LOG.md"]')
    L.append('notes = """Pre-fascicle 0a (2008 draft) of the opening of Chapter 7: the five basic questions (existence, construction, enumeration, generation, optimization) on Langford pairs; orthogonal latin squares from Ozanam and Euler to Parker\'s transversal method and its exact-cover reformulation; the 5757 SGB five-letter words and the graphs words(n,l,t,s); a primer of graph theory (subgraphs, isomorphism, automorphisms, distance, girth, diameter, components, Hamiltonian paths, k-coloring and Theorem B, digraphs, walks, adjacency matrices and their powers); the SGB data structures (vertex and arc nodes, ARCS/NEXT/TIP, utility fields); Algorithm B; SGB generators (roget, book, plane_miles, plane_lisa, raman, random_graph, subsets, parts, simplex, board, miles, econ, games, risc); graph algebra (complement, line graph, union, direct sum, join, Cartesian, direct, strong, odd and lexicographic products); graphical degree sequences (Havel\'s method as Algorithm H, majorization, Lemma M, Corollary H); networks; hypergraphs, incidence matrices, duals and r-uniform hypergraphs; covers and independent sets, independence, chromatic and clique numbers; the exact cover problem defined. The front matter also carries a draft Preface to Volume 4 (pp.v-ix); the back matter is an Index and Glossary (pp.67-74)."""')
    text_out = "\n".join(L) + "\n"
    tomllib.loads(text_out)
    os.makedirs(outdir, exist_ok=True)
    open(os.path.join(outdir, f"{SEC}.toml"), "w", encoding="utf-8").write(text_out)
    with open(os.path.join(outdir, f"{SEC}.exercises.tsv"), "w", encoding="utf-8") as f:
        f.write("item\tn\tpage\trating\tlevel\trecommended\tanswer_page\tresearch_level\tknuth_lists\topen_markers\tstanding\tevidence\n")
        for n in sorted(ex):
            page, rating, level, recm = ex[n]
            lists = []
            if n in PREFACE["research"]: lists.append("research problem (preface p.iv)")
            if n in PREFACE["open_in_answer"]: lists.append("unsolved question posed in the answer (preface p.iv" + (", part (m)" if n == 133 else "") + ")")
            if n in PREFACE["credit_query"]: lists.append("credit query (preface p.iv)")
            if n in PREFACE["credit_query_answer"]: lists.append("credit query for the answer (preface p.iv)")
            ev = f"{SRC} p.{page}; answer p.{ans[n]}"
            f.write("\t".join([f"{U}:ex-{n}", str(n), str(page), rating, str(level), "true" if recm else "false", str(ans[n]),
                               "true" if level >= 46 else "false", "; ".join(lists), "", "observed", ev]) + "\n")
    print(f"unit and sidecar written: {len(ex)} exercises, {rec} recommended, {len(ans)} answers, research-level {rl}")


if __name__ == "__main__":
    main()
