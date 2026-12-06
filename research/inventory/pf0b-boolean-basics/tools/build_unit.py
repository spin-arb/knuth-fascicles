#!/usr/bin/env python3
"""Write the pf0b 7.1.1 unit record and its exercise sidecar from located structure.

Input: the `pdftotext -layout` text of a local PDF made from the pinned, digest-checked
fasc0b.ps.gz after glyph repair (LOG.md); never committed. Printed folio = PDF page - 4 (checked on
every running head). Exercise heads: 'N. [rating]' with an optional leading 'x' (Knuth's
recommended-exercise triangle) on PDF pages 37-54; answer heads: 'N.' at the left margin on PDF
pages 55-81. Hand-located facts (run-in headings found by psbold.py, theorem and table pages, the
owners of the algorithms in exercises and answers, the preface lists) are constants below, each
read on the printed page named. Transcribes nothing beyond Knuth's labels, titles and step names.

Usage: build_unit.py LAYOUT_TXT OUTDIR
"""
import json
import os
import re
import sys
import tomllib

SRC = "sources/registry.tsv:fasc0b.ps.gz"
W, SEC = "pf0b", "7.1.1"

SUBSECTIONS = [  # (title, printed page), bold run-in headings (psbold.py: PDF page - 4)
    ("7.1. Zeros and ones (opening of Section 7.1, with its epigraphs)", 1), ("7.1.1. Boolean basics (section heading)", 1),
    ("Basic identities", 4), ("Functions of n variables", 5), ("Satisfiability", 9),
    ("Simple special cases", 11), ("Medians", 16), ("*Median algebras and median graphs", 18),
    ("*Median labels", 21), ("*Median sets", 26), ("Threshold functions", 29),
    ("Symmetric Boolean functions", 31), ("Canalizing functions", 32), ("Quantitative considerations", 32),
    ("Exercises", 33)]

ALGORITHMS = [  # (label, title, page, steps, region, owner, note)
    ("C", "Core computation for definite Horn clauses", "13-14", "C1, C2, C3, C4, C5, C6", "main", None, None),
    ("H", "Median labels", "23-24", "H1, H2, H3; Subroutine I (Process descendants of r): I1-I10", "main", None, None),
    ("X", None, "36", "X1, X2, X3", "exercises", 27, "untitled algorithm X(F, G) in the statement of exercise 27: decides whether a monotone CNF and a monotone DNF define the same function, returning a distinguishing vector otherwise"),
    ("E", "Find maximal subcubes", "37", "E1, E2, E3, E4", "exercises", 31, "titled algorithm in the statement of exercise 31: maximal subcubes of a union of subcubes by consensus, without listing the points"),
    ("B", None, "55", "B1, B2, B3, B4, B5, B6, B7", "answers", 29, "untitled, stated in the answer to exercise 29"),
    ("P", None, "55", "P1, P2, P3", "answers", 30, "untitled, stated in the answer to exercise 30: all prime implicants from the list of true points, by subcube buddy scans"),
    ("K", None, "69", "K1, K2, K3, K4, K5, K6", "answers", 104, "untitled, stated in the answer to exercise 104: visits the prime implicants (exponent vectors) of a positive threshold function by backtracking"),
]

THEOREMS = [("thm-Q", "Theorem Q", "9"), ("cor-Q", "Corollary Q", "9"), ("thm-H", "Theorem H", "11"),
            ("thm-K", "Theorem K", "16"), ("thm-P", "Theorem P", "17"), ("lemma-M", "Lemma M", "19"),
            ("thm-G", "Theorem G", "20"), ("thm-C", "Theorem C", "22"), ("cor-C", "Corollary C", "23"),
            ("thm-S", "Theorem S", "26"), ("thm-F", "Theorem F", "27"), ("cor-F", "Corollary F", "28"),
            ("thm-T", "Theorem T", "31")]

FIGURES = [(6, "15", "main"), (7, "20", "main"), (8, "47", "exercises")]
TABLES = [(1, "3", "the sixteen logical operations on two variables"), (2, "25", "labels for the free median algebra on four generators"),
          (3, "33", "Boolean functions of n variables"), (4, "33", "distinct under permutation of variables"),
          (5, "33", "distinct under complementation/permutation")]

NO_ANSWER = {92}  # [46] research problem; answers 91 and 93 adjacent on p.67
PREFACE = {  # preface p.iv lists (read on the page)
    "research": {68, 91, 92, 119, 123},
    "open_in_answer": {27, 95},
    "credit_query": {15, 25, 34, 41, 47, 52, 83, 98, 106, 109, 118, 121, 122, 126, 127, 128},
    "schensted": {62, 67, 69},
}
OPEN_MARKERS = {91: "answer: not yet known even in a special case (answer p.67)"}

