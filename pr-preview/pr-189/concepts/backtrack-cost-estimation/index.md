# Monte Carlo estimation of backtrack cost

> Estimating, before or instead of a full search, the total cost of a backtrack tree (its size, the number of solutions, or any additive property) by following random root-to-leaf paths and weighting each node's cost by the product of the branching degrees above it; unbiased by Theorem 7.2.2E, practic

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-189/concepts/backtrack-cost-estimation/

Concept `backtrack-cost-estimation`, type technique.

# Monte Carlo estimation of backtrack cost

Estimating, before or instead of a full search, the total cost of a backtrack tree (its size, the number of solutions, or any additive property) by following random root-to-leaf paths and weighting each node's cost by the product of the branching degrees above it; unbiased by Theorem 7.2.2E, practical by hand or machine (Algorithm 7.2.2E), and a design aid for choosing cutoffs and data structures.

- **Record**: `backtrack-cost-estimation` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/backtrack-cost-estimation.toml))
- **Type**: technique
- **Aliases**: estimating the size of a search tree, Knuth's estimator, estimating the number of solutions

## Content

Statements in the inventory's own words and notation, each located on a page of its source and carrying its standing and evidence. Formulas and numbers are stated exactly; prose, steps and exercises are summarised, never transcribed.

### How it works

