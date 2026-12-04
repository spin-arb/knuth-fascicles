# Prime string

> Definition P: a nonempty string lexicographically smaller than each of its proper suffixes; Knuth's name for Lyndon words (Lyndon's 'standard sequences'). Preprime strings and n-extensions (Definition Q, Theorem Q) underlie Algorithm F, which Fredricksen and Maiorana found while seeking de Bruijn cy

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-36/concepts/prime-string/

Concept `prime-string`, type mathematical-object.

# Prime string

Definition P: a nonempty string lexicographically smaller than each of its proper suffixes; Knuth's name for Lyndon words (Lyndon's 'standard sequences'). Preprime strings and n-extensions (Definition Q, Theorem Q) underlie Algorithm F, which Fredricksen and Maiorana found while seeking de Bruijn cycles.

- **Record**: `prime-string` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/prime-string.toml))
- **Type**: mathematical-object
- **Aliases**: Lyndon word, standard sequence

## Where it is treated

| How | Section |
|---|---|
| defined | `v4f2:7.2.1.1` (no unit record yet); same section number recorded in [pf2a §7.2.1.1](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-36/works/pf2a/7.2.1.1/) |
| defined | `pf2a:7.2.1.1:def-P` (no unit record yet) |
| defined | `pf2a:7.2.1.1:thm-P` (no unit record yet) |
| defined | `v4a:7.2.1.1` (no unit record yet); same section number recorded in [pf2a §7.2.1.1](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-36/works/pf2a/7.2.1.1/) |
| occurs | `pf2a:7.2.1.1:def-Q` (no unit record yet) |
| occurs | `pf2a:7.2.1.1:thm-Q` (no unit record yet) |
| occurs | `pf2a:7.2.1.1:alg-F` (no unit record yet) |
| defines (unit record) | pf2a [§7.2.1.1 Generating all n-tuples](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-36/works/pf2a/7.2.1.1/) |

## Neighbourhood

| Relation | Concept | Standing | Evidence |
|---|---|---|---|
| ← required by | [Algorithm 7.2.1.1F (Prime and preprime string generation)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-36/concepts/algorithm-7-2-1-1f/) | (observed) | pf2a p.27 = v4f2 p.27 ([fasc2a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-36/sources/#src-fasc2a-ps-gz); page zone offset 0, [`research/inventory/prefascicles-2a-2b/data/errata-align-4f2.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/prefascicles-2a-2b/data/errata-align-4f2.tsv)): Theorem Q explains why the algorithm is correct |

Outgoing relations (→) are recorded in this concept's record; incoming ones (←) in the other concept's. Dashed lines in the diagram are provisional.

## Classifications

| Scheme | Code | Match | Standing | Evidence |
|---|---|---|---|---|
| [Wikipedia](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-36/classifications/wikipedia/) | [`en:Lyndon_word`](https://en.wikipedia.org/wiki/Lyndon_word) | exact match | (observed) | [`research/errata/err4f2/authorities/authorities.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/errata/err4f2/authorities/authorities.tsv) (article exists, Wikidata Q1878827); pf2a p.26 = v4f2 p.26 ([fasc2a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-36/sources/#src-fasc2a-ps-gz); page zone offset 0, [`research/inventory/prefascicles-2a-2b/data/errata-align-4f2.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/prefascicles-2a-2b/data/errata-align-4f2.tsv)) equates prime strings with Lyndon words |
| [Wikidata](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-36/classifications/wikidata/) | [`Q1878827`](https://www.wikidata.org/wiki/Q1878827) | exact match | (observed) | [`research/errata/err4f2/authorities/authorities.tsv:`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/errata/err4f2/authorities/authorities.tsv:) wikibase_item of en:Lyndon_word; pf2a p.26 = v4f2 p.26 ([fasc2a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-36/sources/#src-fasc2a-ps-gz); page zone offset 0, [`research/inventory/prefascicles-2a-2b/data/errata-align-4f2.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/prefascicles-2a-2b/data/errata-align-4f2.tsv)) equates prime strings with Lyndon words |
| [OEIS](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-36/classifications/oeis/) | [`A001037`](https://oeis.org/A001037) | related | (provisional) | [`research/errata/err4f2/authorities/authorities.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/errata/err4f2/authorities/authorities.tsv) row A001037; counts binary Lyndon words (its comments); the binary case only |
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-36/classifications/msc2020/) | [`68R15`](https://zbmath.org/classification/?q=cc%3A68R15) | broader external class | (provisional) | [`research/errata/err4f2/authorities/authorities.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/errata/err4f2/authorities/authorities.tsv) row msc2020 68R15 'Combinatorics on words'; the match is a classification judgement |

A provisional mapping is a classification judgement not yet checked against the authority's pinned file; its link is offered for checking, not as a verified entry.
