# Algorithm 7.2.2.1Z (dancing with ZDDs)

> Algorithm Z: Algorithm C turned into a ZDD constructor, memoising residual subproblems by signature so that repeated subproblems are solved once; outputs a ZDD of all solutions.

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-32/concepts/algorithm-7-2-2-1z/

Concept `algorithm-7-2-2-1z`, type algorithm.

# Algorithm 7.2.2.1Z (dancing with ZDDs)

Algorithm Z: Algorithm C turned into a ZDD constructor, memoising residual subproblems by signature so that repeated subproblems are solved once; outputs a ZDD of all solutions.

- **Record**: `algorithm-7-2-2-1z` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/algorithm-7-2-2-1z.toml))
- **Type**: algorithm
- **Aliases**: Algorithm Z, DLX6 (Knuth's CWEB implementation)

## Where it is treated

| How | Section |
|---|---|
| defined | pf5c [§7.2.2.1 Dancing links](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-32/works/pf5c/7.2.2.1/) |
| defined | `v4b:7.2.2.1` (no unit record yet); same section number recorded in [pf5c §7.2.2.1](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-32/works/pf5c/7.2.2.1/) |

## Neighbourhood

| Relation | Concept | Standing | Evidence |
|---|---|---|---|
| → solves | [Exact covering with colors (XCC)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-32/concepts/xcc-problem/) | (observed) | pf5c:7.2.2.1 p.56 ([fasc5c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-32/sources/#src-fasc5c-ps-gz)) |
| → variant-of | [Algorithm 7.2.2.1C (exact covering with colors)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-32/concepts/algorithm-7-2-2-1c/) | (observed) | pf5c:7.2.2.1 p.56 ([fasc5c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-32/sources/#src-fasc5c-ps-gz)): every step slightly different from the corresponding step of C; only Z2 substantially |
| → implements | [Zero-suppressed decision diagram (ZDD)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-32/concepts/zero-suppressed-decision-diagram/) | (observed) | pf5c:7.2.2.1 pp.55-56 ([fasc5c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-32/sources/#src-fasc5c-ps-gz)) |
| → implements | [Dancing links](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-32/concepts/dancing-links/) | (observed) | pf5c:7.2.2.1 p.56 ([fasc5c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-32/sources/#src-fasc5c-ps-gz)); programs.html entry DLX6 ([programs.html](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-32/sources/#src-programs-html); [`research/inventory/initial-research-surface/data/programs-oracle.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/initial-research-surface/data/programs-oracle.tsv)) |
| → attributed-to | `person:m-nishino` (no concept record yet) | (observed) | pf5c:7.2.2.1 p.59 ([fasc5c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-32/sources/#src-fasc5c-ps-gz)): M. Nishino, N. Yasuda, S. Minato, M. Nagata, AAAI 31 (2017), 868-874 |

Outgoing relations (→) are recorded in this concept's record; incoming ones (←) in the other concept's. Dashed lines in the diagram are provisional.

## Classifications

| Scheme | Code | Match | Standing | Evidence |
|---|---|---|---|---|
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-32/classifications/msc2020/) | [`68P05`](https://zbmath.org/classification/?q=cc%3A68P05) | related | (provisional) | code and label 'Data structures' verified in MSC_2020.csv (sha256 f7c88935...d3c78c, msc2020.org, retrieved 2026-12-04); placement is a classification judgement |
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-32/classifications/msc2020/) | [`68R05`](https://zbmath.org/classification/?q=cc%3A68R05) | broader external class | (provisional) | code and label 'Combinatorics in computer science' verified in MSC_2020.csv (sha256 f7c88935...d3c78c, msc2020.org, retrieved 2026-12-04); placement is a classification judgement |

A provisional mapping is a classification judgement not yet checked against the authority's pinned file; its link is offered for checking, not as a verified entry.