- **method** ([pf5b](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-189/works/pf5b/) [§7.2.2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-189/works/pf5b/7.2.2/), p. 19 (draft pagination); observed): Write down the root degree D1, choose X1 uniformly among the legal values, write down D2 for the resulting node, and so on until a node with degree 0 (or a solution). The tree-size estimate is 1 + D1 + D1D2 + ...; the cost estimate weights each node's cost c by the product of degrees above it.
  Evidence: [fasc5b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-189/sources/#src-fasc5b-ps-gz) pp.18-20
- **method** ([pf5b](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-189/works/pf5b/) [§7.2.2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-189/works/pf5b/7.2.2/), p. 21 (draft pagination); observed): Number of solutions: if the walk can be made never to dead-end (for king paths, never moving so as to cut the current square off from the goal), the product D of degrees along a completed walk has expectation equal to the number of solutions; averaging N independent D's converges almost surely.
  Evidence: [fasc5b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-189/sources/#src-fasc5b-ps-gz) pp.21-22
- **method** ([pf5b](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-189/works/pf5b/) [§7.2.2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-189/works/pf5b/7.2.2/), p. 22 (draft pagination); observed): Judging reliability: the sample-variance error bars MN +- sqrt(VN/N) can be misleading for heavy-tailed D; the Diaconis-Chatterjee quality statistic QN = max D(k) / sum D(k) is preferred, stopping when it becomes small (exercise MPR-124).
  Evidence: [fasc5b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-189/sources/#src-fasc5b-ps-gz) pp.22-23
- **method** ([pf5b](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-189/works/pf5b/) [§7.2.2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-189/works/pf5b/7.2.2/), p. 26 (draft pagination); observed): Use in parallel search: Monte Carlo subtree-size estimates allow load balancing of disjoint subtrees across machines (generalising Lehmer's 1964 split of a tree of known shape).
  Evidence: [fasc5b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-189/sources/#src-fasc5b-ps-gz) p.26
- **method** ([pf5b](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-189/works/pf5b/) [§7.2.2, exercises](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-189/works/pf5b/7.2.2/exercises/), p. 30 (draft pagination); observed): Exact quality assessment: one full backtrack can compute the minimum, maximum, mean and variance of the estimator S, via recursive formulas for the subtree extremes m(), M() and second moment, kept in per-level arrays.
  Evidence: [fasc5b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-189/sources/#src-fasc5b-ps-gz) exercise 53 p.30; answer p.44
- **method** ([pf5b](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-189/works/pf5b/) [§7.2.2, exercises](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-189/works/pf5b/7.2.2/exercises/), p. 31 (draft pagination); observed): Searches with lookahead and dynamic ordering (as in Algorithm 7.2.2C) are better estimated as sequences of binary include/exclude branches on the chosen candidate, giving less weight to the include branch when that candidate eliminates many others.
  Evidence: [fasc5b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-189/sources/#src-fasc5b-ps-gz) exercise 56 p.31; answer p.45
- **method** ([pf5b](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-189/works/pf5b/) [§7.2.2, exercises](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-189/works/pf5b/7.2.2/exercises/), p. 31 (draft pagination); observed): Counting simple s-t paths by random walks that never dead-end: maintain for every unused vertex its shortest distance to t through unused vertices and step only to finite-distance vertices; when a vertex joins the path, a two-phase update first marks the vertices whose every route to t used it, then repairs their distances from a distance-ordered queue of unaffected neighbours. Weighting moves by 1 + DIST(v)^2 improved the king-path estimates (exercise 60).
  Evidence: [fasc5b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-189/sources/#src-fasc5b-ps-gz) exercise 58 p.31; answer p.45
- **method** ([pf9c](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-189/works/pf9c/) [§7.2.2.9](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-189/works/pf9c/7.2.2.9/), p. 3 (draft pagination); observed): Report error bars a +- delta with delta about sqrt(sample variance / n), together with the Chatterjee-Diaconis score max(Xk)/(X1 + ... + Xn), which should be small; low variance estimates can still be badly off when the variance is underestimated by the sample.
  Evidence: [fasc9c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-189/sources/#src-fasc9c-ps-gz) p.3
- **method** ([pf9c](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-189/works/pf9c/) [§7.2.2.9](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-189/works/pf9c/7.2.2.9/), p. 5 (draft pagination); observed): Two refinements developed in Section 7.2.2.9: choose the tree shape (binary versus multiway branching) to balance sibling subtree costs, and stratify the tree so that Chen's sampling (algorithm-7-2-2-9c) merges similar subtrees.
  Evidence: [fasc9c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-189/sources/#src-fasc9c-ps-gz) pp.4-7

### Results

- **theorem** ([pf5b](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-189/works/pf5b/) [§7.2.2, exercises](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-189/works/pf5b/7.2.2/exercises/), p. 31 (draft pagination); observed): Nonuniform branching (importance sampling): if child yi is chosen with any positive probability p(yi) depending on the path so far, replacing D \<- D d by D \<- D / p(I) keeps S unbiased; if all costs are positive, p proportional to the child's subtree cost C(child) / (C(parent) - c(parent)) makes S exact (zero variance), which is unattainable in practice but shows which biases reduce variance.
  Evidence: [fasc5b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-189/sources/#src-fasc5b-ps-gz) exercise 54 p.31; answer p.45
- **theorem** ([pf5b](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-189/works/pf5b/) [§7.2.2, exercises](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-189/works/pf5b/7.2.2/exercises/), p. 31 (draft pagination); observed): If the probe can end at M leaves with final degree products D(1), ..., D(M), then their geometric mean is at least M (the bound follows from nonnegativity of the Kullback-Leibler divergence of the leaf distribution from uniform).
  Evidence: [fasc5b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-189/sources/#src-fasc5b-ps-gz) exercise 57 p.31; answer p.45
- **formula** ([pf5b](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-189/works/pf5b/) [§7.2.2, exercises](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-189/works/pf5b/7.2.2/exercises/), p. 30 (draft pagination); observed): Profile estimation: E(D1 D2 ... Dl) equals the number of nodes at depth l of the search tree (Knuth's level l+1), so one random probe gives unbiased estimates of the whole profile.
  Evidence: [fasc5b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-189/sources/#src-fasc5b-ps-gz) exercise 50 p.30; answer p.44
- **formula** ([pf5b](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-189/works/pf5b/) [§7.2.2, exercises](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-189/works/pf5b/7.2.2/exercises/), p. 30 (draft pagination); observed): Martingale view of Theorem 7.2.2E: Z0 = C(), Z(l+1) = c() + D1 c(X1) + ... + D1...Dl c(X1...Xl) + D1...D(l+1) C(X1...X(l+1)); each Zl has expectation C().
  Evidence: [fasc5b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-189/sources/#src-fasc5b-ps-gz) exercise 51 p.30; answer p.44
- **formula** ([pf9c](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-189/works/pf9c/) [§7.2.2.9](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-189/works/pf9c/7.2.2.9/), p. 3 (draft pagination); observed): Reliability of a sample mean of n independent estimates (second moment principle, Cantelli form): Pr(mean \>= mu + a sigma/sqrt(n)) \<= 1/(a^2+1), and likewise below, for a \>= 0 and sigma \> 0.
  Evidence: [fasc9c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-189/sources/#src-fasc9c-ps-gz) p.3 (exercise MPR-48)
- **formula** ([pf9c](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-189/works/pf9c/) [§7.2.2.9](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-189/works/pf9c/7.2.2.9/), p. 3 (draft pagination); observed): Unbiased sample variance: for n \> 1 estimates, n/(n-1) times (mean of squares minus square of mean) has expectation var(X) (exercise 2); an unbiased estimator of the third cumulant is (n^2 S3 - 3n S2 S1 + 2 S1^3)/(n(n-1)(n-2)) with Sm the power sums (Fisher 1929).
  Evidence: [fasc9c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-189/sources/#src-fasc9c-ps-gz) p.3; answers 2-3 p.16

### Cost and measurements

- **data** ([pf5b](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-189/works/pf5b/) [§7.2.2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-189/works/pf5b/7.2.2/), p. 22 (draft pagination); observed): 8x8 corner-to-corner king paths: among 10,000 estimates almost half were below 1e20, about 75% below 1e24, four above 1e28 (largest ~ 2.1e28 from a path of length 57; smallest 19,361,664 from length 10); the running mean nevertheless approaches ~ 5e25 while the exact count is ~ 5.08e25. Estimated proportions of paths through the centre / a given corner / both corners / all three: about 34%, 46%, 22%, 7% (true 38.96%, 50.32%, 25.32%, 9.86%).
  Evidence: [fasc5b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-189/sources/#src-fasc5b-ps-gz) pp.22-23
- **data** ([pf5b](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-189/works/pf5b/) [§7.2.2, exercises](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-189/works/pf5b/7.2.2/exercises/), p. 32 (draft pagination); observed): Variance can dominate: for self-avoiding up/down/right paths across an m x n grid the probe has E D = m^(n-1) but E D^2 = Theta(rho_m^n) with rho_m = 2m + O(1); the generating function of E D^2 over n is rational, e.g. (z + z^2)/(1 - 9z - 6z^2) for m = 3, with numerators and denominators obeying a recurrence in m (Bousquet-Melou, Combinatorics, Probability and Computing 23, 2014).
  Evidence: [fasc5b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-189/sources/#src-fasc5b-ps-gz) exercise 70 p.32; answer p.49

### Examples

- **example** ([pf5b](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-189/works/pf5b/) [§7.2.2, exercises](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-189/works/pf5b/7.2.2/exercises/), p. 31 (draft pagination); observed): Using the estimator as a proof tool: Cayley's sequence Pn (x1 = 1, 1 \<= x(k+1) \<= 2xk; 1, 2, 6, 26, 166, 1626, ...; also profiles of binary trees of height n and binary partitions of 2^n - 1) satisfies Pn \>= 2^C(n,2)/(n-1)!, by lower-bounding the product of degrees along a random path; Pn itself is computable exactly by a joint recurrence in O(n^5) bit operations.
  Evidence: [fasc5b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-189/sources/#src-fasc5b-ps-gz) exercise 61 p.31; answer p.46

### Limitations

- **limitation** ([pf5b](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-189/works/pf5b/) [§7.2.2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-189/works/pf5b/7.2.2/), p. 20 (draft pagination); observed): Good for the order of magnitude when the tree is reasonably homogeneous (16 queens: standard deviation about equal to the mean); poor when cost is concentrated on rare deep branches (binomial tree; maximum-length king paths).
  Evidence: [fasc5b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-189/sources/#src-fasc5b-ps-gz) pp.20-23
- **limitation** ([pf5b](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-189/works/pf5b/) [§7.2.2, exercises](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-189/works/pf5b/7.2.2/exercises/), p. 30 (draft pagination); observed): On the binomial tree (Pl = 'x1 \> ... \> xl', Dk = {1..n}, 2^n nodes) the probe's depth behaves like the number of heads among independent coins with probabilities 1/k, so the estimate is quasi-surely below exp((ln n)^2 ln ln n): typical estimates are drastically low.
  Evidence: [fasc5b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-189/sources/#src-fasc5b-ps-gz) exercise 52 p.30; answer p.44

## Where it is treated

| How | Section |
|---|---|
| defined | pf5b [§7.2.2 Backtrack programming](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-189/works/pf5b/7.2.2/) |
| defined | v4f5 [§7.2.2 Backtrack programming](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-189/works/v4f5/7.2.2/) |
| defined | v4b [§7.2.2 Backtrack programming](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-189/works/v4b/7.2.2/) |
| occurs | pf9c [§7.2.2.9 Estimating backtrack costs](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-189/works/pf9c/7.2.2.9/) |

## Neighbourhood

| Relation | Concept | Standing | Evidence |
|---|---|---|---|
| → analyses | [Algorithm 7.2.2B (Basic backtrack)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-189/concepts/algorithm-7-2-2b/) | (observed) | pf5b:7.2.2 pp.18-23: running-time estimates of backtrack programs set up as for Algorithm B ([fasc5b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-189/sources/#src-fasc5b-ps-gz)) |
| → requires | [Backtrack tree (search tree) and its profile](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-189/concepts/backtrack-tree/) | (observed) | pf5b:7.2.2 pp.19-20 ([fasc5b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-189/sources/#src-fasc5b-ps-gz)) |
| → specialises | [Importance sampling](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-189/concepts/importance-sampling/) | (observed) | pf5b:7.2.2 p.26: 'special cases of so-called importance sampling' ([fasc5b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-189/sources/#src-fasc5b-ps-gz)) |
| → applied-to | [n queens problem](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-189/concepts/n-queens-problem/) | (observed) | pf5b:7.2.2 pp.18-20 and exercise 6 ([fasc5b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-189/sources/#src-fasc5b-ps-gz)) |
| → requires | [Theorem 7.2.2E and Corollary 7.2.2E (unbiased Monte Carlo cost of a backtrack tree)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-189/concepts/theorem-7-2-2e/) | (observed) | pf5b:7.2.2 p.20 and exercises 51, 54-55, 61 ([fasc5b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-189/sources/#src-fasc5b-ps-gz)) |
| ← solved by | [Algorithm 7.2.2.9C (Chen subset sampling)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-189/concepts/algorithm-7-2-2-9c/) | (observed) | pf9c:7.2.2.9 pp.6-7 ([fasc9c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-189/sources/#src-fasc9c-ps-gz)) |
| ← solved by | [Algorithm 7.2.2.9P (Path sampling)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-189/concepts/algorithm-7-2-2-9p/) | (observed) | pf9c:7.2.2.9 p.2 ([fasc9c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-189/sources/#src-fasc9c-ps-gz)) |
| ← solved by | [Algorithm 7.2.2E (Estimated cost of backtrack)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-189/concepts/algorithm-7-2-2e/) | (observed) | pf5b:7.2.2 p.21 ([fasc5b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-189/sources/#src-fasc5b-ps-gz)) |
| ← proved by | [Theorem 7.2.2E and Corollary 7.2.2E (unbiased Monte Carlo cost of a backtrack tree)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-189/concepts/theorem-7-2-2e/) | (observed) | pf5b:7.2.2 p.20 ([fasc5b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-189/sources/#src-fasc5b-ps-gz)) |

Outgoing relations (→) are recorded in this concept's record; incoming ones (←) in the other concept's. Dashed lines in the diagram are provisional.

## Errata

Knuth's corrections that the inventory's structured errata rows attach to this concept, summarised in the inventory's own words; the corrections themselves are in his errata files.

| Erratum | Work | Where | Nature | Summary | Standing |
|---|---|---|---|---|---|
| [`err4b.textxt:22`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-189/errata/#err4b-textxt-22) | [v4b](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-189/works/v4b/) | p. 49, first line of step E5 | algorithm | Reorders step E5 so that D is multiplied by d before the test for termination when d = 0. | (observed) |
| [`err4b.textxt:23`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-189/errata/#err4b-textxt-23) | [v4b](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-189/works/v4b/) | p. 49, replacement for the final six lines | new-text | Rewrites the last six lines of the discussion of Algorithm E: the expected final D equals the number of solutions because each is reached with probability 1/D, and step E2 may terminate successfully before l exceeds n. | (observed) |
| [`err4f5.textxt:29`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-189/errata/#err4f5-textxt-29) | [v4f5](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-189/works/v4f5/) | p. 48, line 19 | typo | 'shaky grounds' becomes 'shaky ground'. | (observed) |
| [`err4f5.textxt:30`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-189/errata/#err4f5-textxt-30) | [v4f5](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-189/works/v4f5/) | p. 48, line 2 before {\eq(34)} | bibliography | Line 2 before equation (34): reorders the cited authors as Chatterjee and Diaconis. | (observed) |
| [`err4f5.textxt:31`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-189/errata/#err4f5-textxt-31) | [v4f5](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-189/works/v4f5/) | p. 48, and 49 | notation | Pages 48-49: the estimate notation Q_N is replaced by chi-hat_N, to agree with the future Section 7.2.2.9. | (observed) |

## Research

Investigations whose working records this concept's record cites as evidence: their findings, checks and executable tools. They are independent research, kept apart from Knuth's text and from the canonical records.

| Investigation | Record | Findings | Tools |
|---|---|---|---|
| [oeis-facets-second-reader](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-189/research/crosswalk/oeis-facets-second-reader/) | `research/crosswalk/oeis-facets-second-reader/` | 3 observation, 1 operation | 3 |
| [oeis-named-sequences](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-189/research/crosswalk/oeis-named-sequences/) | `research/crosswalk/oeis-named-sequences/` | 5 gap, 1 observation, 1 lead | 4 |
| [pf5b-pf9c-facets-second-reader: log](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-189/research/crosswalk/pf5b-pf9c-facets-second-reader/) | `research/crosswalk/pf5b-pf9c-facets-second-reader/` | 5 observation, 1 gap | 3 |
| [concepts-backtracking](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-189/research/inventory/concepts-backtracking/) | `research/inventory/concepts-backtracking/` | 2 observation, 1 operation, 1 obstruction, 1 conjecture | – |
| [printed-pf5-pf6-concept-locators](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-189/research/inventory/printed-pf5-pf6-concept-locators/) | `research/inventory/printed-pf5-pf6-concept-locators/` | 3  | 2 |

## Classifications

| Scheme | Code | Match | Standing | Evidence |
|---|---|---|---|---|
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-189/classifications/msc2020/) | [`65C05`](https://zbmath.org/classification/?q=cc%3A65C05) Monte Carlo methods | broader external class | (observed) | MSC2020 'Monte Carlo methods'; code and label verified in [`research/inventory/concepts-backtracking/authorities.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/concepts-backtracking/authorities.tsv) (msc2020); match strength is our judgement |
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-189/classifications/msc2020/) | [`68W20`](https://zbmath.org/classification/?q=cc%3A68W20) Randomized algorithms | broader external class | (observed) | MSC2020 'Randomized algorithms'; code and label verified in authorities.tsv (msc2020); match strength is our judgement |
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-189/classifications/msc2020/) | [`68W40`](https://zbmath.org/classification/?q=cc%3A68W40) Analysis of algorithms | related | (observed) | MSC2020 'Analysis of algorithms'; code and label verified in authorities.tsv (msc2020); match strength is our judgement |
| [Wikidata](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-189/classifications/wikidata/) | [`Q1539564`](https://www.wikidata.org/wiki/Q1539564) | broader external class | (observed) | item Q1539564, importance sampling: distribution estimation technique (enwiki 'Importance sampling', rev 2572547608), in this reading's saved Special:EntityData answer ([`research/crosswalk/pf5b-pf9c-facets-second-reader/data/items-Q1539564.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf5b-pf9c-facets-second-reader/data/items-Q1539564.json), 2026-12-08); basis read on pf5b ([fasc5b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-189/sources/#src-fasc5b-ps-gz), sha256 0e8695be…) p.26: after citing the Monte Carlo estimates of backtrack cost, Knuth says such methods can be considered special cases of so-called importance sampling; match strength is a classification judgement, agreed by a second reader (second reading 2026-12-08, [`research/crosswalk/pf5b-pf9c-facets-second-reader`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf5b-pf9c-facets-second-reader)) |
| [OEIS](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-189/classifications/oeis/) | [`A002449`](https://oeis.org/A002449) | related | (observed) | entry name 'Number of different types of binary trees of height n.'; quoted terms compared with the entry data in [`research/crosswalk/oeis-named-sequences/data/oeis/s-cayley.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/oeis-named-sequences/data/oeis/s-cayley.json) (oeis.org JSON, sha256 346b439a48b3…, 2026-12-07): entry names binary trees of height n and cites Cayley 1857 (reference added by Knuth); the record calls the run Cayley's sequence P_n and quotes no index, so offset not compared; second reading 2026-12-07 ([`research/crosswalk/oeis-facets-second-reader/README.md`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/oeis-facets-second-reader/README.md)): pf5b p.31 exercise 61 defines P_n with x_1 = 1, so P_1..P_6 = 1, 2, 6, 26, 166, 1626 = A002449(1..6) (entry offset 0) in the oeisdata record; match strength is a classification judgement |
