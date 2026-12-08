# Algorithm 7.2.2.1C (exact covering with colors)

> Algorithm C: Algorithm X extended to colours, visiting every solution of an XCC problem by 'committing' coloured secondary items (purifying their lists) instead of covering them.

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-146/concepts/algorithm-7-2-2-1c/

Concept `algorithm-7-2-2-1c`, type algorithm.

# Algorithm 7.2.2.1C (exact covering with colors)

Algorithm C: Algorithm X extended to colours, visiting every solution of an XCC problem by 'committing' coloured secondary items (purifying their lists) instead of covering them.

- **Record**: `algorithm-7-2-2-1c` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/algorithm-7-2-2-1c.toml))
- **Type**: algorithm
- **Aliases**: Algorithm C, DLX2 (Knuth's CWEB implementation)

## Content

Statements in the inventory's own words and notation, each located on a page of its source and carrying its standing and evidence. Formulas and numbers are stated exactly; prose, steps and exercises are summarised, never transcribed.

### What it is

- **contract** ([pf5c](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-146/works/pf5c/) [§7.2.2.1](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-146/works/pf5c/7.2.2.1/), p. 26 (draft pagination); observed): Input: an XCC problem in the Table 2 layout (Table 1 plus a COLOR field: c \> 0 for an explicit colour, 0 otherwise; header colours unused, spacer colours nonnegative). Output: every solution, as for Algorithm X.
  Evidence: [fasc5c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-146/sources/#src-fasc5c-ps-gz) p.26

### How it works

- **method** ([pf5c](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-146/works/pf5c/) [§7.2.2.1](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-146/works/pf5c/7.2.2.1/), p. 26 (draft pagination); observed): Steps C1-C8 match X1-X8 except that C5 commits each other item of the chosen option and C6 uncommits in reverse. commit(p, j): cover'(j) if COLOR(p) = 0, purify(p) if COLOR(p) \> 0. purify(p): for every node q in the list of item TOP(p), set COLOR(q) \<- -1 if it has p's colour, else hide'(q). unpurify restores colour c or unhides, walking upward.
  Evidence: [fasc5c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-146/sources/#src-fasc5c-ps-gz) p.26
- **method** ([pf5c](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-146/works/pf5c/) [§7.2.2.1](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-146/works/pf5c/7.2.2.1/), p. 26 (draft pagination); observed): cover', hide', uncover', unhide' are the operations of Algorithm X except that hide'/unhide' skip nodes with COLOR \< 0, so a list already purified is not purged again.
  Evidence: [fasc5c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-146/sources/#src-fasc5c-ps-gz) p.26
- **invariant** ([pf5c](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-146/works/pf5c/) [§7.2.2.1](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-146/works/pf5c/7.2.2.1/), p. 25 (draft pagination); observed): After committing, every secondary item fixed to colour c by a chosen option has only colour-c options left, marked COLOR = -1 (nodes already known correct, except hidden ones); uncoloured secondary items are covered outright.
  Evidence: [fasc5c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-146/sources/#src-fasc5c-ps-gz) p.25

### Results

- **theorem** ([pf5c](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-146/works/pf5c/) [§7.2.2.1](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-146/works/pf5c/7.2.2.1/), p. 26 (draft pagination); observed): Algorithm C is almost word-for-word identical to Algorithm X, and solves every XCC problem, hence every CSP (p.28).
  Evidence: [fasc5c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-146/sources/#src-fasc5c-ps-gz) p.26

### Cost and measurements

- **data** ([pf5c](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-146/works/pf5c/) [§7.2.2.1](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-146/works/pf5c/7.2.2.1/), p. 27 (draft pagination); observed): MacMahon's 24 triangles in a hexagon with all-white boundary: all solutions in 5.2 G-mems once hexagon symmetry (fixing the all-white triangle) and colour symmetry (exercise 122) are removed.
  Evidence: [fasc5c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-146/sources/#src-fasc5c-ps-gz) p.27

### History

- **history** ([pf5c](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-146/works/pf5c/) [§7.2.2.1](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-146/works/pf5c/7.2.2.1/), p. 59 (draft pagination); observed): Knuth extended Algorithm X to Algorithm C in November 2000 while thinking about two-dimensional de Bruijn sequences; CWEB program DLX2 (2016) implements it.
  Evidence: [fasc5c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-146/sources/#src-fasc5c-ps-gz) p.59; programs.html entry DLX2 ([programs.html](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-146/sources/#src-programs-html); [`research/inventory/initial-research-surface/data/programs-oracle.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/initial-research-surface/data/programs-oracle.tsv))

## Where it is treated

| How | Section |
|---|---|
| defined | pf5c [§7.2.2.1 Dancing links](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-146/works/pf5c/7.2.2.1/) |
| defined | v4b [§7.2.2.1 Dancing links](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-146/works/v4b/7.2.2.1/) |

## Neighbourhood

| Relation | Concept | Standing | Evidence |
|---|---|---|---|
| → solves | [Exact covering with colors (XCC)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-146/concepts/xcc-problem/) | (observed) | pf5c:7.2.2.1 p.26 ([fasc5c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-146/sources/#src-fasc5c-ps-gz)) |
| → variant-of | [Algorithm 7.2.2.1X (exact cover via dancing links)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-146/concepts/algorithm-7-2-2-1x/) | (observed) | pf5c:7.2.2.1 p.26 ([fasc5c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-146/sources/#src-fasc5c-ps-gz)): almost word-for-word identical to Algorithm X |
| → implements | [Dancing links](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-146/concepts/dancing-links/) | (observed) | pf5c:7.2.2.1 pp.25-26 ([fasc5c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-146/sources/#src-fasc5c-ps-gz)); programs.html entry DLX2 ([programs.html](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-146/sources/#src-programs-html)) |
| → implements | [MRV heuristic (minimum remaining values)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-146/concepts/mrv-heuristic/) | (observed) | pf5c:7.2.2.1 p.26 step C3 ([fasc5c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-146/sources/#src-fasc5c-ps-gz)) |
| → solves | [Exact cover problem (XC)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-146/concepts/exact-cover-problem/) | (observed) | pf5c:7.2.2.1 p.24 ([fasc5c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-146/sources/#src-fasc5c-ps-gz)): XC is a special case of XCC |
| ← has variant | [Algorithm 7.2.2.1C$ (min-cost covers)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-146/concepts/algorithm-7-2-2-1c-dollar/) | (observed) | pf5c:7.2.2.1 p.52 ([fasc5c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-146/sources/#src-fasc5c-ps-gz)); programs.html entry DLX5 ([programs.html](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-146/sources/#src-programs-html); [`research/inventory/initial-research-surface/data/programs-oracle.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/initial-research-surface/data/programs-oracle.tsv)): extension to min-cost covers |
| ← has variant | [Algorithm 7.2.2.1M (covering with multiplicities and colors)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-146/concepts/algorithm-7-2-2-1m/) | (observed) | pf5c:7.2.2.1 p.33 ([fasc5c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-146/sources/#src-fasc5c-ps-gz)): extends Algorithms X and C |
| ← has variant | [Algorithm 7.2.2.1Z (dancing with ZDDs)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-146/concepts/algorithm-7-2-2-1z/) | (observed) | pf5c:7.2.2.1 p.56 ([fasc5c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-146/sources/#src-fasc5c-ps-gz)): every step slightly different from the corresponding step of C; only Z2 substantially |
| ← has variant | [Algorithm C (Exact covering with colors, dancing cells)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-146/concepts/algorithm-7-2-2-3c/) | (observed) | pf7a p.63 (same conventions, sparse sets instead of linked lists) ([fasc7a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-146/sources/#src-fasc7a-ps-gz)) |

Outgoing relations (→) are recorded in this concept's record; incoming ones (←) in the other concept's. Dashed lines in the diagram are provisional.

## Errata

Knuth's corrections that the inventory's structured errata rows attach to this concept, summarised in the inventory's own words; the corrections themselves are in his errata files.

| Erratum | Work | Where | Nature | Summary | Standing |
|---|---|---|---|---|---|
| [`err4b.textxt:65`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-146/errata/#err4b-textxt-65) | [v4b](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-146/works/v4b/) | p. 176, in exercise 399 | exercise | Raises the rating of exercise 399 from 22 to 23 and refers it to Algorithm X instead of Algorithm C. | (observed) |
| [`err4b.textxt:129`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-146/errata/#err4b-textxt-129) | [v4b](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-146/works/v4b/) | p. 444, replacement for answer 114 | answer | Replaces answer 114 with P. Weigel's improved encoding of sudoku symmetry under a permutation alpha, with permutation items and secondary items; with transposition Algorithm C finds 30,258,432 solutions (first counted by E. Russell in 2005). | (observed) |
| [`err4b.textxt:144`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-146/errata/#err4b-textxt-144) | [v4b](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-146/works/v4b/) | p. 463, replacement for answer 171 | answer | Replaces answer 171 with an XCC formulation for labelling the Petersen graph's ten vertices with words, notes the 120-fold symmetry and how to break it, and reports two solutions in WORDS(834). | (observed) |
| [`err4f5.textxt:119`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-146/errata/#err4f5-textxt-119) | [v4f5](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-146/works/v4f5/) | p. 226, append new paragraph to answer 12 | answer | Answer 12: new paragraph extending the printout to colours for Algorithm C. | (observed) |
| [`err4f5.textxt:131`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-146/errata/#err4f5-textxt-131) | [v4f5](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-146/works/v4f5/) | p. 241, in the table for answer 80, to match page 87 | table | Table in answer 80: LEN(x) also names TOP(x), and COLOR entries for six spacer nodes should be zero, to match page 87. | (observed) |
| [`err4f5.textxt:48`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-146/errata/#err4f5-textxt-48) | [v4f5](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-146/works/v4f5/) | p. 87, line 4 after {\eq(49)} | cross-ref | Line 4 after (49): a field is never examined except in printouts (pointing to answer 12). | (observed) |
| [`err4f5.textxt:49`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-146/errata/#err4f5-textxt-49) | [v4f5](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-146/works/v4f5/) | p. 87, line 7 of Table 2 | table | Table 2, line 7: the LEN(x) row label also names TOP(x). | (observed) |
| [`err4f5.textxt:50`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-146/errata/#err4f5-textxt-50) | [v4f5](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-146/works/v4f5/) | p. 87, new line for nodes $x=0, 1, 2, 3, 4, 5, 6$ in Table 2 | table | Table 2: adds a COLOR(x) row for header nodes 0-6 (dashes, with 0 for node 6). | (observed) |
| [`err4f5.textxt:51`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-146/errata/#err4f5-textxt-51) | [v4f5](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-146/works/v4f5/) | p. 88, in first line of {\eq(55)} | algorithm | Equation (55), first line: adds setting COLOR(i) to c before following DLINK(i). | (observed) |
| [`err4f5.textxt:52`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-146/errata/#err4f5-textxt-52) | [v4f5](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-146/works/v4f5/) | p. 88, third line of step C5 | wording | Algorithm C step C5: 'covers' becomes 'commits'. | (observed) |
| [`err4f5.textxt:53`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-146/errata/#err4f5-textxt-53) | [v4f5](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-146/works/v4f5/) | p. 88, third line of step C6 | wording | Algorithm C step C6: 'uncovers' becomes 'uncommits'. | (observed) |

## Research

Investigations whose working records this concept's record cites as evidence: their findings, checks and executable tools. They are independent research, kept apart from Knuth's text and from the canonical records.

| Investigation | Record | Findings | Tools |
|---|---|---|---|
| [wikidata-oeis-7-2-2-backtracking](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-146/research/crosswalk/wikidata-oeis-7-2-2-backtracking/) | `research/crosswalk/wikidata-oeis-7-2-2-backtracking/` | 5 observation, 1 obstruction | 7 |
| [initial-research-surface](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-146/research/inventory/initial-research-surface/) | `research/inventory/initial-research-surface/` | 23 observation, 5 operation, 4 oracle, 4 counterexample, 3 conjecture, 2 obstruction, 1 unknown | 5 |

## Classifications

| Scheme | Code | Match | Standing | Evidence |
|---|---|---|---|---|
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-146/classifications/msc2020/) | [`68R05`](https://zbmath.org/classification/?q=cc%3A68R05) Combinatorics in computer science | broader external class | (observed) | code and label 'Combinatorics in computer science' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…); basis read on pf5c ([fasc5c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-146/sources/#src-fasc5c-ps-gz), sha256 1d0cb9e9…) p.26: Algorithm C (Exact covering with colors) visits all solutions of an XCC problem: a combinatorial algorithm; match strength is a classification judgement, agreed by a second reader (second reading 2026-12-08, [`research/crosswalk/pf5c-facets-second-reader`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf5c-facets-second-reader)) |
| [Wikidata](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-146/classifications/wikidata/) | [`Q6424025`](https://www.wikidata.org/wiki/Q6424025) | related | (observed) | item Q6424025, Knuth's Algorithm X: Algorithm for exact cover problem (enwiki 'Knuth's Algorithm X', rev 2570665542), in the saved Special:EntityData answer ([`research/crosswalk/wikidata-oeis-7-2-2-backtracking/data/items-20261208.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-oeis-7-2-2-backtracking/data/items-20261208.json)); basis read on pf5c ([fasc5c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-146/sources/#src-fasc5c-ps-gz), sha256 1d0cb9e9…) p.28: 'Algorithm C — which extends Algorithm X and solves arbitrary XCC problems'; an extension of the item's algorithm, so related; match strength is a classification judgement, agreed by a second reader (second reading 2026-12-08, [`research/crosswalk/pf5c-facets-second-reader`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf5c-facets-second-reader)) |
| [Wikipedia](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-146/classifications/wikipedia/) | [`en:Knuth's_Algorithm_X`](https://en.wikipedia.org/wiki/Knuth's_Algorithm_X) | related | (observed) | article title is the enwiki sitelink of Q6424025 in the saved Special:EntityData answer ([`research/crosswalk/wikidata-oeis-7-2-2-backtracking/data/items-20261208.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-oeis-7-2-2-backtracking/data/items-20261208.json)); basis read on pf5c ([fasc5c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-146/sources/#src-fasc5c-ps-gz), sha256 1d0cb9e9…) p.28: as for the Wikidata facet: Algorithm C extends Algorithm X; match strength is a classification judgement, agreed by a second reader (second reading 2026-12-08, [`research/crosswalk/pf5c-facets-second-reader`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf5c-facets-second-reader)) |
