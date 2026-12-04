#!/usr/bin/env python3
"""Seed concept records (inventory/concepts/<id>.toml) for fascicle-inventory--concept-seed.

Every relation states its standing and a locator:
  observed     read in a pinned primary source at the cited page or catalogue entry;
  provisional  read only in Knuth's margin index hints (which he calls "often flaky"), or a
               structural parallel / classification judgement of ours, not yet second-read.
Facets are classification judgements (provisional) unless the authority file is pinned; none is.
Summaries are our own words. Usage: concepts_seed.py REPO_ROOT
"""

import json
import pathlib
import sys

F8 = "pf8a:7.2.2.4"
F9 = "pf9b:7.2.2.8"
S8 = "sources/registry.tsv:fasc8a.ps.gz"
S9 = "sources/registry.tsv:fasc9b.ps.gz"
PG = "sources/registry.tsv:programs.html"
TP = "sources/registry.tsv:taocp.html"


def p8(page, what=""):
    return f"{F8} p.{page} ({S8}){' ' + what if what else ''}"


def p9(page, what=""):
    return f"{F9} p.{page} ({S9}){' ' + what if what else ''}"


def prog(name):
    return f"programs.html entry {name} ({PG})"


def side(work, page, terms):
    return f"{work} p.{page} margin index hints: {terms}"


O, P = "observed", "provisional"
JUDGE = "classification judgement; verify against a pinned MSC2020 file"
WPJ = "title judgement; verify the article exists and matches"

C = []


def c(id, label, type, summary, defined_in=(), occurs_in=(), aliases=(), relations=(), facets=()):
    C.append(dict(id=id, label=label, type=type, summary=summary, defined_in=list(defined_in),
                  occurs_in=list(occurs_in), aliases=list(aliases), relations=list(relations),
                  facets=list(facets)))


# --- Section 7.2.2.4: Hamiltonian paths and cycles -------------------------------------------
c("hamiltonian-cycle-problem", "Hamiltonian path and cycle problems", "problem",
  "Find, list or count paths or cycles that visit every vertex of a graph exactly once; the subject of Section 7.2.2.4.",
  defined_in=[F8], aliases=["Hamiltonian circuit", "spanning cycle", "HC", "HP"],
  relations=[("reduces-to", "satisfiability-problem", O, p8(37, "subsection 'SAT encodings'"))],
  facets=[("msc2020", "05C45", "broadMatch", P, JUDGE), ("msc2020", "05C85", "relatedMatch", P, JUDGE),
          ("wikipedia", "en:Hamiltonian_path_problem", "closeMatch", P, WPJ)])
c("knights-tour", "Knight's tour", "puzzle",
  "A Hamiltonian path or cycle in the graph of knight moves on a board; 7.2.2.4 treats its history, heuristics and censuses.",
  defined_in=[F8], occurs_in=[F8 + ":ex-160", F8 + ":ex-161", F8 + ":ex-210"],
  relations=[("exemplifies", "hamiltonian-cycle-problem", O, p8(2, "subsection 'Hamiltonian paths in antiquity'")),
             ("exemplifies", "hamiltonian-cycle-problem", O, p8(18, "subsection 'A census of knight's tours'"))],
  facets=[("msc2020", "00A08", "broadMatch", P, JUDGE), ("wikipedia", "en:Knight's_tour", "exactMatch", P, WPJ)])
c("algorithm-7-2-2-4w", "Algorithm 7.2.2.4W (Warnsdorf's rule)", "algorithm",
  "A greedy heuristic that extends a path by moving to a neighbour of least remaining degree, optionally toward target vertices.",
  defined_in=[F8 + ":alg-W"],
  relations=[("applied-to", "knights-tour", O, p8(6, "subsection 'A greedy heuristic'")),
             ("solves", "hamiltonian-cycle-problem", P, p8(7, "heuristic: may fail to find a path")),
             ("implements", "backtracking", O, prog("BACK-WARNSDORF") + " and " + p8("iv", "preface pairs W with BACK-WARNSDORF"))])
