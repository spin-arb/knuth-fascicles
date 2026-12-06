# Algorithm 7.2.1.2G (General permutation generator)

> Given a Sims table for a permutation group, visits every group element by a mixed-radix counter c_k whose increments apply table entries; bypass steps G2.0-G2.2 skip unwanted blocks. Heap's method is one choice of table. Heading at pf2b p.11 = v4f2 p.49.

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-51/concepts/algorithm-7-2-1-2g/

Concept `algorithm-7-2-1-2g`, type algorithm.

# Algorithm 7.2.1.2G (General permutation generator)

Given a Sims table for a permutation group, visits every group element by a mixed-radix counter c_k whose increments apply table entries; bypass steps G2.0-G2.2 skip unwanted blocks. Heap's method is one choice of table. Heading at pf2b p.11 = v4f2 p.49.

- **Record**: `algorithm-7-2-1-2g` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/algorithm-7-2-1-2g.toml))
- **Type**: algorithm

## Where it is treated

| How | Section |
|---|---|
| defined | `v4f2:7.2.1.2:alg-G` (no unit record yet) |
| defined | `pf2b:7.2.1.2:alg-G` (no unit record yet) |
| defined | `v4a:7.2.1.2` (no unit record yet); same section number recorded in [pf2b §7.2.1.2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-51/works/pf2b/7.2.1.2/) |
| occurs | `v4f2:p52:l6` (no unit record yet) |
| occurs | `v4f2:7.2.1.2:ans-37` (no unit record yet) |
| defines (unit record) | pf2b [§7.2.1.2 Generating all permutations](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-51/works/pf2b/7.2.1.2/) |

## Neighbourhood

| Relation | Concept | Standing | Evidence |
|---|---|---|---|
| → implements | [Sims table](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-51/concepts/sims-table/) | (observed) | pf2b p.9 = v4f2 p.47 ([fasc2b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-51/sources/#src-fasc2b-ps-gz); page zone offset +38, [`research/inventory/prefascicles-2a-2b/data/errata-align-4f2.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/prefascicles-2a-2b/data/errata-align-4f2.tsv)) (Lemma S) and p.11 |
| ← has variant | [Algorithm 7.2.1.2H (Dual permutation generator)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-51/concepts/algorithm-7-2-1-2h/) | (observed) | pf2b p.17 = v4f2 p.55 ([fasc2b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-51/sources/#src-fasc2b-ps-gz); page zone offset +38, [`research/inventory/prefascicles-2a-2b/data/errata-align-4f2.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/prefascicles-2a-2b/data/errata-align-4f2.tsv)): given a Sims table as in Algorithm G |

Outgoing relations (→) are recorded in this concept's record; incoming ones (←) in the other concept's. Dashed lines in the diagram are provisional.

## Classifications

| Scheme | Code | Match | Standing | Evidence |
|---|---|---|---|---|
| [Wikipedia](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-51/classifications/wikipedia/) | [`en:Heap's_algorithm`](https://en.wikipedia.org/wiki/Heap's_algorithm) | narrower external class | (provisional) | [`research/errata/err4f2/authorities/authorities.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/errata/err4f2/authorities/authorities.tsv) (Wikidata Q16907296); pf2b p.13 = v4f2 p.51 ([fasc2b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-51/sources/#src-fasc2b-ps-gz); page zone offset +38, [`research/inventory/prefascicles-2a-2b/data/errata-align-4f2.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/prefascicles-2a-2b/data/errata-align-4f2.tsv)): Heap's method as a Sims-table choice |
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-51/classifications/msc2020/) | [`68R05`](https://zbmath.org/classification/?q=cc%3A68R05) | broader external class | (provisional) | [`research/errata/err4f2/authorities/authorities.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/errata/err4f2/authorities/authorities.tsv) row msc2020 68R05 'Combinatorics in computer science'; the match is a classification judgement |

A provisional mapping is a classification judgement not yet checked against the authority's pinned file; its link is offered for checking, not as a verified entry.
