# Algorithm 7.2.2.1C$ (min-cost covers)

> Algorithm C$: Algorithm C with option costs, finding the K least-cost solutions by keeping a heap of the K best costs as a moving cutoff and never walking list entries too expensive to help.

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-196/concepts/algorithm-7-2-2-1c-dollar/

Concept `algorithm-7-2-2-1c-dollar`, type algorithm.

# Algorithm 7.2.2.1C$ (min-cost covers)

Algorithm C$: Algorithm C with option costs, finding the K least-cost solutions by keeping a heap of the K best costs as a moving cutoff and never walking list entries too expensive to help.

- **Record**: `algorithm-7-2-2-1c-dollar` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/algorithm-7-2-2-1c-dollar.toml))
- **Type**: algorithm
- **Aliases**: Algorithm C$, DLX5 (Knuth's CWEB implementation)

## Content

Statements in the inventory's own words and notation, each located on a page of its source and carrying its standing and evidence. Formulas and numbers are stated exactly; prose, steps and exercises are summarised, never transcribed.

### What it is

- **contract** ([pf5c](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-196/works/pf5c/) [§7.2.2.1](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-196/works/pf5c/7.2.2.1/), p. 52 (draft pagination); observed): Input: an XCC problem with a nonnegative integer cost per option, and K. Output: K solutions of least total cost (ties allowed). Described as modifications C1$-C8$ of Algorithm C; the same changes turn X into X$ (p.49).
  Evidence: [fasc5c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-196/sources/#src-fasc5c-ps-gz) p.52

### How it works

- **method** ([pf5c](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-196/works/pf5c/) [§7.2.2.1](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-196/works/pf5c/7.2.2.1/), p. 53 (draft pagination); observed): BEST\[1..K\] holds the K least costs so far, heap-ordered with BEST\[floor(j/2)\] \>= BEST\[j\] (Eq. 5.2.3), initially infinite; the cutoff T = BEST\[1\]; a solution of cost c \< T is sifted in as in Algorithm 5.2.3H, otherwise rejected.
  Evidence: [fasc5c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-196/sources/#src-fasc5c-ps-gz) p.53
- **method** ([pf5c](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-196/works/pf5c/) [§7.2.2.1](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-196/works/pf5c/7.2.2.1/), p. 53 (draft pagination); observed): Cover, purify, uncover and unpurify take a threshold theta and stop when COST(q) \>= theta; uncover/unpurify then walk downward and unhide goes left to right (valid by exercise 2). At level l with partial cost C_l, C4$ covers i with theta_0 = T - C_l - COST(x_l), kept in TH0\[l\]; C5$ uses theta = T - C_l - COST(x_l), kept in TH\[l\], and goes to C7$ if theta \<= 0.
  Evidence: [fasc5c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-196/sources/#src-fasc5c-ps-gz) p.53
- **method** ([pf5c](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-196/works/pf5c/) [§7.2.2.1](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-196/works/pf5c/7.2.2.1/), p. 54 (draft pagination); observed): C3$ jumps to C8$ if some primary item has no affordable option; otherwise it picks the item with fewest not-too-costly options, breaking ties by the most expensive cheapest option (exercise 248). Problem-specific lower bounds cut earlier: with one primary item per option, C_l plus the cheapest option of every active primary item must stay below T; queens bound rows and columns separately; the USA partition uses exercise 249.
  Evidence: [fasc5c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-196/sources/#src-fasc5c-ps-gz) p.54
- **invariant** ([pf5c](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-196/works/pf5c/) [§7.2.2.1](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-196/works/pf5c/7.2.2.1/), p. 53 (draft pagination); observed): Step C1$ stores each option's cost in all its nodes (64 extra bits) and sorts every item list by cost: COST(x) \<= COST(DLINK(x)) for non-header nodes.
  Evidence: [fasc5c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-196/sources/#src-fasc5c-ps-gz) p.53

### Results

- **formula** ([pf5c](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-196/works/pf5c/) [§7.2.2.1](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-196/works/pf5c/7.2.2.1/), p. 54 (draft pagination); observed): Cost preprocessing ('cover charge'): if every option containing primary item p costs at least c, subtracting c from all of them leaves the set of optimal solutions unchanged, since p is covered exactly once (exercise 247).
  Evidence: [fasc5c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-196/sources/#src-fasc5c-ps-gz) p.54

### Cost and measurements

- **data** ([pf5c](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-196/works/pf5c/) [§7.2.2.1](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-196/works/pf5c/7.2.2.1/), p. 50 (draft pagination); observed): Prime squares (ten distinct 5-digit primes in the rows and columns of a 5 x 5 array, minimum product via costs floor(C ln p)): the K = 10 cheapest in 440 G-mems with preprocessing, 1270 without; the five costliest in 22 G-mems.
  Evidence: [fasc5c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-196/sources/#src-fasc5c-ps-gz) p.50
- **data** ([pf5c](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-196/works/pf5c/) [§7.2.2.1](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-196/works/pf5c/7.2.2.1/), p. 50 (draft pagination); observed): USA 48 contiguous states into eight connected 6-state parts with fewest cut edges: optimum exterior cost 72, i.e. 36 edges, in 3.2 G-mems (1046 M-mems after removing 4961 useless options); six 8-state parts: cost 54 in under 2 G-mems; equipopulated parts with cost x^2: 3.3 G-mems (pp.51-52).
  Evidence: [fasc5c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-196/sources/#src-fasc5c-ps-gz) p.50

### Examples

- **example** ([pf5c](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-196/works/pf5c/) [§7.2.2.1](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-196/works/pf5c/7.2.2.1/), p. 52 (draft pagination); observed): Ten solutions found with costs 3,1,4,1,5,9,2,6,5,3: with K = 3 only those of cost 3,1,4,1,2 are accepted and the successive cutoffs are inf, inf, 4, 3, 3, 3, 2, 2, 2, 2 (p.53).
  Evidence: [fasc5c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-196/sources/#src-fasc5c-ps-gz) p.52

## Where it is treated

| How | Section |
|---|---|
| defined | pf5c [§7.2.2.1 Dancing links](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-196/works/pf5c/7.2.2.1/) |
| defined | v4b [§7.2.2.1 Dancing links](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-196/works/v4b/7.2.2.1/) |

## Neighbourhood

| Relation | Concept | Standing | Evidence |
|---|---|---|---|
| → solves | [Minimum-cost exact cover (and min-cost XCC)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-196/concepts/min-cost-exact-cover/) | (observed) | pf5c:7.2.2.1 pp.49, 52 ([fasc5c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-196/sources/#src-fasc5c-ps-gz)) |
| → variant-of | [Algorithm 7.2.2.1C (exact covering with colors)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-196/concepts/algorithm-7-2-2-1c/) | (observed) | pf5c:7.2.2.1 p.52 ([fasc5c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-196/sources/#src-fasc5c-ps-gz)); programs.html entry DLX5 ([programs.html](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-196/sources/#src-programs-html); [`research/inventory/initial-research-surface/data/programs-oracle.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/initial-research-surface/data/programs-oracle.tsv)): extension to min-cost covers |
| → implements | [Dancing links](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-196/concepts/dancing-links/) | (observed) | programs.html entry DLX5 ([programs.html](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-196/sources/#src-programs-html); [`research/inventory/initial-research-surface/data/programs-oracle.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/initial-research-surface/data/programs-oracle.tsv)); pf5c:7.2.2.1 p.53 ([fasc5c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-196/sources/#src-fasc5c-ps-gz)) |
| → implements | [Branch and bound](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-196/concepts/branch-and-bound/) | (observed) | read on pf5c ([fasc5c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-196/sources/#src-fasc5c-ps-gz), sha256 1d0cb9e9…) p.54: branching on an item while rejecting any partial solution whose lower-bounded cost reaches the cutoff T (pp.53-54) is the branch-and-bound scheme; Knuth does not use the name here, so the name stays a classification (second reading 2026-12-08, [`research/crosswalk/pf5c-facets-second-reader`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf5c-facets-second-reader); first reading: pf5c:7.2.2.1 pp.53-54 ([fasc5c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-196/sources/#src-fasc5c-ps-gz)): cutoff T with lower bounds; the name 'branch and bound' is our classification, not Knuth's word here) |
| → requires | [Heap (heap-ordered array)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-196/concepts/heap/) | (observed) | pf5c:7.2.2.1 p.53 ([fasc5c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-196/sources/#src-fasc5c-ps-gz)): BEST table heap-ordered as in Eq. 5.2.3, sifted as in Algorithm 5.2.3H |
| ← specialised by | [Algorithm 7.2.2.1X$ (min-cost exact cover)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-196/concepts/algorithm-7-2-2-1x-dollar/) | (observed) | pf5c:7.2.2.1 p.49 ([fasc5c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-196/sources/#src-fasc5c-ps-gz)): the modifications converting X to X$ also convert C to C$ |

Outgoing relations (→) are recorded in this concept's record; incoming ones (←) in the other concept's. Dashed lines in the diagram are provisional.

## Research

Investigations whose working records this concept's record cites as evidence: their findings, checks and executable tools. They are independent research, kept apart from Knuth's text and from the canonical records.

| Investigation | Record | Findings | Tools |
|---|---|---|---|
| [wikidata-oeis-7-2-2-backtracking](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-196/research/crosswalk/wikidata-oeis-7-2-2-backtracking/) | `research/crosswalk/wikidata-oeis-7-2-2-backtracking/` | 5 observation, 1 obstruction | 7 |
| [initial-research-surface](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-196/research/inventory/initial-research-surface/) | `research/inventory/initial-research-surface/` | 23 observation, 5 operation, 4 oracle, 4 counterexample, 3 conjecture, 2 obstruction, 1 unknown | 5 |

## Classifications

| Scheme | Code | Match | Standing | Evidence |
|---|---|---|---|---|
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-196/classifications/msc2020/) | [`90C27`](https://zbmath.org/classification/?q=cc%3A90C27) Combinatorial optimization | broader external class | (observed) | code and label 'Combinatorial optimization' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…); basis read on pf5c ([fasc5c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-196/sources/#src-fasc5c-ps-gz), sha256 1d0cb9e9…) p.52: Algorithm C$ is to find the K min-cost solutions of an XCC problem with option costs: a combinatorial optimisation algorithm; match strength is a classification judgement, agreed by a second reader (second reading 2026-12-08, [`research/crosswalk/pf5c-facets-second-reader`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf5c-facets-second-reader)) |
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-196/classifications/msc2020/) | [`90C57`](https://zbmath.org/classification/?q=cc%3A90C57) Polyhedral combinatorics, branch-and-bound, branch-and-cut | related | (observed) | code and label 'Polyhedral combinatorics, branch-and-bound, branch-and-cut' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…); basis read on pf5c ([fasc5c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-196/sources/#src-fasc5c-ps-gz), sha256 1d0cb9e9…) p.54: step C3$ jumps to C8$ when a lower bound on the cost of any completion reaches the cutoff T; the bounding half of branch-and-bound, used inside a dancing-links backtrack; match strength is a classification judgement, agreed by a second reader (second reading 2026-12-08, [`research/crosswalk/pf5c-facets-second-reader`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf5c-facets-second-reader)) |
| [Wikidata](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-196/classifications/wikidata/) | [`Q2393251`](https://www.wikidata.org/wiki/Q2393251) | related | (observed) | item Q2393251, Dancing Links: a technique for reverting a deleted node from a circular doubly linked list (enwiki 'Dancing links', rev 2572548392), in the saved Special:EntityData answer ([`research/crosswalk/wikidata-oeis-7-2-2-backtracking/data/items-20261208.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-oeis-7-2-2-backtracking/data/items-20261208.json)); basis read on pf5c ([fasc5c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-196/sources/#src-fasc5c-ps-gz), sha256 1d0cb9e9…) p.53: Algorithm C$ generalises covering, purifying, uncovering and unpurifying with a cost threshold, justified as dancing links by exercise 2; an algorithm using the technique, not the technique; match strength is a classification judgement, agreed by a second reader (second reading 2026-12-08, [`research/crosswalk/pf5c-facets-second-reader`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf5c-facets-second-reader)) |
| [Wikipedia](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-196/classifications/wikipedia/) | [`en:Dancing_links`](https://en.wikipedia.org/wiki/Dancing_links) | related | (observed) | article title is the enwiki sitelink of Q2393251 in the saved Special:EntityData answer ([`research/crosswalk/wikidata-oeis-7-2-2-backtracking/data/items-20261208.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-oeis-7-2-2-backtracking/data/items-20261208.json)); basis read on pf5c ([fasc5c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-196/sources/#src-fasc5c-ps-gz), sha256 1d0cb9e9…) p.53: as for the Wikidata facet: the dancing-links operations with a threshold parameter; match strength is a classification judgement, agreed by a second reader (second reading 2026-12-08, [`research/crosswalk/pf5c-facets-second-reader`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf5c-facets-second-reader)) |
