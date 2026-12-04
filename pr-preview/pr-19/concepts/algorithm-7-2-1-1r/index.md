# Algorithm 7.2.1.1R (Recursive de Bruijn cycle generation)

> Given a coroutine that outputs an m-ary de Bruijn cycle of length m^n, a coroutine that outputs one of length m^(n+1) (for n >= 2); with Algorithm D it forms the coroutine families analysed in exercises 96-98. Heading at pf2a p.24 = v4f2 p.24.

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-19/concepts/algorithm-7-2-1-1r/

Concept `algorithm-7-2-1-1r`, type algorithm.

# Algorithm 7.2.1.1R (Recursive de Bruijn cycle generation)

Given a coroutine that outputs an m-ary de Bruijn cycle of length m^n, a coroutine that outputs one of length m^(n+1) (for n >= 2); with Algorithm D it forms the coroutine families analysed in exercises 96-98. Heading at pf2a p.24 = v4f2 p.24.

- **Record**: `algorithm-7-2-1-1r` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/algorithm-7-2-1-1r.toml))
- **Type**: algorithm

## Where it is treated

| How | Section |
|---|---|
| defined | `v4f2:7.2.1.1:alg-R` (no unit record yet) |
| defined | `pf2a:7.2.1.1:alg-R` (no unit record yet) |
| defined | `v4a:7.2.1.1` (no unit record yet); same section number recorded in [pf2a §7.2.1.1](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-19/works/pf2a/7.2.1.1/) |
| occurs | `v4f2:7.2.1.1:ex-96` (no unit record yet) |
| occurs | `v4f2:7.2.1.1:ans-96` (no unit record yet) |
| occurs | `v4f2:7.2.1.1:ans-97` (no unit record yet) |
| defines (unit record) | pf2a [§7.2.1.1 Generating all n-tuples](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-19/works/pf2a/7.2.1.1/) |

## Neighbourhood

| Relation | Concept | Standing | Evidence |
|---|---|---|---|
| ← has variant | [Algorithm 7.2.1.1D (Doubly recursive de Bruijn cycle generation)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-19/concepts/algorithm-7-2-1-1d/) | (observed) | pf2a p.24 = v4f2 p.24 ([fasc2a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-19/sources/#src-fasc2a-ps-gz); page zone offset 0, [`research/inventory/prefascicles-2a-2b/data/errata-align-4f2.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/prefascicles-2a-2b/data/errata-align-4f2.tsv)): R raises the order from n to n+1, D doubles it to 2n |

Outgoing relations (→) are recorded in this concept's record; incoming ones (←) in the other concept's. Dashed lines in the diagram are provisional.

## Classifications

| Scheme | Code | Match | Standing | Evidence |
|---|---|---|---|---|
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-19/classifications/msc2020/) | [`68R05`](https://zbmath.org/classification/?q=cc%3A68R05) | broader external class | (provisional) | [`research/errata/err4f2/authorities/authorities.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/errata/err4f2/authorities/authorities.tsv) row msc2020 68R05 'Combinatorics in computer science'; the match is a classification judgement |

A provisional mapping is a classification judgement not yet checked against the authority's pinned file; its link is offered for checking, not as a verified entry.
