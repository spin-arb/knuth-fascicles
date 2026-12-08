# Exact cover problem (XC)

> Choose options (sets of items) so that every primary item is covered exactly once and every secondary item at most once; equivalently, choose rows of a 0-1 matrix summing to 1 in every primary column. The central problem of Section 7.2.2.1.

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/concepts/exact-cover-problem/

Concept `exact-cover-problem`, type problem.

# Exact cover problem (XC)

Choose options (sets of items) so that every primary item is covered exactly once and every secondary item at most once; equivalently, choose rows of a 0-1 matrix summing to 1 in every primary column. The central problem of Section 7.2.2.1.

- **Record**: `exact-cover-problem` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/exact-cover-problem.toml))
- **Type**: problem
- **Aliases**: XC, exact covering, set partitioning (as a 0-1 matrix problem), tiling (geometric exact cover)

## Content

Statements in the inventory's own words and notation, each located on a page of its source and carrying its standing and evidence. Formulas and numbers are stated exactly; prose, steps and exercises are summarised, never transcribed.

### What it is

- **definition** ([pf5c](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/works/pf5c/) [§7.2.2.1](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/works/pf5c/7.2.2.1/), p. 2 (draft pagination); observed): Given an M x N 0-1 matrix, find all row subsets whose sum is exactly 1 in every column. In Knuth's terms each row is an option (a set of items) and the goal is disjoint options covering all items.
  Evidence: [fasc5c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/sources/#src-fasc5c-ps-gz) p.2
- **definition** ([pf5c](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/works/pf5c/) [§7.2.2.1](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/works/pf5c/7.2.2.1/), p. 7 (draft pagination); observed): Refined form: N items, N1 primary and N2 = N - N1 secondary; every option contains at least one primary item; a solution contains each primary item exactly once and each secondary item at most once. Purely secondary options are excluded since they would never be chosen.
  Evidence: [fasc5c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/sources/#src-fasc5c-ps-gz) p.7
- **definition** ([pf5c](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/works/pf5c/) [§7.2.2.1](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/works/pf5c/7.2.2.1/), p. 34 (draft pagination); observed): Strict problem: no two options equal and no two items equal; any problem reduces to a strict one whose solutions determine the original's (exercise 179).
  Evidence: [fasc5c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/sources/#src-fasc5c-ps-gz) p.34
- **assumption** ([pf5c](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/works/pf5c/) [§7.2.2.1](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/works/pf5c/7.2.2.1/), p. 2 (draft pagination); observed): Real inputs are very sparse, so problems are stored with one node per 1 in the matrix rather than as a bit array.
  Evidence: [fasc5c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/sources/#src-fasc5c-ps-gz) p.2

### How it works

- **construction** ([pf5c](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/works/pf5c/) [§7.2.2.1](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/works/pf5c/7.2.2.1/), p. 38 (draft pagination); observed): Special cases by option size: every option of size 2 (X2C) is perfect matching in a graph; X3C, X4C likewise; sudoku is X4C. 2D matching (2DM) is X2C with options 'X_j Y_k' between two disjoint item sets (bipartite matching); sudoku is also 4DM (p.39).
  Evidence: [fasc5c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/sources/#src-fasc5c-ps-gz) p.38
- **construction** ([pf5c](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/works/pf5c/) [§7.2.2.1](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/works/pf5c/7.2.2.1/), p. 37 (draft pagination); observed): When the options are all 2^n - 1 nonempty subsets of n items (the 'extreme' problem), the solutions are the set partitions, counted by the Bell numbers.
  Evidence: [fasc5c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/sources/#src-fasc5c-ps-gz) p.37
- **construction** ([pf6a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/works/pf6a/) [§7.2.2.2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/works/pf6a/7.2.2.2/), p. 5 (draft pagination); observed): As SAT: one variable per option and, for each item, the constraint S1 on the options containing it (eq. (12), Langford pairs).
  Evidence: [fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/sources/#src-fasc6a-ps-gz) p.5

### Results

- **theorem** ([pf5c](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/works/pf5c/) [§7.2.2.1](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/works/pf5c/7.2.2.1/), p. 3 (draft pagination); observed): Every tentative choice of an option leaves a residual exact cover problem on fewer items and options (obtained by deleting all options that meet the chosen one), which is why backtracking is natural.
  Evidence: [fasc5c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/sources/#src-fasc5c-ps-gz) p.3
- **formula** ([pf5c](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/works/pf5c/) [§7.2.2.1](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/works/pf5c/7.2.2.1/), p. 19 (draft pagination); observed): If x in {0,1}^M solves sum_i x_i a_ij = 1 for all j, then for any weights alpha_j and b_i = sum_j alpha_j a_ij, sum_i x_i b_i = alpha_1 + ... + alpha_N (the basis of factoring).
  Evidence: [fasc5c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/sources/#src-fasc5c-ps-gz) p.19

### Examples

- **example** ([pf5c](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/works/pf5c/) [§7.2.2.1](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/works/pf5c/7.2.2.1/), p. 2 (draft pagination); observed): Items a..g and options 'c e', 'a d g', 'b c f', 'a d f', 'b g', 'd e g' have the unique solution formed by options 1, 4 and 5.
  Evidence: [fasc5c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/sources/#src-fasc5c-ps-gz) p.2

### History

- **history** ([pf5c](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/works/pf5c/) [§7.2.2.1](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/works/pf5c/7.2.2.1/), p. 59 (draft pagination); observed): First computer programs: J. F. Pierce, Management Science 15 (1968), and R. S. Garfinkel and G. L. Nemhauser, Operations Research 17 (1969), both for minimum-cost covers with bit-vector options and a fixed item order; operations research writes items as rows and options as columns.
  Evidence: [fasc5c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/sources/#src-fasc5c-ps-gz) p.59

## Where it is treated

| How | Section |
|---|---|
| defined | pf5c [§7.2.2.1 Dancing links](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/works/pf5c/7.2.2.1/) |
| defined | v4b [§7.2.2.1 Dancing links](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/works/v4b/7.2.2.1/) |
| defined | pf0a [§7 Introduction to combinatorial searching](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/works/pf0a/7/) |
| occurs | pf9b [§7.2.2.8 A potpourri of puzzles](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/works/pf9b/7.2.2.8/) |
| occurs | pf1b [§7.1.4 Binary decision diagrams](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/works/pf1b/7.1.4/) |
| occurs | pf5b [§7.2.2 Backtrack programming](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/works/pf5b/7.2.2/) |
| occurs | pf6a [§7.2.2.2 Satisfiability](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/works/pf6a/7.2.2.2/) |
| occurs | v4f1 [§7.1.4 Binary decision diagrams](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/works/v4f1/7.1.4/) |
| occurs | v4f6 [§7.2.2.2 Satisfiability](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/works/v4f6/7.2.2.2/) |

## Neighbourhood

| Relation | Concept | Standing | Evidence |
|---|---|---|---|
| → generalises | [Perfect matching problem](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/concepts/perfect-matching-problem/) | (observed) | pf5c:7.2.2.1 p.38 ([fasc5c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/sources/#src-fasc5c-ps-gz)): X2C is perfect matching |
| → generalises | [Maximum bipartite matching](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/concepts/bipartite-matching/) | (observed) | pf5c:7.2.2.1 p.39 ([fasc5c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/sources/#src-fasc5c-ps-gz)): 2D matching (2DM) is the X2C case with options 'X_j Y_k' |
| → specialises | [Exact covering with colors (XCC)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/concepts/xcc-problem/) | (observed) | pf5c:7.2.2.1 p.24 ([fasc5c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/sources/#src-fasc5c-ps-gz)): ordinary exact cover is a special case of XCC |
| → requires | [Primary and secondary items](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/concepts/primary-and-secondary-items/) | (observed) | pf5c:7.2.2.1 p.7 ([fasc5c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/sources/#src-fasc5c-ps-gz)) |
| → reduces-to | [Satisfiability (SAT)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/concepts/satisfiability-problem/) | (provisional) | pf9b p.9 margin index hints: exact cover problem; XC problem; SAT solver |
| ← solved by | [Algorithm 7.2.2.1C (exact covering with colors)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/concepts/algorithm-7-2-2-1c/) | (observed) | pf5c:7.2.2.1 p.24 ([fasc5c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/sources/#src-fasc5c-ps-gz)): XC is a special case of XCC |
| ← solved by | [Algorithm 7.2.2.1N (counting exact covers by bitwise dynamic programming)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/concepts/algorithm-7-2-2-1n/) | (observed) | pf5c:7.2.2.1 exercise 40, pp.63-64 ([fasc5c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/sources/#src-fasc5c-ps-gz)): counts its solutions |
| ← solved by | [Algorithm 7.2.2.1X (exact cover via dancing links)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/concepts/algorithm-7-2-2-1x/) | (observed) | pf5c:7.2.2.1 p.5 ([fasc5c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/sources/#src-fasc5c-ps-gz)); programs.html entry DLX1 ([programs.html](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/sources/#src-programs-html)) |
| ← approached by | [Dancing links](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/concepts/dancing-links/) | (observed) | pf5c:7.2.2.1 pp.2-5 ([fasc5c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/sources/#src-fasc5c-ps-gz)); also programs.html entry DLX1 ([programs.html](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/sources/#src-programs-html)) |
| ← reduced from | [Enigma machine](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/concepts/enigma-machine/) | (provisional) | pf9b p.9 margin index hints: exact cover problem; XC problem; SAT solver |
| ← approached by | [Factoring an exact cover problem](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/concepts/factoring-an-exact-cover-problem/) | (observed) | pf5c:7.2.2.1 pp.19-22 ([fasc5c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/sources/#src-fasc5c-ps-gz)) |
| ← required by | [Langford clauses langford(n) and langford'(n)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/concepts/langford-clauses/) | (observed) | pf6a p.5 ([fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/sources/#src-fasc6a-ps-gz)) |
| ← approached by | [Exploiting local equivalence (bipairs)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/concepts/local-equivalence/) | (observed) | pf5c:7.2.2.1 pp.42-44 ([fasc5c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/sources/#src-fasc5c-ps-gz)) |
| ← generalised by | [Minimum-cost exact cover (and min-cost XCC)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/concepts/min-cost-exact-cover/) | (observed) | pf5c:7.2.2.1 p.47 ([fasc5c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/sources/#src-fasc5c-ps-gz)): costs added to options |
| ← approached by | [MRV heuristic (minimum remaining values)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/concepts/mrv-heuristic/) | (observed) | pf5c:7.2.2.1 p.5 step X3 ([fasc5c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/sources/#src-fasc5c-ps-gz)) |
| ← approached by | [Preprocessing exact cover options (blocking and forcing)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/concepts/option-preprocessing/) | (observed) | pf5c:7.2.2.1 pp.44-47 ([fasc5c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/sources/#src-fasc5c-ps-gz)) |
| ← reduced from | [Orthogonal latin squares](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/concepts/orthogonal-latin-squares/) | (observed) | pf0a:7 p.7: combining transversals is an exact cover problem ([fasc0a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/sources/#src-fasc0a-ps-gz)) |
| ← exemplified by | [Pentominoes](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/concepts/pentomino/) | (observed) | pf5c:7.2.2.1 pp.16-18 ([fasc5c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/sources/#src-fasc5c-ps-gz)) |
| ← exemplified by | [Polycubes (and the Soma cube)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/concepts/polycube/) | (observed) | pf5c:7.2.2.1 pp.18-22 ([fasc5c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/sources/#src-fasc5c-ps-gz)) |
| ← exemplified by | [Polyominoes (and their packing as exact cover)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/concepts/polyomino/) | (observed) | pf5c:7.2.2.1 pp.15-18 ([fasc5c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/sources/#src-fasc5c-ps-gz)) |
| ← approached by | [Primary and secondary items](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/concepts/primary-and-secondary-items/) | (observed) | pf5c:7.2.2.1 p.7 ([fasc5c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/sources/#src-fasc5c-ps-gz)) |
| ← reduced from | [Satisfiability (SAT)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/concepts/satisfiability-problem/) | (provisional) | judgement: listed as an application of SAT encodings (pf6a p.5, 'Exact covering'); direction recorded as exact cover encoded in SAT |
| ← approached by | [Sparse-set data structures](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/concepts/sparse-set/) | (observed) | programs.html entry SSXCC0 ([programs.html](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/sources/#src-programs-html)) |
| ← exemplified by | [Sudoku (as exact cover)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/concepts/sudoku/) | (observed) | pf5c:7.2.2.1 pp.10-13 ([fasc5c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/sources/#src-fasc5c-ps-gz)) |
| ← reduced from | [The tot-tibi problem (Proteus verse enumeration)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/concepts/tot-tibi-problem/) | (observed) | pf4b:7.2.1.7 p.17: readily solved as a special case of exact cover ([fasc4b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/sources/#src-fasc4b-ps-gz)) |
| ← generalised by | [Exact covering with colors (XCC)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/concepts/xcc-problem/) | (observed) | pf5c:7.2.2.1 p.24 ([fasc5c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/sources/#src-fasc5c-ps-gz)) |
| ← approached by | [Zero-suppressed decision diagram (ZDD)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/concepts/zero-suppressed-decision-diagram/) | (observed) | pf1b p.49 ([fasc1b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/sources/#src-fasc1b-ps-gz)) |

Outgoing relations (→) are recorded in this concept's record; incoming ones (←) in the other concept's. Dashed lines in the diagram are provisional.

## Errata

Knuth's corrections that the inventory's structured errata rows attach to this concept, summarised in the inventory's own words; the corrections themselves are in his errata files.

| Erratum | Work | Where | Nature | Summary | Standing |
|---|---|---|---|---|---|
| [`all4a-pre.ps.gz:230`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/errata/#all4a-pre-ps-gz-230) | [v4a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/works/v4a/) | p. 515, line -4 of answer 8 | wording | In answer 8, nonprimary columns becomes nonprimary items (the newer exact cover terminology). | (observed) |
| [`all4a-pre.ps.gz:231`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/errata/#all4a-pre-ps-gz-231) | [v4a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/works/v4a/) | p. 515, line -3 of answer 8 | cross-ref | In answer 8, a reference to exercise 7.2.2.1-00 (in the 10th printing, -26) becomes 7.2.2.1-27. | (observed) |
| [`all4a-pre.ps.gz:234`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/errata/#all4a-pre-ps-gz-234) | [v4a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/works/v4a/) | p. 517, replacement for answer 17 | answer | Answer 17 is replaced by explicit hypergraph constructions: (a) 3n vertices and n^2 triples from a latin square, (b) 4n^2 vertices and n^3-n^2+n quadruples for a pair of squares. | (observed) |
| [`all4a-pre.ps.gz:462`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/errata/#all4a-pre-ps-gz-462) | [v4a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/works/v4a/) | p. 830, lines 9 and 10 after the title | wording | In Appendix D, the description of a Boolean function of index variables (i,j) is corrected so that 0 represents FALSE and 1 TRUE. | (observed) |
| [`err4a.textxt:50`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/errata/#err4a-textxt-50) | [v4a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/works/v4a/) | p. 516, last line of answer 9 | wording | Last line of answer 9: "132 rows" becomes "132 options". | (observed) |
| [`err4b.textxt:117`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/errata/#err4b-textxt-117) | [v4b](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/works/v4b/) | p. 422, replacement for answer 33 | answer | Replaces answer 33 with N. Posting's solution: append an all-ones row, so that one solution uses only that row and all others solve the original matrix. | (observed) |
| [`err4b.textxt:187`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/errata/#err4b-textxt-187) | [v4b](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/works/v4b/) | p. 532, replacement for the first paragraph of answer 399 | answer | Replaces the first paragraph of answer 399 with P. Weigel's exact-cover formulation of cage puzzles: row, column and cage items, cells of clueless cages, and one option per feasible labelling of a cage, with examples from puzzle 398(a). | (observed) |
| [`err4f5.textxt:163`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/errata/#err4f5-textxt-163) | [v4f5](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/works/v4f5/) | p. 293, lines 1 and 2 | wording | Lines 1-2 of page 293: 'exact problem' becomes 'exact cover problem'. | (observed) |
| [`err4f5.textxt:40`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/errata/#err4f5-textxt-40) | [v4f5](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/works/v4f5/) | p. 64, line 2 before {\eq(5)} | wording | Line 2 before (5): the task is to find all subsets rather than a subset (of options forming an exact cover). | (observed) |
| [`err4f5.textxt:41`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/errata/#err4f5-textxt-41) | [v4f5](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/works/v4f5/) | p. 65, replacement for the third bullet point in {\eq(9)} | algorithm | Replaces the third bullet of the recursive exact-cover procedure (9): for each deleted option containing i, cover its other items and recursively extend solutions. | (observed) |
| [`err4f6.textxt:107`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/errata/#err4f6-textxt-107) | [v4f6](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/works/v4f6/) | p. 186, in answer 12 | notation | In answer 12, exact-cover 'columns' become 'items' (three places). | (observed) |
| [`err4f6.textxt:108`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/errata/#err4f6-textxt-108) | [v4f6](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/works/v4f6/) | p. 186, in answer 13 | notation | In answer 13, exact-cover 'rows' become 'options' (two places). | (observed) |
| [`err4f6.textxt:140`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/errata/#err4f6-textxt-140) | [v4f6](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/works/v4f6/) | p. 225, in answer 212 | notation | In answer 212, 'of the rows' becomes 'with options' and the pointer to the sudoku discussion in Section 7.2.2.1 is dropped. | (observed) |
| [`err4f6.textxt:209`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/errata/#err4f6-textxt-209) | [v4f6](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/works/v4f6/) | p. 290, or 291 {(in third paragraph of answer 525)} | notation | In answer 525, the exact cover problem is described in items and options (3n items, 5n options, five options per item, three items per option) instead of rows and columns. | (observed) |
| [`err4f6.textxt:210`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/errata/#err4f6-textxt-210) | [v4f6](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/works/v4f6/) | p. 291, last lines of answer 525 | history | Replaces the closing remark of answer 525: the instance that defeated all SAT solvers in the 2014 competition is a 3D-matching problem that dancing links (Algorithm 7.2.2.1X) solves almost instantly. | (observed) |
| [`err4f6.textxt:12`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/errata/#err4f6-textxt-12) | [v4f6](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/works/v4f6/) | p. vii, lines 3 and 11 | exercise | The Section 7.2.2.1 exercise printed in the preface for future inclusion in Fascicle 5 (Langford pairs as exact cover) gets its final number 15 in place of the placeholder 00, in two places. | (observed) |
| [`err4f6.textxt:13`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/errata/#err4f6-textxt-13) | [v4f6](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/works/v4f6/) | p. vii, lines 4, 10, 11, 12 | notation | In the same preface exercise, exact-cover 'rows' become 'options' (four places) and 'columns' become 'items' (one), the dancing-links terminology adopted for Fascicle 5. | (observed) |
| [`err4f6.textxt:18`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/errata/#err4f6-textxt-18) | [v4f6](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/works/v4f6/) | p. 5, bottom and page 6 top | notation | In the exact-covering example at the bottom of page 5 and top of page 6, 'row(s)' become 'option(s)' and 'column(s)' become 'item(s)' (twelve changes), matching Fascicle 5's terminology. | (observed) |

## Research

Investigations whose working records this concept's record cites as evidence: their findings, checks and executable tools. They are independent research, kept apart from Knuth's text and from the canonical records.

| Investigation | Record | Findings | Tools |
|---|---|---|---|
| [printed-facets-second-reader: second reading of the facets on printed-work concepts](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/research/crosswalk/printed-facets-second-reader/) | `research/crosswalk/printed-facets-second-reader/` | 3 observation, 1 counterexample, 1 obstruction | 2 |
| [concepts-dancing-links](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/research/inventory/concepts-dancing-links/) | `research/inventory/concepts-dancing-links/` | 4 observation, 1 operation, 1 obstruction, 1 conjecture, 1 unknown | – |
| [pf6a-sat-applications](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/research/inventory/pf6a-sat-applications/) | `research/inventory/pf6a-sat-applications/` | 5  | 3 |
| [unit-concept-backfill: units' defines/uses and concepts' defined_in/occurs_in, made mutual](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/research/inventory/unit-concept-backfill/) | `research/inventory/unit-concept-backfill/` | – | 1 |

## Classifications

| Scheme | Code | Match | Standing | Evidence |
|---|---|---|---|---|
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/classifications/msc2020/) | [`05B40`](https://zbmath.org/classification/?q=cc%3A05B40) Combinatorial aspects of packing and covering | broader external class | (observed) | code and label 'Combinatorial aspects of packing and covering' verified in MSC_2020.csv (sha256 f7c88935...d3c78c, msc2020.org, retrieved 2026-12-04); placement is a classification judgement; second reading 2026-12-08: code re-read in the authority (MSC_2020.csv sha256 f7c889354c20…, fetched afresh, digest checked); match judged agree ([`research/crosswalk/printed-facets-second-reader/data/judgements.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/printed-facets-second-reader/data/judgements.tsv)) |
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/classifications/msc2020/) | [`68R05`](https://zbmath.org/classification/?q=cc%3A68R05) Combinatorics in computer science | related | (observed) | code and label 'Combinatorics in computer science' verified in MSC_2020.csv (sha256 f7c88935...d3c78c, msc2020.org, retrieved 2026-12-04); placement is a classification judgement; second reading 2026-12-08: code re-read in the authority (MSC_2020.csv sha256 f7c889354c20…, fetched afresh, digest checked); match judged agree ([`research/crosswalk/printed-facets-second-reader/data/judgements.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/printed-facets-second-reader/data/judgements.tsv)) |
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/classifications/msc2020/) | [`90C09`](https://zbmath.org/classification/?q=cc%3A90C09) Boolean programming | related | (observed) | code and label 'Boolean programming' verified in MSC_2020.csv (sha256 f7c88935...d3c78c, msc2020.org, retrieved 2026-12-04); placement is a classification judgement; the 0-1 equation view of p.19; second reading 2026-12-08: code re-read in the authority (MSC_2020.csv sha256 f7c889354c20…, fetched afresh, digest checked); match judged agree ([`research/crosswalk/printed-facets-second-reader/data/judgements.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/printed-facets-second-reader/data/judgements.tsv)) |
| [Wikidata](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/classifications/wikidata/) | [`Q388260`](https://www.wikidata.org/wiki/Q388260) | close match | (observed) | Wikidata Q388260 rev 1941414171 ([`research/inventory/concepts-dancing-links/data/wikidata-sparql-2026-12-04.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/concepts-dancing-links/data/wikidata-sparql-2026-12-04.json) (query.wikidata.org, 2026-12-04)): label 'exact cover', description 'disjoint family of sets, drawn from a larger collection, with the same union...'; the item describes the covering family rather than the search problem |
| [Wikipedia](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/classifications/wikipedia/) | [`en:Exact_cover`](https://en.wikipedia.org/wiki/Exact_cover) | exact match | (observed) | enwiki sitelink 'Exact cover' of Wikidata Q388260 ([`research/inventory/concepts-dancing-links/data/wikidata-sparql-2026-12-04.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/concepts-dancing-links/data/wikidata-sparql-2026-12-04.json) (query.wikidata.org, 2026-12-04)) |
