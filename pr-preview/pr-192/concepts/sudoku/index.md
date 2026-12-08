# Sudoku (as exact cover)

> Sudoku as an exact cover problem: 729 options over 324 items (cell, row-digit, column-digit, box-digit); Algorithm X with MRV performs the human 'naked single' and 'hidden single' deductions automatically.

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-192/concepts/sudoku/

Concept `sudoku`, type puzzle.

# Sudoku (as exact cover)

Sudoku as an exact cover problem: 729 options over 324 items (cell, row-digit, column-digit, box-digit); Algorithm X with MRV performs the human 'naked single' and 'hidden single' deductions automatically.

- **Record**: `sudoku` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/sudoku.toml))
- **Type**: puzzle
- **Aliases**: sudoku square, Number Place, Su Doku, jigsaw sudoku (variant), gerechte design (prehistory)

## Content

Statements in the inventory's own words and notation, each located on a page of its source and carrying its standing and evidence. Formulas and numbers are stated exactly; prose, steps and exercises are summarised, never transcribed.

### What it is

- **definition** ([pf5c](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-192/works/pf5c/) [§7.2.2.1](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-192/works/pf5c/7.2.2.1/), p. 10 (draft pagination); observed): A sudoku square is a 9 x 9 array, divided into 3 x 3 boxes, filled with 1..9 so that every row, column and box contains each digit exactly once (equivalently at least once, or at most once); a puzzle asks to complete a partial square.
  Evidence: [fasc5c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-192/sources/#src-fasc5c-ps-gz) p.10

### How it works

- **construction** ([pf5c](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-192/works/pf5c/) [§7.2.2.1](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-192/works/pf5c/7.2.2.1/), p. 10 (draft pagination); observed): With rows, columns and boxes numbered 0..8: options 'p_ij r_ik c_jk b_xk' for 0 \<= i, j \< 9, 1 \<= k \<= 9, x = 3 floor(i/3) + floor(j/3); 729 options, 324 items; option (i,j,k) is chosen iff s_ij = k. Clues remove their items and every option meeting them (p.11).
  Evidence: [fasc5c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-192/sources/#src-fasc5c-ps-gz) p.10
- **construction** ([pf5c](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-192/works/pf5c/) [§7.2.2.1](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-192/works/pf5c/7.2.2.1/), p. 14 (draft pagination); observed): Jigsaw (geometric, polyomino, squiggly) sudoku: the same options with x(i,j) an irregular region map; invented by J. Mark Thompson (GAMES World of Puzzles, 1996, as 'Latin Squares').
  Evidence: [fasc5c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-192/sources/#src-fasc5c-ps-gz) p.14

### Results

- **theorem** ([pf5c](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-192/works/pf5c/) [§7.2.2.1](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-192/works/pf5c/7.2.2.1/), p. 38 (draft pagination); observed): Sudoku is an X4C problem (every option has 4 items) and a 4DM problem (p.39).
  Evidence: [fasc5c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-192/sources/#src-fasc5c-ps-gz) p.38

### Cost and measurements

- **data** ([pf5c](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-192/works/pf5c/) [§7.2.2.1](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-192/works/pf5c/7.2.2.1/), p. 13 (draft pagination); observed): Puzzle (b), 17 clues: 307 options, an 89-node search tree, about 250 kilomems to initialise and 50 more to solve; with only the cell items primary the tree has 41,877 nodes. Among several dozen published puzzles, about 70% needed no branching, 10% more than 100 nodes, none more than 282.
  Evidence: [fasc5c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-192/sources/#src-fasc5c-ps-gz) p.13
- **data** ([pf5c](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-192/works/pf5c/) [§7.2.2.1](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-192/works/pf5c/7.2.2.1/), p. 12 (draft pagination); observed): Every uniquely solvable puzzle has at least 17 clues (G. McGuire, B. Tugemann, G. Civario, Experimental Mathematics 23 (2014), 190-217, about 3.6 seconds per square); there are exactly 5,472,730,538 nonisomorphic sudoku squares (established in Section 7.2.3).
  Evidence: [fasc5c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-192/sources/#src-fasc5c-ps-gz) p.12

### Examples

- **example** ([pf5c](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-192/works/pf5c/) [§7.2.2.1](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-192/works/pf5c/7.2.2.1/), p. 11 (draft pagination); observed): Length-1 item lists are forced moves: a cell item with one option is a naked single, a row/column/box item with one option a hidden single; puzzle (a), with 32 clues, is solved by naked singles alone if cell items come first.
  Evidence: [fasc5c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-192/sources/#src-fasc5c-ps-gz) p.11

### History

- **history** ([pf5c](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-192/works/pf5c/) [§7.2.2.1](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-192/works/pf5c/7.2.2.1/), p. 10 (draft pagination); observed): Howard Garns's 'Number Place' (Dell Pencil Puzzles & Word Games #16, May 1979); named Su Doku by Nikoli in 1984; Walter Behrens's 1956 'gerechte' latin squares for crop trials contain the earliest known published sudoku solution (pp.14-15).
  Evidence: [fasc5c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-192/sources/#src-fasc5c-ps-gz) p.10

## Where it is treated

| How | Section |
|---|---|
| defined | pf5c [§7.2.2.1 Dancing links](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-192/works/pf5c/7.2.2.1/) |
| defined | v4f5 [§7.2.2.1 Dancing links](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-192/works/v4f5/7.2.2.1/) |
| defined | v4b [§7.2.2.1 Dancing links](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-192/works/v4b/7.2.2.1/) |

## Neighbourhood

| Relation | Concept | Standing | Evidence |
|---|---|---|---|
| → exemplifies | [Exact cover problem (XC)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-192/concepts/exact-cover-problem/) | (observed) | pf5c:7.2.2.1 pp.10-13 ([fasc5c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-192/sources/#src-fasc5c-ps-gz)) |
| → exemplifies | [MRV heuristic (minimum remaining values)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-192/concepts/mrv-heuristic/) | (observed) | pf5c:7.2.2.1 p.13 ([fasc5c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-192/sources/#src-fasc5c-ps-gz)): forced moves arise from length-1 lists |
| → counts | `oeis:A109741` (no concept record yet) | (observed) | pf5c:7.2.2.1 p.12 (5,472,730,538 nonisomorphic squares); OEIS A109741 'Number of inequivalent (completed) n^2 X n^2 sudokus', term a(3) = 5472730538 (oeis.org JSON, 2026-12-04) |
| → attributed-to | `person:howard-garns` (no concept record yet) | (observed) | pf5c:7.2.2.1 p.10 ([fasc5c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-192/sources/#src-fasc5c-ps-gz)) |

Outgoing relations (→) are recorded in this concept's record; incoming ones (←) in the other concept's. Dashed lines in the diagram are provisional.

## Errata

Knuth's corrections that the inventory's structured errata rows attach to this concept, summarised in the inventory's own words; the corrections themselves are in his errata files.

| Erratum | Work | Where | Nature | Summary | Standing |
|---|---|---|---|---|---|
| [`err4b.textxt:129`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-192/errata/#err4b-textxt-129) | [v4b](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-192/works/v4b/) | p. 444, replacement for answer 114 | answer | Replaces answer 114 with P. Weigel's improved encoding of sudoku symmetry under a permutation alpha, with permutation items and secondary items; with transposition Algorithm C finds 30,258,432 solutions (first counted by E. Russell in 2005). | (observed) |
| [`err4f5.textxt:124`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-192/errata/#err4f5-textxt-124) | [v4f5](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-192/works/v4f5/) | p. 234, replacement for answer 52 | answer | Replaces answer 52 (Stappers): the hardest 'world's hardest sudoku' by Algorithm X tree size, with estimated search-tree size and running time. | (observed) |
| [`err4f5.textxt:126`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-192/errata/#err4f5-textxt-126) | [v4f5](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-192/works/v4f5/) | p. 237, bottom line | answer | Bottom line of page 237: swap D and U in the top row of the SUDOKU answer. | (observed) |
| [`err4f5.textxt:63`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-192/errata/#err4f5-textxt-63) | [v4f5](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-192/works/v4f5/) | p. 127, last sentence of exercise 53 | exercise | Exercise 53: makes the final request precise: show that exactly 13 essentially different 4-clue shidoku puzzles have a unique solution. | (observed) |
| [`err4f5.textxt:64`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-192/errata/#err4f5-textxt-64) | [v4f5](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-192/works/v4f5/) | p. 127, line 1 of exercise 57 | math | Exercise 57: a count stated as exactly 27 becomes 'at most'. | (observed) |
| [`err4f6.textxt:100`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-192/errata/#err4f6-textxt-100) | [v4f6](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-192/works/v4f6/) | p. 183, row 16, column 39 of the big matrix in exercise 518 | math | Corrects one digit (0 to 2) at row 16, column 39 of the large matrix in exercise 518. | (observed) |
| [`err4f6.textxt:101`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-192/errata/#err4f6-textxt-101) | [v4f6](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-192/works/v4f6/) | p. 183, line 2 of exercise {518(a)} | notation | Renames three variables on line 2 of exercise 518(a): r, s, t become p, q, r. | (observed) |
| [`err4f6.textxt:140`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-192/errata/#err4f6-textxt-140) | [v4f6](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-192/works/v4f6/) | p. 225, in answer 212 | notation | In answer 212, 'of the rows' becomes 'with options' and the pointer to the sudoku discussion in Section 7.2.2.1 is dropped. | (observed) |

## Research

Investigations whose working records this concept's record cites as evidence: their findings, checks and executable tools. They are independent research, kept apart from Knuth's text and from the canonical records.

| Investigation | Record | Findings | Tools |
|---|---|---|---|
| [concepts-dancing-links](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-192/research/inventory/concepts-dancing-links/) | `research/inventory/concepts-dancing-links/` | 4 observation, 1 operation, 1 obstruction, 1 conjecture, 1 unknown | – |
| [printed-pf5-pf6-concept-locators](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-192/research/inventory/printed-pf5-pf6-concept-locators/) | `research/inventory/printed-pf5-pf6-concept-locators/` | 3  | 2 |

## Classifications

| Scheme | Code | Match | Standing | Evidence |
|---|---|---|---|---|
| [OEIS](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-192/classifications/oeis/) | [`A109741`](https://oeis.org/A109741) | related | (observed) | oeis.org entry JSON fetched 2026-12-04: 'Number of inequivalent (completed) n^2 X n^2 sudokus (or Sudokus)', data 1, 1, 2, 5472730538 agrees with p.12 |
| [OEIS](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-192/classifications/oeis/) | [`A107739`](https://oeis.org/A107739) | related | (observed) | oeis.org entry JSON fetched 2026-12-04: 'Number of (completed) sudokus (or Sudokus) of size n^2 X n^2' (total count; not printed in pf5c pp.1-60) |
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-192/classifications/msc2020/) | [`05B15`](https://zbmath.org/classification/?q=cc%3A05B15) Orthogonal arrays, Latin squares, Room squares | broader external class | (observed) | code and label 'Orthogonal arrays, Latin squares, Room squares' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…); basis read on pf5c ([fasc5c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-192/sources/#src-fasc5c-ps-gz), sha256 1d0cb9e9…) p.10: a sudoku square is a 9 x 9 array with each digit once in every row, column and box: a Latin square with box constraints; match strength is a classification judgement, agreed by a second reader (second reading 2026-12-08, [`research/crosswalk/pf5c-facets-second-reader`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf5c-facets-second-reader)) |
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-192/classifications/msc2020/) | [`00A08`](https://zbmath.org/classification/?q=cc%3A00A08) Recreational mathematics | related | (observed) | code and label 'Recreational mathematics' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…); basis read on pf5c ([fasc5c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-192/sources/#src-fasc5c-ps-gz), sha256 1d0cb9e9…) p.10: sudoku ranks among the most popular recreations of all time; match strength is a classification judgement, agreed by a second reader (second reading 2026-12-08, [`research/crosswalk/pf5c-facets-second-reader`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf5c-facets-second-reader)) |
| [Wikidata](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-192/classifications/wikidata/) | [`Q44914`](https://www.wikidata.org/wiki/Q44914) | close match | (observed) | Wikidata Q44914 rev 2558013907 ([`research/inventory/concepts-dancing-links/data/wikidata-sparql-2026-12-04.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/concepts-dancing-links/data/wikidata-sparql-2026-12-04.json) (query.wikidata.org, 2026-12-04)): label 'sudoku', description 'logic-based number-placement puzzle'; the puzzle in general, this record its exact cover formulation |
| [Wikipedia](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-192/classifications/wikipedia/) | [`en:Sudoku`](https://en.wikipedia.org/wiki/Sudoku) | close match | (observed) | enwiki sitelink 'Sudoku' of Wikidata Q44914 ([`research/inventory/concepts-dancing-links/data/wikidata-sparql-2026-12-04.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/concepts-dancing-links/data/wikidata-sparql-2026-12-04.json) (query.wikidata.org, 2026-12-04)) |
