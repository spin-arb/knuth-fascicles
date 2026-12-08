# Weighted binary search tree optimization

> Choose the shape of an ordered binary search tree to minimize weighted successful-search cost. The same objective can be maximized; Knuth’s Volume 3 erratum reports that a maximum is attained by a chain.

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/optimum-binary-search-tree/

Concept `optimum-binary-search-tree`, type problem.

# Weighted binary search tree optimization

Choose the shape of an ordered binary search tree to minimize weighted successful-search cost. The same objective can be maximized; Knuth’s Volume 3 erratum reports that a maximum is attained by a chain.

- **Record**: `optimum-binary-search-tree` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/optimum-binary-search-tree.toml))
- **Type**: problem
- **Aliases**: optimum binary search tree, optimal BST, pessimal binary search tree

## Content

Statements in the inventory's own words and notation, each located on a page of its source and carrying its standing and evidence. Formulas and numbers are stated exactly; prose, steps and exercises are summarised, never transcribed.

### What it is

- **definition** (`unknown`; provisional): Let x1 \< ... \< xn be distinct keys with nonnegative frequencies w1,...,wn. A search compares with the root and continues into the ordered left or right subtree until equality. With the root at depth zero, C(T)=sum_i wi\*(depth_T(xi)+1); minimizing C minimizes the total number of comparisons for the specified successful searches.
  Evidence: [erickson-dynamic-programming-2019.pdf](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-erickson-dynamic-programming-2019-pdf), section 3.9, printed pp.117-120 (PDF pp.21-24); the explicit depth expression is the equivalent cost model derived from the recurrence; second reading 2026-12-08 (reproduce-and-verify--optimum-bst-second-reader, independent brute-force and DP code sharing nothing with the first reading; sources fetched afresh, sha256 checked): agrees: A1 (cost = sum w_i(depth_i+1) equals the recurrence on every interval); Erickson p.117 (input, frequencies) and p.118 (OptCost recurrence) read; depth form is our derivation ([`research/verify/optimum-bst-second-reader/tools/check.py`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/verify/optimum-bst-second-reader/tools/check.py), data/check-output.txt, data/verdicts.tsv)
- **assumption** (`unknown`; provisional): The tree and frequencies are static, and each visited key costs one comparison. Weights need not sum to one. If W=sum_i wi \> 0, average successful-search cost is C/W; with W=0 every tree has cost zero and an average conditioned on a successful search is undefined.
  Evidence: [erickson-dynamic-programming-2019.pdf](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-erickson-dynamic-programming-2019-pdf), section 3.9, printed pp.117-120 (PDF pp.21-24); normalization and the zero-weight boundary are direct derivations; second reading 2026-12-08 (reproduce-and-verify--optimum-bst-second-reader, independent brute-force and DP code sharing nothing with the first reading; sources fetched afresh, sha256 checked): agrees: C5 (W=0: every tree costs 0); Erickson pp.117-118 read; normalisation is our derivation ([`research/verify/optimum-bst-second-reader/tools/check.py`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/verify/optimum-bst-second-reader/tools/check.py), data/check-output.txt, data/verdicts.tsv)

### Results

- **theorem** ([v3](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/v3/) [§answers](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/v3/answers/), p. 711; observed): For the maximum-cost successful-search problem, some degenerate binary search tree is worst. Knuth credits Douglas A. Hamilton and reports that exercise 6.1-14 yields an O(n log n) construction. The replacement answer’s particular instance has THIS at the root, THE at the bottom, and average 22.907 comparisons.
  Evidence: sources/knuth/errata/err3.textxt, page 711 replacement answer 29 dated 2023-11-11; source digest 1f91ba761727086e81681e5f8b747753cf786fe31911d6b9ce0b20e8a947a5cb
