# Section 7.1.4 (Binary decision diagrams), located and condensed from pre-fascicle 1b

Investigation `fascicle-inventory--pf1b-bdd` (4 December 2026), also entering
`classification-crosswalk`. Source: Knuth's free pre-fascicle 1b, "A draft of Section 7.1.4",
zeroth printing (revision 6), 22 December 2008 (`sources/registry.tsv:fasc1b.ps.gz`).

| product | content |
|---|---|
| `inventory/units/pf1b/7.1.4.toml` | pp.0-56 main text, 23 run-in subsections; Algorithms C, B, R, S, U, J in the text and I, A, K, N, H, E, T in answers; Theorems M, U, B, K, J+, J-, W, X, A, Y, S, Corollaries Y, S; Figs. 21-29; Tables 1-2; equations (1)-(137); cross-references |
| `inventory/units/pf1b/7.1.4.exercises.tsv` | all 264 exercises: page, rating, recommended mark (89), answer page (179 has none printed), research-level flags (9), Knuth's open-question markers (5) |
| `inventory/concepts/` (43 new, 2 extended) | operative concept records: summary plus 198 located `content` statements (definitions, contracts, methods, invariants, formulas, theorems, proof ideas, assumptions, costs, data, constructions, examples, limitations, history), 78 typed evidenced relations, 135 provisional facets checked against pinned authority data |

Concept families: the BDD as canonical object (beads and their count, sequential instruction form,
profile and quasi-profile, QDDs, worst case U_n and the average case); bottom-up computation
(Algorithm C counting and uniform sampling, Algorithm B Boolean programming, the reliability
polynomial via Boole's law of development, and the distributive-algebra 'sweeping generalization'
that contains them); construction (Algorithm R reduction in O(N + n), melding, Algorithm S
breadth-first synthesis, the top-down AND recursion with unique table, memo cache and Algorithm U,
reference-counted BDD bases, ternary MUX/ANDAND, quantifiers, Boolean difference, Rudell's
EXISTS, functional composition); size theory (Theorem M for module networks, symmetric and
threshold functions, multiplexers, hidden weighted bit with Bryant's Theorem B and the plastic
constant, permutation matrices (Theorem K), read-once functions (Theorem W), multiplication
(Woelfel's Theorem X, Amano-Maruoka Theorems A and Y)); ordering (master profile charts, level
swaps, jump-up/jump-down Theorems J+ and J-, Rudell's sifting Algorithm J); ZDDs (zeads, family
algebra, exact cover, dictionaries, simple paths and cycles, prime implicants and sweet
functions, Theorem and Corollary S).

Pages are the 2008 draft's own; Volume 4A (2011) and Fascicle 1 (2009) paginate differently, so
`incorporated_into = "v4a:7.1.4"` is provisional. Accuracy: 51 values the draft reports are
recomputed independently from their definitions (`tools/verify_numbers.py`, output in `data/`),
296 numeric locators re-read (`tools/accuracy_check.py`), and every formula with complements or
special operators read on a page image. Method, failures and repairs: [`LOG.md`](LOG.md).
Statements and next steps: [`findings.tsv`](findings.tsv).

Rebuild: fetch `fasc1b.ps.gz` into `sources/cache/`, check its digest, gunzip,
`../pf1a-bitwise/tools/repair_glyphs.py`, `gs -sDEVICE=pdfwrite`, `pdftotext -raw` and `-layout`;
run `../initial-research-surface/tools/prefascicle.py`, repair folios (printed = PDF - 8; PDF 65 is
the first exercise page) and run `../prefascicles-5-7/tools/ex_heads.py`; then
`tools/build_unit.py STRUCT HEADS inventory/units/pf1b < concept-id-list`; fetch the MSC2020 CSV and
CCS SKOS named in LOG.md and run `tools/write_concepts.py MSC CCS .` (reads `concept_data.py` and
`data/`); `tools/verify_numbers.py` and `tools/accuracy_check.py LAYOUT.txt .` re-check.
