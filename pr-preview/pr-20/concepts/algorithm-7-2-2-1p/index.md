# Algorithm 7.2.2.1P (preprocessing for exact covering)

> Algorithm P: preprocess an XCC problem by repeatedly deleting options that block a primary item and items that a primary item forces, preserving the number of solutions.

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-20/concepts/algorithm-7-2-2-1p/

Concept `algorithm-7-2-2-1p`, type algorithm.

# Algorithm 7.2.2.1P (preprocessing for exact covering)

Algorithm P: preprocess an XCC problem by repeatedly deleting options that block a primary item and items that a primary item forces, preserving the number of solutions.

- **Record**: `algorithm-7-2-2-1p` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/algorithm-7-2-2-1p.toml))
- **Type**: algorithm
- **Aliases**: Algorithm P

## Where it is treated

| How | Section |
|---|---|
| defined | pf5c [§7.2.2.1 Dancing links](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-20/works/pf5c/7.2.2.1/) |

## Neighbourhood

| Relation | Concept | Standing | Evidence |
|---|---|---|---|
| → implements | [Preprocessing exact cover options (blocking and forcing)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-20/concepts/option-preprocessing/) | (observed) | pf5c:7.2.2.1 pp.44-46 ([fasc5c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-20/sources/#src-fasc5c-ps-gz)) |
| → implements | [Dancing links](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-20/concepts/dancing-links/) | (observed) | pf5c:7.2.2.1 p.45 ([fasc5c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-20/sources/#src-fasc5c-ps-gz)): uses the data structures of Algorithm C with cover''/hide''/uncover'' |

Outgoing relations (→) are recorded in this concept's record; incoming ones (←) in the other concept's. Dashed lines in the diagram are provisional.

## Classifications

| Scheme | Code | Match | Standing | Evidence |
|---|---|---|---|---|
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-20/classifications/msc2020/) | [`68Q27`](https://zbmath.org/classification/?q=cc%3A68Q27) | broader external class | (provisional) | code and label 'Parameterized complexity, tractability and kernelization' verified in MSC_2020.csv (sha256 f7c88935...d3c78c, msc2020.org, retrieved 2026-12-04); placement is a classification judgement; Knuth calls preprocessing 'kernelization' (p.44) |
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-20/classifications/msc2020/) | [`68R05`](https://zbmath.org/classification/?q=cc%3A68R05) | related | (provisional) | code and label 'Combinatorics in computer science' verified in MSC_2020.csv (sha256 f7c88935...d3c78c, msc2020.org, retrieved 2026-12-04); placement is a classification judgement |

A provisional mapping is a classification judgement not yet checked against the authority's pinned file; its link is offered for checking, not as a verified entry.
