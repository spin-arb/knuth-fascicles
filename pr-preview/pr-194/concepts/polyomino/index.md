# Polyominoes (and their packing as exact cover)

> Rookwise-connected sets of n unit squares (Golomb's n-ominoes); packing them is the classic geometric exact cover problem, with one item per piece and per cell and one option per placement.

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-194/concepts/polyomino/

Concept `polyomino`, type mathematical-object.

# Polyominoes (and their packing as exact cover)

Rookwise-connected sets of n unit squares (Golomb's n-ominoes); packing them is the classic geometric exact cover problem, with one item per piece and per cell and one option per placement.

- **Record**: `polyomino` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/polyomino.toml))
- **Type**: mathematical-object
- **Aliases**: n-omino, monomino, domino, tromino, tetromino, pentomino, hexomino

## Content

Statements in the inventory's own words and notation, each located on a page of its source and carrying its standing and evidence. Formulas and numbers are stated exactly; prose, steps and exercises are summarised, never transcribed.

### What it is

- **definition** ([pf5c](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-194/works/pf5c/) [§7.2.2.1](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-194/works/pf5c/7.2.2.1/), p. 15 (draft pagination); observed): An n-omino is a rookwise-connected region of n square cells (S. W. Golomb, AMM 61 (1954), 675-682); monominoes, dominoes, trominoes, tetrominoes, pentominoes, hexominoes for n = 1..6, polyominoes in general.
  Evidence: [fasc5c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-194/sources/#src-fasc5c-ps-gz) p.15

### How it works

- **method** ([pf5c](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-194/works/pf5c/) [§7.2.2.1](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-194/works/pf5c/7.2.2.1/), p. 17 (draft pagination); observed): Symmetry of the board is removed by restricting the placements of one piece; placements isolating a region whose area is not a multiple of the piece size can be discarded beforehand.
  Evidence: [fasc5c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-194/sources/#src-fasc5c-ps-gz) p.17
- **method** ([pf5b](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-194/works/pf5b/) [§7.2.2, exercises](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-194/works/pf5b/7.2.2/exercises/), p. 34 (draft pagination); observed): Exercise 75 asks for a backtrack algorithm listing the n-element connected subsets of a graph that contain a given vertex v, in a canonical breadth-first order; in the 3 x 3 grid exactly 21 connected five-element subsets contain the corner. The margin index terms are 'polyominoes' and 'pentominoes'; the draft's index lists 'Polyominoes, 34, 52'.
  Evidence: [fasc5b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-194/sources/#src-fasc5b-ps-gz) p.34 (exercise 75); index p.57
- **construction** ([pf5c](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-194/works/pf5c/) [§7.2.2.1](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-194/works/pf5c/7.2.2.1/), p. 16 (draft pagination); observed): Packing as exact cover: one primary item per piece and per board cell; one option per placement of a piece in any rotation or reflection, listing the piece and its cells (generated as in exercise 266).
  Evidence: [fasc5c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-194/sources/#src-fasc5c-ps-gz) p.16

### Cost and measurements

- **data** ([pf5c](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-194/works/pf5c/) [§7.2.2.1](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-194/works/pf5c/7.2.2.1/), p. 15 (draft pagination); observed): Shapes counted with mirror images identified (pieces may be flipped): one domino, two trominoes (straight, bent), five tetrominoes, twelve pentominoes (p.15).
  Evidence: [fasc5c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-194/sources/#src-fasc5c-ps-gz) p.15
- **data** ([pf5c](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-194/works/pf5c/) [§7.2.2.1](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-194/works/pf5c/7.2.2.1/), p. 42 (draft pagination); observed): 45 Y pentominoes tile a 15 x 15 square (first found by J. Haselgrove, 1973, when only even-area rectangles were known); 212 incongruent tilings.
  Evidence: [fasc5c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-194/sources/#src-fasc5c-ps-gz) p.42
- **data** ([pf5b](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-194/works/pf5b/) [§7.2.2, answers](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-194/works/pf5b/7.2.2/exercises/), p. 52 (draft pagination); observed): Answer 76: the connected n-element subsets of the n x n grid (n-omino placements) number 1, 4, 22, 113, 571, 2816, 13616, 64678, 302574 for n = 1..9; larger n are deferred to Section 7.2.3.
  Evidence: [fasc5b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-194/sources/#src-fasc5b-ps-gz) p.52 (answer 76); n = 1..6 recomputed by exhaustive enumeration in [`research/inventory/printed-pf5-pf6-draft-unknowns/data/checks-run.txt`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/printed-pf5-pf6-draft-unknowns/data/checks-run.txt)

### Limitations

- **limitation** ([pf5c](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-194/works/pf5c/) [§7.2.2.1](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-194/works/pf5c/7.2.2.1/), p. 18 (draft pagination); observed): Early programs (J. G. Fletcher, CACM 1965; N. G. de Bruijn) generated placements on the fly and always filled the first empty cell; the cell order then decides between 71,191 and 1.5 billion nodes for 3 x 20; MRV eventually wins on larger problems.
  Evidence: [fasc5c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-194/sources/#src-fasc5c-ps-gz) p.18

## Where it is treated

| How | Section |
|---|---|
| defined | pf5c [§7.2.2.1 Dancing links](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-194/works/pf5c/7.2.2.1/) |
| defined | v4f5 [§7.2.2.1 Dancing links](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-194/works/v4f5/7.2.2.1/) |
| defined | v4b [§7.2.2.1 Dancing links](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-194/works/v4b/7.2.2.1/) |
| occurs | pf5b [§7.2.2 Backtrack programming](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-194/works/pf5b/7.2.2/) |
| occurs | v4f5 [§7.2.2 Backtrack programming](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-194/works/v4f5/7.2.2/) |

## Neighbourhood

| Relation | Concept | Standing | Evidence |
|---|---|---|---|
| → exemplifies | [Exact cover problem (XC)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-194/concepts/exact-cover-problem/) | (observed) | pf5c:7.2.2.1 pp.15-18 ([fasc5c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-194/sources/#src-fasc5c-ps-gz)) |
| → named-after | `person:solomon-w-golomb` (no concept record yet) | (observed) | pf5c:7.2.2.1 p.15 ([fasc5c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-194/sources/#src-fasc5c-ps-gz)): Golomb's suggestion, AMM 61 (1954) |
| ← approached by | [Backtrack programming](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-194/concepts/backtracking/) | (observed) | pf5b:7.2.2 exercise 76, answer p.52: connected-subset generation counts polyomino placements ([fasc5b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-194/sources/#src-fasc5b-ps-gz)) |
| ← approached by | [Factoring an exact cover problem](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-194/concepts/factoring-an-exact-cover-problem/) | (observed) | pf5c:7.2.2.1 p.20 ([fasc5c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-194/sources/#src-fasc5c-ps-gz)): trominoes and monomino on the chessboard; isolated pentomino region |
| ← exemplified by | [Pentominoes](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-194/concepts/pentomino/) | (observed) | pf5c:7.2.2.1 p.15 ([fasc5c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-194/sources/#src-fasc5c-ps-gz)) |

Outgoing relations (→) are recorded in this concept's record; incoming ones (←) in the other concept's. Dashed lines in the diagram are provisional.

## Errata

Knuth's corrections that the inventory's structured errata rows attach to this concept, summarised in the inventory's own words; the corrections themselves are in his errata files.

| Erratum | Work | Where | Nature | Summary | Standing |
|---|---|---|---|---|---|
| [`err4f5.textxt:74`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-194/errata/#err4f5-textxt-74) | [v4f5](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-194/works/v4f5/) | p. 150, in exercise 225 | wording | Exercise 225: specifies the 'one-sided' 6x15 case. | (observed) |
| [`err4f7.textxt:256`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-194/errata/#err4f7-textxt-256) | [v4f7](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-194/works/v4f7/) | p. 222, line $-6$ | wording | Qualifies 'polyominoes without' as 'reasonable' polyominoes on line -6 of page 222. | (observed) |

## Research

Investigations whose working records this concept's record cites as evidence: their findings, checks and executable tools. They are independent research, kept apart from Knuth's text and from the canonical records.

| Investigation | Record | Findings | Tools |
|---|---|---|---|
| [concepts-dancing-links](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-194/research/inventory/concepts-dancing-links/) | `research/inventory/concepts-dancing-links/` | 4 observation, 1 operation, 1 obstruction, 1 conjecture, 1 unknown | – |
| [printed-pf5-pf6-concept-locators](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-194/research/inventory/printed-pf5-pf6-concept-locators/) | `research/inventory/printed-pf5-pf6-concept-locators/` | 3  | 2 |
| [printed-pf5-pf6-draft-unknowns](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-194/research/inventory/printed-pf5-pf6-draft-unknowns/) | `research/inventory/printed-pf5-pf6-draft-unknowns/` | 4  | 4 |
| [unit-concept-backfill: units' defines/uses and concepts' defined_in/occurs_in, made mutual](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-194/research/inventory/unit-concept-backfill/) | `research/inventory/unit-concept-backfill/` | – | 1 |

## Classifications

| Scheme | Code | Match | Standing | Evidence |
|---|---|---|---|---|
| [OEIS](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-194/classifications/oeis/) | [`A000105`](https://oeis.org/A000105) | related | (observed) | oeis.org entry JSON fetched 2026-12-04: 'Number of free polyominoes (or square animals) with n cells', data 1, 1, 1, 2, 5, 12, 35, ... agrees with the counts 1, 2, 5, 12 for n = 2..5 on pp.15-16 |
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-194/classifications/msc2020/) | [`05B50`](https://zbmath.org/classification/?q=cc%3A05B50) Polyominoes | broader external class | (observed) | code and label 'Polyominoes' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…); basis read on pf5c ([fasc5c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-194/sources/#src-fasc5c-ps-gz), sha256 1d0cb9e9…) p.15: a rookwise-connected region of n square cells, after Golomb; match strength is a classification judgement, agreed by a second reader (second reading 2026-12-08, [`research/crosswalk/pf5c-facets-second-reader`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf5c-facets-second-reader)) |
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-194/classifications/msc2020/) | [`05B45`](https://zbmath.org/classification/?q=cc%3A05B45) Combinatorial aspects of tessellation and tiling problems | related | (observed) | code and label 'Combinatorial aspects of tessellation and tiling problems' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…); basis read on pf5c ([fasc5c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-194/sources/#src-fasc5c-ps-gz), sha256 1d0cb9e9…) p.15: the section uses polyominoes chiefly for packings of boxes; tiling is related; match strength is a classification judgement, agreed by a second reader (second reading 2026-12-08, [`research/crosswalk/pf5c-facets-second-reader`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf5c-facets-second-reader)) |
| [Wikidata](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-194/classifications/wikidata/) | [`Q1144819`](https://www.wikidata.org/wiki/Q1144819) | exact match | (observed) | Wikidata Q1144819 rev 2535912279 ([`research/inventory/concepts-dancing-links/data/wikidata-sparql-2026-12-04.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/concepts-dancing-links/data/wikidata-sparql-2026-12-04.json) (query.wikidata.org, 2026-12-04)): label 'polyomino', description 'polyform whose cells are squares' |
| [Wikipedia](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-194/classifications/wikipedia/) | [`en:Polyomino`](https://en.wikipedia.org/wiki/Polyomino) | exact match | (observed) | enwiki sitelink 'Polyomino' of Wikidata Q1144819 ([`research/inventory/concepts-dancing-links/data/wikidata-sparql-2026-12-04.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/concepts-dancing-links/data/wikidata-sparql-2026-12-04.json) (query.wikidata.org, 2026-12-04)) |
