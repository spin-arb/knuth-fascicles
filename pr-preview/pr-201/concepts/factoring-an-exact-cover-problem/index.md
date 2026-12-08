# Factoring an exact cover problem

> Derive necessary conditions from weighted column sums of the exact cover matrix (every solution must hit each weighted total exactly), then prune options or add constraints; colouring arguments are special cases.

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-201/concepts/factoring-an-exact-cover-problem/

Concept `factoring-an-exact-cover-problem`, type technique.

# Factoring an exact cover problem

Derive necessary conditions from weighted column sums of the exact cover matrix (every solution must hit each weighted total exactly), then prune options or add constraints; colouring arguments are special cases.

- **Record**: `factoring-an-exact-cover-problem` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/factoring-an-exact-cover-problem.toml))
- **Type**: technique
- **Aliases**: factoring, factorization (of exact cover), coloring arguments, weighted column sums

## Content

Statements in the inventory's own words and notation, each located on a page of its source and carrying its standing and evidence. Formulas and numbers are stated exactly; prose, steps and exercises are summarised, never transcribed.

### Results

- **formula** ([pf5c](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-201/works/pf5c/) [§7.2.2.1](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-201/works/pf5c/7.2.2.1/), p. 19 (draft pagination); observed): If x solves the exact cover equations sum_i x_i a_ij = 1, then sum_i x_i b_i = alpha_1 + ... + alpha_N for b_i = sum_j alpha_j a_ij and any weights alpha.
  Evidence: [fasc5c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-201/sources/#src-fasc5c-ps-gz) p.19

### Examples

- **example** ([pf5c](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-201/works/pf5c/) [§7.2.2.1](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-201/works/pf5c/7.2.2.1/), p. 19 (draft pagination); observed): All weights 1 on the 7-item problem: option sizes are 2 or 3 and must total 7, so exactly two size-2 options (rows 1 and 5) are used.
  Evidence: [fasc5c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-201/sources/#src-fasc5c-ps-gz) p.19
- **example** ([pf5c](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-201/works/pf5c/) [§7.2.2.1](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-201/works/pf5c/7.2.2.1/), p. 20 (draft pagination); observed): 21 straight trominoes and a monomino on a chessboard: weighting cells with (i - j) mod 3 = 0, then (i + j) mod 3 = 1, forces the monomino to (2,2), (2,5), (5,2) or (5,5) (Golomb's 1954 colouring, a special case).
  Evidence: [fasc5c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-201/sources/#src-fasc5c-ps-gz) p.20
- **example** ([pf5c](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-201/works/pf5c/) [§7.2.2.1](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-201/works/pf5c/7.2.2.1/), p. 20 (draft pagination); observed): A pentomino placement isolating 27 cells is useless: residual options meet those cells in 0 or 5 places, so 27 cannot be reached.
  Evidence: [fasc5c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-201/sources/#src-fasc5c-ps-gz) p.20
- **example** ([pf5c](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-201/works/pf5c/) [§7.2.2.1](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-201/works/pf5c/7.2.2.1/), p. 21 (draft pagination); observed): Six 1 x 2 x 2 cuboids in a 3 x 3 x 3 box: counting vertex, edge, face and centre cubies gives a + b = 6, a \<= 8, 2a + b \<= 12, a + 2b \<= 6, b \<= 1, hence a = 6, b = 0: one cuboid per face (Slothouber and Graatsma, Cubics, 1970).
  Evidence: [fasc5c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-201/sources/#src-fasc5c-ps-gz) p.21
- **example** ([pf5c](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-201/works/pf5c/) [§7.2.2.1](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-201/works/pf5c/7.2.2.1/), p. 21 (draft pagination); observed): Soma cube: vertex counts force piece 2 onto a vertex and piece 3 along an edge; black-cubie (vertex + face) counts fix pieces 1 and 7; 200 of 688 options go, and 13 new primary items with six options encoding 'five of pieces 1, 2, 4, 5, 6, 7 take their maximum corners' cut 407 to 108 M-mems for 11,520 solutions (p.22; M. J. T. Guy, R. K. Guy, J. H. Conway, 1961).
  Evidence: [fasc5c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-201/sources/#src-fasc5c-ps-gz) p.21

### Limitations

- **limitation** ([pf5c](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-201/works/pf5c/) [§7.2.2.1](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-201/works/pf5c/7.2.2.1/), p. 60 (draft pagination); observed): Factoring can prune drastically where preprocessing cannot; Knuth names it among the directions still to develop for XCC solving (exercise 343).
  Evidence: [fasc5c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-201/sources/#src-fasc5c-ps-gz) p.60

## Where it is treated

| How | Section |
|---|---|
| defined | pf5c [§7.2.2.1 Dancing links](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-201/works/pf5c/7.2.2.1/) |
| defined | v4f5 [§7.2.2.1 Dancing links](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-201/works/v4f5/7.2.2.1/) |
| defined | v4b [§7.2.2.1 Dancing links](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-201/works/v4b/7.2.2.1/) |

## Neighbourhood

| Relation | Concept | Standing | Evidence |
|---|---|---|---|
| → applied-to | [Exact cover problem (XC)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-201/concepts/exact-cover-problem/) | (observed) | pf5c:7.2.2.1 pp.19-22 ([fasc5c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-201/sources/#src-fasc5c-ps-gz)) |
| → applied-to | [Polycubes (and the Soma cube)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-201/concepts/polycube/) | (observed) | pf5c:7.2.2.1 pp.20-22 ([fasc5c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-201/sources/#src-fasc5c-ps-gz)): cuboid packing and Soma cube |
| → applied-to | [Polyominoes (and their packing as exact cover)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-201/concepts/polyomino/) | (observed) | pf5c:7.2.2.1 p.20 ([fasc5c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-201/sources/#src-fasc5c-ps-gz)): trominoes and monomino on the chessboard; isolated pentomino region |

Outgoing relations (→) are recorded in this concept's record; incoming ones (←) in the other concept's. Dashed lines in the diagram are provisional.

## Errata

Knuth's corrections that the inventory's structured errata rows attach to this concept, summarised in the inventory's own words; the corrections themselves are in his errata files.

| Erratum | Work | Where | Nature | Summary | Standing |
|---|---|---|---|---|---|
| [`err4f5.textxt:58`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-201/errata/#err4f5-textxt-58) | [v4f5](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-201/works/v4f5/) | p. 107, line 19 | wording | Deletes a sentence claiming further simplifications arise. | (observed) |
| [`err4f5.textxt:59`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-201/errata/#err4f5-textxt-59) | [v4f5](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-201/works/v4f5/) | p. 110, line 1 after {\eq(108)} | wording | Line 1 after (108): the period ending a statement about Sigma_1 and Sigma_2 becomes an exclamation mark. | (observed) |

## Research

Investigations whose working records this concept's record cites as evidence: their findings, checks and executable tools. They are independent research, kept apart from Knuth's text and from the canonical records.

| Investigation | Record | Findings | Tools |
|---|---|---|---|
| [wikidata-oeis-7-2-2-backtracking](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-201/research/crosswalk/wikidata-oeis-7-2-2-backtracking/) | `research/crosswalk/wikidata-oeis-7-2-2-backtracking/` | 5 observation, 1 obstruction | 7 |
| [printed-pf5-pf6-concept-locators](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-201/research/inventory/printed-pf5-pf6-concept-locators/) | `research/inventory/printed-pf5-pf6-concept-locators/` | 3  | 2 |

## Classifications

| Scheme | Code | Match | Standing | Evidence |
|---|---|---|---|---|
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-201/classifications/msc2020/) | [`05B40`](https://zbmath.org/classification/?q=cc%3A05B40) Combinatorial aspects of packing and covering | broader external class | (observed) | code and label 'Combinatorial aspects of packing and covering' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…); basis read on pf5c ([fasc5c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-201/sources/#src-fasc5c-ps-gz), sha256 1d0cb9e9…) p.19: weighted sums of the columns of an exact cover matrix give necessary conditions on any solution: a method within combinatorial covering; match strength is a classification judgement, agreed by a second reader (second reading 2026-12-08, [`research/crosswalk/pf5c-facets-second-reader`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf5c-facets-second-reader)) |
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-201/classifications/msc2020/) | [`05B45`](https://zbmath.org/classification/?q=cc%3A05B45) Combinatorial aspects of tessellation and tiling problems | related | (observed) | code and label 'Combinatorial aspects of tessellation and tiling problems' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…); basis read on pf5c ([fasc5c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-201/sources/#src-fasc5c-ps-gz), sha256 1d0cb9e9…) p.20: the worked examples are tilings and packings (Soma cube, 21 straight trominoes and a monomino on the chessboard); tiling is related; match strength is a classification judgement, agreed by a second reader (second reading 2026-12-08, [`research/crosswalk/pf5c-facets-second-reader`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf5c-facets-second-reader)) |
| [Wikidata](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-201/classifications/wikidata/) | [`Q388260`](https://www.wikidata.org/wiki/Q388260) | related | (observed) | item Q388260, exact cover: disjoint family of sets, drawn from a larger collection, with the same union as the whole collection (enwiki 'Exact cover', rev 1941414171), in the saved Special:EntityData answer ([`research/crosswalk/wikidata-oeis-7-2-2-backtracking/data/items-20261208.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-oeis-7-2-2-backtracking/data/items-20261208.json)); basis read on pf5c ([fasc5c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-201/sources/#src-fasc5c-ps-gz), sha256 1d0cb9e9…) p.19: a technique applied to exact cover problems; related; match strength is a classification judgement, agreed by a second reader (second reading 2026-12-08, [`research/crosswalk/pf5c-facets-second-reader`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf5c-facets-second-reader)) |
| [Wikipedia](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-201/classifications/wikipedia/) | [`en:Exact_cover`](https://en.wikipedia.org/wiki/Exact_cover) | related | (observed) | article title is the enwiki sitelink of Q388260 in the saved Special:EntityData answer ([`research/crosswalk/wikidata-oeis-7-2-2-backtracking/data/items-20261208.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-oeis-7-2-2-backtracking/data/items-20261208.json)); basis read on pf5c ([fasc5c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-201/sources/#src-fasc5c-ps-gz), sha256 1d0cb9e9…) p.19: as for the Wikidata facet; match strength is a classification judgement, agreed by a second reader (second reading 2026-12-08, [`research/crosswalk/pf5c-facets-second-reader`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf5c-facets-second-reader)) |
