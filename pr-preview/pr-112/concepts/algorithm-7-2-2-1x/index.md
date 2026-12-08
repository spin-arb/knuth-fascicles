# Algorithm 7.2.2.1X (exact cover via dancing links)

> Algorithm X: visit every solution of an exact cover problem by backtracking on the dancing-links representation, branching on an uncovered primary item and trying each option that covers it.

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-112/concepts/algorithm-7-2-2-1x/

Concept `algorithm-7-2-2-1x`, type algorithm.

# Algorithm 7.2.2.1X (exact cover via dancing links)

Algorithm X: visit every solution of an exact cover problem by backtracking on the dancing-links representation, branching on an uncovered primary item and trying each option that covers it.

- **Record**: `algorithm-7-2-2-1x` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/algorithm-7-2-2-1x.toml))
- **Type**: algorithm
- **Aliases**: Algorithm X, DLX1 (Knuth's CWEB implementation)

## Content

Statements in the inventory's own words and notation, each located on a page of its source and carrying its standing and evidence. Formulas and numbers are stated exactly; prose, steps and exercises are summarised, never transcribed.

### What it is

- **contract** ([pf5c](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-112/works/pf5c/) [§7.2.2.1](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-112/works/pf5c/7.2.2.1/), p. 5 (draft pagination); observed): Input: items (primary in the active list) and options in the Table 1 layout. Output: every solution, visited as the options x_0..x_{l-1} chosen at levels 0..l-1; on termination all links are restored.
  Evidence: [fasc5c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-112/sources/#src-fasc5c-ps-gz) p.5

### How it works

- **method** ([pf5c](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-112/works/pf5c/) [§7.2.2.1](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-112/works/pf5c/7.2.2.1/), p. 5 (draft pagination); observed): X2: if no primary item is active, visit. X3: choose an active item i (MRV of exercise 9 recommended). X4: cover(i), x_l \<- first node of i. X5: cover the other items of x_l's option, left to right, and descend. X6: uncover them right to left, advance x_l down i's list. X7: when the list is exhausted, uncover(i). X8: leave the level.
  Evidence: [fasc5c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-112/sources/#src-fasc5c-ps-gz) p.5
- **invariant** ([pf5c](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-112/works/pf5c/) [§7.2.2.1](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-112/works/pf5c/7.2.2.1/), p. 5 (draft pagination); observed): On entry to level l the structure represents exactly the residual problem after choosing x_0..x_{l-1}: active items are the uncovered primary items and each item list holds exactly the compatible options.
  Evidence: [fasc5c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-112/sources/#src-fasc5c-ps-gz) p.5

### Cost and measurements

- **cost** ([pf5c](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-112/works/pf5c/) [§7.2.2.1](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-112/works/pf5c/7.2.2.1/), p. 37 (draft pagination); observed): Running time is typically about 13 mems per update (a cover call or a LEN decrement in hide).
  Evidence: [fasc5c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-112/sources/#src-fasc5c-ps-gz) p.37
- **cost** ([pf5c](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-112/works/pf5c/) [§7.2.2.1](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-112/works/pf5c/7.2.2.1/), p. 38 (draft pagination); observed): Extreme problem (all 2^n - 1 options on n items, solutions = set partitions): x_n = 22 Bell(n) + 12 Gould(n) - (2n/3 - 1)3^n - (5/2)n 2^n - 12n - 5 - 12\[n=1\] - 18\[n=0\] updates, about 29.156 per solution asymptotically (22 + 12 times the Euler-Gompertz constant 0.59634...). Coefficient 2/3 confirmed by research/inventory/concepts-dancing-links/check_formulas.py.
  Evidence: [fasc5c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-112/sources/#src-fasc5c-ps-gz) p.38
- **cost** ([pf5c](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-112/works/pf5c/) [§7.2.2.1](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-112/works/pf5c/7.2.2.1/), p. 39 (draft pagination); observed): Perfect matching on K_{2q+1} (unsolvable): U(2q+1) = 1 + 2q + 4q^2 + 2q U(2q-1), fewer than 8.244 updates per leaf of 2^q q! leaves; on K_{2q}: U(2q) = 1 - 2q + 4q^2 + (2q-1)U(2q-2), fewer than 10.054 updates per matching.
  Evidence: [fasc5c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-112/sources/#src-fasc5c-ps-gz) p.39
- **cost** ([pf5c](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-112/works/pf5c/) [§7.2.2.1](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-112/works/pf5c/7.2.2.1/), p. 39 (draft pagination); observed): Bounded permutations (p_j \<= a_j, a 2DM problem): about 12 updates per solution for a_j = min(j+1, n) (2^{n-1} solutions) and about 4e - 1 ~ 9.87 for a_j = min(2j, n) (exercise 196).
  Evidence: [fasc5c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-112/sources/#src-fasc5c-ps-gz) p.39
- **data** ([pf5c](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-112/works/pf5c/) [§7.2.2.1](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-112/works/pf5c/7.2.2.1/), p. 6 (draft pagination); observed): Langford pairs n = 16 with symmetry removed: 326,721,800 solutions in about 1.13 trillion mems, about 3460 mems per solution (the specialised Algorithm 7.2.2L with exercise 7.2.2-21 needs about 400 G-mems).
  Evidence: [fasc5c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-112/sources/#src-fasc5c-ps-gz) p.6
- **data** ([pf5c](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-112/works/pf5c/) [§7.2.2.1](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-112/works/pf5c/7.2.2.1/), p. 8 (draft pagination); observed): 16 queens: all 14,772,512 solutions in 76 G-mems with items in natural order, 40 G-mems in organ-pipe (centre-first) order, versus 9 G-mems for the bitwise Algorithm 7.2.2W.
  Evidence: [fasc5c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-112/sources/#src-fasc5c-ps-gz) p.8

### Limitations

- **limitation** ([pf5c](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-112/works/pf5c/) [§7.2.2.1](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-112/works/pf5c/7.2.2.1/), p. 18 (draft pagination); observed): Without MRV (always i \<- RLINK(0)) the order of items decides everything: 3 x 20 pentominoes need a 1.5-billion-node tree with cells in row order but 71,191 nodes as 20 x 3; tuned early programs (Fletcher 1965, de Bruijn) beat Algorithm X on small problems, MRV wins as problems grow.
  Evidence: [fasc5c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-112/sources/#src-fasc5c-ps-gz) p.18

### History

- **history** ([pf5c](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-112/works/pf5c/) [§7.2.2.1](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-112/works/pf5c/7.2.2.1/), p. 59 (draft pagination); observed): General exact cover version published in Knuth's 2000 tribute to C. A. R. Hoare (reprinted with additions as Chapter 38 of the book Knuth cites as FGbook); the CWEB program DLX1 (2016, 2017) implements Algorithm 7.2.2.1X.
  Evidence: [fasc5c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-112/sources/#src-fasc5c-ps-gz) p.59; programs.html entry DLX1 ([programs.html](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-112/sources/#src-programs-html); [`research/inventory/initial-research-surface/data/programs-oracle.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/initial-research-surface/data/programs-oracle.tsv))

## Where it is treated

| How | Section |
|---|---|
| defined | pf5c [§7.2.2.1 Dancing links](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-112/works/pf5c/7.2.2.1/) |
| defined | v4b [§7.2.2.1 Dancing links](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-112/works/v4b/7.2.2.1/) |

## Neighbourhood

| Relation | Concept | Standing | Evidence |
|---|---|---|---|
| → solves | [Exact cover problem (XC)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-112/concepts/exact-cover-problem/) | (observed) | pf5c:7.2.2.1 p.5 ([fasc5c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-112/sources/#src-fasc5c-ps-gz)); programs.html entry DLX1 ([programs.html](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-112/sources/#src-programs-html)) |
| → implements | [Dancing links](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-112/concepts/dancing-links/) | (observed) | pf5c:7.2.2.1 pp.4-5 ([fasc5c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-112/sources/#src-fasc5c-ps-gz)) |
| → implements | [Backtrack programming](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-112/concepts/backtracking/) | (observed) | pf5c:7.2.2.1 p.5 ([fasc5c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-112/sources/#src-fasc5c-ps-gz)): levels l with backtrack list x_0..x_T |
| → implements | [MRV heuristic (minimum remaining values)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-112/concepts/mrv-heuristic/) | (observed) | pf5c:7.2.2.1 p.5 step X3 and exercise 9 (p.61, answer p.121) ([fasc5c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-112/sources/#src-fasc5c-ps-gz)) |
| → variant-of | [Algorithm 7.2.2B (Basic backtrack)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-112/concepts/algorithm-7-2-2b/) | (provisional) | pf5c:7.2.2.1 pp.1-6 ([fasc5c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-112/sources/#src-fasc5c-ps-gz)): a backtrack procedure in the framework of Section 7.2.2; Knuth compares it with Algorithms 7.2.2L and 7.2.2W but does not call it a variant of 7.2.2B |
| → attributed-to | `person:donald-e-knuth` (no concept record yet) | (observed) | pf5c:7.2.2.1 p.59 ([fasc5c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-112/sources/#src-fasc5c-ps-gz)): general exact cover version in Knuth's 2000 tribute to Hoare |
| ← has variant | [Algorithm 7.2.2.1C (exact covering with colors)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-112/concepts/algorithm-7-2-2-1c/) | (observed) | pf5c:7.2.2.1 p.26 ([fasc5c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-112/sources/#src-fasc5c-ps-gz)): almost word-for-word identical to Algorithm X |
| ← has variant | [Algorithm 7.2.2.1X$ (min-cost exact cover)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-112/concepts/algorithm-7-2-2-1x-dollar/) | (observed) | pf5c:7.2.2.1 p.48 ([fasc5c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-112/sources/#src-fasc5c-ps-gz)): the min-cost variant of Algorithm X |
| ← analysed by | [Lemma 7.2.2.1D (dominant nodes of a direct-sum search tree)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-112/concepts/lemma-7-2-2-1d/) | (observed) | pf5c:7.2.2.1 pp.40-41 ([fasc5c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-112/sources/#src-fasc5c-ps-gz)) |
| ← analysed by | [Theorem 7.2.2.1E (search-tree size of Algorithm X)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-112/concepts/theorem-7-2-2-1e/) | (observed) | pf5c:7.2.2.1 pp.34-36 ([fasc5c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-112/sources/#src-fasc5c-ps-gz)) |

Outgoing relations (→) are recorded in this concept's record; incoming ones (←) in the other concept's. Dashed lines in the diagram are provisional.

## Errata

Knuth's corrections that the inventory's structured errata rows attach to this concept, summarised in the inventory's own words; the corrections themselves are in his errata files.

| Erratum | Work | Where | Nature | Summary | Standing |
|---|---|---|---|---|---|
| [`err4b.textxt:29`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-112/errata/#err4b-textxt-29) | [v4b](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-112/works/v4b/) | p. 69, line 2 of Algorithm X | algorithm | The opening of Algorithm X now also declares the global variables N, Z, i, j, l and p. | (observed) |
| [`err4b.textxt:65`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-112/errata/#err4b-textxt-65) | [v4b](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-112/works/v4b/) | p. 176, in exercise 399 | exercise | Raises the rating of exercise 399 from 22 to 23 and refers it to Algorithm X instead of Algorithm C. | (observed) |
| [`err4b.textxt:139`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-112/errata/#err4b-textxt-139) | [v4b](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-112/works/v4b/) | p. 459, line 13 of answer 151 | cross-ref | Answer 151 now cites exercise 413 alongside Algorithm X. | (observed) |
| [`err4b.textxt:177`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-112/errata/#err4b-textxt-177) | [v4b](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-112/works/v4b/) | p. 509, and 510, replacement for answer 336 | answer | Replaces answer 336 with P. Weigel's model of the dowelled pieces (cubie primary items, dowel secondary items, 192 options): Algorithm X finds 24 solutions, all equivalent by rotation, and the model shows a further drilling property noted by the puzzle's designer. | (observed) |
| [`err4b.textxt:188`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-112/errata/#err4b-textxt-188) | [v4b](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-112/works/v4b/) | p. 533, at the beginning of answer 400 | answer | Answer 400 now says Algorithm X solves the 2048 problems almost instantly. | (observed) |
| [`err4b.textxt:190`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-112/errata/#err4b-textxt-190) | [v4b](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-112/works/v4b/) | p. 533, replacement for answer 402 | answer | Replaces answer 402: how the puzzle was made, the size of its exact-cover formulation, how much preprocessing by Algorithm P shrinks it, and the costs and search-tree sizes of Algorithms P and X with and without preprocessing. | (observed) |
| [`err4b.textxt:191`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-112/errata/#err4b-textxt-191) | [v4b](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-112/works/v4b/) | p. 533, replacement for answer 403 | answer | Replaces answer 403 with F. Stappers's puzzle matching 42 digits of pi, and a workaround (treating a row as a clueless cage) that lets Algorithm X solve it cheaply. | (observed) |
| [`err4f5.textxt:118`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-112/errata/#err4f5-textxt-118) | [v4f5](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-112/works/v4f5/) | p. 226, line 2 of answer 12 | wording | Answer 12, line 2: quotes the printed NAME(TOP(q)) output form. | (observed) |
| [`err4f5.textxt:124`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-112/errata/#err4f5-textxt-124) | [v4f5](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-112/works/v4f5/) | p. 234, replacement for answer 52 | answer | Replaces answer 52 (Stappers): the hardest 'world's hardest sudoku' by Algorithm X tree size, with estimated search-tree size and running time. | (observed) |
| [`err4f5.textxt:43`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-112/errata/#err4f5-textxt-43) | [v4f5](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-112/works/v4f5/) | p. 66, first line of cover$(i)$ | wording | First line of the cover(i) routine: rewords the note on local variables (undeclared variables like p, l, r are local). | (provisional) |
| [`err4f6.textxt:210`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-112/errata/#err4f6-textxt-210) | [v4f6](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-112/works/v4f6/) | p. 291, last lines of answer 525 | history | Replaces the closing remark of answer 525: the instance that defeated all SAT solvers in the 2014 competition is a 3D-matching problem that dancing links (Algorithm 7.2.2.1X) solves almost instantly. | (observed) |

## Research

Investigations whose working records this concept's record cites as evidence: their findings, checks and executable tools. They are independent research, kept apart from Knuth's text and from the canonical records.

| Investigation | Record | Findings | Tools |
|---|---|---|---|
| [printed-facets-second-reader: second reading of the facets on printed-work concepts](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-112/research/crosswalk/printed-facets-second-reader/) | `research/crosswalk/printed-facets-second-reader/` | 3 observation, 1 counterexample, 1 obstruction | 2 |
| [concepts-dancing-links](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-112/research/inventory/concepts-dancing-links/) | `research/inventory/concepts-dancing-links/` | 4 observation, 1 operation, 1 obstruction, 1 conjecture, 1 unknown | – |
| [initial-research-surface](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-112/research/inventory/initial-research-surface/) | `research/inventory/initial-research-surface/` | 23 observation, 5 operation, 4 oracle, 4 counterexample, 3 conjecture, 2 obstruction, 1 unknown | 5 |

## Classifications

| Scheme | Code | Match | Standing | Evidence |
|---|---|---|---|---|
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-112/classifications/msc2020/) | [`68R05`](https://zbmath.org/classification/?q=cc%3A68R05) Combinatorics in computer science | broader external class | (observed) | code and label 'Combinatorics in computer science' verified in MSC_2020.csv (sha256 f7c88935...d3c78c, msc2020.org, retrieved 2026-12-04); placement is a classification judgement; second reading 2026-12-08: code re-read in the authority (MSC_2020.csv sha256 f7c889354c20…, fetched afresh, digest checked); match judged agree ([`research/crosswalk/printed-facets-second-reader/data/judgements.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/printed-facets-second-reader/data/judgements.tsv)) |
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-112/classifications/msc2020/) | [`05B40`](https://zbmath.org/classification/?q=cc%3A05B40) Combinatorial aspects of packing and covering | related | (observed) | code and label 'Combinatorial aspects of packing and covering' verified in MSC_2020.csv (sha256 f7c88935...d3c78c, msc2020.org, retrieved 2026-12-04); placement is a classification judgement; second reading 2026-12-08: code re-read in the authority (MSC_2020.csv sha256 f7c889354c20…, fetched afresh, digest checked); match judged agree ([`research/crosswalk/printed-facets-second-reader/data/judgements.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/printed-facets-second-reader/data/judgements.tsv)) |
| [Wikidata](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-112/classifications/wikidata/) | [`Q6424025`](https://www.wikidata.org/wiki/Q6424025) | exact match | (observed) | Wikidata Q6424025 rev 2570665542 ([`research/inventory/concepts-dancing-links/data/wikidata-sparql-2026-12-04.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/concepts-dancing-links/data/wikidata-sparql-2026-12-04.json) (query.wikidata.org, 2026-12-04)): label 'Knuth's Algorithm X', description 'Algorithm for exact cover problem' |
| [Wikipedia](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-112/classifications/wikipedia/) | [`en:Knuth's_Algorithm_X`](https://en.wikipedia.org/wiki/Knuth's_Algorithm_X) | exact match | (observed) | enwiki sitelink 'Knuth's Algorithm X' of Wikidata Q6424025 ([`research/inventory/concepts-dancing-links/data/wikidata-sparql-2026-12-04.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/concepts-dancing-links/data/wikidata-sparql-2026-12-04.json) (query.wikidata.org, 2026-12-04)) |
