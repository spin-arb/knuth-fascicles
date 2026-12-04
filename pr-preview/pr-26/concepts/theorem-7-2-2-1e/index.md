# Theorem 7.2.2.1E (search-tree size of Algorithm X)

> Theorem E (Eppstein): Algorithm X with MRV on a strict n-option exact cover problem explores O(4^{n/5}) search-tree nodes, and Omega(7^{n/8}) can occur.

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-26/concepts/theorem-7-2-2-1e/

Concept `theorem-7-2-2-1e`, type theorem.

# Theorem 7.2.2.1E (search-tree size of Algorithm X)

Theorem E (Eppstein): Algorithm X with MRV on a strict n-option exact cover problem explores O(4^{n/5}) search-tree nodes, and Omega(7^{n/8}) can occur.

- **Record**: `theorem-7-2-2-1e` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/theorem-7-2-2-1e.toml))
- **Type**: theorem
- **Aliases**: Theorem E (Eppstein), doomsday function bound

## Where it is treated

| How | Section |
|---|---|
| defined | pf5c [§7.2.2.1 Dancing links](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-26/works/pf5c/7.2.2.1/) |

## Neighbourhood

| Relation | Concept | Standing | Evidence |
|---|---|---|---|
| → analyses | [Algorithm 7.2.2.1X (exact cover via dancing links)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-26/concepts/algorithm-7-2-2-1x/) | (observed) | pf5c:7.2.2.1 pp.34-36 ([fasc5c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-26/sources/#src-fasc5c-ps-gz)) |
| → requires | [MRV heuristic (minimum remaining values)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-26/concepts/mrv-heuristic/) | (observed) | pf5c:7.2.2.1 p.34 ([fasc5c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-26/sources/#src-fasc5c-ps-gz)): D(n) bounds the tree when step X3 uses MRV |
| → attributed-to | `person:david-eppstein` (no concept record yet) | (observed) | pf5c:7.2.2.1 p.36 and exercise 182 (p.83) ([fasc5c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-26/sources/#src-fasc5c-ps-gz)) |

Outgoing relations (→) are recorded in this concept's record; incoming ones (←) in the other concept's. Dashed lines in the diagram are provisional.

## Classifications

| Scheme | Code | Match | Standing | Evidence |
|---|---|---|---|---|
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-26/classifications/msc2020/) | [`68W40`](https://zbmath.org/classification/?q=cc%3A68W40) | broader external class | (provisional) | code and label 'Analysis of algorithms' verified in MSC_2020.csv (sha256 f7c88935...d3c78c, msc2020.org, retrieved 2026-12-04); placement is a classification judgement |

A provisional mapping is a classification judgement not yet checked against the authority's pinned file; its link is offered for checking, not as a verified entry.
