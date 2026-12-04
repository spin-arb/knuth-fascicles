# Multiple covering with colors (MCC)

> Multiple covering with colors: each primary item must be covered a number of times within a prescribed interval [u..v], with colour-consistent secondary items. It contains XCC (u = v = 1) and the classical set cover problem.

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-20/concepts/mcc-problem/

Concept `mcc-problem`, type problem.

# Multiple covering with colors (MCC)

Multiple covering with colors: each primary item must be covered a number of times within a prescribed interval [u..v], with colour-consistent secondary items. It contains XCC (u = v = 1) and the classical set cover problem.

- **Record**: `mcc-problem` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/mcc-problem.toml))
- **Type**: problem
- **Aliases**: MCC, covering with multiplicities and colors, exact cover with multiplicities

## Where it is treated

| How | Section |
|---|---|
| defined | pf5c [§7.2.2.1 Dancing links](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-20/works/pf5c/7.2.2.1/) |

## Neighbourhood

| Relation | Concept | Standing | Evidence |
|---|---|---|---|
| → generalises | [Exact covering with colors (XCC)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-20/concepts/xcc-problem/) | (observed) | pf5c:7.2.2.1 p.29 ([fasc5c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-20/sources/#src-fasc5c-ps-gz)) |
| → generalises | `set-cover-problem` (no concept record yet) | (observed) | pf5c:7.2.2.1 p.29 ([fasc5c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-20/sources/#src-fasc5c-ps-gz)): u_j = 1, v_j = M without secondary items is the cover problem of 7.2.2.6 |
| ← solved by | [Algorithm 7.2.2.1M (covering with multiplicities and colors)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-20/concepts/algorithm-7-2-2-1m/) | (observed) | pf5c:7.2.2.1 p.33 ([fasc5c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-20/sources/#src-fasc5c-ps-gz)) |
| ← approached by | [Dancing links](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-20/concepts/dancing-links/) | (observed) | pf5c:7.2.2.1 pp.31-34 ([fasc5c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-20/sources/#src-fasc5c-ps-gz)) |
| ← approached by | [MRV heuristic (minimum remaining values)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-20/concepts/mrv-heuristic/) | (observed) | pf5c:7.2.2.1 p.33 step M3 and exercise 166 ([fasc5c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-20/sources/#src-fasc5c-ps-gz)) |
| ← specialised by | [Exact covering with colors (XCC)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-20/concepts/xcc-problem/) | (observed) | pf5c:7.2.2.1 p.29 ([fasc5c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-20/sources/#src-fasc5c-ps-gz)): every XCC problem is the case u_j = v_j = 1 |

Outgoing relations (→) are recorded in this concept's record; incoming ones (←) in the other concept's. Dashed lines in the diagram are provisional.

## Classifications

| Scheme | Code | Match | Standing | Evidence |
|---|---|---|---|---|
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-20/classifications/msc2020/) | [`05B40`](https://zbmath.org/classification/?q=cc%3A05B40) | broader external class | (provisional) | code and label 'Combinatorial aspects of packing and covering' verified in MSC_2020.csv (sha256 f7c88935...d3c78c, msc2020.org, retrieved 2026-12-04); placement is a classification judgement |
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-20/classifications/msc2020/) | [`90C10`](https://zbmath.org/classification/?q=cc%3A90C10) | related | (provisional) | code and label 'Integer programming' verified in MSC_2020.csv (sha256 f7c88935...d3c78c, msc2020.org, retrieved 2026-12-04); placement is a classification judgement; column sums in intervals |

A provisional mapping is a classification judgement not yet checked against the authority's pinned file; its link is offered for checking, not as a verified entry.
