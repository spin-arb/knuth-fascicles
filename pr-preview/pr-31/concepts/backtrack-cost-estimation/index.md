# Monte Carlo estimation of backtrack cost

> Estimating, before or instead of a full search, the total cost of a backtrack tree (its size, the number of solutions, or any additive property) by following random root-to-leaf paths and weighting each node's cost by the product of the branching degrees above it; unbiased by Theorem 7.2.2E, practic

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-31/concepts/backtrack-cost-estimation/

Concept `backtrack-cost-estimation`, type technique.

# Monte Carlo estimation of backtrack cost

Estimating, before or instead of a full search, the total cost of a backtrack tree (its size, the number of solutions, or any additive property) by following random root-to-leaf paths and weighting each node's cost by the product of the branching degrees above it; unbiased by Theorem 7.2.2E, practical by hand or machine (Algorithm 7.2.2E), and a design aid for choosing cutoffs and data structures.

- **Record**: `backtrack-cost-estimation` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/backtrack-cost-estimation.toml))
- **Type**: technique
- **Aliases**: estimating the size of a search tree, Knuth's estimator, estimating the number of solutions

## Content

Statements in the inventory's own words and notation, each located on a page of its source and carrying its standing and evidence. Formulas and numbers are stated exactly; prose, steps and exercises are summarised, never transcribed.

### How it works

