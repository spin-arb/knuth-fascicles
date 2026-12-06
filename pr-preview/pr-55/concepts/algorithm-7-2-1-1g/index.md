# Algorithm 7.2.1.1G (Gray binary generation)

> Visits all binary n-tuples in the order of the Gray binary code, keeping a parity bit to decide which bit to complement next. Heading at pf2a p.6 = v4f2 p.6.

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-55/concepts/algorithm-7-2-1-1g/

Concept `algorithm-7-2-1-1g`, type algorithm.

# Algorithm 7.2.1.1G (Gray binary generation)

Visits all binary n-tuples in the order of the Gray binary code, keeping a parity bit to decide which bit to complement next. Heading at pf2a p.6 = v4f2 p.6.

- **Record**: `algorithm-7-2-1-1g` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/algorithm-7-2-1-1g.toml))
- **Type**: algorithm

## Where it is treated

| How | Section |
|---|---|
| defined | `v4f2:7.2.1.1:alg-G` (no unit record yet) |
| defined | `pf2a:7.2.1.1:alg-G` (no unit record yet) |
| defined | `v4a:7.2.1.1` (no unit record yet); same section number recorded in [pf2a §7.2.1.1](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-55/works/pf2a/7.2.1.1/) |
| occurs | `v4f2:7.2.1.1:eq-12` (no unit record yet) |
| defines (unit record) | pf2a [§7.2.1.1 Generating all n-tuples](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-55/works/pf2a/7.2.1.1/) |

## Neighbourhood

| Relation | Concept | Standing | Evidence |
|---|---|---|---|
| → variant-of | [Algorithm 7.2.1.1M (Mixed-radix generation)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-55/concepts/algorithm-7-2-1-1m/) | (provisional) | pf2a p.6 = v4f2 p.6 ([fasc2a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-55/sources/#src-fasc2a-ps-gz); page zone offset 0, [`research/inventory/prefascicles-2a-2b/data/errata-align-4f2.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/prefascicles-2a-2b/data/errata-align-4f2.tsv)): same tuples, Gray order instead of counting |
| ← has variant | [Algorithm 7.2.1.1L (Loopless Gray binary generation)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-55/concepts/algorithm-7-2-1-1l/) | (observed) | pf2a p.10 = v4f2 p.10 ([fasc2a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-55/sources/#src-fasc2a-ps-gz); page zone offset 0, [`research/inventory/prefascicles-2a-2b/data/errata-align-4f2.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/prefascicles-2a-2b/data/errata-align-4f2.tsv)): same Gray order, focus pointers instead of a parity bit |

Outgoing relations (→) are recorded in this concept's record; incoming ones (←) in the other concept's. Dashed lines in the diagram are provisional.

## Classifications

| Scheme | Code | Match | Standing | Evidence |
|---|---|---|---|---|
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-55/classifications/msc2020/) | [`68R05`](https://zbmath.org/classification/?q=cc%3A68R05) Combinatorics in computer science | broader external class | (provisional) | [`research/errata/err4f2/authorities/authorities.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/errata/err4f2/authorities/authorities.tsv) row msc2020 68R05 'Combinatorics in computer science'; the match is a classification judgement |

A provisional mapping is a classification judgement not yet checked against the authority's pinned file; its link is offered for checking, not as a verified entry.
