# Theorem 7.2.2E and Corollary 7.2.2E (unbiased Monte Carlo cost of a backtrack tree)

> The expected value of c() + D1(c(X1) + D2(c(X1X2) + D3(c(X1X2X3) + ...))), along a path chosen by picking a uniformly random child at each node (Dk the branching degrees met), equals the total cost of the backtrack tree; with every cost 1 it is the number of nodes, E(1 + D1 + D1D2 + ...).

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-194/concepts/theorem-7-2-2e/

Concept `theorem-7-2-2e`, type theorem.

# Theorem 7.2.2E and Corollary 7.2.2E (unbiased Monte Carlo cost of a backtrack tree)

The expected value of c() + D1(c(X1) + D2(c(X1X2) + D3(c(X1X2X3) + ...))), along a path chosen by picking a uniformly random child at each node (Dk the branching degrees met), equals the total cost of the backtrack tree; with every cost 1 it is the number of nodes, E(1 + D1 + D1D2 + ...).

- **Record**: `theorem-7-2-2e` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/theorem-7-2-2e.toml))
- **Type**: theorem
- **Aliases**: Theorem E (Section 7.2.2), Corollary E (Section 7.2.2), Knuth's tree-size estimator

## Content

Statements in the inventory's own words and notation, each located on a page of its source and carrying its standing and evidence. Formulas and numbers are stated exactly; prose, steps and exercises are summarised, never transcribed.

### What it is