CROSS_REFS = ["section 1.2.3", "section 1.2.6", "section 2.2.1", "section 2.2.3", "section 2.3.3", "section 3.3.2",
              "section 4.6", "section 4.6.1", "section 4.6.4", "chapter 5", "section 5.3.4", "section 6.5",
              "section 7.1.2", "section 7.1.3", "section 7.2.3", "section 7.4.1", "section 7.9"]

DEFINES = ["boolean-normal-forms", "multilinear-representation", "subcube", "horn-function", "krom-function",
           "median-algebra", "median-graph", "self-dual-boolean-function", "threshold-function",
           "symmetric-boolean-function", "boolean-function-classification", "algorithm-7-1-1c", "algorithm-7-1-1h",
           "algorithm-7-1-1e", "theorem-7-1-1q", "corollary-7-1-1q", "theorem-7-1-1h", "theorem-7-1-1k",
           "theorem-7-1-1p", "lemma-7-1-1m", "theorem-7-1-1g", "theorem-7-1-1c", "corollary-7-1-1c",
           "theorem-7-1-1s", "theorem-7-1-1f", "corollary-7-1-1f", "theorem-7-1-1t", "prime-implicant",
           "monotone-boolean-function", "two-sat", "implication-digraph"]
USES = ["satisfiability-problem", "strong-component", "union-find", "bitwise-boolean-operations", "sideways-addition"]


def q(s):
    return json.dumps(s, ensure_ascii=False)


def heads(text):
    pages = text.split("\f")
    ex, ans = {}, {}
    for i, p in enumerate(pages, 1):
        folio = i - 4
        for line in p.split("\n"):
            if 37 <= i <= 54:
                m = re.match(r"^\s*(x\s+)?(\d{1,3})\.\s*\[\s*(HM|M)?\s*(\d{1,2})\s*\]", line)
                if m and int(m.group(2)) not in ex:
                    ex[int(m.group(2))] = (folio, (m.group(3) or "") + m.group(4), int(m.group(4)), bool(m.group(1)))
            if 55 <= i <= 81:
                m = re.match(r"^\s{0,3}(\d{1,3})\.\s", line)
                if m and int(m.group(1)) not in ans:
                    ans[int(m.group(1))] = folio
    return ex, ans