c("algorithm-7-2-2-4f", "Algorithm 7.2.2.4F (Long paths by flipping)", "algorithm",
  "Grows long simple paths by reversing ('flipping') subpaths, a method the text traces to Euler.",
  defined_in=[F8 + ":alg-F"],
  relations=[("solves", "hamiltonian-cycle-problem", P, p8(10)),
             ("attributed-to", "person:leonhard-euler", O, p8(9, "subsection 'Path flipping'; " + prog("HAM-EULER")))])
c("algorithm-7-2-2-4h", "Algorithm 7.2.2.4H (All Hamiltonian cycles)", "algorithm",
  "Exhaustive search that visits every Hamiltonian cycle of a graph, maintaining forced edges with reversible sparse-set structures.",
  defined_in=[F8 + ":alg-H"],
  relations=[("solves", "hamiltonian-cycle-problem", O, p8(14)),
             ("implements", "sparse-set", O, prog("SSHAM") + "; " + p8("iv", "preface pairs H with SSHAM")),
             ("implements", "backtracking", O, p8(11, "subsection 'Searching exhaustively'"))])
c("algorithm-7-2-2-4e", "Algorithm 7.2.2.4E (Enumerate Hamiltonian cycles)", "algorithm",
  "Counts Hamiltonian cycles by dynamic programming over frontier states ('m-classes') stored in a trie, rather than visiting each cycle.",
  defined_in=[F8 + ":alg-E"],
  relations=[("solves", "hamiltonian-cycle-problem", O, p8(26)),
             ("implements", "transfer-matrix-method", O, p8(45, "History: the approach 'often called the transfer-matrix' method")),
             ("applied-to", "knights-tour", O, F8 + ":ex-210 p.61 (generating functions of closed m x n knight's tours via Algorithm E)")],
  facets=[("msc2020", "05A15", "relatedMatch", P, JUDGE)])
c("algorithm-7-2-2-4e-plus", "Algorithm 7.2.2.4E+ (Hamiltonian paths)", "algorithm",
  "The variant of Algorithm E that counts Hamiltonian paths (open tours) instead of cycles.",
  defined_in=[F8 + ":alg-E+"],
  relations=[("variant-of", "algorithm-7-2-2-4e", O, prog("DYNAHAMP") + "; " + p8("iv"))])
c("algorithm-7-2-2-4b", "Algorithm 7.2.2.4B (All directed or bidirected Hamiltonian cycles)", "algorithm",
  "Extends exhaustive Hamiltonian-cycle search to digraphs and bidirected graphs.",
  defined_in=[F8 + ":alg-B"],
  relations=[("solves", "hamiltonian-cycle-problem", O, p8(34)),
             ("implements", "sparse-set", O, prog("SSBIDIHAM") + "; " + prog("SSDIHAM")),
             ("variant-of", "algorithm-7-2-2-4h", P, p8(34, "step names B1-B16 parallel H1-H16 (our reading of the structure)")),
             ("applied-to", "bidirected-graph", O, p8(30, "subsection 'Directed and bidirected graphs'"))])
c("algorithm-7-2-2-4c", "Algorithm 7.2.2.4C (CEGAR cuts)", "algorithm",
  "Finds Hamiltonian cycles with a SAT solver: solve a relaxation, find the short cycles in the answer, add clauses that cut them, repeat.",
  defined_in=[F8 + ":alg-C"],
  relations=[("implements", "cegar", O, p8(40, "algorithm title")),
             ("implements", "algorithm-7-2-2-2c", O, p8(47, "implemented as an extension of Algorithm 7.2.2.2C")),
             ("solves", "hamiltonian-cycle-problem", O, p8(40)),
             ("implements", "cycle-cover", P, p8(38, "Fig. 127 shows cycle covers in the SAT-encodings subsection"))])
c("bidirected-graph", "Bidirected graph", "mathematical-object",
  "A graph whose edge ends each carry an orientation; 7.2.2.4 defines Hamiltonian cycles for them and studies their reachability.",
  occurs_in=[F8, F8 + ":ex-275", F8 + ":ex-281"],
  relations=[("generalises", "directed-graph", P, p8(30, "our reading: digraphs are the special case used by SSDIHAM"))],
  facets=[("wikipedia", "en:Bidirected_graph", "exactMatch", P, WPJ)])