- **method** ([pf5b](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-31/works/pf5b/) [§7.2.2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-31/works/pf5b/7.2.2/), p. 19 (draft pagination); observed): Write down the root degree D1, choose X1 uniformly among the legal values, write down D2 for the resulting node, and so on until a node with degree 0 (or a solution). The tree-size estimate is 1 + D1 + D1D2 + ...; the cost estimate weights each node's cost c by the product of degrees above it.
  Evidence: [fasc5b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-31/sources/#src-fasc5b-ps-gz) pp.18-20
- **method** ([pf5b](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-31/works/pf5b/) [§7.2.2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-31/works/pf5b/7.2.2/), p. 21 (draft pagination); observed): Number of solutions: if the walk can be made never to dead-end (for king paths, never moving so as to cut the current square off from the goal), the product D of degrees along a completed walk has expectation equal to the number of solutions; averaging N independent D's converges almost surely.
  Evidence: [fasc5b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-31/sources/#src-fasc5b-ps-gz) pp.21-22
- **method** ([pf5b](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-31/works/pf5b/) [§7.2.2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-31/works/pf5b/7.2.2/), p. 22 (draft pagination); observed): Judging reliability: the sample-variance error bars MN +- sqrt(VN/N) can be misleading for heavy-tailed D; the Diaconis-Chatterjee quality statistic QN = max D(k) / sum D(k) is preferred, stopping when it becomes small (exercise MPR-124).
  Evidence: [fasc5b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-31/sources/#src-fasc5b-ps-gz) pp.22-23
- **method** ([pf5b](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-31/works/pf5b/) [§7.2.2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-31/works/pf5b/7.2.2/), p. 26 (draft pagination); observed): Use in parallel search: Monte Carlo subtree-size estimates allow load balancing of disjoint subtrees across machines (generalising Lehmer's 1964 split of a tree of known shape).
  Evidence: [fasc5b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-31/sources/#src-fasc5b-ps-gz) p.26

### Cost and measurements

- **data** ([pf5b](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-31/works/pf5b/) [§7.2.2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-31/works/pf5b/7.2.2/), p. 22 (draft pagination); observed): 8x8 corner-to-corner king paths: among 10,000 estimates almost half were below 1e20, about 75% below 1e24, four above 1e28 (largest ~ 2.1e28 from a path of length 57; smallest 19,361,664 from length 10); the running mean nevertheless approaches ~ 5e25 while the exact count is ~ 5.08e25. Estimated proportions of paths through the centre / a given corner / both corners / all three: about 34%, 46%, 22%, 7% (true 38.96%, 50.32%, 25.32%, 9.86%).
  Evidence: [fasc5b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-31/sources/#src-fasc5b-ps-gz) pp.22-23

### Limitations

- **limitation** ([pf5b](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-31/works/pf5b/) [§7.2.2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-31/works/pf5b/7.2.2/), p. 20 (draft pagination); observed): Good for the order of magnitude when the tree is reasonably homogeneous (16 queens: standard deviation about equal to the mean); poor when cost is concentrated on rare deep branches (binomial tree; maximum-length king paths).
  Evidence: [fasc5b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-31/sources/#src-fasc5b-ps-gz) pp.20-23

## Where it is treated

| How | Section |
|---|---|
| defined | pf5b [§7.2.2 Backtrack programming](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-31/works/pf5b/7.2.2/) |
| occurs | pf9c [§7.2.2.9 Estimating backtrack costs](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-31/works/pf9c/7.2.2.9/) |

## Neighbourhood

| Relation | Concept | Standing | Evidence |
|---|---|---|---|
| → analyses | [Algorithm 7.2.2B (Basic backtrack)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-31/concepts/algorithm-7-2-2b/) | (observed) | pf5b:7.2.2 pp.18-23: running-time estimates of backtrack programs set up as for Algorithm B ([fasc5b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-31/sources/#src-fasc5b-ps-gz)) |
| → requires | [Backtrack tree (search tree) and its profile](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-31/concepts/backtrack-tree/) | (observed) | pf5b:7.2.2 pp.19-20 ([fasc5b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-31/sources/#src-fasc5b-ps-gz)) |
| → specialises | `importance-sampling` (no concept record yet) | (observed) | pf5b:7.2.2 p.26: 'special cases of so-called importance sampling' ([fasc5b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-31/sources/#src-fasc5b-ps-gz)) |
| ← solved by | [Algorithm 7.2.2E (Estimated cost of backtrack)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-31/concepts/algorithm-7-2-2e/) | (observed) | pf5b:7.2.2 p.21 ([fasc5b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-31/sources/#src-fasc5b-ps-gz)) |
| ← proved by | [Theorem 7.2.2E and Corollary 7.2.2E (unbiased Monte Carlo cost of a backtrack tree)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-31/concepts/theorem-7-2-2e/) | (observed) | pf5b:7.2.2 p.20 ([fasc5b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-31/sources/#src-fasc5b-ps-gz)) |

Outgoing relations (→) are recorded in this concept's record; incoming ones (←) in the other concept's. Dashed lines in the diagram are provisional.

## Classifications

| Scheme | Code | Match | Standing | Evidence |
|---|---|---|---|---|
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-31/classifications/msc2020/) | [`65C05`](https://zbmath.org/classification/?q=cc%3A65C05) | broader external class | (observed) | MSC2020 'Monte Carlo methods'; code and label verified in [`research/inventory/concepts-backtracking/authorities.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/concepts-backtracking/authorities.tsv) (msc2020); match strength is our judgement |
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-31/classifications/msc2020/) | [`68W20`](https://zbmath.org/classification/?q=cc%3A68W20) | broader external class | (observed) | MSC2020 'Randomized algorithms'; code and label verified in authorities.tsv (msc2020); match strength is our judgement |
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-31/classifications/msc2020/) | [`68W40`](https://zbmath.org/classification/?q=cc%3A68W40) | related | (observed) | MSC2020 'Analysis of algorithms'; code and label verified in authorities.tsv (msc2020); match strength is our judgement |
| [Wikidata](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-31/classifications/wikidata/) | [`Q1539564`](https://www.wikidata.org/wiki/Q1539564) | broader external class | (provisional) | Wikidata search API 2026-12-04: 'importance sampling' ([`research/inventory/concepts-backtracking/authorities.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/concepts-backtracking/authorities.tsv)); entity not pinned |

A provisional mapping is a classification judgement not yet checked against the authority's pinned file; its link is offered for checking, not as a verified entry.
