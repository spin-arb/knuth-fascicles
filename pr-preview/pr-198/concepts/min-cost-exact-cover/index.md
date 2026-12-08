# Minimum-cost exact cover (and min-cost XCC)

> Exact cover (or XCC) with a nonnegative cost per option, asking for the minimum-cost solution or the K cheapest; objectives such as products, cut sizes and balance are encoded as additive option costs.

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-198/concepts/min-cost-exact-cover/

Concept `min-cost-exact-cover`, type problem.

# Minimum-cost exact cover (and min-cost XCC)

Exact cover (or XCC) with a nonnegative cost per option, asking for the minimum-cost solution or the K cheapest; objectives such as products, cut sizes and balance are encoded as additive option costs.

- **Record**: `min-cost-exact-cover` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/min-cost-exact-cover.toml))
- **Type**: problem
- **Aliases**: min-cost exact cover, weighted exact cover, set partitioning problem (operations research)

## Content

Statements in the inventory's own words and notation, each located on a page of its source and carrying its standing and evidence. Formulas and numbers are stated exactly; prose, steps and exercises are summarised, never transcribed.

### What it is

- **definition** ([pf5c](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-198/works/pf5c/) [§7.2.2.1](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-198/works/pf5c/7.2.2.1/), p. 47 (draft pagination); observed): Every option has a nonnegative cost; seek solutions of minimum total cost, or the K least-cost solutions, ideally without examining most expensive ones (integer costs for Algorithms X$ and C$).
  Evidence: [fasc5c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-198/sources/#src-fasc5c-ps-gz) p.47

### How it works

- **construction** ([pf5c](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-198/works/pf5c/) [§7.2.2.1](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-198/works/pf5c/7.2.2.1/), p. 49 (draft pagination); observed): Products become sums: to minimise a product of primes give option p the cost floor(C ln p), with C large enough to make truncation negligible but small enough to avoid overflow.
  Evidence: [fasc5c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-198/sources/#src-fasc5c-ps-gz) p.49
- **construction** ([pf5c](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-198/works/pf5c/) [§7.2.2.1](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-198/works/pf5c/7.2.2.1/), p. 50 (draft pagination); observed): Graph partition into connected parts with fewest cut edges: give each part (an option) its exterior cost, the number of edges leaving it; every cut edge is counted twice, so the cut size is half the total cost.
  Evidence: [fasc5c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-198/sources/#src-fasc5c-ps-gz) p.50
- **construction** ([pf5c](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-198/works/pf5c/) [§7.2.2.1](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-198/works/pf5c/7.2.2.1/), p. 52 (draft pagination); observed): Balanced parts: cost x^2 for a part of population x minimises the sum of squared deviations from P/8 when exactly eight parts are used (exercise 243); choosing the population window \[L..U) with L \> P/9 and U \<= P/7 forces eight parts (p.51).
  Evidence: [fasc5c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-198/sources/#src-fasc5c-ps-gz) p.52

### Results

- **formula** ([pf5c](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-198/works/pf5c/) [§7.2.2.1](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-198/works/pf5c/7.2.2.1/), p. 54 (draft pagination); observed): Cover charge: if every option containing primary item p costs at least c, subtracting c from each leaves the optimal solutions unchanged, since p is covered exactly once.
  Evidence: [fasc5c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-198/sources/#src-fasc5c-ps-gz) p.54

### History

- **history** ([pf5c](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-198/works/pf5c/) [§7.2.2.1](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-198/works/pf5c/7.2.2.1/), p. 59 (draft pagination); observed): The earliest exact cover programs (J. F. Pierce 1968; R. S. Garfinkel and G. L. Nemhauser 1969) were minimum-cost solvers.
  Evidence: [fasc5c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-198/sources/#src-fasc5c-ps-gz) p.59

## Where it is treated

| How | Section |
|---|---|
| defined | pf5c [§7.2.2.1 Dancing links](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-198/works/pf5c/7.2.2.1/) |
| defined | v4f5 [§7.2.2.1 Dancing links](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-198/works/v4f5/7.2.2.1/) |
| defined | v4b [§7.2.2.1 Dancing links](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-198/works/v4b/7.2.2.1/) |

## Neighbourhood

| Relation | Concept | Standing | Evidence |
|---|---|---|---|
| → generalises | [Exact cover problem (XC)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-198/concepts/exact-cover-problem/) | (observed) | pf5c:7.2.2.1 p.47 ([fasc5c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-198/sources/#src-fasc5c-ps-gz)): costs added to options |
| ← solved by | [Algorithm 7.2.2.1C$ (min-cost covers)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-198/concepts/algorithm-7-2-2-1c-dollar/) | (observed) | pf5c:7.2.2.1 pp.49, 52 ([fasc5c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-198/sources/#src-fasc5c-ps-gz)) |
| ← solved by | [Algorithm 7.2.2.1X$ (min-cost exact cover)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-198/concepts/algorithm-7-2-2-1x-dollar/) | (observed) | pf5c:7.2.2.1 p.48 ([fasc5c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-198/sources/#src-fasc5c-ps-gz)) |

Outgoing relations (→) are recorded in this concept's record; incoming ones (←) in the other concept's. Dashed lines in the diagram are provisional.

## Errata

Knuth's corrections that the inventory's structured errata rows attach to this concept, summarised in the inventory's own words; the corrections themselves are in his errata files.

| Erratum | Work | Where | Nature | Summary | Standing |
|---|---|---|---|---|---|
| [`err4f5.textxt:157`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-198/errata/#err4f5-textxt-157) | [v4f5](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-198/works/v4f5/) | p. 284, replacement for answer 232 | answer | Replaces answer 232: rounding errors make Algorithm X$ find wrong minimum-cost solutions; the figure was prepared with scaled integer costs. | (observed) |
| [`err4f5.textxt:158`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-198/errata/#err4f5-textxt-158) | [v4f5](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-198/works/v4f5/) | p. 286, in answer 239 | math | Answer 239: an exponent i becomes j on line 3 and a book title gains its final 's' on line 9. | (observed) |
| [`err4f5.textxt:159`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-198/errata/#err4f5-textxt-159) | [v4f5](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-198/works/v4f5/) | p. 286, line 8 of answer 239 | wording | Answer 239, line 8: clarifies 'smaller additional cost'. | (observed) |
| [`err4f5.textxt:75`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-198/errata/#err4f5-textxt-75) | [v4f5](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-198/works/v4f5/) | p. 150, in exercise 235 | math | Exercise 235: a cost formula gains a factor 4 ($4d(i,j)^4). | (observed) |

## Research

Investigations whose working records this concept's record cites as evidence: their findings, checks and executable tools. They are independent research, kept apart from Knuth's text and from the canonical records.

| Investigation | Record | Findings | Tools |
|---|---|---|---|
| [wikidata-oeis-7-2-2-backtracking](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-198/research/crosswalk/wikidata-oeis-7-2-2-backtracking/) | `research/crosswalk/wikidata-oeis-7-2-2-backtracking/` | 5 observation, 1 obstruction | 7 |
| [printed-pf5-pf6-concept-locators](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-198/research/inventory/printed-pf5-pf6-concept-locators/) | `research/inventory/printed-pf5-pf6-concept-locators/` | 3  | 2 |

## Classifications

| Scheme | Code | Match | Standing | Evidence |
|---|---|---|---|---|
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-198/classifications/msc2020/) | [`90C27`](https://zbmath.org/classification/?q=cc%3A90C27) Combinatorial optimization | broader external class | (observed) | code and label 'Combinatorial optimization' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…); basis read on pf5c ([fasc5c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-198/sources/#src-fasc5c-ps-gz), sha256 1d0cb9e9…) p.47: each option is assigned a nonnegative cost and the task is to seek solutions of minimum cost: combinatorial optimisation; match strength is a classification judgement, agreed by a second reader (second reading 2026-12-08, [`research/crosswalk/pf5c-facets-second-reader`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf5c-facets-second-reader)) |
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-198/classifications/msc2020/) | [`90C09`](https://zbmath.org/classification/?q=cc%3A90C09) Boolean programming | related | (observed) | code and label 'Boolean programming' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…); basis read on pf5c ([fasc5c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-198/sources/#src-fasc5c-ps-gz), sha256 1d0cb9e9…) p.47: a minimum-cost choice of a 0-1 vector of options subject to exact covering; Boolean programming is related; match strength is a classification judgement, agreed by a second reader (second reading 2026-12-08, [`research/crosswalk/pf5c-facets-second-reader`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf5c-facets-second-reader)) |
| [Wikidata](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-198/classifications/wikidata/) | [`Q388260`](https://www.wikidata.org/wiki/Q388260) | related | (observed) | item Q388260, exact cover: disjoint family of sets, drawn from a larger collection, with the same union as the whole collection (enwiki 'Exact cover', rev 1941414171), in the saved Special:EntityData answer ([`research/crosswalk/wikidata-oeis-7-2-2-backtracking/data/items-20261208.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-oeis-7-2-2-backtracking/data/items-20261208.json)); basis read on pf5c ([fasc5c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-198/sources/#src-fasc5c-ps-gz), sha256 1d0cb9e9…) p.47: exact cover with costs on the options; related to the plain problem; match strength is a classification judgement, agreed by a second reader (second reading 2026-12-08, [`research/crosswalk/pf5c-facets-second-reader`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf5c-facets-second-reader)) |
| [Wikipedia](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-198/classifications/wikipedia/) | [`en:Exact_cover`](https://en.wikipedia.org/wiki/Exact_cover) | related | (observed) | article title is the enwiki sitelink of Q388260 in the saved Special:EntityData answer ([`research/crosswalk/wikidata-oeis-7-2-2-backtracking/data/items-20261208.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-oeis-7-2-2-backtracking/data/items-20261208.json)); basis read on pf5c ([fasc5c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-198/sources/#src-fasc5c-ps-gz), sha256 1d0cb9e9…) p.47: as for the Wikidata facet; match strength is a classification judgement, agreed by a second reader (second reading 2026-12-08, [`research/crosswalk/pf5c-facets-second-reader`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf5c-facets-second-reader)) |
