#!/usr/bin/env python3
"""Write findings.tsv for fascicle-inventory--initial-research-surface (append-only once merged).

Columns: kind, statement, evidence, assumptions. A statement is what a source shows; anything
of ours (a reading, a proposed computation, a suspected connection) is labelled
"interpretation:" in `assumptions`, and a row whose substance is ours is kind `conjecture`.
Page references: pf8a = sources/registry.tsv:fasc8a.ps.gz (08 May 2026 printing),
pf9b = sources/registry.tsv:fasc9b.ps.gz (05 Nov 2026 draft); `ex`/`ans` are exercise/answer.
"""

import pathlib

INV = "research/inventory/initial-research-surface"
U8 = "inventory/units/pf8a/7.2.2.4.exercises.tsv"
U9 = "inventory/units/pf9b/7.2.2.8.exercises.tsv"
ROWS = [
    # ---- operations: reusable procedures -----------------------------------------------------
    ("operation", "Pre-fascicle structure extractor: gs ps->pdf, pdftotext -bbox, words with x>=430pt are Knuth's margin index hints, the rest is the main column; locates folios, exercises (number, rating, recommended), answers, Algorithm headers and steps, figures, tables and TAOCP cross-references",
     f"{INV}/tools/prefascicle.py; validated on pf8a and pf9b ({INV}/LOG.md)",
     "A4 pages with sidenotes at x~442.6pt; Knuth's recommended-exercise triangle renders through manfnt as a lone 'x' at x<70pt"),
    ("operation", "Appendix C index parser for Volumes 1-3: recovers en dashes ('{'), primes (trailing or next-line '0'), lost 'fi' ligature and wrapped page lists",
     f"{INV}/tools/appc_index.py -> {INV}/data/appc-index.tsv",
     "pdftotext -raw output of the pinned 1-appc/2-appc/3-appc.ps.gz"),
    ("operation", "Errata head indexer: all 2232 head lines of the 14 vendored TeX errata files parse (multi-line heads and nonstandard dates included); century follows Knuth's own \\date macro (yy<97 -> \\hundred=20, else 19)",
     f"{INV}/tools/errata_heads.py -> {INV}/data/errata-heads.tsv, errata-refs.tsv",
     "the vendored files are read only"),
    ("operation", "Programs-page parser: programs.html has unclosed and unopened <dt> elements (HAMSAT has only </dt>); splitting on <dt> then </dd> pairs every program with its description",
     f"{INV}/tools/programs_oracle.py -> {INV}/data/programs-oracle.tsv",
     "programs.html as pinned 2026-08-09"),
    ("operation", "Open-question locator: a phrase scan (open, unknown, conjecture, unsolved, not known ...) over exercises and answers points to candidate unsettled questions; recall is low (it misses 3 of the 4 answers pf8a's preface names as posing unsolved questions), so it is a reading aid only",
     f"{INV}/tools/prefascicle.py OPEN_MARKERS; open_markers column of {U8} and {U9}",
     "a hit is a pointer to read, never a finding that a question is open"),
    # ---- oracles ---------------------------------------------------------------------------------
    ("oracle", "Every algorithm, program, theorem, lemma, corollary, law and definition that Knuth's Appendix C index sheets name for Volumes 1-3: 484 entries in 80 sections (248 algorithms, 78 programs, 100 theorems, 29 lemmas, 14 definitions, 7 corollaries, 4 laws, 2 subroutines, 2 coroutines), with pages",
     f"{INV}/data/appc-index.tsv; inventory/units/v1|v2|v3/*.toml; sources/registry.tsv:1-appc.ps.gz, 2-appc.ps.gz, 3-appc.ps.gz",
     "the sheets are undated (Last-Modified 2011-01-07); page numbers are of the printing they index"),
    ("oracle", "Knuth's own implementation map: 276 program files on programs.html; 17 name a TAOCP algorithm (7.2.2.1X/C/M/C$/Z = DLX1/2/3/5/6; 7.2.2.2A/B/W/S/D/L/C = SAT0/SAT0W/SAT8/SAT9/SAT10/SAT11/SAT13; 7.2.2.4E, E+ = DYNAHAM(P); 7.2.2.4C = HAMSAT; 7.2.1.1R, D = CO-DEBRUIJN; 6.2.2G = GARSIA-WACHS), 8 more a section or exercise",
     f"{INV}/data/programs-oracle.tsv; sources/registry.tsv:programs.html",
     "interpretation: a reference implementation to test any reimplementation against"),
    ("oracle", "pf8a preface pairs every main algorithm of 7.2.2.4 with a program: B = SSBIDIHAM (and SSDIHAM for digraphs), C = HAMSAT, E = DYNAHAM, E+ = DYNAHAMP, F = HAM-EULER, H = SSHAM, W = BACK-WARNSDORF; benchmark graphs of Table 1 are in programs/ham-benchmarks.tgz",
     "pf8a preface pp.iii-iv; inventory/units/pf8a/7.2.2.4.toml programs",
     ""),
    ("oracle", "Index of every errata head: 2176 dated changes (928 bugs, 921 amendments, 327 improvements, 0 plans) plus 56 worked-example heads (four per file, page 0.666); per file err1 186, err1f1 110, err2 111, err3 55, err4a 98, err4b 240, err4f0 95, err4f1 117, err4f2 154, err4f3 181, err4f4 72, err4f5 213, err4f6 207, err4f7 337",
     f"{INV}/data/errata-heads.tsv",
     "head lines only; unit/item location is errata-resolution's work"),
    # ---- observations ------------------------------------------------------------------------------
    ("observation", "pf8a's contents page locates the preceding sections: Chapter 7 at 4A p.1; 7.2 and 7.2.1 at 4A p.281; 7.2.2 at 4B p.30; 7.2.2.1 at 4B p.65; 7.2.2.2 at 4B p.185; 7.2.2.3 at Fascicle 7 p.1",
     "pf8a contents page (front matter); toc_locates in inventory/units/pf8a/7.2.2.4.toml",
     "first-page anchors for v4a, v4b and v4f7 unit records"),
    ("observation", "pf8a 7.2.2.4 spans pp.1-48 with run-in subsections at pp.2, 6, 9, 11, 18, 21, 30, 37, 42 (*Color coding) and 43 (History); exercises pp.49-71, answers pp.72-125; six algorithms with printed headers: W p.7, F p.10, H p.14, E p.26, B p.34, C p.40",
     "inventory/units/pf8a/7.2.2.4.toml", ""),
    ("observation", "pf9b 7.2.2.8 spans pp.1-22: The Enigma p.1, The Bombes p.6, A secret message p.8, Perfect digital invariants p.11 (Algorithm P p.13), Skeleton multiplication puzzles p.14, Discrete dissections p.18; exercises pp.22-28, answers pp.29-42",
     "inventory/units/pf9b/7.2.2.8.toml", ""),
    ("observation", "The drafts print only some exercise numbers: pf8a has 215 exercises numbered within 1-375 (160 numbers absent), pf9b 70 within 1-96 (26 absent); both end with a placeholder exercise 999 [M00]",
     f"{U8}; {U9}", "absent numbers are absent from the printing itself (checked in the raw text), not extraction losses"),
    ("observation", "The '*Color coding' subsection of pf8a (p.42) is a placeholder in this printing: its body says only that more is to come",
     "pf8a p.42", "its eventual content is unknown"),
    ("observation", "Exercise ratings: pf8a has 63 recommended exercises, pf9b 22; ratings in both run from 05 to 46. Research-level (>=46) exercises are exactly those the prefaces list: pf8a 161, 205, 210, 225; pf9b 40, 89. Term-project level (40-45): pf8a 163 [40], 275 [41]; pf9b 95 [40], 96 [40]",
     f"{U8}; {U9}; pf8a preface p.iii; pf9b preface p.iii", "the prefaces' lists end with '. . .'"),
    ("observation", "Algorithm 7.2.2.4C (CEGAR cuts) is implemented as an extension of Algorithm 7.2.2.2C (CDCL SAT solving)",
     "pf8a p.47", ""),
    ("observation", "Algorithm 7.2.2.4E counts Hamiltonian cycles by the approach the History calls the transfer-matrix method, storing frontier classes in a trie (arrays MEM and WT)",
     "pf8a pp.24-26, 45", ""),
    ("observation", "Algorithm 7.2.2.4B's sixteen step names repeat Algorithm 7.2.2.4H's (Initialize ... Advance at root level), while its title extends the search to directed and bidirected graphs",
     "pf8a pp.14-15, 34-35; inventory/units/pf8a/7.2.2.4.toml", "interpretation: B is H's generalisation; recorded as a provisional variant-of relation"),
    ("observation", "Sparse-set data structures carry both 7.2.2.4's exhaustive Hamiltonian searches (SSHAM, SSDIHAM, SSBIDIHAM) and Knuth's 'dancing cells' rewrites of the exact-cover solvers (SSXCC0, SSXCC, SSMCC, XCCDC)",
     "sources/registry.tsv:programs.html entries named", "interpretation: one data-structure technique shared across 7.2.2.1, 7.2.2.3 and 7.2.2.4"),
    ("observation", "New exercises added in the errata at research or project level: err4b ordinal 86 (4B p.317) ex 5 [HM47]; err4f2 38 (4f2 p.33) ex 45 [M40] and 48 [HM48]; err4f2 67 (4f2 p.75) ex 113 [HM43]; err4f5 33 (4f5 p.53) ex 15 [HM42]; err3 13 (V3 p.197) ex 37 [HM39]",
     f"{INV}/data/errata-heads.tsv new_exercise column; sources/knuth/errata", "the replacement exercises' later incorporation into hardcovers is unknown here"),
    ("observation", "Errata entries quoting corrected computed values, e.g. err4f7 ordinal 24 (4f7 p.25: a count of labelings corrected from 156 to 1872) and 25 (4f7 p.26: 844161 corrected to 844164 of 1540944)",
     "sources/knuth/errata/err4f7.textxt heads 24-25", "interpretation: corrected numbers are reproducible targets for independent computation"),
    ("observation", "Errata activity by year of the effective date: 2005-2010 cluster (fascicles 0-4), quiet 2011-2015, rising from 2016 to 382 entries dated 2026 (mostly err4f7, the live fascicle)",
     f"{INV}/data/errata-heads.tsv date column", ""),
    ("observation", "pf8a answer 37: Flye Sainte-Marie (1877) and a stated total of 62,176 tours of the 4x8 board, all open",
     "pf8a ans 37 (answers pp.72-125)", "interpretation: a reproducible count for a reproduction programme"),
    # ---- open questions as Knuth states them, with our proposed computational angle -------------
    ("observation", "Knuth's research problem pf8a ex 161 [46]: can a closed n x n knight's tour have fewer than 12n+O(1) intersections? Ex 160 [39] asks for the fewest intersections on 8x8; its answer reports Jelliss's tour with 76 and his view that the minimum is a task for computers",
     "pf8a ex 160-161 p.58; ans 160", "interpretation: an exact 8x8 minimum looks reachable by SAT or exact cover with crossing constraints (Algorithms 7.2.2.4C, 7.2.2.1C$); untested"),
    ("observation", "Knuth's research problem pf8a ex 210 [HM46]: with S_m(z), S+_m(z) the generating functions of closed and open m x n knight's tours (rational by the periodicity of Algorithms E and E+), prove or disprove that the denominator Q+_m is a multiple of Q_m^3 for m>=5",
     "pf8a ex 210 p.61", "interpretation: computing the rational functions for m=5,6 with a transfer-matrix implementation (DYNAHAM/DYNAHAMP as oracle) would give evidence, not proof; untested"),
    ("observation", "Knuth's research problem pf8a ex 225 [46]: construct a Hamiltonian cycle in the shift-and-save-or-bump digraph SB(m,3) for all m>1 (ex 223 defines SB(m,n); ex 224 [M35] shows non-Hamiltonicity when m mod 4 = 3 and n is even)",
     "pf8a ex 223-225 p.63", "interpretation: cycles for small m found by Algorithm B or SAT might suggest a uniform construction; untested"),
    ("observation", "Knuth's research problem pf8a ex 205 [HM46]: the average total number of pointers when exercise 204's method builds a compact trie from n random marked involutions",
     "pf8a ex 205 p.61", "interpretation: simulation could suggest the asymptotics; untested"),
    ("observation", "pf8a's preface says the answers to exercises 281, 369, 370 and 375 (list partial) implicitly pose further unsolved questions; ans 281 concerns reachability in bidirected graphs, ans 375 a Monte Carlo cycle-length distribution",
     "pf8a preface p.iii; answers pp.72-125", "which question each answer poses is not yet read out: unknown"),
    ("observation", "Knuth's research problem pf9b ex 40 [HM46]: are there infinitely many radices m for which x = pi_m x has (a) exactly 2 (b) more than 2 solutions? Answer 40: empirical results for m<=180 support (b) strongly and (a) mildly (citing B. L. Schwartz, 1970)",
     "pf9b ex 39-40 p.24; ans 40", "interpretation: extending the search beyond m=180 (Algorithm 7.2.2.8P, BACK-PDI) is a bounded computation; untested"),
    ("observation", "Knuth's research problem pf9b ex 89 [M46]: for which Pythagorean triples (u,v,w) are the exercise's square dissections possible? Answer 89: Shisheng Li's exhaustive searches settle all w<100; the smallest unsolved cases are (56,90,106), (60,91,109), (80,84,116)",
     "pf9b ex 89 p.27; ans 89", "interpretation: three explicit, finite search targets for exact cover with connectivity; untested"),
    ("observation", "pf9b ex 95 [40] asks whether the 8x8 square dissects into the 9x9 Sierpinski carpet with at most six rookwise connected pieces; ex 96 [40] asks for dissection algorithms that rule out disconnected pieces early instead of generating all dissections first",
     "pf9b ex 95-96 pp.27-28", "interpretation: ex 96 is the same lazy-constraint pattern as Algorithm 7.2.2.4C's cycle cuts (see the conjecture row)"),
    ("observation", "Attribution requests: pf8a's preface asks who deserves credit for 51 listed exercises (36 ... 372, partial) and whether exercise 79 (credited to unpublished work of Nikolai Beluhov) has appeared in print; pf9b's for 16 (2 ... 65) and whether the 'tagging algorithm' of its answer 39 was published",
     f"pf8a preface pp.iii-iv; pf9b preface p.iv; knuth_lists column of {U8} and {U9}", "interpretation: bounded literature searches"),
    # ---- schema counterexamples ------------------------------------------------------------------
    ("counterexample", "inventory/README.md says each errata file's first entry is a worked example; in fact the first four heads of every file are (one per macro, all page 0.666) and their dates use a locally redefined century (\\hundred{17}, {19})",
     "sources/knuth/errata/*.textxt preambles, e.g. err4f7.textxt lines 107-140", "an ontology-design edit to the README's errata section"),
    ("counterexample", "inventory/README.md dates two-digit years before about 60 as 20xx; Knuth's \\date macro uses 97 as the threshold. No current non-example entry falls between, so no row differs",
     "sources/knuth/errata/err1.textxt lines 61-66", "an ontology-design edit"),
    ("counterexample", "Errata heads whose work code differs from their file: err1f1 46 and 63 ('141.'), err2 53-54 ('3.'), err2 109-111 ('7.'), err4b 186 ('a4b.'), err4f1 5 ('4f0.'), err4f2 74 ('472.'), err4f6 43 and 124 ('46.'); nonstandard dates at err4b 151 ('23.3.16'), err4f6 187-188 ('16.4.04'), err4f7 234 ('226.09.13')",
     f"{INV}/data/errata-heads.tsv anomaly column", "reported as printed; whether a typo or a deliberate cross-reference is for errata-resolution to settle"),
    ("counterexample", "The unit schema has no place for per-exercise rows (rating, recommended, answer page, Knuth's lists); this investigation adds a sidecar <section>.exercises.tsv beside the unit TOML and an optional subsections/toc_locates/exercise_pages field set",
     f"{U8}; {U9}; inventory/units/pf8a/7.2.2.4.toml", "additive; no existing record is invalidated; ontology-design may adopt or reshape it"),
    # ---- obstructions and unknowns --------------------------------------------------------------
    ("obstruction", "Fascicles 0-7 and Volumes 4A/4B are not freely available as text: their section titles, page spans and named items can be located only indirectly (errata keys and bodies, pre-fascicle contents and cross-references, Knuth's programs page, publisher previews); this investigation wrote no v4* unit records",
     "frontier/CAPABILITIES.md (freely available copies only); sources/registry.tsv", "the next lever is errata-body references plus publisher previews, pinned"),
    ("obstruction", "Margin index hints are Knuth's own and 'often flaky' (pf8a and pf9b title-page note); relations resting only on them are recorded as provisional",
     "pf8a and pf9b first page", ""),
    ("unknown", "The 2004 MMIX fascicle draft (fasc1.ps.gz, pinned) is a full free text but not the 2005 printing of v1f1; whether to inventory it as its own work id is an open schema decision",
     "sources/registry.tsv:fasc1.ps.gz", "ontology-design"),
    # ---- conjectured connections (ours, untested) -----------------------------------------------
    ("conjecture", "Lazy constraint generation recurs: 7.2.2.4C adds cycle-cutting clauses only when a solver's answer contains short cycles; pf9b ex 96 asks for the same treatment of connectivity in dissections, and SB(m,3) or knight-tour crossing searches could use it too",
     "pf8a p.40, p.47; pf9b ex 96", "interpretation, untested: a shared CEGAR-style connectivity module could serve 7.2.2.4 and 7.2.2.8"),
    ("conjecture", "Two independent counting routes exist for Hamiltonian paths: transfer-matrix dynamic programming (Algorithm 7.2.2.4E/E+) and ZDD construction (SIMPATH with its Hamiltonian-path change file); agreement between them is a cheap correctness oracle for either",
     "pf8a p.26; programs.html SIMPATH", "interpretation, untested"),
    ("conjecture", "7.2.2.8 reuses the earlier solvers as black boxes: the Enigma message is attacked by exact cover or SAT, the dissections by dancing links and bipartite matching",
     "pf9b margin hints pp.9, 19-20", "provisional: rests on index hints, not yet on reading the paragraphs"),
]


def main():
    out = pathlib.Path(INV) / "findings.tsv"
    lines = ["kind\tstatement\tevidence\tassumptions"]
    for k, s, e, a in ROWS:
        for f in (k, s, e, a):
            assert "\t" not in f and "\n" not in f, s[:40]
        lines.append("\t".join((k, s, e, a)))
    out.write_text("\n".join(lines) + "\n", encoding="utf-8")
    print(len(ROWS), "rows")


if __name__ == "__main__":
    main()