- **formula** ([v3](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/v3/) [§answers](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/v3/answers/), p. 711; provisional): Conditional on the chain theorem, maximum cost obeys M(i,j)=sum_{k=i}^j wk + max(M(i+1,j), M(i,j-1)), with M(i,i-1)=0: a chain’s root must be one of the interval’s endpoints. This gives an O(n^2) reference computation, not the O(n log n) method cited by Knuth.
  Evidence: [`research/inventory/v3-optimum-bst/check.py`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/v3-optimum-bst/check.py) and check-results.json (independent finite computation); own derivation from the preceding observed theorem; second reading 2026-12-08 (reproduce-and-verify--optimum-bst-second-reader, independent brute-force and DP code sharing nothing with the first reading; sources fetched afresh, sha256 checked): agrees: A5 (n=0..6, w in {0,1,2}), B5 (200 random rational vectors n=7..8): brute-force maximum = endpoint recurrence; err3.textxt lines 573-582 re-read ([`research/verify/optimum-bst-second-reader/tools/check.py`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/verify/optimum-bst-second-reader/tools/check.py), data/check-output.txt, data/verdicts.tsv)

### Examples

- **example** (`unknown`; provisional): For ordered key frequencies (4,3,4), the optimum has the middle key at the root and cost 3+2\*4+2\*4=19. A most-frequent-root rule must choose an endpoint; even its best continuation costs 21. Thus choosing a heaviest key as root is not an exact algorithm.
  Evidence: [`research/inventory/v3-optimum-bst/check.py`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/v3-optimum-bst/check.py) and check-results.json (independent finite computation); direct enumeration of the five three-key trees; second reading 2026-12-08 (reproduce-and-verify--optimum-bst-second-reader, independent brute-force and DP code sharing nothing with the first reading; sources fetched afresh, sha256 checked): agrees: C1 (19, unique root 2; best endpoint-rooted 21; 5 trees) ([`research/verify/optimum-bst-second-reader/tools/check.py`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/verify/optimum-bst-second-reader/tools/check.py), data/check-output.txt, data/verdicts.tsv)

### Limitations

- **limitation** (`unknown`; provisional): This slice does not include unsuccessful searches. Nonzero gap probabilities change the objective and empty-subtree boundary values; the successful-only recurrence cannot be used unchanged for that problem.
  Evidence: [erickson-dynamic-programming-2019.pdf](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-erickson-dynamic-programming-2019-pdf), section 3.9, printed pp.117-120 (PDF pp.21-24) (input contains only key frequencies); model-domain distinction; second reading 2026-12-08 (reproduce-and-verify--optimum-bst-second-reader, independent brute-force and DP code sharing nothing with the first reading; sources fetched afresh, sha256 checked): agrees: Erickson pp.117-120 read: input is key frequencies only, no gap weights ([`research/verify/optimum-bst-second-reader/tools/check.py`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/verify/optimum-bst-second-reader/tools/check.py), data/check-output.txt, data/verdicts.tsv)
- **limitation** ([v3](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/v3/) [§answers](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/v3/answers/), p. 711; provisional): The free erratum identifies answer 29 and page 711 but does not identify its section, state the original weights, or supply Hamilton’s proof or the exercise 6.1-14 algorithm. No exact optimum-tree textbook page, Algorithm K identity, theorem letter or exercise correspondence is inferred.
  Evidence: sources/knuth/errata/err3.textxt p.711; [`inventory/units/v3/6.2.2.toml`](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/units/v3/6.2.2.toml) only establishes the index-sheet item list; second reading 2026-12-08 (reproduce-and-verify--optimum-bst-second-reader, independent brute-force and DP code sharing nothing with the first reading; sources fetched afresh, sha256 checked): agrees: err3.textxt lines 573-582 re-read (no section, weights, proof or algorithm); [`inventory/units/v3/6.2.2.toml`](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/units/v3/6.2.2.toml) read (index-sheet items only) ([`research/verify/optimum-bst-second-reader/tools/check.py`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/verify/optimum-bst-second-reader/tools/check.py), data/check-output.txt, data/verdicts.tsv)

## Where it is treated

| How | Section |
|---|---|
| occurs | `v3:p711` (no unit record yet) |

## Neighbourhood