c("cycle-cover", "Cycle cover", "mathematical-object",
  "A set of disjoint cycles covering every vertex; a Hamiltonian cycle is a cycle cover with one cycle.",
  occurs_in=[F8],
  relations=[("generalises", "hamiltonian-cycle-problem", P, p8(38, "Fig. 127"))])
c("color-coding", "Color coding", "technique",
  "A starred subsection heading of 7.2.2.4 whose body is not yet written in this printing (p.42 holds only a placeholder); what it will cover is unknown from this source.",
  occurs_in=[F8],
  relations=[("applied-to", "hamiltonian-cycle-problem", P, p8(42, "placement as a subsection of 7.2.2.4 only; body is a placeholder"))],
  facets=[("wikipedia", "en:Color-coding", "exactMatch", P, WPJ)])
c("transfer-matrix-method", "Transfer-matrix method", "technique",
  "Enumeration by propagating counts over a finite set of boundary states, column by column.",
  occurs_in=[F8],
  relations=[("applied-to", "knights-tour", O, p8(45))],
  facets=[("msc2020", "05A15", "broadMatch", P, JUDGE), ("wikipedia", "en:Transfer-matrix_method", "closeMatch", P, WPJ)])
c("sparse-set", "Sparse-set data structures", "data-structure",
  "Paired permutation and inverse arrays that support constant-time deletion and exact undoing during backtracking.",
  occurs_in=[F8],
  relations=[("applied-to", "hamiltonian-cycle-problem", O, prog("SSHAM")),
             ("applied-to", "exact-cover-problem", O, prog("SSXCC0"))],
  facets=[("msc2020", "68P05", "broadMatch", P, JUDGE)])

# --- Exact cover and dancing links (7.2.2.1) ---------------------------------------------------
c("dancing-links", "Dancing links", "technique",
  "Reversible deletion from doubly linked lists, letting a backtrack search undo its choices cheaply; the mechanism of Algorithm 7.2.2.1X.",
  defined_in=["v4b:7.2.2.1", "v4f5:7.2.2.1"], occurs_in=[F9],
  aliases=["DLX"],
  relations=[("applied-to", "exact-cover-problem", O, prog("DLX1")),
             ("applied-to", "discrete-dissection", P, side("pf9b", 20, "dancing links"))],
  facets=[("msc2020", "68P05", "relatedMatch", P, JUDGE), ("wikipedia", "en:Dancing_Links", "exactMatch", P, WPJ)])
c("dancing-cells", "Dancing cells", "technique",
  "Knuth's sparse-set replacement for dancing links in exact-cover solvers.",
  occurs_in=[],
  relations=[("implements", "sparse-set", O, prog("SSXCC0")),
             ("variant-of", "dancing-links", P, prog("SSXCC0") + " ('instead of dancing links'); relation type is our judgement")])
c("exact-cover-problem", "Exact cover problem (XC)", "problem",
  "Choose options so that every primary item is covered exactly once; with colours and multiplicities in Knuth's extensions.",
  defined_in=["v4b:7.2.2.1"], occurs_in=[F9], aliases=["XC"],
  relations=[("reduces-to", "satisfiability-problem", P, side("pf9b", 9, "exact cover problem; XC problem; SAT solver"))],
  facets=[("msc2020", "05B40", "broadMatch", P, JUDGE), ("wikipedia", "en:Exact_cover", "exactMatch", P, WPJ)])
for lab, title, prog_name, rel in [
        ("x", "exact cover via dancing links", "DLX1", None),
        ("c", "color-controlled covers", "DLX2", ("algorithm-7-2-2-1x", "extension to color-controlled covers")),
        ("m", "general column sums", "DLX3", ("algorithm-7-2-2-1c", "extension to general column sums")),
        ("c-dollar", "min-cost covers", "DLX5", ("algorithm-7-2-2-1c", "extension to min-cost covers")),
        ("z", "dancing with ZDDs", "DLX6", ("algorithm-7-2-2-1x", "'dancing with ZDDs'"))]:
    rels = [("solves", "exact-cover-problem", O, prog(prog_name)),
            ("implements", "dancing-links", O, prog(prog_name))]
    if rel:
        rels.append(("variant-of", rel[0], O if lab != "z" else P, prog(prog_name) + f": {rel[1]}"))
    if lab == "z":
        rels.append(("implements", "zero-suppressed-decision-diagram", O, prog("DLX6")))
    c(f"algorithm-7-2-2-1{lab}", f"Algorithm 7.2.2.1{'C$' if lab == 'c-dollar' else lab.upper()} ({title})",
      "algorithm", f"Named on Knuth's programs page as {title}; his implementation is {prog_name}. Section and page in Volume 4B unknown from the free sources.",
      defined_in=["v4b:7.2.2.1"], relations=rels)

