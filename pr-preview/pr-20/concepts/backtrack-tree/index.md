# Backtrack tree (search tree) and its profile

> The tree whose nodes are the prefixes x1...xl for which every cutoff Pk (k <= l) holds, with root the empty prefix and edges labelled by the value appended; its nodes are exactly the times a backtrack program enters a level, so its size and per-node cost determine the running time. The profile (p0, 

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-20/concepts/backtrack-tree/

Concept `backtrack-tree`, type mathematical-object.

# Backtrack tree (search tree) and its profile

The tree whose nodes are the prefixes x1...xl for which every cutoff Pk (k <= l) holds, with root the empty prefix and edges labelled by the value appended; its nodes are exactly the times a backtrack program enters a level, so its size and per-node cost determine the running time. The profile (p0, p1, ..., pn) counts nodes per level, and pn is the number of solutions.

- **Record**: `backtrack-tree` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/backtrack-tree.toml))
- **Type**: mathematical-object
- **Aliases**: search tree, profile of a backtrack tree

## Where it is treated

| How | Section |
|---|---|
| defined | pf5b [§7.2.2 Backtrack programming](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-20/works/pf5b/7.2.2/) |

## Neighbourhood

| Relation | Concept | Standing | Evidence |
|---|---|---|---|
| → requires | [Backtrack programming](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-20/concepts/backtracking/) | (observed) | pf5b:7.2.2 p.3 ([fasc5b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-20/sources/#src-fasc5b-ps-gz)) |
| ← required by | [Algorithm 7.2.2B (Basic backtrack)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-20/concepts/algorithm-7-2-2b/) | (observed) | pf5b:7.2.2 p.3: the tree is the trace of step B2 ([fasc5b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-20/sources/#src-fasc5b-ps-gz)) |
| ← required by | [Monte Carlo estimation of backtrack cost](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-20/concepts/backtrack-cost-estimation/) | (observed) | pf5b:7.2.2 pp.19-20 ([fasc5b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-20/sources/#src-fasc5b-ps-gz)) |
| ← required by | [Backtrack programming](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-20/concepts/backtracking/) | (observed) | pf5b:7.2.2 p.3 ([fasc5b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-20/sources/#src-fasc5b-ps-gz)) |
| ← required by | [Theorem 7.2.2E and Corollary 7.2.2E (unbiased Monte Carlo cost of a backtrack tree)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-20/concepts/theorem-7-2-2e/) | (observed) | pf5b:7.2.2 pp.19-20 ([fasc5b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-20/sources/#src-fasc5b-ps-gz)) |

Outgoing relations (→) are recorded in this concept's record; incoming ones (←) in the other concept's. Dashed lines in the diagram are provisional.

## Classifications

| Scheme | Code | Match | Standing | Evidence |
|---|---|---|---|---|
| [OEIS](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-20/classifications/oeis/) | [`A319283`](https://oeis.org/A319283) | related | (observed) | number of nodes of the n-queens backtrack tree; pinned in [`research/inventory/concepts-backtracking/authorities.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/concepts-backtracking/authorities.tsv) (oeis) |
| [OEIS](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-20/classifications/oeis/) | [`A319284`](https://oeis.org/A319284) | related | (observed) | profiles of the n-queens backtrack tree; pinned in authorities.tsv (oeis) |
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-20/classifications/msc2020/) | [`68R05`](https://zbmath.org/classification/?q=cc%3A68R05) | broader external class | (observed) | MSC2020 'Combinatorics in computer science'; code and label verified in [`research/inventory/concepts-backtracking/authorities.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/concepts-backtracking/authorities.tsv) (msc2020); match strength is our judgement |