| Relation | Concept | Standing | Evidence |
|---|---|---|---|
| ← solved by | [Interval dynamic programming for optimum binary search trees](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/optimum-bst-dynamic-programming/) | (provisional) | [erickson-dynamic-programming-2019.pdf](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-erickson-dynamic-programming-2019-pdf), section 3.9, printed pp.117-120 (PDF pp.21-24); second reading 2026-12-08 (reproduce-and-verify--optimum-bst-second-reader, independent brute-force and DP code sharing nothing with the first reading; sources fetched afresh, sha256 checked): agrees: solves -> optimum-binary-search-tree: Erickson 3.9 pp.117-120 read; A1 ([`research/verify/optimum-bst-second-reader/tools/check.py`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/verify/optimum-bst-second-reader/tools/check.py), data/check-output.txt, data/verdicts.tsv) |
| ← approached by | [Monotone roots and the quadratic optimum-search-tree bound](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/optimum-bst-monotone-roots/) | (provisional) | [cp-knuth-optimization.md](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-cp-knuth-optimization-md), Conditions / Algorithm / Complexity / On practice / Proof of correctness; second reading 2026-12-08 (reproduce-and-verify--optimum-bst-second-reader, independent brute-force and DP code sharing nothing with the first reading; sources fetched afresh, sha256 checked): agrees: applied-to -> optimum-binary-search-tree: cp On practice read ([`research/verify/optimum-bst-second-reader/tools/check.py`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/verify/optimum-bst-second-reader/tools/check.py), data/check-output.txt, data/verdicts.tsv) |

Outgoing relations (→) are recorded in this concept's record; incoming ones (←) in the other concept's. Dashed lines in the diagram are provisional.

## Errata

Knuth's corrections that the inventory's structured errata rows attach to this concept, summarised in the inventory's own words; the corrections themselves are in his errata files.