# --- Satisfiability (7.2.2.2) ------------------------------------------------------------------
c("satisfiability-problem", "Satisfiability (SAT)", "problem",
  "Decide whether a Boolean formula in conjunctive normal form has a satisfying assignment; the subject of Section 7.2.2.2.",
  defined_in=["v4b:7.2.2.2", "v4f6:7.2.2.2"], occurs_in=[F8, F9],
  facets=[("msc2020", "68R07", "broadMatch", P, JUDGE), ("wikipedia", "en:Boolean_satisfiability_problem", "exactMatch", P, WPJ)])
for lab, title, prog_name, wp in [
        ("a", "very basic SAT solver", "SAT0", None),
        ("b", "teeny tiny SAT solver", "SAT0W", None),
        ("d", "Davis-Putnam SAT solver", "SAT10", "en:DPLL_algorithm"),
        ("l", "lookahead 3SAT solver", "SAT11", None),
        ("w", "WalkSAT", "SAT8", "en:WalkSAT"),
        ("s", "survey propagation SAT solver", "SAT9", None),
        ("c", "conflict-driven clause learning SAT solver", "SAT13", "en:Conflict-driven_clause_learning")]:
    c(f"algorithm-7-2-2-2{lab}", f"Algorithm 7.2.2.2{lab.upper()} ({title})", "algorithm",
      f"Named on Knuth's programs page as '{title}'; his implementation is {prog_name}.",
      defined_in=["v4b:7.2.2.2"],
      relations=[("solves", "satisfiability-problem", O, prog(prog_name))],
      facets=[("wikipedia", wp, "closeMatch", P, WPJ)] if wp else [])

# --- Decision diagrams (7.1.4) and paths ---------------------------------------------------------
c("binary-decision-diagram", "Binary decision diagram (BDD)", "data-structure",
  "Reduced ordered DAG representing a Boolean function; Section 7.1.4, where Knuth practised with his BDD14 package.",
  defined_in=["v4a:7.1.4", "v4f1:7.1.4"],
  relations=[],
  facets=[("wikipedia", "en:Binary_decision_diagram", "exactMatch", P, WPJ)])
c("zero-suppressed-decision-diagram", "Zero-suppressed decision diagram (ZDD)", "data-structure",
  "BDD variant suited to families of sparse sets; Section 7.1.4.",
  defined_in=["v4a:7.1.4", "v4f1:7.1.4"],
  relations=[("variant-of", "binary-decision-diagram", O, prog("BDD15") + " (ZDD package for Section 7.1.4)")],
  facets=[("wikipedia", "en:Zero-suppressed_decision_diagram", "exactMatch", P, WPJ)])
c("simpath", "SIMPATH (ZDDs of simple paths)", "program",
  "Knuth's program family that builds a ZDD of all simple paths (or cycles, Hamiltonian paths) of a graph.",
  relations=[("implements", "zero-suppressed-decision-diagram", O, prog("SIMPATH")),
             ("applied-to", "hamiltonian-cycle-problem", O, prog("SIMPATH") + " change files for Hamiltonian paths")])

# --- Backtracking (7.2.2) ---------------------------------------------------------------------
c("backtracking", "Backtrack programming", "technique",
  "Depth-first search of partial solutions with undoing; Section 7.2.2 and the framework of 7.2.2.1-7.2.2.9.",
  defined_in=["v4b:7.2.2", "v4f5:7.2.2"], occurs_in=[F8, F9],
  facets=[("msc2020", "68T20", "broadMatch", P, JUDGE), ("wikipedia", "en:Backtracking", "exactMatch", P, WPJ)])
