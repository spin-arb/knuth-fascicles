# Algorithm 7.2.2.1M (covering with multiplicities and colors)

> Algorithm M: dancing links for MCC problems; each level picks only the first of the options an item will use, 'tweaking' skipped options out of the item's list instead of making a combinatorial branch.

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/concepts/algorithm-7-2-2-1m/

Concept `algorithm-7-2-2-1m`, type algorithm.

# Algorithm 7.2.2.1M (covering with multiplicities and colors)

Algorithm M: dancing links for MCC problems; each level picks only the first of the options an item will use, 'tweaking' skipped options out of the item's list instead of making a combinatorial branch.

- **Record**: `algorithm-7-2-2-1m` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/algorithm-7-2-2-1m.toml))
- **Type**: algorithm
- **Aliases**: Algorithm M, DLX3 (Knuth's CWEB implementation)

## Content

Statements in the inventory's own words and notation, each located on a page of its source and carrying its standing and evidence. Formulas and numbers are stated exactly; prose, steps and exercises are summarised, never transcribed.

### What it is

- **contract** ([pf5c](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/works/pf5c/) [§7.2.2.1](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/works/pf5c/7.2.2.1/), p. 33 (draft pagination); observed): Input: an MCC problem; each primary item p gets SLACK(p) = v - u (fixed) and BOUND(p) = v (decremented as options are chosen) for its interval \[u..v\]. Output: every solution. Algorithms X and C are the case u = v = 1.
  Evidence: [fasc5c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/sources/#src-fasc5c-ps-gz) p.33

### How it works

- **method** ([pf5c](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/works/pf5c/) [§7.2.2.1](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/works/pf5c/7.2.2.1/), p. 31 (draft pagination); observed): To choose k of an item's t options without a C(t,k)-way branch, each branch picks only the first option to be used; the item stays active and the residual problem asks for the rest from later options in its list (k = 3, t = 5: a 3-way branch on a, b, c).
  Evidence: [fasc5c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/sources/#src-fasc5c-ps-gz) p.31
- **method** ([pf5c](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/works/pf5c/) [§7.2.2.1](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/works/pf5c/7.2.2.1/), p. 32 (draft pagination); observed): tweak(x, p), for x = DLINK(p): hide'(x), unlink x from the top of p's list, LEN(p) \<- LEN(p) - 1. untweak(l) restores every option tweaked at level l from FT\[l\], the first tweak of that level, walking the surviving DLINKs, resetting ULINKs, unhiding in the same order as hiding and adding back to LEN. For multiplicity 0..1 the item is covered by cover'(p) and tweak'/untweak' omit hide/unhide, untweak' ending with uncover'(p) (p.33).
  Evidence: [fasc5c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/sources/#src-fasc5c-ps-gz) p.32
- **method** ([pf5c](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/works/pf5c/) [§7.2.2.1](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/works/pf5c/7.2.2.1/), p. 33 (draft pagination); observed): M3 chooses i and goes to M9 if theta_i = 0; M4 decrements BOUND(i), covering i if it reaches 0, and records FT\[l\]; M5 gives up when LEN(i) \<= BOUND(i) - SLACK(i), otherwise tweaks x_l, or, once i's options are exhausted with BOUND(i) != 0, deactivates i to explore solutions using no more of them; M6 decrements BOUND of the option's other primary items (covering at 0) and commits its secondary items; M7 reverses; M8 restores i by uncover or untweak; M9 reactivates a deactivated item.
  Evidence: [fasc5c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/sources/#src-fasc5c-ps-gz) p.33

### Results

- **formula** ([pf5c](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/works/pf5c/) [§7.2.2.1, answers](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/works/pf5c/7.2.2.1/exercises/), p. 167 (draft pagination); observed): Branching degree (answer 166): theta_p = (LEN(p) + 1) monus (BOUND(p) monus SLACK(p)), where x monus y = max(x - y, 0); Knuth's MRV for M breaks ties by smaller SLACK, then larger LEN, and prefers the longer list when theta and SLACK = 0 tie.
  Evidence: [fasc5c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/sources/#src-fasc5c-ps-gz) p.167

### Limitations

- **limitation** ([pf5c](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/works/pf5c/) [§7.2.2.1](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/works/pf5c/7.2.2.1/), p. 31 (draft pagination); observed): With letter-counting items the plain MRV branches uselessly on binary counters; the nonsharp preference heuristic (exercise 10) is needed so that 1000-way branches on words come first.
  Evidence: [fasc5c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/sources/#src-fasc5c-ps-gz) p.31
- **limitation** ([pf5c](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/works/pf5c/) [§7.2.2.1](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/works/pf5c/7.2.2.1/), p. 60 (draft pagination); observed): An Algorithm M$ (min-cost) and ZDD output for MCC are named as desirable extensions, as are item weights in options (a matrix not of 0s and 1s).
  Evidence: [fasc5c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/sources/#src-fasc5c-ps-gz) p.60

### History

- **history** ([pf5c](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/works/pf5c/) [§7.2.2.1](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/works/pf5c/7.2.2.1/), p. 59 (draft pagination); observed): A fixed-multiplicity special case dates from August 2004 (packing bricks into boxes); the current form from January 2017, after Wei-Hwa Huang's independent 2007 generalisation of Algorithm X. CWEB program DLX3 implements Algorithm 7.2.2.1M.
  Evidence: [fasc5c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/sources/#src-fasc5c-ps-gz) p.59; programs.html entry DLX3 ([programs.html](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/sources/#src-programs-html); [`research/inventory/initial-research-surface/data/programs-oracle.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/initial-research-surface/data/programs-oracle.tsv))

## Where it is treated

| How | Section |
|---|---|
| defined | pf5c [§7.2.2.1 Dancing links](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/works/pf5c/7.2.2.1/) |
| defined | v4b [§7.2.2.1 Dancing links](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/works/v4b/7.2.2.1/) |

## Neighbourhood

| Relation | Concept | Standing | Evidence |
|---|---|---|---|
| → solves | [Multiple covering with colors (MCC)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/concepts/mcc-problem/) | (observed) | pf5c:7.2.2.1 p.33 ([fasc5c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/sources/#src-fasc5c-ps-gz)) |
| → variant-of | [Algorithm 7.2.2.1C (exact covering with colors)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/concepts/algorithm-7-2-2-1c/) | (observed) | pf5c:7.2.2.1 p.33 ([fasc5c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/sources/#src-fasc5c-ps-gz)): extends Algorithms X and C |
| → implements | [Dancing links](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/concepts/dancing-links/) | (observed) | pf5c:7.2.2.1 pp.31-33 ([fasc5c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/sources/#src-fasc5c-ps-gz)): tweak/untweak dance step; programs.html entry DLX3 ([programs.html](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/sources/#src-programs-html)) |
| → implements | [MRV heuristic (minimum remaining values)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/concepts/mrv-heuristic/) | (observed) | pf5c:7.2.2.1 p.33 step M3 and exercise 166 (p.81, answer p.167) ([fasc5c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/sources/#src-fasc5c-ps-gz)) |
| → attributed-to | `person:wei-hwa-huang` (no concept record yet) | (observed) | pf5c:7.2.2.1 p.59 ([fasc5c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/sources/#src-fasc5c-ps-gz)): independent 2007 generalisation of Algorithm X that preceded the current form |

Outgoing relations (→) are recorded in this concept's record; incoming ones (←) in the other concept's. Dashed lines in the diagram are provisional.

## Errata

Knuth's corrections that the inventory's structured errata rows attach to this concept, summarised in the inventory's own words; the corrections themselves are in his errata files.

| Erratum | Work | Where | Nature | Summary | Standing |
|---|---|---|---|---|---|
| [`err4b.textxt:147`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/errata/#err4b-textxt-147) | [v4b](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/works/v4b/) | p. 464, in answer 172{(a)} | math | Revises four quoted running times and sizes in answer 172(a), including that with the first step forced downward Algorithm M finds 7!^2 = 25,401,600 solutions in 365 gigamems. | (observed) |
| [`err4b.textxt:169`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/errata/#err4b-textxt-169) | [v4b](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/works/v4b/) | p. 498, and 499 in answer 306 | answer | Corrects answer 306: the coordinate ranges are extended to let small squares cross the boundary, and the counts Algorithm M finds are restated, with the spurious solutions that form disjoint cycles separated out. | (observed) |
| [`err4f5.textxt:54`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/errata/#err4f5-textxt-54) | [v4f5](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/works/v4f5/) | p. 96, line 1 | wording | 'partially covers' becomes 'commits', in line with the new term. | (observed) |
| [`err4f5.textxt:55`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/errata/#err4f5-textxt-55) | [v4f5](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/works/v4f5/) | p. 96, line 4 of step M7 | wording | Algorithm M step M7: 'uncovers' becomes 'uncovers or uncommits'. | (observed) |

## Research

Investigations whose working records this concept's record cites as evidence: their findings, checks and executable tools. They are independent research, kept apart from Knuth's text and from the canonical records.

| Investigation | Record | Findings | Tools |
|---|---|---|---|
| [wikidata-oeis-7-2-2-backtracking](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/research/crosswalk/wikidata-oeis-7-2-2-backtracking/) | `research/crosswalk/wikidata-oeis-7-2-2-backtracking/` | 5 observation, 1 obstruction | 7 |
| [initial-research-surface](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/research/inventory/initial-research-surface/) | `research/inventory/initial-research-surface/` | 23 observation, 5 operation, 4 oracle, 4 counterexample, 3 conjecture, 2 obstruction, 1 unknown | 5 |

## Classifications

| Scheme | Code | Match | Standing | Evidence |
|---|---|---|---|---|
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/classifications/msc2020/) | [`68R05`](https://zbmath.org/classification/?q=cc%3A68R05) Combinatorics in computer science | broader external class | (observed) | code and label 'Combinatorics in computer science' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…); basis read on pf5c ([fasc5c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/sources/#src-fasc5c-ps-gz), sha256 1d0cb9e9…) p.33: Algorithm M (Covering with multiplicities and colors) visits all solutions of an MCC problem: a combinatorial algorithm; match strength is a classification judgement, agreed by a second reader (second reading 2026-12-08, [`research/crosswalk/pf5c-facets-second-reader`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf5c-facets-second-reader)) |
| [Wikidata](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/classifications/wikidata/) | [`Q2393251`](https://www.wikidata.org/wiki/Q2393251) | related | (observed) | item Q2393251, Dancing Links: a technique for reverting a deleted node from a circular doubly linked list (enwiki 'Dancing links', rev 2572548392), in the saved Special:EntityData answer ([`research/crosswalk/wikidata-oeis-7-2-2-backtracking/data/items-20261208.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-oeis-7-2-2-backtracking/data/items-20261208.json)); basis read on pf5c ([fasc5c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/sources/#src-fasc5c-ps-gz), sha256 1d0cb9e9…) p.28: 'in Algorithm M below, we'll see that the dancing links approach can handle it'; an algorithm built on the technique; match strength is a classification judgement, agreed by a second reader (second reading 2026-12-08, [`research/crosswalk/pf5c-facets-second-reader`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf5c-facets-second-reader)) |
| [Wikipedia](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/classifications/wikipedia/) | [`en:Dancing_links`](https://en.wikipedia.org/wiki/Dancing_links) | related | (observed) | article title is the enwiki sitelink of Q2393251 in the saved Special:EntityData answer ([`research/crosswalk/wikidata-oeis-7-2-2-backtracking/data/items-20261208.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-oeis-7-2-2-backtracking/data/items-20261208.json)); basis read on pf5c ([fasc5c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/sources/#src-fasc5c-ps-gz), sha256 1d0cb9e9…) p.28: as for the Wikidata facet; match strength is a classification judgement, agreed by a second reader (second reading 2026-12-08, [`research/crosswalk/pf5c-facets-second-reader`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf5c-facets-second-reader)) |