def main():
    text = open(sys.argv[1], encoding="utf-8").read()
    outdir = sys.argv[2]
    ex, ans = heads(text)
    assert sorted(ex) == list(range(1, 134)), sorted(set(range(1, 134)) - set(ex))
    assert set(range(1, 134)) - set(ans) == NO_ANSWER
    prev = 0
    for n in sorted(ans):
        assert ans[n] >= prev, (n, ans[n], prev); prev = ans[n]
    prev = 0
    for n in sorted(ex):
        assert ex[n][0] >= prev; prev = ex[n][0]
    U = f"{W}:{SEC}"
    L = [f'id = "{U}"', f'work = "{W}"', f'section = "{SEC}"', 'title = "Boolean basics"', f'parent = "{W}:7.1"',
         'pages = "1-33"', 'exercise_pages = "33-50"', 'answer_pages = "51-77"',
         'editions = ["pf0b pre-fascicle 0b, zeroth printing (revision 14), 30 January 2008 (copyright page); preface dated 05 September 2005"]',
         'incorporated_into = "v4a:7.1.1"  # provisional; basis: title page \'A draft of Section 7.1.1: Boolean basics\' and section-number match; p.30 cites Table 2 as \'on page 71\' while this draft prints it on p.25; Volume 4A pagination not established',
         "subsections = ["]
    L.append(",\n".join(f"  {{ title = {q(t)}, page = {q(str(p))}, level = {0 if t.startswith('7.1. ') else 1}, evidence = {q(f'{SRC} p.{p}' + ('' if t[0].isdigit() or t == 'Exercises' else ' (bold run-in heading)'))} }}" for t, p in SUBSECTIONS))
    L.append("]")
    items = []
    for lab, title, page, steps, region, owner, note in ALGORITHMS:
        d = f"  {{ id = {q(f'{U}:alg-{lab}')}, label = {q(f'Algorithm {lab}' + (f' ({title})' if title else ''))}, page = {q(page)}, steps = {q(steps)}"
        if region != "main":
            d += f", region = {q(region)}, {'exercise' if region == 'exercises' else 'answer'} = {owner}, note = {q(note)}"
        d += f", standing = \"observed\", evidence = {q(f'{SRC} p.{page}' + (f' ({region[:-1]} {owner})' if owner else ''))} }}"
        items.append(d)
    L += ["algorithms = [", ",\n".join(items), "]"]
    L.append("programs = []  # no MMIX or other program in this draft")
    L += ["theorems = [", ",\n".join(f"  {{ id = {q(f'{U}:{i}')}, label = {q(lab)}, page = {q(p)}, standing = \"observed\", evidence = {q(f'{SRC} p.{p}')} }}" for i, lab, p in THEOREMS), "]"]
    L += ["figures = [", ",\n".join(f"  {{ id = {q(f'{U}:fig-{n}')}, page = {q(p)}, region = {q(r)} }}" for n, p, r in FIGURES), "]"]
    L += ["tables = [", ",\n".join(f"  {{ id = {q(f'{U}:table-{n}')}, page = {q(p)}, note = {q(t)} }}" for n, p, t in TABLES), "]"]
    rec = sum(1 for n in ex if ex[n][3])
    rl = [f"{n} [{ex[n][1]}]" for n in sorted(ex) if ex[n][2] >= 46]
    L.append(f'exercises = {{ count = 133, ranges = ["1-133"], numbering_gaps = 0, recommended = {rec}, research_level = {q(rl)}, no_answer_printed = [92], sidecar = "inventory/units/{W}/{SEC}.exercises.tsv" }}')
    L.append('equations = { count = 95, ranges = ["1-95"], note = "displayed equation numbers (1)-(95) in the main text; figures are numbered from 6 (Figs. 1-5 belong to earlier parts of Chapter 7)" }')
    L.append(f"defines = {q(DEFINES)}")
    L.append(f"uses = {q(USES)}")
    L.append(f"cross_refs = {q(CROSS_REFS)}")
    L.append('standing = "observed"')
    L.append(f'evidence = ["{SRC}", "research/inventory/pf0b-boolean-basics/LOG.md"]')
    L.append('notes = """Pre-fascicle 0b (2008 draft) of Section 7.1.1, with the opening of Section 7.1 on p.1: the sixteen binary operations and their history, basic identities, the multilinear (Zhegalkin) representation and Boole\'s law of development, full and general DNF/CNF, implicants and prime implicants as maximal subcubes, satisfiability and 3SAT, Horn clauses (Theorem H, Algorithm C) and Krom clauses (2SAT, Theorem K), the median operation, monotone self-dual functions (Theorem P), median algebras and median graphs (Lemma M, Theorems G and C, Algorithm H), median sets and 2CNF (Theorem S), comparator-inverter networks and retracts (Theorem F), threshold functions and Chow parameters (Theorem T), symmetric functions, canalizing functions, and counts of functions of each kind (Tables 3-5). Seven algorithms in all: C and H in the text, X and E in exercise statements, B, P and K in answers. Equation (95) is the list of the 14 classes of three-variable functions."""')
    text_out = "\n".join(L) + "\n"
    tomllib.loads(text_out)
    os.makedirs(outdir, exist_ok=True)
    open(os.path.join(outdir, f"{SEC}.toml"), "w", encoding="utf-8").write(text_out)
    with open(os.path.join(outdir, f"{SEC}.exercises.tsv"), "w", encoding="utf-8") as f:
        f.write("item\tn\tpage\trating\tlevel\trecommended\tanswer_page\tresearch_level\tknuth_lists\topen_markers\tstanding\tevidence\n")
        for n in sorted(ex):
            page, rating, level, recm = ex[n]
            ap = "none printed" if n in NO_ANSWER else str(ans[n])
            lists = []
            if n in PREFACE["research"]: lists.append("research problem (preface p.iv)")
            if n in PREFACE["open_in_answer"]: lists.append("unsolved question posed in the answer (preface p.iv)")
            if n in PREFACE["credit_query"]: lists.append("credit query (preface p.iv)")
            if n in PREFACE["schensted"]: lists.append("credited to unpublished work of Craige Schensted (preface p.iv)")
            ev = f"{SRC} p.{page}; " + ("no answer printed (answers 91 and 93 adjacent on p.67)" if n in NO_ANSWER else f"answer p.{ap}")
            f.write("\t".join([f"{U}:ex-{n}", str(n), str(page), rating, str(level), "true" if recm else "false", ap,
                               "true" if level >= 46 else "false", "; ".join(lists), OPEN_MARKERS.get(n, ""), "observed", ev]) + "\n")
    print(f"unit and sidecar written: {len(ex)} exercises, {rec} recommended, {len(ans)} answers, research-level {rl}")


if __name__ == "__main__":
    main()