- **definition** ([pf5b](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-194/works/pf5b/) [§7.2.2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-194/works/pf5b/7.2.2/), p. 20 (draft pagination); observed): Nodes are prefixes x1...xl; c(x1...xl) is the cost at that node; C(x1...xl) is the subtree cost, with the recurrence C(x1..xl) = c(x1..xl) + sum over the d legal children y of C(x1..xl y). C() is the total cost.
  Evidence: [fasc5b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-194/sources/#src-fasc5b-ps-gz) pp.19-20
- **assumption** ([pf5b](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-194/works/pf5b/) [§7.2.2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-194/works/pf5b/7.2.2/), p. 21 (draft pagination); observed): Uniform child choice at each node; the estimate is unbiased but its variance depends on how balanced the tree is (the binomial tree is an extreme case: see algorithm-7-2-2e).
  Evidence: [fasc5b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-194/sources/#src-fasc5b-ps-gz) pp.20-21

### Results

- **theorem** ([pf5b](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-194/works/pf5b/) [§7.2.2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-194/works/pf5b/7.2.2/), p. 20 (draft pagination); observed): Theorem E: if X1, X2, ... are chosen by moving from the root to a uniformly random child at each node until a leaf, with Dk the number of children of the node at depth k-1, then C() = E\[ c() + D1(c(X1) + D2(c(X1X2) + D3(c(X1X2X3) + ...))) \].
  Evidence: [fasc5b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-194/sources/#src-fasc5b-ps-gz) p.20
- **theorem** ([pf5b](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-194/works/pf5b/) [§7.2.2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-194/works/pf5b/7.2.2/), p. 20 (draft pagination); observed): Corollary E (all costs 1): the number of nodes of the backtrack tree equals E(1 + D1 + D1D2 + D1D2D3 + ...) = E(1 + D1(1 + D2(1 + D3(1 + ...)))).
  Evidence: [fasc5b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-194/sources/#src-fasc5b-ps-gz) p.20
- **proof** ([pf5b](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-194/works/pf5b/) [§7.2.2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-194/works/pf5b/7.2.2/), p. 20 (draft pagination); observed): A node x1...xl whose ancestors have degrees d1, ..., dl is reached with probability 1/(d1...dl) and then contributes d1...dl c(x1...xl); so its expected contribution is exactly c(x1...xl), and linearity of expectation sums these over all nodes.
  Evidence: [fasc5b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-194/sources/#src-fasc5b-ps-gz) p.20

### Examples

- **example** ([pf5b](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-194/works/pf5b/) [§7.2.2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-194/works/pf5b/7.2.2/), p. 20 (draft pagination); observed): 4-queens tree (17 nodes): six root-to-leaf paths with probabilities 1/8, 1/8, 1/4, 1/4, 1/8, 1/8; the first contributes c()/8 + c(1)/2 + c(13).
  Evidence: [fasc5b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-194/sources/#src-fasc5b-ps-gz) p.20

### History

- **history** ([pf5b](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-194/works/pf5b/) [§7.2.2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-194/works/pf5b/7.2.2/), p. 26 (draft pagination); observed): First described briefly by M. Hall, Jr. and D. E. Knuth (AMM 72, no. 2 part 2, 1965, 21-28), in detail by Knuth (Math. Comp. 29, 1975, 121-136); a special case of importance sampling (Hammersley and Handscomb, Monte Carlo Methods, 1964, 57-59); random self-avoiding walks of this kind were inaugurated by M. N. and A. W. Rosenbluth (J. Chem. Phys. 23, 1955).
  Evidence: [fasc5b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-194/sources/#src-fasc5b-ps-gz) p.26

## Where it is treated

| How | Section |
|---|---|
| defined | `pf5b:7.2.2:thm-E` (no unit record yet) |
| defined | `pf5b:7.2.2:cor-E` (no unit record yet) |
| defined | `v4f5:7.2.2:thm-E` (no unit record yet) |
| defined | `v4b:7.2.2:thm-E` (no unit record yet) |
| defined | `v4f5:7.2.2:cor-E` (no unit record yet) |
| defined | `v4b:7.2.2:cor-E` (no unit record yet) |
| occurs | pf9c [§7.2.2.9 Estimating backtrack costs](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-194/works/pf9c/7.2.2.9/) |
| defines (unit record) | pf5b [§7.2.2 Backtrack programming](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-194/works/pf5b/7.2.2/) |
| defines (unit record) | v4b [§7.2.2 Backtrack programming](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-194/works/v4b/7.2.2/) |
| defines (unit record) | v4f5 [§7.2.2 Backtrack programming](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-194/works/v4f5/7.2.2/) |

## Neighbourhood

| Relation | Concept | Standing | Evidence |
|---|---|---|---|
| → proves | [Monte Carlo estimation of backtrack cost](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-194/concepts/backtrack-cost-estimation/) | (observed) | pf5b:7.2.2 p.20 ([fasc5b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-194/sources/#src-fasc5b-ps-gz)) |
| → analyses | [Algorithm 7.2.2E (Estimated cost of backtrack)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-194/concepts/algorithm-7-2-2e/) | (observed) | pf5b:7.2.2 p.21: E(S) is the true cost ([fasc5b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-194/sources/#src-fasc5b-ps-gz)) |
| → requires | [Backtrack tree (search tree) and its profile](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-194/concepts/backtrack-tree/) | (observed) | pf5b:7.2.2 pp.19-20 ([fasc5b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-194/sources/#src-fasc5b-ps-gz)) |
| ← required by | [Algorithm 7.2.2.9P (Path sampling)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-194/concepts/algorithm-7-2-2-9p/) | (observed) | pf9c:7.2.2.9 p.2: unbiasedness via Pr(s) = 1/w(s), the argument of Theorem 7.2.2E ([fasc9c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-194/sources/#src-fasc9c-ps-gz)) |
| ← required by | [Algorithm 7.2.2E (Estimated cost of backtrack)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-194/concepts/algorithm-7-2-2e/) | (observed) | pf5b:7.2.2 pp.20-21: E(S) = C() is Theorem E ([fasc5b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-194/sources/#src-fasc5b-ps-gz)) |
| ← required by | [Monte Carlo estimation of backtrack cost](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-194/concepts/backtrack-cost-estimation/) | (observed) | pf5b:7.2.2 p.20 and exercises 51, 54-55, 61 ([fasc5b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-194/sources/#src-fasc5b-ps-gz)) |

Outgoing relations (→) are recorded in this concept's record; incoming ones (←) in the other concept's. Dashed lines in the diagram are provisional.

## Research

Investigations whose working records this concept's record cites as evidence: their findings, checks and executable tools. They are independent research, kept apart from Knuth's text and from the canonical records.

| Investigation | Record | Findings | Tools |
|---|---|---|---|
| [pf5b-pf9c-facets-second-reader: log](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-194/research/crosswalk/pf5b-pf9c-facets-second-reader/) | `research/crosswalk/pf5b-pf9c-facets-second-reader/` | 5 observation, 1 gap | 3 |
| [prefascicle-corrections-second-reader: log](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-194/research/crosswalk/prefascicle-corrections-second-reader/) | `research/crosswalk/prefascicle-corrections-second-reader/` | 5 observation, 1 negative | 2 |
| [concepts-backtracking](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-194/research/inventory/concepts-backtracking/) | `research/inventory/concepts-backtracking/` | 2 observation, 1 operation, 1 obstruction, 1 conjecture | – |
| [printed-pf5-pf6-concept-locators](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-194/research/inventory/printed-pf5-pf6-concept-locators/) | `research/inventory/printed-pf5-pf6-concept-locators/` | 3  | 2 |
| [unit-concept-backfill: units' defines/uses and concepts' defined_in/occurs_in, made mutual](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-194/research/inventory/unit-concept-backfill/) | `research/inventory/unit-concept-backfill/` | – | 1 |

## Classifications

| Scheme | Code | Match | Standing | Evidence |
|---|---|---|---|---|
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-194/classifications/msc2020/) | [`65C05`](https://zbmath.org/classification/?q=cc%3A65C05) Monte Carlo methods | broader external class | (observed) | MSC2020 'Monte Carlo methods'; code and label verified in [`research/inventory/concepts-backtracking/authorities.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/concepts-backtracking/authorities.tsv) (msc2020); match strength is our judgement |
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-194/classifications/msc2020/) | [`68W40`](https://zbmath.org/classification/?q=cc%3A68W40) Analysis of algorithms | broader external class | (observed) | MSC2020 'Analysis of algorithms'; code and label verified in [`research/inventory/concepts-backtracking/authorities.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/concepts-backtracking/authorities.tsv) (msc2020); match strength is our judgement |
| [Wikidata](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-194/classifications/wikidata/) | [`Q1539564`](https://www.wikidata.org/wiki/Q1539564) | related | (observed) | Wikidata search API 2026-12-04: 'importance sampling', 'distribution estimation technique'; Knuth calls the method a special case of importance sampling (pf5b p.26); entity not pinned; second reading 2026-12-08, [`research/crosswalk/pf5b-pf9c-facets-second-reader:`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf5b-pf9c-facets-second-reader:) item Q1539564, importance sampling: distribution estimation technique (enwiki 'Importance sampling', rev 2572547608), in this reading's saved Special:EntityData answer ([`research/crosswalk/pf5b-pf9c-facets-second-reader/data/items-Q1539564.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf5b-pf9c-facets-second-reader/data/items-Q1539564.json), 2026-12-08); read on pf5b ([fasc5b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-194/sources/#src-fasc5b-ps-gz), sha256 0e8695be…) p.20: match corrected from broadMatch to relatedMatch: Theorem E is the identity that the path-weighted expectation equals the cost of backtracking; p.26 calls the estimation methods special cases of importance sampling, but a theorem is not an instance of a sampling technique, so related (the method record backtrack-cost-estimation keeps broadMatch); kept provisional (one reader for the correction); further reading 2026-12-08, [`research/crosswalk/prefascicle-corrections-second-reader:`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/prefascicle-corrections-second-reader:) item Q1539564 'importance sampling' (distribution estimation technique; aliases none; enwiki 'Importance sampling', rev 2572547608) in this reading's Special:EntityData answer ([`research/crosswalk/prefascicle-corrections-second-reader/data/wikidata-items.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/prefascicle-corrections-second-reader/data/wikidata-items.json)); read on pf5b ([fasc5b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-194/sources/#src-fasc5b-ps-gz), sha256 0e8695be…, digest checked) pp.20, 26: Theorem E (p.20) is the unbiasedness identity for the path estimate; p.26 calls the estimation methods special cases of importance sampling; the theorem is associated with, not an instance of, the technique; match agreed by this further reader, so the placement now has two readers; match strength is a classification judgement |
