# Algorithm 7.2.2.1P (preprocessing for exact covering)

> Algorithm P: preprocess an XCC problem by repeatedly deleting options that block a primary item and items that a primary item forces, preserving the number of solutions.

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/concepts/algorithm-7-2-2-1p/

Concept `algorithm-7-2-2-1p`, type algorithm.

# Algorithm 7.2.2.1P (preprocessing for exact covering)

Algorithm P: preprocess an XCC problem by repeatedly deleting options that block a primary item and items that a primary item forces, preserving the number of solutions.

- **Record**: `algorithm-7-2-2-1p` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/algorithm-7-2-2-1p.toml))
- **Type**: algorithm
- **Aliases**: Algorithm P

## Content

Statements in the inventory's own words and notation, each located on a page of its source and carrying its standing and evidence. Formulas and numbers are stated exactly; prose, steps and exercises are summarised, never transcribed.

### What it is

- **definition** ([pf5c](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/works/pf5c/) [§7.2.2.1](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/works/pf5c/7.2.2.1/), p. 45 (draft pagination); observed): Option o blocks primary item p if covering o's first item and committing the others (as Algorithm C would) leaves p with no options; then o is useless. Primary item p forces item i if every option of p contains an uncoloured i; then i can be deleted. Examples: 'd e g' blocks a and a forces d in the 7-item problem; in Langford n = 3, '1 s4 s6' blocks s3, then '1 s1 s3' and '2 s2 s5' block s4.
  Evidence: [fasc5c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/sources/#src-fasc5c-ps-gz) p.45
- **contract** ([pf5c](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/works/pf5c/) [§7.2.2.1](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/works/pf5c/7.2.2.1/), p. 46 (draft pagination); observed): Input: any item/option list acceptable to Algorithm X or C. Output: a problem with the same number of solutions, free of blocking and forcing; its solutions convert back to the original's. If a primary item has no options the problem collapses to an unsolvable one (P9).
  Evidence: [fasc5c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/sources/#src-fasc5c-ps-gz) p.46

### How it works

- **method** ([pf5c](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/works/pf5c/) [§7.2.2.1](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/works/pf5c/7.2.2.1/), p. 46 (draft pagination); observed): Rounds over all items until no change: cover i with cover'' (hide'' records any primary item whose LEN falls to 0); if one is found, i is forced and is removed with its occurrences (P7, exercise 222); otherwise test each option starting in i's list for blocking (exercise 220) and delete the stacked blockers after uncovering (exercise 221).
  Evidence: [fasc5c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/sources/#src-fasc5c-ps-gz) p.46
- **invariant** ([pf5c](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/works/pf5c/) [§7.2.2.1](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/works/pf5c/7.2.2.1/), p. 47 (draft pagination); observed): The data structures are in a safe state at step P3, so a run can stop there under a time budget and output the partially reduced problem (P10).
  Evidence: [fasc5c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/sources/#src-fasc5c-ps-gz) p.47

### Cost and measurements

- **data** ([pf5c](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/works/pf5c/) [§7.2.2.1](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/works/pf5c/7.2.2.1/), p. 46 (draft pagination); observed): Nothing to remove for Langford pairs (n \> 5) or n queens (n \> 3); MacMahon triangles: 576 of 1537 options removed in 20 M-mems, same search tree; 6 x 10 pentominoes: 235 of 2032 removed in 0.19 G-mems, total 3.71 versus 4.11 G-mems; one-sided pentominoes 6 x 15: 3308 -\> 3157 options, 15.5 -\> 13.1 T-mems for 260 M-mems.
  Evidence: [fasc5c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/sources/#src-fasc5c-ps-gz) p.46
- **data** ([pf5c](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/works/pf5c/) [§7.2.2.1](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/works/pf5c/7.2.2.1/), p. 47 (draft pagination); observed): Sudoku solutions symmetric about the main diagonal (exercise 114): 5410 -\> 2426 options (585 -\> 506 primaries), 30,286,432 solutions in 287 G-mems instead of 2162 (7.5x); prime squares: 83630 -\> 62900 options (p.49).
  Evidence: [fasc5c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/sources/#src-fasc5c-ps-gz) p.47

### Limitations

- **limitation** ([pf5c](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/works/pf5c/) [§7.2.2.1](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/works/pf5c/7.2.2.1/), p. 45 (draft pagination); observed): Blocking and forcing are polynomial-time and incomplete: they miss the pentomino isolated-region argument and the Soma factoring; a complete preprocessor would recognise every problem with at most one solution, which is not expected.
  Evidence: [fasc5c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/sources/#src-fasc5c-ps-gz) p.45

## Where it is treated

| How | Section |
|---|---|
| defined | pf5c [§7.2.2.1 Dancing links](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/works/pf5c/7.2.2.1/) |
| defined | `v4f5:7.2.2.1:alg-P` (no unit record yet) |
| defined | `v4b:7.2.2.1:alg-P` (no unit record yet) |
| defines (unit record) | v4b [§7.2.2.1 Dancing links](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/works/v4b/7.2.2.1/) |
| defines (unit record) | v4f5 [§7.2.2.1 Dancing links](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/works/v4f5/7.2.2.1/) |

## Neighbourhood

| Relation | Concept | Standing | Evidence |
|---|---|---|---|
| → implements | [Preprocessing exact cover options (blocking and forcing)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/concepts/option-preprocessing/) | (observed) | pf5c:7.2.2.1 pp.44-46 ([fasc5c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/sources/#src-fasc5c-ps-gz)) |
| → implements | [Dancing links](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/concepts/dancing-links/) | (observed) | pf5c:7.2.2.1 p.45 ([fasc5c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/sources/#src-fasc5c-ps-gz)): uses the data structures of Algorithm C with cover''/hide''/uncover'' |

Outgoing relations (→) are recorded in this concept's record; incoming ones (←) in the other concept's. Dashed lines in the diagram are provisional.

## Errata

Knuth's corrections that the inventory's structured errata rows attach to this concept, summarised in the inventory's own words; the corrections themselves are in his errata files.

| Erratum | Work | Where | Nature | Summary | Standing |
|---|---|---|---|---|---|
| [`err4b.textxt:38`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/errata/#err4b-textxt-38) | [v4b](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/works/v4b/) | p. 110, in step P3 | algorithm | In step P3 of the preprocessing algorithm the test becomes i > N instead of i = N. | (observed) |
| [`err4b.textxt:39`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/errata/#err4b-textxt-39) | [v4b](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/works/v4b/) | p. 110, line 1 of step P5 | algorithm | Step P5 also takes the branch when the item's COLOR field is nonzero. | (observed) |
| [`err4b.textxt:190`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/errata/#err4b-textxt-190) | [v4b](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/works/v4b/) | p. 533, replacement for answer 402 | answer | Replaces answer 402: how the puzzle was made, the size of its exact-cover formulation, how much preprocessing by Algorithm P shrinks it, and the costs and search-tree sizes of Algorithms P and X with and without preprocessing. | (observed) |

## Research

Investigations whose working records this concept's record cites as evidence: their findings, checks and executable tools. They are independent research, kept apart from Knuth's text and from the canonical records.

| Investigation | Record | Findings | Tools |
|---|---|---|---|
| [wikidata-oeis-7-2-2-backtracking](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/research/crosswalk/wikidata-oeis-7-2-2-backtracking/) | `research/crosswalk/wikidata-oeis-7-2-2-backtracking/` | 5 observation, 1 obstruction | 7 |
| [initial-research-surface](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/research/inventory/initial-research-surface/) | `research/inventory/initial-research-surface/` | 23 observation, 5 operation, 4 oracle, 4 counterexample, 3 conjecture, 2 obstruction, 1 unknown | 5 |
| [printed-pf5-pf6-concept-locators](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/research/inventory/printed-pf5-pf6-concept-locators/) | `research/inventory/printed-pf5-pf6-concept-locators/` | 3  | 2 |

## Classifications

| Scheme | Code | Match | Standing | Evidence |
|---|---|---|---|---|
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/classifications/msc2020/) | [`68Q27`](https://zbmath.org/classification/?q=cc%3A68Q27) Parameterized complexity, tractability and kernelization | broader external class | (observed) | code and label 'Parameterized complexity, tractability and kernelization' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…); basis read on pf5c ([fasc5c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/sources/#src-fasc5c-ps-gz), sha256 1d0cb9e9…) p.44: preprocessing 'is often called kernelization', and Algorithm P is 'a case in point'; match strength is a classification judgement, agreed by a second reader (second reading 2026-12-08, [`research/crosswalk/pf5c-facets-second-reader`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf5c-facets-second-reader)) |
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/classifications/msc2020/) | [`68R05`](https://zbmath.org/classification/?q=cc%3A68R05) Combinatorics in computer science | broader external class | (observed) | code and label 'Combinatorics in computer science' verified in MSC_2020.csv (sha256 f7c88935...d3c78c, msc2020.org, retrieved 2026-12-04); placement is a classification judgement; second reading 2026-12-08, [`research/crosswalk/pf5c-facets-second-reader:`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf5c-facets-second-reader:) code and label 'Combinatorics in computer science' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…); read on pf5c ([fasc5c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/sources/#src-fasc5c-ps-gz), sha256 1d0cb9e9…) p.46: match corrected from relatedMatch to broadMatch: Algorithm P (Preprocessing for exact covering) is itself a combinatorial algorithm on the data structures of Algorithm C, an instance of the class as Algorithms C, M, N and Z are (all broadMatch to 68R05); kept provisional (one reader for the correction); further reading 2026-12-08, [`research/crosswalk/prefascicle-corrections-second-reader:`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/prefascicle-corrections-second-reader:) code and label 'Combinatorics in computer science' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, fetched 2026-12-08, digest checked); read on pf5c ([fasc5c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/sources/#src-fasc5c-ps-gz), sha256 1d0cb9e9…, digest checked) p.46: Algorithm P (Preprocessing for exact covering) is stated as reducing an XCC problem with the data structures of Algorithm C: a combinatorial algorithm, an instance of the class; match agreed by this further reader, so the placement now has two readers; match strength is a classification judgement |
| [Wikidata](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/classifications/wikidata/) | [`Q388260`](https://www.wikidata.org/wiki/Q388260) | related | (observed) | item Q388260, exact cover: disjoint family of sets, drawn from a larger collection, with the same union as the whole collection (enwiki 'Exact cover', rev 1941414171), in the saved Special:EntityData answer ([`research/crosswalk/wikidata-oeis-7-2-2-backtracking/data/items-20261208.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-oeis-7-2-2-backtracking/data/items-20261208.json)); basis read on pf5c ([fasc5c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/sources/#src-fasc5c-ps-gz), sha256 1d0cb9e9…) p.44: Algorithm P transforms an XCC problem into one with the same number of solutions; related to the problem; match strength is a classification judgement, agreed by a second reader (second reading 2026-12-08, [`research/crosswalk/pf5c-facets-second-reader`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf5c-facets-second-reader)) |
| [Wikipedia](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/classifications/wikipedia/) | [`en:Exact_cover`](https://en.wikipedia.org/wiki/Exact_cover) | related | (observed) | article title is the enwiki sitelink of Q388260 in the saved Special:EntityData answer ([`research/crosswalk/wikidata-oeis-7-2-2-backtracking/data/items-20261208.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-oeis-7-2-2-backtracking/data/items-20261208.json)); basis read on pf5c ([fasc5c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/sources/#src-fasc5c-ps-gz), sha256 1d0cb9e9…) p.44: as for the Wikidata facet; match strength is a classification judgement, agreed by a second reader (second reading 2026-12-08, [`research/crosswalk/pf5c-facets-second-reader`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf5c-facets-second-reader)) |
