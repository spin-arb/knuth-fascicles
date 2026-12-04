# Algorithm 7.2.2.1M (covering with multiplicities and colors)

> Algorithm M: dancing links for MCC problems; each level picks only the first of the options an item will use, 'tweaking' skipped options out of the item's list instead of making a combinatorial branch.

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-32/concepts/algorithm-7-2-2-1m/

Concept `algorithm-7-2-2-1m`, type algorithm.

# Algorithm 7.2.2.1M (covering with multiplicities and colors)

Algorithm M: dancing links for MCC problems; each level picks only the first of the options an item will use, 'tweaking' skipped options out of the item's list instead of making a combinatorial branch.

- **Record**: `algorithm-7-2-2-1m` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/algorithm-7-2-2-1m.toml))
- **Type**: algorithm
- **Aliases**: Algorithm M, DLX3 (Knuth's CWEB implementation)

## Where it is treated

| How | Section |
|---|---|
| defined | pf5c [§7.2.2.1 Dancing links](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-32/works/pf5c/7.2.2.1/) |
| defined | `v4b:7.2.2.1` (no unit record yet); same section number recorded in [pf5c §7.2.2.1](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-32/works/pf5c/7.2.2.1/) |

## Neighbourhood

| Relation | Concept | Standing | Evidence |
|---|---|---|---|
| → solves | [Multiple covering with colors (MCC)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-32/concepts/mcc-problem/) | (observed) | pf5c:7.2.2.1 p.33 ([fasc5c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-32/sources/#src-fasc5c-ps-gz)) |
| → variant-of | [Algorithm 7.2.2.1C (exact covering with colors)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-32/concepts/algorithm-7-2-2-1c/) | (observed) | pf5c:7.2.2.1 p.33 ([fasc5c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-32/sources/#src-fasc5c-ps-gz)): extends Algorithms X and C |
| → implements | [Dancing links](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-32/concepts/dancing-links/) | (observed) | pf5c:7.2.2.1 pp.31-33 ([fasc5c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-32/sources/#src-fasc5c-ps-gz)): tweak/untweak dance step; programs.html entry DLX3 ([programs.html](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-32/sources/#src-programs-html)) |
| → implements | [MRV heuristic (minimum remaining values)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-32/concepts/mrv-heuristic/) | (observed) | pf5c:7.2.2.1 p.33 step M3 and exercise 166 (p.81, answer p.167) ([fasc5c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-32/sources/#src-fasc5c-ps-gz)) |
| → attributed-to | `person:wei-hwa-huang` (no concept record yet) | (observed) | pf5c:7.2.2.1 p.59 ([fasc5c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-32/sources/#src-fasc5c-ps-gz)): independent 2007 generalisation of Algorithm X that preceded the current form |

Outgoing relations (→) are recorded in this concept's record; incoming ones (←) in the other concept's. Dashed lines in the diagram are provisional.

## Classifications

| Scheme | Code | Match | Standing | Evidence |
|---|---|---|---|---|
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-32/classifications/msc2020/) | [`68R05`](https://zbmath.org/classification/?q=cc%3A68R05) | broader external class | (provisional) | code and label 'Combinatorics in computer science' verified in MSC_2020.csv (sha256 f7c88935...d3c78c, msc2020.org, retrieved 2026-12-04); placement is a classification judgement |

A provisional mapping is a classification judgement not yet checked against the authority's pinned file; its link is offered for checking, not as a verified entry.
