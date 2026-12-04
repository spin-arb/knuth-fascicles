# Primary and secondary items

> Splitting the items of an exact cover problem into primary (covered exactly once) and secondary (covered at most once) items; replaces slack options and is the hook for colours, symmetry breaking and many encodings.

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-26/concepts/primary-and-secondary-items/

Concept `primary-and-secondary-items`, type technique.

# Primary and secondary items

Splitting the items of an exact cover problem into primary (covered exactly once) and secondary (covered at most once) items; replaces slack options and is the hook for colours, symmetry breaking and many encodings.

- **Record**: `primary-and-secondary-items` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/primary-and-secondary-items.toml))
- **Type**: technique
- **Aliases**: required and elective items, primary items, secondary items

## Where it is treated

| How | Section |
|---|---|
| defined | pf5c [§7.2.2.1 Dancing links](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-26/works/pf5c/7.2.2.1/) |

## Neighbourhood

| Relation | Concept | Standing | Evidence |
|---|---|---|---|
| → applied-to | [Exact cover problem (XC)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-26/concepts/exact-cover-problem/) | (observed) | pf5c:7.2.2.1 p.7 ([fasc5c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-26/sources/#src-fasc5c-ps-gz)) |
| → applied-to | [n queens problem](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-26/concepts/n-queens-problem/) | (observed) | pf5c:7.2.2.1 pp.6-8 ([fasc5c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-26/sources/#src-fasc5c-ps-gz)) |
| ← required by | [Exact cover problem (XC)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-26/concepts/exact-cover-problem/) | (observed) | pf5c:7.2.2.1 p.7 ([fasc5c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-26/sources/#src-fasc5c-ps-gz)) |
| ← required by | [Exploiting local equivalence (bipairs)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-26/concepts/local-equivalence/) | (observed) | pf5c:7.2.2.1 p.43 ([fasc5c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-26/sources/#src-fasc5c-ps-gz)): a new secondary item excludes one half of a bipair |
| ← required by | [Exact covering with colors (XCC)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-26/concepts/xcc-problem/) | (observed) | pf5c:7.2.2.1 p.24 ([fasc5c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-26/sources/#src-fasc5c-ps-gz)) |

Outgoing relations (→) are recorded in this concept's record; incoming ones (←) in the other concept's. Dashed lines in the diagram are provisional.

## Classifications

| Scheme | Code | Match | Standing | Evidence |
|---|---|---|---|---|
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-26/classifications/msc2020/) | [`05B40`](https://zbmath.org/classification/?q=cc%3A05B40) | broader external class | (provisional) | code and label 'Combinatorial aspects of packing and covering' verified in MSC_2020.csv (sha256 f7c88935...d3c78c, msc2020.org, retrieved 2026-12-04); placement is a classification judgement |

A provisional mapping is a classification judgement not yet checked against the authority's pinned file; its link is offered for checking, not as a verified entry.