c("algorithm-7-2-2b", "Algorithm 7.2.2B", "algorithm",
  "The generic backtrack algorithm of Section 7.2.2, cited by both pre-fascicles.",
  defined_in=["v4b:7.2.2"], occurs_in=[F8, F9],
  relations=[("implements", "backtracking", O, p8(37, "cites Algorithm 7.2.2B"))])

# --- Section 7.2.2.8: puzzles ---------------------------------------------------------------------
c("enigma-machine", "Enigma machine", "machine",
  "The rotor cipher machine; 7.2.2.8 models its rotors, reflector and plugboard as permutations and breaks a toy message.",
  defined_in=[F9],
  relations=[("requires", "fullswap", O, p9(1)),
             ("reduces-to", "exact-cover-problem", P, side("pf9b", 9, "exact cover problem; XC problem; SAT solver")),
             ("reduces-to", "satisfiability-problem", P, side("pf9b", 9, "SAT solver")),
             ("requires", "union-find", P, side("pf9b", 7, "equivalence algorithm; union-find algorithm"))],
  facets=[("msc2020", "94A60", "broadMatch", P, JUDGE), ("wikipedia", "en:Enigma_machine", "exactMatch", P, WPJ)])
c("bombe", "Bombe", "machine",
  "The electromechanical device used to search Enigma settings, discussed in the subsection 'The Bombes'.",
  occurs_in=[F9],
  relations=[("applied-to", "enigma-machine", O, p9(6)),
             ("attributed-to", "person:alan-turing", P, side("pf9b", 6, "Bombe; involution; Turing; Welchman"))],
  facets=[("wikipedia", "en:Bombe", "exactMatch", P, WPJ)])
c("delta-tree", "Delta tree", "data-structure",
  "Knuth's tree of rotor-offset sequences used to enumerate feasible Enigma settings.",
  defined_in=[F9], occurs_in=[F9 + ":ex-14", F9 + ":ex-15"],
  relations=[("applied-to", "enigma-machine", O, p9(5))])
c("fullswap", "Fullswap", "mathematical-object",
  "Knuth's term for a fixed-point-free involution (a permutation made only of 2-cycles), as in Enigma's reflector.",
  defined_in=[F9],
  relations=[("specialises", "involution", P, side("pf9b", 1, "fullswap; 2-cycles; derangement; involution; perfect matchings"))])
c("union-find", "Union-find algorithms", "algorithm",
  "Maintaining a partition under merging; planned as Section 7.4.1.1 (Knuth's TAOCP page) and indexed in 7.2.2.8's Enigma analysis.",
  occurs_in=[F9],
  relations=[("applied-to", "enigma-machine", P, side("pf9b", 7, "union-find algorithm"))],
  facets=[("wikipedia", "en:Disjoint-set_data_structure", "exactMatch", P, WPJ)])
c("perfect-digital-invariant", "Perfect digital invariant (PDI)", "sequence",
  "A number equal to the sum of a fixed power of its digits (e.g. 153 in radix 10); 7.2.2.8 finds all of them by backtracking.",
  defined_in=[F9], aliases=["narcissistic number"], occurs_in=[F9 + ":ex-38", F9 + ":ex-39", F9 + ":ex-40"],
  relations=[("attributed-to", "person:henry-dudeney", O, p9(11, "subsection opens with Dudeney (1923)"))],
  facets=[("msc2020", "11A63", "broadMatch", P, JUDGE), ("wikipedia", "en:Perfect_digital_invariant", "exactMatch", P, WPJ)])
c("algorithm-7-2-2-8p", "Algorithm 7.2.2.8P (Perfect digital invariants)", "algorithm",
  "Search over digit multisets for perfect digital invariants (Knuth's related program BACK-PDI is on his programs page).",
  defined_in=[F9 + ":alg-P"],
  relations=[("solves", "perfect-digital-invariant", O, p9(13)),
             ("implements", "backtracking", P, side("pf9b", 12, "backtrack algorithm"))])
c("skeleton-multiplication-puzzle", "Skeleton multiplication puzzles", "puzzle",
  "Reconstruct a long multiplication from the positions of a few digits; 7.2.2.8 searches for such puzzles with special digit patterns.",
  defined_in=[F9], aliases=["hidden-digit puzzle", "mushikuizan"],
  relations=[("exemplifies", "backtracking", O, prog("BACK-SKELETON") + "; " + p9(14))],
  facets=[("msc2020", "00A08", "broadMatch", P, JUDGE)])