| Erratum | Work | Where | Nature | Summary | Standing |
|---|---|---|---|---|---|
| [`err3-1e.ps.gz:305`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/errata/#err3-1e-ps-gz-305) | v3e1 | p. 438, Fig. 16 | figure | Fig. 16 gets part labels a) and b), and some circles become squares in the upper tree. | (observed) |
| [`err3-1e.ps.gz:306`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/errata/#err3-1e-ps-gz-306) | v3e1 | p. 438, lines 10 and 11 from the bottom | math | Comparison counts in the text are corrected (4.75 to 4.15, and two others). | (observed) |
| [`err3-1e.ps.gz:307`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/errata/#err3-1e-ps-gz-307) | v3e1 | p. 439, lines 3--6 | new-text | The weight-balancing root heuristic is described with its weakness, and Paul J. Bayer's theorem that it stays near optimal (exercise 36). | (observed) |
| [`err3-1e.ps.gz:308`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/errata/#err3-1e-ps-gz-308) | v3e1 | p. 439, Fig. 17 | figure | The axis labels of Fig. 17 should run from 4.0 to 4.9. | (observed) |
| [`err3-1e.ps.gz:309`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/errata/#err3-1e-ps-gz-309) | v3e1 | p. 439, line -7 | history | Fredman's O(n) construction of nearly optimum trees (1975) is cited, with Mehlhorn's book. | (observed) |
| [`err3-1e.ps.gz:310`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/errata/#err3-1e-ps-gz-310) | v3e1 | p. 444, should be simplified | algorithm | Plan: simplify the Hu-Tucker presentation, perhaps switching to the Garsia-Wachs algorithm. | (observed) |
| [`err3-1e.ps.gz:311`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/errata/#err3-1e-ps-gz-311) | v3e1 | p. 445, technical terms | new-text | Plan: mention entropy explicitly so that new exercise 36 is a natural generalization. | (observed) |
| [`err3-1e.ps.gz:312`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/errata/#err3-1e-ps-gz-312) | v3e1 | p. 446, new paragraph before `history and bibliography' | new-text | New paragraph: Kleitman and Saks's sawtooth-order bound (26) on optimum weighted path length, improving Theorem G without knowing the weight order. | (observed) |
| [`err3-1e.ps.gz:313`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/errata/#err3-1e-ps-gz-313) | v3e1 | p. 447, just before the exercises | bibliography | References to the Garsia-Wachs algorithm, Kingston's proof and Hu-Morgenthaler's linear-time cases are added. | (observed) |
| [`err3-1e.ps.gz:318`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/errata/#err3-1e-ps-gz-318) | v3e1 | p. 450, new version of exercise 30 | exercise | Exercise 30 is replaced: the quadrangle inequality for optimum tree costs. | (observed) |
| [`err3-1e.ps.gz:320`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/errata/#err3-1e-ps-gz-320) | v3e1 | p. 450, new version of exercise 36 | exercise | Exercise 36 is replaced: Bayer's entropy bounds for optimum binary search trees. | (observed) |
| [`err3.textxt:53`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/errata/#err3-textxt-53) | [v3](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/v3/) | p. 711, replacement for answer 29 | answer | Replacement answer 29: the worst binary search tree is a degenerate one (22.907 comparisons); Hamilton's theorem says some degenerate tree is always worst, so pessimal trees can be found in O(n log n) steps. | (provisional) |

## Research

Investigations whose working records this concept's record cites as evidence: their findings, checks and executable tools. They are independent research, kept apart from Knuth's text and from the canonical records.

| Investigation | Record | Findings | Tools |
|---|---|---|---|
| [wikidata-oeis-pf3b-pf0a-v1f1](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/research/crosswalk/wikidata-oeis-pf3b-pf0a-v1f1/) | `research/crosswalk/wikidata-oeis-pf3b-pf0a-v1f1/` | 4 observation | 12 |
| [Optimum binary search trees: bounded investigation](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/research/inventory/v3-optimum-bst/) | `research/inventory/v3-optimum-bst/` | 2 observation, 2 operation, 1 obstruction | – |
| [optimum-bst-second-reader](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/research/verify/optimum-bst-second-reader/) | `research/verify/optimum-bst-second-reader/` | 2 observation | 1 |

## Classifications

| Scheme | Code | Match | Standing | Evidence |
|---|---|---|---|---|
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/classifications/msc2020/) | [`68P05`](https://zbmath.org/classification/?q=cc%3A68P05) Data structures | related | (provisional) | [`inventory/vocabularies/msc2020/codes.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/vocabularies/msc2020/codes.tsv); label verified in the pinned authority extract; mapping is a judgement |
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/classifications/msc2020/) | [`68P10`](https://zbmath.org/classification/?q=cc%3A68P10) Searching and sorting | related | (provisional) | [`inventory/vocabularies/msc2020/codes.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/vocabularies/msc2020/codes.tsv); label verified in the pinned authority extract; mapping is a judgement |
| [Wikidata](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/classifications/wikidata/) | [`Q17154715`](https://www.wikidata.org/wiki/Q17154715) | exact match | (provisional) | Wikidata item 'Optimal binary search tree' (computer science concept), enwiki sitelink en:Optimal_binary_search_tree, fetched from Special:EntityData rev 2571966869 2026-12-08T13:16:53Z ([`research/crosswalk/wikidata-oeis-pf3b-pf0a-v1f1/data/items-20261208.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-oeis-pf3b-pf0a-v1f1/data/items-20261208.json)); match strength is a classification judgement: same concept |
| [Wikipedia](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/classifications/wikipedia/) | [`en:Optimal_binary_search_tree`](https://en.wikipedia.org/wiki/Optimal_binary_search_tree) | exact match | (provisional) | enwiki sitelink of Wikidata Q17154715 ([`research/crosswalk/wikidata-oeis-pf3b-pf0a-v1f1/data/items-20261208.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-oeis-pf3b-pf0a-v1f1/data/items-20261208.json)); same match as the item: same concept |
| [Wikidata](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/classifications/wikidata/) | [`Q623818`](https://www.wikidata.org/wiki/Q623818) | broader external class | (provisional) | Wikidata item 'binary search tree' (data structure in tree form with 0, 1, or 2 children per node, sorted for fast lookup), enwiki sitelink en:Binary_search_tree, fetched from Special:EntityData rev 2571897522 2026-12-08T13:16:53Z ([`research/crosswalk/wikidata-oeis-pf3b-pf0a-v1f1/data/items-20261208.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-oeis-pf3b-pf0a-v1f1/data/items-20261208.json)); match strength is a classification judgement: an optimum binary search tree is a binary search tree |
| [Wikipedia](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/classifications/wikipedia/) | [`en:Binary_search_tree`](https://en.wikipedia.org/wiki/Binary_search_tree) | broader external class | (provisional) | enwiki sitelink of Wikidata Q623818 ([`research/crosswalk/wikidata-oeis-pf3b-pf0a-v1f1/data/items-20261208.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-oeis-pf3b-pf0a-v1f1/data/items-20261208.json)); same match as the item: an optimum binary search tree is a binary search tree |

A provisional mapping is a classification judgement not yet checked against the authority's pinned file; its link is offered for checking, not as a verified entry.
