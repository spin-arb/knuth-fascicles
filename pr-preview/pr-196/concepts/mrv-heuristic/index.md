# MRV heuristic (minimum remaining values)

> MRV (minimum remaining values): branch on the active primary item with the fewest remaining options; Knuth's default choice rule in Algorithms X, C, M and their variants.

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-196/concepts/mrv-heuristic/

Concept `mrv-heuristic`, type technique.

# MRV heuristic (minimum remaining values)

MRV (minimum remaining values): branch on the active primary item with the fewest remaining options; Knuth's default choice rule in Algorithms X, C, M and their variants.

- **Record**: `mrv-heuristic` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/mrv-heuristic.toml))
- **Type**: technique
- **Aliases**: MRV, minimum remaining values, branch on the item with fewest options, sharp preference heuristic (variant), nonsharp preference heuristic (variant)

## Content

Statements in the inventory's own words and notation, each located on a page of its source and carrying its standing and evidence. Formulas and numbers are stated exactly; prose, steps and exercises are summarised, never transcribed.

### What it is

- **definition** ([pf5c](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-196/works/pf5c/) [§7.2.2.1, exercises](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-196/works/pf5c/7.2.2.1/exercises/), p. 61 (draft pagination); observed): Exercise 9: in step X3 choose an active item i with minimum LEN(i), and the first such item on ties; answer 9 (p.121) does this in one pass over the active list, optionally exiting at once on LEN = 0.
  Evidence: [fasc5c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-196/sources/#src-fasc5c-ps-gz) p.61

### How it works

- **method** ([pf5c](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-196/works/pf5c/) [§7.2.2.1, exercises](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-196/works/pf5c/7.2.2.1/exercises/), p. 61 (draft pagination); observed): Sharp preference (exercise 10): an item whose name does not start with '#' is chosen only if its LEN \<= 1 or no other choice exists (answer: add M to its score); nonsharp preference is the mirror image (answer 10, p.121).
  Evidence: [fasc5c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-196/sources/#src-fasc5c-ps-gz) p.61
- **method** ([pf5c](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-196/works/pf5c/) [§7.2.2.1](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-196/works/pf5c/7.2.2.1/), p. 54 (draft pagination); observed): For min-cost search (C$): fewest not-too-costly options, ties broken by the most expensive cheapest option, to reach cutoffs sooner.
  Evidence: [fasc5c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-196/sources/#src-fasc5c-ps-gz) p.54

### Results

- **formula** ([pf5c](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-196/works/pf5c/) [§7.2.2.1, answers](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-196/works/pf5c/7.2.2.1/exercises/), p. 167 (draft pagination); observed): For multiplicities (answer 166): score theta_p = (LEN(p) + 1) monus (BOUND(p) monus SLACK(p)); ties go to smaller SLACK, then larger LEN.
  Evidence: [fasc5c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-196/sources/#src-fasc5c-ps-gz) p.167

### Cost and measurements

- **data** ([pf5c](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-196/works/pf5c/) [§7.2.2.1](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-196/works/pf5c/7.2.2.1/), p. 8 (draft pagination); observed): The order of the active list matters through the tie rule: 16 queens takes 76 G-mems with items in natural order and 40 G-mems in organ-pipe (centre-first) order.
  Evidence: [fasc5c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-196/sources/#src-fasc5c-ps-gz) p.8

### Examples

- **example** ([pf5c](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-196/works/pf5c/) [§7.2.2.1](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-196/works/pf5c/7.2.2.1/), p. 13 (draft pagination); observed): In sudoku, length-1 item lists are exactly naked singles (cell items) and hidden singles (row, column and box items), so MRV makes Algorithm X take every such forced move automatically.
  Evidence: [fasc5c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-196/sources/#src-fasc5c-ps-gz) p.13

### Limitations

- **limitation** ([pf5c](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-196/works/pf5c/) [§7.2.2.1](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-196/works/pf5c/7.2.2.1/), p. 40 (draft pagination); observed): MRV can lose focus when the input splits into independent parts (Lemma 7.2.2.1D); and without MRV, pentomino trees range from 71,191 to 1.5 billion nodes depending on cell order (p.18).
  Evidence: [fasc5c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-196/sources/#src-fasc5c-ps-gz) p.40

## Where it is treated

| How | Section |
|---|---|
| defined | pf5c [§7.2.2.1 Dancing links](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-196/works/pf5c/7.2.2.1/) |
| defined | v4f5 [§7.2.2.1 Dancing links](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-196/works/v4f5/7.2.2.1/) |
| defined | v4b [§7.2.2.1 Dancing links](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-196/works/v4b/7.2.2.1/) |

## Neighbourhood

| Relation | Concept | Standing | Evidence |
|---|---|---|---|
| → specialises | [Dynamic ordering of choices](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-196/concepts/dynamic-variable-ordering/) | (observed) | read on pf5b ([fasc5b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-196/sources/#src-fasc5b-ps-gz), sha256 0e8695be…) p.26: pf5b p.10 introduces dynamic ordering of choices and p.26 traces the idea of dynamic ordering by branching on variables with the fewest remaining choices (margin: minimum remaining values); pf5c p.61 exercise 9 names that choice MRV (second reading 2026-12-08, [`research/crosswalk/pf5c-facets-second-reader`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf5c-facets-second-reader); first reading: pf5c:7.2.2.1 exercise 9 (p.61) ([fasc5c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-196/sources/#src-fasc5c-ps-gz)) names MRV; pf5b:7.2.2 subsection 'Dynamic ordering of choices' p.10 ([fasc5b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-196/sources/#src-fasc5b-ps-gz)); the link is our reading, target owned by fascicle-inventory--concepts-backtracking) |
| → applied-to | [Exact cover problem (XC)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-196/concepts/exact-cover-problem/) | (observed) | pf5c:7.2.2.1 p.5 step X3 ([fasc5c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-196/sources/#src-fasc5c-ps-gz)) |
| → applied-to | [Multiple covering with colors (MCC)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-196/concepts/mcc-problem/) | (observed) | pf5c:7.2.2.1 p.33 step M3 and exercise 166 ([fasc5c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-196/sources/#src-fasc5c-ps-gz)) |
| ← implemented by | [Algorithm 7.2.2.1C (exact covering with colors)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-196/concepts/algorithm-7-2-2-1c/) | (observed) | pf5c:7.2.2.1 p.26 step C3 ([fasc5c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-196/sources/#src-fasc5c-ps-gz)) |
| ← implemented by | [Algorithm 7.2.2.1M (covering with multiplicities and colors)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-196/concepts/algorithm-7-2-2-1m/) | (observed) | pf5c:7.2.2.1 p.33 step M3 and exercise 166 (p.81, answer p.167) ([fasc5c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-196/sources/#src-fasc5c-ps-gz)) |
| ← implemented by | [Algorithm 7.2.2.1X (exact cover via dancing links)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-196/concepts/algorithm-7-2-2-1x/) | (observed) | pf5c:7.2.2.1 p.5 step X3 and exercise 9 (p.61, answer p.121) ([fasc5c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-196/sources/#src-fasc5c-ps-gz)) |
| ← implemented by | [Algorithm C (Exact covering with colors, dancing cells)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-196/concepts/algorithm-7-2-2-3c/) | (observed) | pf7a p.63 step C2 ([fasc7a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-196/sources/#src-fasc7a-ps-gz)) |
| ← analysed by | [Lemma 7.2.2.1D (dominant nodes of a direct-sum search tree)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-196/concepts/lemma-7-2-2-1d/) | (observed) | pf5c:7.2.2.1 pp.40-41 ([fasc5c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-196/sources/#src-fasc5c-ps-gz)) |
| ← exemplified by | [Sudoku (as exact cover)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-196/concepts/sudoku/) | (observed) | pf5c:7.2.2.1 p.13 ([fasc5c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-196/sources/#src-fasc5c-ps-gz)): forced moves arise from length-1 lists |
| ← required by | [Theorem 7.2.2.1E (search-tree size of Algorithm X)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-196/concepts/theorem-7-2-2-1e/) | (observed) | pf5c:7.2.2.1 p.34 ([fasc5c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-196/sources/#src-fasc5c-ps-gz)): D(n) bounds the tree when step X3 uses MRV |

Outgoing relations (→) are recorded in this concept's record; incoming ones (←) in the other concept's. Dashed lines in the diagram are provisional.

## Research

Investigations whose working records this concept's record cites as evidence: their findings, checks and executable tools. They are independent research, kept apart from Knuth's text and from the canonical records.

| Investigation | Record | Findings | Tools |
|---|---|---|---|
| [printed-pf5-pf6-concept-locators](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-196/research/inventory/printed-pf5-pf6-concept-locators/) | `research/inventory/printed-pf5-pf6-concept-locators/` | 3  | 2 |

## Classifications

| Scheme | Code | Match | Standing | Evidence |
|---|---|---|---|---|
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-196/classifications/msc2020/) | [`68T20`](https://zbmath.org/classification/?q=cc%3A68T20) Problem solving in the context of artificial intelligence (heuristics, search strategies, etc.) | broader external class | (observed) | code and label 'Problem solving in the context of artificial intelligence (heuristics, search strategies, etc.)' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…); basis read on pf5c ([fasc5c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-196/sources/#src-fasc5c-ps-gz), sha256 1d0cb9e9…) p.61: exercise 9: branch on an item of minimum LEN, the minimum remaining values heuristic; a search heuristic; match strength is a classification judgement, agreed by a second reader (second reading 2026-12-08, [`research/crosswalk/pf5c-facets-second-reader`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf5c-facets-second-reader)) |
