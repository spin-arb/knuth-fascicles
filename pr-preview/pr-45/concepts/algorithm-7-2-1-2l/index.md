# Algorithm 7.2.1.2L (Lexicographic permutation generation)

> Visits all permutations of a multiset in lexicographic order by finding the rightmost ascent, swapping in the next larger element and reversing the suffix; analysed for multisets in exercises 6-7. Heading at pf2b p.1 = v4f2 p.39.

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-45/concepts/algorithm-7-2-1-2l/

Concept `algorithm-7-2-1-2l`, type algorithm.

# Algorithm 7.2.1.2L (Lexicographic permutation generation)

Visits all permutations of a multiset in lexicographic order by finding the rightmost ascent, swapping in the next larger element and reversing the suffix; analysed for multisets in exercises 6-7. Heading at pf2b p.1 = v4f2 p.39.

- **Record**: `algorithm-7-2-1-2l` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/algorithm-7-2-1-2l.toml))
- **Type**: algorithm

## Where it is treated

| How | Section |
|---|---|
| defined | `v4f2:7.2.1.2:alg-L` (no unit record yet) |
| defined | `pf2b:7.2.1.2:alg-L` (no unit record yet) |
| defined | `v4a:7.2.1.2` (no unit record yet); same section number recorded in [pf2b §7.2.1.2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-45/works/pf2b/7.2.1.2/) |
| occurs | `v4f2:7.2.1.2:ans-1` (no unit record yet) |
| occurs | `v4f2:7.2.1.2:ans-2` (no unit record yet) |
| occurs | `v4f2:7.2.1.2:ans-6` (no unit record yet) |
| occurs | `v4f2:7.2.1.2:ans-7` (no unit record yet) |
| defines (unit record) | pf2b [§7.2.1.2 Generating all permutations](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-45/works/pf2b/7.2.1.2/) |
| uses (unit record) | pf3a [§7.2.1.3 Generating all combinations](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-45/works/pf3a/7.2.1.3/) |

## Neighbourhood

| Relation | Concept | Standing | Evidence |
|---|---|---|---|
| ← has variant | [Algorithm 7.2.1.2X (Lexicographic permutations with restricted prefixes)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-45/concepts/algorithm-7-2-1-2x/) | (provisional) | pf2b p.16 = v4f2 p.54 ([fasc2b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-45/sources/#src-fasc2b-ps-gz); page zone offset +38, [`research/inventory/prefascicles-2a-2b/data/errata-align-4f2.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/prefascicles-2a-2b/data/errata-align-4f2.tsv)): lexicographic order with prefix cutoffs |

Outgoing relations (→) are recorded in this concept's record; incoming ones (←) in the other concept's. Dashed lines in the diagram are provisional.

## Classifications

| Scheme | Code | Match | Standing | Evidence |
|---|---|---|---|---|
| [Wikipedia](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-45/classifications/wikipedia/) | [`en:Permutation#Generation_in_lexicographic_order`](https://en.wikipedia.org/wiki/Permutation#Generation_in_lexicographic_order) | close match | (provisional) | [`research/errata/err4f2/authorities/authorities.tsv:`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/errata/err4f2/authorities/authorities.tsv:) article Permutation (Wikidata Q161519); section anchor not machine-checked |
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-45/classifications/msc2020/) | [`68R05`](https://zbmath.org/classification/?q=cc%3A68R05) | broader external class | (provisional) | [`research/errata/err4f2/authorities/authorities.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/errata/err4f2/authorities/authorities.tsv) row msc2020 68R05 'Combinatorics in computer science'; the match is a classification judgement |

A provisional mapping is a classification judgement not yet checked against the authority's pinned file; its link is offered for checking, not as a verified entry.
