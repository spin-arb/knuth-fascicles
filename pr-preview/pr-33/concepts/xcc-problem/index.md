# Exact covering with colors (XCC)

> Exact covering with colors: an exact cover problem whose secondary items carry colours in each option, so several chosen options may share a secondary item provided they agree on its colour. It contains ordinary exact cover and every constraint satisfaction problem.

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-33/concepts/xcc-problem/

Concept `xcc-problem`, type problem.

# Exact covering with colors (XCC)

Exact covering with colors: an exact cover problem whose secondary items carry colours in each option, so several chosen options may share a secondary item provided they agree on its colour. It contains ordinary exact cover and every constraint satisfaction problem.

- **Record**: `xcc-problem` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/xcc-problem.toml))
- **Type**: problem
- **Aliases**: XCC, exact cover with colors, color-controlled covering

## Where it is treated

| How | Section |
|---|---|
| defined | pf5c [§7.2.2.1 Dancing links](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-33/works/pf5c/7.2.2.1/) |

## Neighbourhood

| Relation | Concept | Standing | Evidence |
|---|---|---|---|
| → generalises | [Exact cover problem (XC)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-33/concepts/exact-cover-problem/) | (observed) | pf5c:7.2.2.1 p.24 ([fasc5c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-33/sources/#src-fasc5c-ps-gz)) |
| → specialises | [Multiple covering with colors (MCC)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-33/concepts/mcc-problem/) | (observed) | pf5c:7.2.2.1 p.29 ([fasc5c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-33/sources/#src-fasc5c-ps-gz)): every XCC problem is the case u_j = v_j = 1 |
| → generalises | `constraint-satisfaction-problem` (no concept record yet) | (observed) | pf5c:7.2.2.1 p.28 and exercise 100 (p.70, answer p.142) ([fasc5c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-33/sources/#src-fasc5c-ps-gz)) |
| → requires | [Primary and secondary items](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-33/concepts/primary-and-secondary-items/) | (observed) | pf5c:7.2.2.1 p.24 ([fasc5c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-33/sources/#src-fasc5c-ps-gz)) |
| ← solved by | [Algorithm 7.2.2.1C (exact covering with colors)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-33/concepts/algorithm-7-2-2-1c/) | (observed) | pf5c:7.2.2.1 p.26 ([fasc5c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-33/sources/#src-fasc5c-ps-gz)) |
| ← solved by | [Algorithm 7.2.2.1Z (dancing with ZDDs)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-33/concepts/algorithm-7-2-2-1z/) | (observed) | pf5c:7.2.2.1 p.56 ([fasc5c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-33/sources/#src-fasc5c-ps-gz)) |
| ← approached by | [Dancing links](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-33/concepts/dancing-links/) | (observed) | pf5c:7.2.2.1 pp.24-26 ([fasc5c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-33/sources/#src-fasc5c-ps-gz)) |
| ← specialised by | [Exact cover problem (XC)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-33/concepts/exact-cover-problem/) | (observed) | pf5c:7.2.2.1 p.24 ([fasc5c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-33/sources/#src-fasc5c-ps-gz)): ordinary exact cover is a special case of XCC |
| ← generalised by | [Multiple covering with colors (MCC)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-33/concepts/mcc-problem/) | (observed) | pf5c:7.2.2.1 p.29 ([fasc5c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-33/sources/#src-fasc5c-ps-gz)) |
| ← approached by | [Preprocessing exact cover options (blocking and forcing)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-33/concepts/option-preprocessing/) | (observed) | pf5c:7.2.2.1 pp.44-47 ([fasc5c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-33/sources/#src-fasc5c-ps-gz)) |

Outgoing relations (→) are recorded in this concept's record; incoming ones (←) in the other concept's. Dashed lines in the diagram are provisional.

## Classifications

| Scheme | Code | Match | Standing | Evidence |
|---|---|---|---|---|
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-33/classifications/msc2020/) | [`05B40`](https://zbmath.org/classification/?q=cc%3A05B40) | broader external class | (provisional) | code and label 'Combinatorial aspects of packing and covering' verified in MSC_2020.csv (sha256 f7c88935...d3c78c, msc2020.org, retrieved 2026-12-04); placement is a classification judgement |
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-33/classifications/msc2020/) | [`68R05`](https://zbmath.org/classification/?q=cc%3A68R05) | related | (provisional) | code and label 'Combinatorics in computer science' verified in MSC_2020.csv (sha256 f7c88935...d3c78c, msc2020.org, retrieved 2026-12-04); placement is a classification judgement |

A provisional mapping is a classification judgement not yet checked against the authority's pinned file; its link is offered for checking, not as a verified entry.
