# Exploiting local equivalence (bipairs)

> When two pairs of disjoint options cover the same items (a bipair), every solution using one pair has a twin using the other; forbidding one half of each bipair, chosen consistently, removes redundant search without losing solvability.

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-32/concepts/local-equivalence/

Concept `local-equivalence`, type technique.

# Exploiting local equivalence (bipairs)

When two pairs of disjoint options cover the same items (a bipair), every solution using one pair has a twin using the other; forbidding one half of each bipair, chosen consistently, removes redundant search without losing solvability.

- **Record**: `local-equivalence` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/local-equivalence.toml))
- **Type**: technique
- **Aliases**: bipair, bipairs, local equivalence, strong exact covering

## Where it is treated

| How | Section |
|---|---|
| defined | pf5c [§7.2.2.1 Dancing links](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-32/works/pf5c/7.2.2.1/) |

## Neighbourhood

| Relation | Concept | Standing | Evidence |
|---|---|---|---|
| → applied-to | [Exact cover problem (XC)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-32/concepts/exact-cover-problem/) | (observed) | pf5c:7.2.2.1 pp.42-44 ([fasc5c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-32/sources/#src-fasc5c-ps-gz)) |
| → requires | [Primary and secondary items](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-32/concepts/primary-and-secondary-items/) | (observed) | pf5c:7.2.2.1 p.43 ([fasc5c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-32/sources/#src-fasc5c-ps-gz)): a new secondary item excludes one half of a bipair |
| ← proved by | [Theorem 7.2.2.1S (strong solutions exist)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-32/concepts/theorem-7-2-2-1s/) | (observed) | pf5c:7.2.2.1 p.44 ([fasc5c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-32/sources/#src-fasc5c-ps-gz)): Theorem S justifies excluding one half of each canonical bipair |

Outgoing relations (→) are recorded in this concept's record; incoming ones (←) in the other concept's. Dashed lines in the diagram are provisional.

## Classifications

| Scheme | Code | Match | Standing | Evidence |
|---|---|---|---|---|
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-32/classifications/msc2020/) | [`05B40`](https://zbmath.org/classification/?q=cc%3A05B40) | broader external class | (provisional) | code and label 'Combinatorial aspects of packing and covering' verified in MSC_2020.csv (sha256 f7c88935...d3c78c, msc2020.org, retrieved 2026-12-04); placement is a classification judgement |

A provisional mapping is a classification judgement not yet checked against the authority's pinned file; its link is offered for checking, not as a verified entry.
