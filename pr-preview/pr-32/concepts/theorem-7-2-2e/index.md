# Theorem 7.2.2E and Corollary 7.2.2E (unbiased Monte Carlo cost of a backtrack tree)

> The expected value of c() + D1(c(X1) + D2(c(X1X2) + D3(c(X1X2X3) + ...))), along a path chosen by picking a uniformly random child at each node (Dk the branching degrees met), equals the total cost of the backtrack tree; with every cost 1 it is the number of nodes, E(1 + D1 + D1D2 + ...).

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-32/concepts/theorem-7-2-2e/

Concept `theorem-7-2-2e`, type theorem.

# Theorem 7.2.2E and Corollary 7.2.2E (unbiased Monte Carlo cost of a backtrack tree)

The expected value of c() + D1(c(X1) + D2(c(X1X2) + D3(c(X1X2X3) + ...))), along a path chosen by picking a uniformly random child at each node (Dk the branching degrees met), equals the total cost of the backtrack tree; with every cost 1 it is the number of nodes, E(1 + D1 + D1D2 + ...).

- **Record**: `theorem-7-2-2e` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/theorem-7-2-2e.toml))
- **Type**: theorem
- **Aliases**: Theorem E (Section 7.2.2), Corollary E (Section 7.2.2), Knuth's tree-size estimator

## Where it is treated

| How | Section |
|---|---|
| defined | `pf5b:7.2.2:thm-E` (no unit record yet) |
| defined | `pf5b:7.2.2:cor-E` (no unit record yet) |
| defines (unit record) | pf5b [§7.2.2 Backtrack programming](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-32/works/pf5b/7.2.2/) |

## Neighbourhood

| Relation | Concept | Standing | Evidence |
|---|---|---|---|
| → proves | [Monte Carlo estimation of backtrack cost](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-32/concepts/backtrack-cost-estimation/) | (observed) | pf5b:7.2.2 p.20 ([fasc5b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-32/sources/#src-fasc5b-ps-gz)) |
| → analyses | [Algorithm 7.2.2E (Estimated cost of backtrack)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-32/concepts/algorithm-7-2-2e/) | (observed) | pf5b:7.2.2 p.21: E(S) is the true cost ([fasc5b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-32/sources/#src-fasc5b-ps-gz)) |
| → requires | [Backtrack tree (search tree) and its profile](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-32/concepts/backtrack-tree/) | (observed) | pf5b:7.2.2 pp.19-20 ([fasc5b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-32/sources/#src-fasc5b-ps-gz)) |
| ← required by | [Algorithm 7.2.2E (Estimated cost of backtrack)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-32/concepts/algorithm-7-2-2e/) | (observed) | pf5b:7.2.2 pp.20-21: E(S) = C() is Theorem E ([fasc5b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-32/sources/#src-fasc5b-ps-gz)) |
| ← required by | [Monte Carlo estimation of backtrack cost](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-32/concepts/backtrack-cost-estimation/) | (observed) | pf5b:7.2.2 p.20 and exercises 51, 54-55, 61 ([fasc5b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-32/sources/#src-fasc5b-ps-gz)) |

Outgoing relations (→) are recorded in this concept's record; incoming ones (←) in the other concept's. Dashed lines in the diagram are provisional.

## Classifications

| Scheme | Code | Match | Standing | Evidence |
|---|---|---|---|---|
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-32/classifications/msc2020/) | [`65C05`](https://zbmath.org/classification/?q=cc%3A65C05) | broader external class | (observed) | MSC2020 'Monte Carlo methods'; code and label verified in [`research/inventory/concepts-backtracking/authorities.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/concepts-backtracking/authorities.tsv) (msc2020); match strength is our judgement |
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-32/classifications/msc2020/) | [`68W40`](https://zbmath.org/classification/?q=cc%3A68W40) | broader external class | (observed) | MSC2020 'Analysis of algorithms'; code and label verified in [`research/inventory/concepts-backtracking/authorities.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/concepts-backtracking/authorities.tsv) (msc2020); match strength is our judgement |
| [Wikidata](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-32/classifications/wikidata/) | [`Q1539564`](https://www.wikidata.org/wiki/Q1539564) | broader external class | (provisional) | Wikidata search API 2026-12-04: 'importance sampling', 'distribution estimation technique'; Knuth calls the method a special case of importance sampling (pf5b p.26); entity not pinned |

A provisional mapping is a classification judgement not yet checked against the authority's pinned file; its link is offered for checking, not as a verified entry.