c("discrete-dissection", "Discrete dissections", "problem",
  "Cut one pixel shape into a few pieces that reassemble into another, e.g. a square into two smaller squares.",
  defined_in=[F9], occurs_in=[F9 + ":ex-89", F9 + ":ex-95", F9 + ":ex-96"],
  relations=[("requires", "rookwise-connectivity", O, p9(21)),
             ("exemplifies", "backtracking", O, prog("BACK-DISSECT")),
             ("requires", "bipartite-matching", P, side("pf9b", 19, "bipartite matching"))],
  facets=[("msc2020", "52C20", "relatedMatch", P, JUDGE)])
c("rookwise-connectivity", "Rookwise connectivity", "mathematical-object",
  "Connectivity of a pixel set through edge-adjacent cells, as opposed to kingwise (diagonal) adjacency.",
  occurs_in=[F9], aliases=["4-connectivity"],
  relations=[("applied-to", "discrete-dissection", O, p9(21))])

# --- Other cross-fascicle families -----------------------------------------------------------
c("de-bruijn-cycle", "de Bruijn cycle", "mathematical-object",
  "A cyclic sequence containing every m-ary n-tuple exactly once; generated by the recursive coroutines Algorithms 7.2.1.1R and 7.2.1.1D (programs page, CO-DEBRUIJN; ranking in exercises 7.2.1.1-97 to 99).",
  defined_in=["v4a:7.2.1.1", "v4f2:7.2.1.1"],
  relations=[],
  facets=[("wikipedia", "en:De_Bruijn_sequence", "exactMatch", P, WPJ)])
c("shift-and-save-or-bump-digraph", "SB(m, n), shift and save or bump", "mathematical-object",
  "Digraph on m-ary n-strings with a rotation arc and a rotate-and-increment arc from each vertex; Hamiltonicity studied in exercises.",
  defined_in=[F8 + ":ex-223"], occurs_in=[F8 + ":ex-224", F8 + ":ex-225"],
  relations=[("exemplifies", "hamiltonian-cycle-problem", O, f"{F8}:ex-223 to ex-225 pp.62-63 ({S8})")])
c("cegar", "Counterexample-guided abstraction refinement (CEGAR)", "technique",
  "Solve a relaxed problem, inspect the solution for violations, add constraints that exclude them, and repeat.",
  occurs_in=[F8],
  relations=[("applied-to", "hamiltonian-cycle-problem", O, p8(40))],
  facets=[("wikipedia", "en:Counterexample-guided_abstraction_refinement", "exactMatch", P, WPJ)])


def q(s):
    return json.dumps(str(s), ensure_ascii=False)


def write(root):
    d = root / "inventory" / "concepts"
    d.mkdir(parents=True, exist_ok=True)
    ids = {x["id"] for x in C}
    for x in C:
        rels = ",\n".join("  { rel = %s, to = %s, standing = %s, evidence = %s }" % tuple(map(q, r))
                          for r in x["relations"])
        facets = ",\n".join("  { scheme = %s, code = %s, match = %s, standing = %s, evidence = %s }"
                            % tuple(map(q, f)) for f in x["facets"])
        text = "\n".join([
            f"id = {q(x['id'])}", f"label = {q(x['label'])}",
            f"aliases = [{', '.join(map(q, x['aliases']))}]", f"type = {q(x['type'])}",
            f'summary = """{x["summary"]}"""',
            f"defined_in = [{', '.join(map(q, x['defined_in']))}]",
            f"occurs_in = [{', '.join(map(q, x['occurs_in']))}]",
            "relations = [", rels, "]", "facets = [", facets, "]", 'merged_into = ""',
            f'# targets not (yet) recorded as concepts: {", ".join(sorted({r[1] for r in x["relations"] if r[1] not in ids})) or "none"}'
        ])
        (d / f"{x['id']}.toml").write_text(text + "\n", encoding="utf-8")
    return len(C)


if __name__ == "__main__":
    print(write(pathlib.Path(sys.argv[1])), "concepts")
