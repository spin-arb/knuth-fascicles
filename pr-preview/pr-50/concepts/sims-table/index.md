# Sims table

> Sets S_1..S_{n-1} of permutations (after Charles C. Sims) such that every element of a permutation group is uniquely a product of one member of each; Lemma S characterises them, and they parameterise the general permutation generator Algorithm 7.2.1.2G and its dual H.

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-50/concepts/sims-table/

Concept `sims-table`, type data-structure.

# Sims table

Sets S_1..S_{n-1} of permutations (after Charles C. Sims) such that every element of a permutation group is uniquely a product of one member of each; Lemma S characterises them, and they parameterise the general permutation generator Algorithm 7.2.1.2G and its dual H.

- **Record**: `sims-table` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/sims-table.toml))
- **Type**: data-structure
- **Aliases**: table of coset representatives

## Where it is treated

| How | Section |
|---|---|
| defined | `v4f2:7.2.1.2` (no unit record yet); same section number recorded in [pf2b §7.2.1.2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-50/works/pf2b/7.2.1.2/) |
| defined | `pf2b:7.2.1.2:lemma-S` (no unit record yet) |
| occurs | `pf2b:7.2.1.2:alg-G` (no unit record yet) |
| occurs | `pf2b:7.2.1.2:alg-H` (no unit record yet) |
| occurs | `v4f2:7.2.1.2:ans-36` (no unit record yet) |
| occurs | `v4f2:7.2.1.2:ans-37` (no unit record yet) |
| occurs | `v4f2:7.2.1.2:ans-43` (no unit record yet) |
| defines (unit record) | pf2b [§7.2.1.2 Generating all permutations](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-50/works/pf2b/7.2.1.2/) |

## Neighbourhood

| Relation | Concept | Standing | Evidence |
|---|---|---|---|
| ← implemented by | [Algorithm 7.2.1.2G (General permutation generator)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-50/concepts/algorithm-7-2-1-2g/) | (observed) | pf2b p.9 = v4f2 p.47 ([fasc2b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-50/sources/#src-fasc2b-ps-gz); page zone offset +38, [`research/inventory/prefascicles-2a-2b/data/errata-align-4f2.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/prefascicles-2a-2b/data/errata-align-4f2.tsv)) (Lemma S) and p.11 |
| ← implemented by | [Algorithm 7.2.1.2H (Dual permutation generator)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-50/concepts/algorithm-7-2-1-2h/) | (observed) | pf2b p.17 = v4f2 p.55 ([fasc2b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-50/sources/#src-fasc2b-ps-gz); page zone offset +38, [`research/inventory/prefascicles-2a-2b/data/errata-align-4f2.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/prefascicles-2a-2b/data/errata-align-4f2.tsv)) |

Outgoing relations (→) are recorded in this concept's record; incoming ones (←) in the other concept's. Dashed lines in the diagram are provisional.

## Classifications

| Scheme | Code | Match | Standing | Evidence |
|---|---|---|---|---|
| [Wikipedia](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-50/classifications/wikipedia/) | [`en:Schreier–Sims_algorithm`](https://en.wikipedia.org/wiki/Schreier–Sims_algorithm) | related | (provisional) | [`research/errata/err4f2/authorities/authorities.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/errata/err4f2/authorities/authorities.tsv) (Wikidata Q7432874); builds the base and strong generating set a Sims table records |
| [Wikipedia](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-50/classifications/wikipedia/) | [`en:Strong_generating_set`](https://en.wikipedia.org/wiki/Strong_generating_set) | related | (provisional) | [`research/errata/err4f2/authorities/authorities.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/errata/err4f2/authorities/authorities.tsv) (Wikidata Q7624555) |
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-50/classifications/msc2020/) | [`20B35`](https://zbmath.org/classification/?q=cc%3A20B35) | broader external class | (provisional) | [`research/errata/err4f2/authorities/authorities.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/errata/err4f2/authorities/authorities.tsv) row msc2020 20B35 'Subgroups of symmetric groups'; the match is a classification judgement |

A provisional mapping is a classification judgement not yet checked against the authority's pinned file; its link is offered for checking, not as a verified entry.
