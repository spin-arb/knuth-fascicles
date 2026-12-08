# Preprocessing exact cover options (blocking and forcing)

> Reduce an exact cover problem before searching, by deleting options that block a primary item and items forced by a primary item (Knuth's instance of kernelization), keeping the solution count.

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-201/concepts/option-preprocessing/

Concept `option-preprocessing`, type technique.

# Preprocessing exact cover options (blocking and forcing)

Reduce an exact cover problem before searching, by deleting options that block a primary item and items forced by a primary item (Knuth's instance of kernelization), keeping the solution count.

- **Record**: `option-preprocessing` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/option-preprocessing.toml))
- **Type**: technique
- **Aliases**: kernelization (of exact cover problems), blocking, forcing, preprocessing the options

## Content

Statements in the inventory's own words and notation, each located on a page of its source and carrying its standing and evidence. Formulas and numbers are stated exactly; prose, steps and exercises are summarised, never transcribed.

### What it is

- **definition** ([pf5c](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-201/works/pf5c/) [§7.2.2.1](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-201/works/pf5c/7.2.2.1/), p. 44 (draft pagination); observed): Preprocessing transforms a combinatorial problem into an equivalent, hopefully simpler one (often called kernelization); here it keeps the number of solutions and lets solutions be converted back.
  Evidence: [fasc5c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-201/sources/#src-fasc5c-ps-gz) p.44

### How it works

- **method** ([pf5c](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-201/works/pf5c/) [§7.2.2.1](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-201/works/pf5c/7.2.2.1/), p. 45 (draft pagination); observed): Blocking: delete an option if choosing it would leave some primary item with no options. Forcing: delete item i if some primary item has an uncoloured i in every one of its options.
  Evidence: [fasc5c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-201/sources/#src-fasc5c-ps-gz) p.45

### Examples

- **example** ([pf5c](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-201/works/pf5c/) [§7.2.2.1](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-201/works/pf5c/7.2.2.1/), p. 51 (draft pagination); observed): Problem-specific removal of useless options: 4961 of 11505 connected 6-state sets cannot occur in any partition of the USA graph (e.g. one cutting the map into 11 and 31 states), detected by exercise 242.
  Evidence: [fasc5c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-201/sources/#src-fasc5c-ps-gz) p.51

### Limitations

- **limitation** ([pf5c](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-201/works/pf5c/) [§7.2.2.1](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-201/works/pf5c/7.2.2.1/), p. 45 (draft pagination); observed): Polynomial-time and incomplete: misses area/parity arguments (a pentomino placement isolating 27 cells) and the Soma factoring; a perfect preprocessor would recognise problems with at most one solution, so one must stop somewhere.
  Evidence: [fasc5c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-201/sources/#src-fasc5c-ps-gz) p.45
- **limitation** ([pf5c](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-201/works/pf5c/) [§7.2.2.1](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-201/works/pf5c/7.2.2.1/), p. 47 (draft pagination); observed): A mixed bag: large wins on diagonally symmetric sudoku (7.5x) and prime squares, little or nothing on Langford pairs, queens or MacMahon triangles; it can be time-boxed, and could be applied to subproblems during search.
  Evidence: [fasc5c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-201/sources/#src-fasc5c-ps-gz) p.47

## Where it is treated

| How | Section |
|---|---|
| defined | pf5c [§7.2.2.1 Dancing links](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-201/works/pf5c/7.2.2.1/) |
| defined | v4f5 [§7.2.2.1 Dancing links](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-201/works/v4f5/7.2.2.1/) |
| defined | v4b [§7.2.2.1 Dancing links](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-201/works/v4b/7.2.2.1/) |

## Neighbourhood

| Relation | Concept | Standing | Evidence |
|---|---|---|---|
| → applied-to | [Exact covering with colors (XCC)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-201/concepts/xcc-problem/) | (observed) | pf5c:7.2.2.1 pp.44-47 ([fasc5c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-201/sources/#src-fasc5c-ps-gz)) |
| → applied-to | [Exact cover problem (XC)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-201/concepts/exact-cover-problem/) | (observed) | pf5c:7.2.2.1 pp.44-47 ([fasc5c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-201/sources/#src-fasc5c-ps-gz)) |
| ← implemented by | [Algorithm 7.2.2.1P (preprocessing for exact covering)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-201/concepts/algorithm-7-2-2-1p/) | (observed) | pf5c:7.2.2.1 pp.44-46 ([fasc5c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-201/sources/#src-fasc5c-ps-gz)) |

Outgoing relations (→) are recorded in this concept's record; incoming ones (←) in the other concept's. Dashed lines in the diagram are provisional.

## Errata

Knuth's corrections that the inventory's structured errata rows attach to this concept, summarised in the inventory's own words; the corrections themselves are in his errata files.

| Erratum | Work | Where | Nature | Summary | Standing |
|---|---|---|---|---|---|
| [`err4b.textxt:38`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-201/errata/#err4b-textxt-38) | [v4b](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-201/works/v4b/) | p. 110, in step P3 | algorithm | In step P3 of the preprocessing algorithm the test becomes i > N instead of i = N. | (observed) |
| [`err4b.textxt:39`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-201/errata/#err4b-textxt-39) | [v4b](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-201/works/v4b/) | p. 110, line 1 of step P5 | algorithm | Step P5 also takes the branch when the item's COLOR field is nonzero. | (observed) |
| [`err4b.textxt:190`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-201/errata/#err4b-textxt-190) | [v4b](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-201/works/v4b/) | p. 533, replacement for answer 402 | answer | Replaces answer 402: how the puzzle was made, the size of its exact-cover formulation, how much preprocessing by Algorithm P shrinks it, and the costs and search-tree sizes of Algorithms P and X with and without preprocessing. | (observed) |

## Research

Investigations whose working records this concept's record cites as evidence: their findings, checks and executable tools. They are independent research, kept apart from Knuth's text and from the canonical records.

| Investigation | Record | Findings | Tools |
|---|---|---|---|
| [concepts-dancing-links](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-201/research/inventory/concepts-dancing-links/) | `research/inventory/concepts-dancing-links/` | 4 observation, 1 operation, 1 obstruction, 1 conjecture, 1 unknown | – |
| [printed-pf5-pf6-concept-locators](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-201/research/inventory/printed-pf5-pf6-concept-locators/) | `research/inventory/printed-pf5-pf6-concept-locators/` | 3  | 2 |

## Classifications

| Scheme | Code | Match | Standing | Evidence |
|---|---|---|---|---|
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-201/classifications/msc2020/) | [`68Q27`](https://zbmath.org/classification/?q=cc%3A68Q27) Parameterized complexity, tractability and kernelization | broader external class | (observed) | code and label 'Parameterized complexity, tractability and kernelization' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…); basis read on pf5c ([fasc5c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-201/sources/#src-fasc5c-ps-gz), sha256 1d0cb9e9…) p.44: 'preprocessing ... is an important paradigm, which is often called kernelization'; match strength is a classification judgement, agreed by a second reader (second reading 2026-12-08, [`research/crosswalk/pf5c-facets-second-reader`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf5c-facets-second-reader)) |
| [Wikidata](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-201/classifications/wikidata/) | [`Q1759539`](https://www.wikidata.org/wiki/Q1759539) | broader external class | (observed) | Wikidata Q1759539 rev 2573981617 ([`research/inventory/concepts-dancing-links/data/wikidata-sparql-2026-12-04.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/concepts-dancing-links/data/wikidata-sparql-2026-12-04.json) (query.wikidata.org, 2026-12-04)): label 'kernelization', description 'technique for designing efficient algorithms that achieve their efficiency by a preprocessing stage...'; Knuth names the paradigm kernelization (p.44) |
| [Wikipedia](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-201/classifications/wikipedia/) | [`en:Kernelization`](https://en.wikipedia.org/wiki/Kernelization) | broader external class | (observed) | enwiki sitelink 'Kernelization' of Wikidata Q1759539 ([`research/inventory/concepts-dancing-links/data/wikidata-sparql-2026-12-04.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/concepts-dancing-links/data/wikidata-sparql-2026-12-04.json) (query.wikidata.org, 2026-12-04)) |
