# Universal cycle of permutations

> A permutation analog of a de Bruijn cycle (exercise 111): a cycle of n! symbols whose successive windows correspond one-to-one with the permutations; err4f2 adds Williams's explicit constructions as exercise and answer 112 (via Hamiltonian cycles in a two-generator Cayley graph) and moves the counti

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-16/concepts/universal-cycle-of-permutations/

Concept `universal-cycle-of-permutations`, type mathematical-object.

# Universal cycle of permutations

A permutation analog of a de Bruijn cycle (exercise 111): a cycle of n! symbols whose successive windows correspond one-to-one with the permutations; err4f2 adds Williams's explicit constructions as exercise and answer 112 (via Hamiltonian cycles in a two-generator Cayley graph) and moves the counting problem to exercise 113.

- **Record**: `universal-cycle-of-permutations` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/universal-cycle-of-permutations.toml))
- **Type**: mathematical-object

## Where it is treated

| How | Section |
|---|---|
| defined | `v4f2:7.2.1.2:ex-111` (no unit record yet) |
| defined | pf2b [§7.2.1.2 Generating all permutations](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-16/works/pf2b/7.2.1.2/) |
| occurs | `v4f2:7.2.1.2:ex-112` (no unit record yet) |
| occurs | `v4f2:7.2.1.2:ans-112` (no unit record yet) |
| occurs | `v4f2:7.2.1.2:ans-113` (no unit record yet) |

## Neighbourhood

| Relation | Concept | Standing | Evidence |
|---|---|---|---|
| → requires | [Cayley graph](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-16/concepts/cayley-graph/) | (observed) | err4f2.textxt:67 (sources/knuth/errata/err4f2.textxt): exercise 112(a) equates universal cycles with Cayley-graph Hamiltonian cycles |
| → requires | [de Bruijn cycle](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-16/concepts/de-bruijn-cycle/) | (provisional) | pf2b p.37 = v4f2 p.75 ([fasc2b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-16/sources/#src-fasc2b-ps-gz); page zone offset +38, [`research/inventory/prefascicles-2a-2b/data/errata-align-4f2.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/prefascicles-2a-2b/data/errata-align-4f2.tsv)): defined as a permutation-oriented analog of de Bruijn cycles |

Outgoing relations (→) are recorded in this concept's record; incoming ones (←) in the other concept's. Dashed lines in the diagram are provisional.

## Classifications

| Scheme | Code | Match | Standing | Evidence |
|---|---|---|---|---|
| [Wikipedia](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-16/classifications/wikipedia/) | [`en:Superpermutation`](https://en.wikipedia.org/wiki/Superpermutation) | related | (provisional) | [`research/errata/err4f2/authorities/authorities.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/errata/err4f2/authorities/authorities.tsv) (Wikidata Q17048413); a different covering notion; en:Universal_cycle does not exist |
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-16/classifications/msc2020/) | [`05A05`](https://zbmath.org/classification/?q=cc%3A05A05) | broader external class | (provisional) | [`research/errata/err4f2/authorities/authorities.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/errata/err4f2/authorities/authorities.tsv) row msc2020 05A05 'Permutations, words, matrices'; the match is a classification judgement |

A provisional mapping is a classification judgement not yet checked against the authority's pinned file; its link is offered for checking, not as a verified entry.
