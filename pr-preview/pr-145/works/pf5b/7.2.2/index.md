# §7.2.2 Backtrack programming · pf5b

> Section 7.2.2, Backtrack programming, in Pre-fascicle 5b (pf5b) of The Art of Computer Programming: 8 algorithms, 2 theorems, 3 figures, 3 tables, 79 exercises, with sources and standing.

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-145/works/pf5b/7.2.2/

Citation: Donald E. Knuth, The Art of Computer Programming, Pre-fascicle 5b (draft), §7.2.2, pp. 1-27. Inventory record pf5b:7.2.2: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-145/works/pf5b/7.2.2/

- **Record**: `pf5b:7.2.2` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/units/pf5b/7.2.2.toml))
- **Pages**: pp. 1–27 (draft pagination)
- **Exercises**: pp. 27–35 (draft pagination)
- **Answers**: pp. 36–53 (draft pagination)
- **Edition**: pf5b alpha-test pre-fascicle dated September 11, 2019 (title page)
- **Parent**: `pf5b:7.2` (no unit record yet); same section number recorded in [pf2a §7.2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-145/works/pf2a/7.2/), [v4a §7.2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-145/works/v4a/7.2/), [v4f2 §7.2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-145/works/v4f2/7.2/)
- **Incorporated into**: v4f5 [§7.2.2 Backtrack programming](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-145/works/v4f5/7.2.2/) — provisional; basis: preface p.iii: 'this portion of fascicle 5 previews the opening pages of Section 7.2.2', entitled 'Backtrack programming'.
- **Standing**: (observed)
- **Evidence**: [fasc5b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-145/sources/#src-fasc5b-ps-gz); rendering and extraction method: [`research/inventory/prefascicles-5-7/LOG.md`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/prefascicles-5-7/LOG.md)

Located from the freely available alpha-test pre-fascicle on Knuth's site; every page is this draft's own pagination, not the published fascicle's. Preface lists (pp.iii-v) end with '. . .' and are partial by Knuth's own statement. Algorithms stated inside exercises or answers carry region and are located by their step lists; titles are recorded only where Knuth prints one.

Same section number in other works: v4b [§7.2.2 Backtrack programming](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-145/works/v4b/7.2.2/), v4f5 [§7.2.2 Backtrack programming](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-145/works/v4f5/7.2.2/). A shared number is a navigation aid, not an established correspondence of pages or items.

## Subsections

| Page | Heading | Evidence |
|---|---|---|
| 4 | Data structures  | [fasc5b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-145/sources/#src-fasc5b-ps-gz) run-in heading p.4 |
| 5 | Walker’s method  | [fasc5b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-145/sources/#src-fasc5b-ps-gz) run-in heading p.5 |
| 6 | Permutations and Langford pairs  | [fasc5b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-145/sources/#src-fasc5b-ps-gz) run-in heading p.6 |
| 8 | Word rectangles  | [fasc5b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-145/sources/#src-fasc5b-ps-gz) run-in heading p.8 |
| 9 | Commafree codes  | [fasc5b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-145/sources/#src-fasc5b-ps-gz) run-in heading p.9 |
| 10 | Dynamic ordering of choices  | [fasc5b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-145/sources/#src-fasc5b-ps-gz) run-in heading p.10 |
| 11 | Sequential allocation redux  | [fasc5b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-145/sources/#src-fasc5b-ps-gz) run-in heading p.11 |
| 13 | Lists for the commafree problem  | [fasc5b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-145/sources/#src-fasc5b-ps-gz) run-in heading p.13 |
| 15 | A general mechanism for doing and undoing  | [fasc5b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-145/sources/#src-fasc5b-ps-gz) run-in heading p.15 |
| 16 | Backtracking through commafree codes  | [fasc5b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-145/sources/#src-fasc5b-ps-gz) run-in heading p.16 |
| 18 | Running time estimates  | [fasc5b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-145/sources/#src-fasc5b-ps-gz) run-in heading p.18 |
| 21 | ‡ Estimating the number of solutions  | [fasc5b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-145/sources/#src-fasc5b-ps-gz) run-in heading p.21 |
| 24 | Factoring the problem  | [fasc5b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-145/sources/#src-fasc5b-ps-gz) run-in heading p.24 |
| 25 | Historical notes  | [fasc5b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-145/sources/#src-fasc5b-ps-gz) run-in heading p.25 |
| 27 | Exercises  | [fasc5b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-145/sources/#src-fasc5b-ps-gz) exercises begin p.27 |

‡ marks a heading Knuth stars (material that can be skipped on a first reading).

## Algorithms

| Item | Label | Page | Steps | Standing | Evidence |
|---|---|---|---|---|---|
| [Algorithm B](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-145/works/pf5b/7.2.2/#alg-B) | Basic backtrack | 2 | B1–B5 (5 steps) | (observed) | [fasc5b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-145/sources/#src-fasc5b-ps-gz) p.2 |
| [Algorithm B*](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-145/works/pf5b/7.2.2/#alg-B-star) | – (untitled (stated within an exercise or answer)) | 4 | B1*, B2*, B3*, B4*, B5* | (observed) | [fasc5b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-145/sources/#src-fasc5b-ps-gz) p.4 |
| [Algorithm W](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-145/works/pf5b/7.2.2/#alg-W) | Walker’s backtrack | 5 | W1–W4 (4 steps) | (observed) | [fasc5b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-145/sources/#src-fasc5b-ps-gz) p.5 |
| [Algorithm L](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-145/works/pf5b/7.2.2/#alg-L) | Langford pairs | 7 | L1–L5 (5 steps) | (observed) | [fasc5b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-145/sources/#src-fasc5b-ps-gz) p.7 |
| [Algorithm C](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-145/works/pf5b/7.2.2/#alg-C) | Four-letter commafree codes | 17–18 | C1–C6 (6 steps) | (observed) | [fasc5b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-145/sources/#src-fasc5b-ps-gz) p.17-18 |
| [Algorithm E](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-145/works/pf5b/7.2.2/#alg-E) | Estimated cost of backtrack | 21 | E1–E5 (5 steps) | (observed) | [fasc5b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-145/sources/#src-fasc5b-ps-gz) p.21 |
| [Algorithm O](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-145/works/pf5b/7.2.2/#alg-O) | – (in the answers; untitled (stated within an exercise or answer)) | 41 | O1–O5 (5 steps) | (observed) | [fasc5b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-145/sources/#src-fasc5b-ps-gz) p.41 |
| [Algorithm R](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-145/works/pf5b/7.2.2/#alg-R) | – (in the answers; untitled (stated within an exercise or answer)) | 52 | R1–R6 (6 steps) | (observed) | [fasc5b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-145/sources/#src-fasc5b-ps-gz) p.52 |

## Theorems, lemmas and corollaries

| Item | Label | Page | Standing | Evidence |
|---|---|---|---|---|
| [Theorem E](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-145/works/pf5b/7.2.2/#thm-E) | – | 20 | (observed) | [fasc5b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-145/sources/#src-fasc5b-ps-gz) p.20 |
| [Corollary E](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-145/works/pf5b/7.2.2/#cor-E) | – | 20 | (observed) | [fasc5b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-145/sources/#src-fasc5b-ps-gz) p.20 |

## Figures

| Item | Label | Page | Standing | Evidence |
|---|---|---|---|---|
| [Fig. 68](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-145/works/pf5b/7.2.2/#fig-68) | – (in the front) | 4 | – | – |
| [Fig. 69](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-145/works/pf5b/7.2.2/#fig-69) | – (in the front) | 19 | – | – |
| [Fig. 70](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-145/works/pf5b/7.2.2/#fig-70) | – (in the front) | 23 | – | – |

## Tables

| Item | Label | Page | Standing | Evidence |
|---|---|---|---|---|
| [Table 1](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-145/works/pf5b/7.2.2/#table-1) | – | 14 | – | – |
| [Table 2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-145/works/pf5b/7.2.2/#table-2) | – | 15 | – | – |
| [Table 666](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-145/works/pf5b/7.2.2/#table-666) | – | 33 | – | – |

## Exercises

- **Count**: 79
- **Ranges**: 1-79
- **Recommended (Knuth's ▸ marks)**: 24
- **Numbering gaps**: 0
- **Research-level (rated 40+)**: [15](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-145/works/pf5b/7.2.2/exercises/#ex-15) [HM47], [48](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-145/works/pf5b/7.2.2/exercises/#ex-48) [M42], [69](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-145/works/pf5b/7.2.2/exercises/#ex-69) [40], [70](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-145/works/pf5b/7.2.2/exercises/#ex-70) [HM40]

Every exercise is listed with its page, rating and answer page on [the exercises page](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-145/works/pf5b/7.2.2/exercises/).

## Concepts

- **Defines**: [Algorithm 7.2.2B (Basic backtrack)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-145/concepts/algorithm-7-2-2b/), [Algorithm 7.2.2C (Four-letter commafree codes)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-145/concepts/algorithm-7-2-2c/), [Algorithm 7.2.2E (Estimated cost of backtrack)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-145/concepts/algorithm-7-2-2e/), [Algorithm 7.2.2L (Langford pairs)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-145/concepts/algorithm-7-2-2l/), [Algorithm 7.2.2W (Walker's backtrack)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-145/concepts/algorithm-7-2-2w/), [Theorem 7.2.2E and Corollary 7.2.2E (unbiased Monte Carlo cost of a backtrack tree)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-145/concepts/theorem-7-2-2e/), [Backtrack programming](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-145/concepts/backtracking/), [Backtrack tree (search tree) and its profile](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-145/concepts/backtrack-tree/), [Monte Carlo estimation of backtrack cost](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-145/concepts/backtrack-cost-estimation/), [Dynamic ordering of choices (minimum remaining values)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-145/concepts/dynamic-variable-ordering/), [Reversible memory: UNDO stack with stamping](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-145/concepts/reversible-memory-stack/), [n queens problem](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-145/concepts/n-queens-problem/), [Word rectangles](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-145/concepts/word-rectangle/), [Commafree codes](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-145/concepts/commafree-code/)
- **Uses**: [Langford pairs](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-145/concepts/langford-pairs/), [Combination ((s,t)-combination)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-145/concepts/combination/), [Partition of an integer](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-145/concepts/integer-partition/), [Restricted growth string](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-145/concepts/restricted-growth-string/), [Binomial tree T_n](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-145/concepts/binomial-tree/), [Depth-first search](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-145/concepts/depth-first-search/), [Bitwise Boolean operations on integers](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-145/concepts/bitwise-boolean-operations/), [Satisfiability (SAT)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-145/concepts/satisfiability-problem/), [Algorithm 7.2.2.2C (Satisfiability by CDCL)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-145/concepts/algorithm-7-2-2-2c/), [Zero-suppressed decision diagram (ZDD)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-145/concepts/zero-suppressed-decision-diagram/), [Exact cover problem (XC)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-145/concepts/exact-cover-problem/), [Polyominoes (and their packing as exact cover)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-145/concepts/polyomino/)

Basis of the list: every concept record whose defined_in names this unit or one of its items

## Knuth's cross-references

| Reference as printed | Inventoried candidates (by edition) |
|---|---|
| algorithm 7.2.1.1F | pf2a [Algorithm F](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-145/works/pf2a/7.2.1.1/#alg-F) in §7.2.1.1, v4a [Algorithm F](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-145/works/v4a/7.2.1.1/#alg-F) in §7.2.1.1, v4f2 [Algorithm F](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-145/works/v4f2/7.2.1.1/#alg-F) in §7.2.1.1 |
| algorithm 7.2.1.2X | pf2b [Algorithm X](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-145/works/pf2b/7.2.1.2/#alg-X) in §7.2.1.2, v4a [Algorithm X](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-145/works/v4a/7.2.1.2/#alg-X) in §7.2.1.2, v4f2 [Algorithm X](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-145/works/v4f2/7.2.1.2/#alg-X) in §7.2.1.2 |
| exercise 1.2.10-22 | not inventoried |
| exercise 1.2.6-67 | not inventoried |
| exercise 7.1.4-209 | pf1b [Exercise 209](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-145/works/pf1b/7.1.4/exercises/#ex-209) in §7.1.4, v4a [Exercise 209](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-145/works/v4a/7.1.4/exercises/#ex-209) in §7.1.4, v4f1 [Exercise 209](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-145/works/v4f1/7.1.4/exercises/#ex-209) in §7.1.4 |
| exercise 7.1.4-225 | pf1b [Exercise 225](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-145/works/pf1b/7.1.4/exercises/#ex-225) in §7.1.4, v4a [Exercise 225](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-145/works/v4a/7.1.4/exercises/#ex-225) in §7.1.4, v4f1 [Exercise 225](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-145/works/v4f1/7.1.4/exercises/#ex-225) in §7.1.4 |
| exercise 7.2.1.4-68 | pf3b [Exercise 68](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-145/works/pf3b/7.2.1.4/exercises/#ex-68) in §7.2.1.4, v4a [Exercise 68](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-145/works/v4a/7.2.1.4/exercises/#ex-68) in §7.2.1.4, v4f3 [Exercise 68](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-145/works/v4f3/7.2.1.4/exercises/#ex-68) in §7.2.1.4 |
| section 1.2 | v1 [§1.2 Mathematical Preliminaries](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-145/works/v1/1.2/) |
| section 2.2.2 | v1 [§2.2.2 Sequential Allocation](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-145/works/v1/2.2.2/) |
| section 2.2.6 | v1 [§2.2.6 Arrays and Orthogonal Lists](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-145/works/v1/2.2.6/) |
| section 2.3 | v1 [§2.3 Trees](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-145/works/v1/2.3/) |
| section 3.4.1 | v2 [§3.4.1 Numerical Distributions](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-145/works/v2/3.4.1/) |
| section 6.3 | v3 [§6.3 Digital Searching](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-145/works/v3/6.3/) |
| section 7.1.4 | pf1b [§7.1.4 Binary decision diagrams](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-145/works/pf1b/7.1.4/), v4a [§7.1.4 Binary decision diagrams](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-145/works/v4a/7.1.4/), v4f1 [§7.1.4 Binary decision diagrams](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-145/works/v4f1/7.1.4/) |
| section 7.2.1 | pf2a [§7.2.1 Generating basic combinatorial patterns](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-145/works/pf2a/7.2.1/), v4a [§7.2.1 Generating basic combinatorial patterns](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-145/works/v4a/7.2.1/), v4f2 [§7.2.1 Generating basic combinatorial patterns](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-145/works/v4f2/7.2.1/) |
| section 7.2.1.1 | pf2a [§7.2.1.1 Generating all n-tuples](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-145/works/pf2a/7.2.1.1/), v4a [§7.2.1.1 Generating all n-tuples](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-145/works/v4a/7.2.1.1/), v4f2 [§7.2.1.1 Generating all n-tuples](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-145/works/v4f2/7.2.1.1/) |
| section 7.2.2.1 | pf5c [§7.2.2.1 Dancing links](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-145/works/pf5c/7.2.2.1/), v4b [§7.2.2.1 Dancing links](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-145/works/v4b/7.2.2.1/), v4f5 [§7.2.2.1 Dancing links](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-145/works/v4f5/7.2.2.1/) |
| section 7.2.2.9 | pf9c [§7.2.2.9 Estimating backtrack costs](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-145/works/pf9c/7.2.2.9/) |
| section 7.2.3 | not inventoried |
| theorem 7.2.1.3L | pf3a [Theorem L](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-145/works/pf3a/7.2.1.3/#thm-L) in §7.2.1.3, v4a [Theorem L](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-145/works/v4a/7.2.1.3/#thm-L) in §7.2.1.3, v4f3 [Theorem L](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-145/works/v4f3/7.2.1.3/#thm-L) in §7.2.1.3 |

Knuth cites by section number, not by edition; every inventoried edition carrying the number is offered.

## Cited from

| Section | Reference as printed |
|---|---|
| pf4b [§7.2.1.7 History and further references](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-145/works/pf4b/7.2.1.7/) | section 7.2.2 |
| pf5c [§7.2.2.1 Dancing links](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-145/works/pf5c/7.2.2.1/) | algorithm 7.2.2B |
| pf5c [§7.2.2.1 Dancing links](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-145/works/pf5c/7.2.2.1/) | algorithm 7.2.2E |
| pf5c [§7.2.2.1 Dancing links](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-145/works/pf5c/7.2.2.1/) | algorithm 7.2.2L |
| pf5c [§7.2.2.1 Dancing links](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-145/works/pf5c/7.2.2.1/) | algorithm 7.2.2W |
| pf5c [§7.2.2.1 Dancing links](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-145/works/pf5c/7.2.2.1/) | exercise 7.2.2-11 |
| pf5c [§7.2.2.1 Dancing links](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-145/works/pf5c/7.2.2.1/) | exercise 7.2.2-16 |
| pf5c [§7.2.2.1 Dancing links](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-145/works/pf5c/7.2.2.1/) | exercise 7.2.2-21 |
| pf5c [§7.2.2.1 Dancing links](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-145/works/pf5c/7.2.2.1/) | exercise 7.2.2-28 |
| pf5c [§7.2.2.1 Dancing links](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-145/works/pf5c/7.2.2.1/) | exercise 7.2.2-6 |
| pf5c [§7.2.2.1 Dancing links](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-145/works/pf5c/7.2.2.1/) | exercise 7.2.2-68 |
| pf5c [§7.2.2.1 Dancing links](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-145/works/pf5c/7.2.2.1/) | exercise 7.2.2-75 |
| pf5c [§7.2.2.1 Dancing links](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-145/works/pf5c/7.2.2.1/) | exercise 7.2.2-76 |
| pf5c [§7.2.2.1 Dancing links](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-145/works/pf5c/7.2.2.1/) | exercise 7.2.2-78 |
| pf5c [§7.2.2.1 Dancing links](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-145/works/pf5c/7.2.2.1/) | section 7.2.2 |
| pf5c [§7.2.2.1 Dancing links](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-145/works/pf5c/7.2.2.1/) | theorem 7.2.2E |
| pf6a [§7.2.2.2 Satisfiability](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-145/works/pf6a/7.2.2.2/) | section 7.2.2 |
| v4f6 [§7.2.2.2 Satisfiability](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-145/works/v4f6/7.2.2.2/) | section 7.2.2 |
| pf7a [§7.2.2.3 Constraint satisfaction](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-145/works/pf7a/7.2.2.3/) | algorithm 7.2.2B |
| pf7a [§7.2.2.3 Constraint satisfaction](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-145/works/pf7a/7.2.2.3/) | algorithm 7.2.2E |
| pf7a [§7.2.2.3 Constraint satisfaction](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-145/works/pf7a/7.2.2.3/) | algorithm 7.2.2W |
| pf7a [§7.2.2.3 Constraint satisfaction](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-145/works/pf7a/7.2.2.3/) | section 7.2.2 |
| v4f7 [§7.2.2.3 Constraint satisfaction](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-145/works/v4f7/7.2.2.3/) | algorithm 7.2.2B |
| v4f7 [§7.2.2.3 Constraint satisfaction](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-145/works/v4f7/7.2.2.3/) | algorithm 7.2.2E |
| v4f7 [§7.2.2.3 Constraint satisfaction](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-145/works/v4f7/7.2.2.3/) | algorithm 7.2.2W |
| v4f7 [§7.2.2.3 Constraint satisfaction](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-145/works/v4f7/7.2.2.3/) | section 7.2.2 |
| pf8a [§7.2.2.4 Hamiltonian paths and cycles](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-145/works/pf8a/7.2.2.4/) | algorithm 7.2.2B |
| pf9b [§7.2.2.8 A potpourri of puzzles](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-145/works/pf9b/7.2.2.8/) | algorithm 7.2.2B |
| pf9c [§7.2.2.9 Estimating backtrack costs](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-145/works/pf9c/7.2.2.9/) | algorithm 7.2.2E |
| pf9c [§7.2.2.9 Estimating backtrack costs](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-145/works/pf9c/7.2.2.9/) | section 7.2.2 |

[pf5b contents](@works/pf5b/#contents)
