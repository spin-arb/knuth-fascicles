# Majorization of partitions

> The partial order on partitions of n in which alpha majorizes beta when every prefix sum of alpha is at least the corresponding prefix sum of beta; it forms a lattice (Fig. 32 draws it for n = 12) and underlies the Gale-Ryser and Muirhead theorems. In pf3b it is introduced and developed entirely in 

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-33/concepts/majorization/

Concept `majorization`, type mathematical-object.

# Majorization of partitions

The partial order on partitions of n in which alpha majorizes beta when every prefix sum of alpha is at least the corresponding prefix sum of beta; it forms a lattice (Fig. 32 draws it for n = 12) and underlies the Gale-Ryser and Muirhead theorems. In pf3b it is introduced and developed entirely in exercises 54-58 and their answers (pp.22-24, 59-62).

- **Record**: `majorization` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/majorization.toml))
- **Type**: mathematical-object
- **Aliases**: dominance order, alpha majorizes beta, alpha >= beta (majorization)

## Where it is treated

| How | Section |
|---|---|
| defined | pf3b [§7.2.1.4 Generating all partitions](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-33/works/pf3b/7.2.1.4/) |
| occurs | `pf3b:7.2.1.4:ex-54` (no unit record yet) |
| occurs | `pf3b:7.2.1.4:ex-55` (no unit record yet) |
| occurs | `pf3b:7.2.1.4:ex-56` (no unit record yet) |
| occurs | `pf3b:7.2.1.4:ex-57` (no unit record yet) |
| occurs | `pf3b:7.2.1.4:ex-58` (no unit record yet) |
| occurs | `pf3b:7.2.1.4:ex-63` (no unit record yet) |
| occurs | `pf3b:7.2.1.4:fig-32` (no unit record yet) |

## Neighbourhood

| Relation | Concept | Standing | Evidence |
|---|---|---|---|
| → requires | [Partition of an integer](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-33/concepts/integer-partition/) | (observed) | pf3b p.22, exercise 54: defined on partitions alpha = a1 a2 ... |
| → requires | [Conjugate of a partition](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-33/concepts/conjugate-partition/) | (observed) | pf3b p.59, answer 54(b),(d): conjugation reverses the order and gives the join |

Outgoing relations (→) are recorded in this concept's record; incoming ones (←) in the other concept's. Dashed lines in the diagram are provisional.

## Classifications

| Scheme | Code | Match | Standing | Evidence |
|---|---|---|---|---|
| [Wikidata](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-33/classifications/wikidata/) | [`Q5290288`](https://www.wikidata.org/wiki/Q5290288) | exact match | (observed) | Wikidata SPARQL ([`research/inventory/concept-majorization/data/authority-pins.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/concept-majorization/data/authority-pins.tsv)): item 'dominance order', described as a partial order on the partitions of a positive integer |
| [Wikidata](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-33/classifications/wikidata/) | [`Q1994695`](https://www.wikidata.org/wiki/Q1994695) | broader external class | (observed) | Wikidata SPARQL ([`research/inventory/concept-majorization/data/authority-pins.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/concept-majorization/data/authority-pins.tsv)): item 'majorization', a preorder on real vectors, of which the partition order is the integer case |
| [Wikipedia](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-33/classifications/wikipedia/) | [`en:Dominance_order`](https://en.wikipedia.org/wiki/Dominance_order) | exact match | (observed) | enwiki sitelink of Q5290288 ([`research/inventory/concept-majorization/data/authority-pins.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/concept-majorization/data/authority-pins.tsv)) |
| [Wikipedia](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-33/classifications/wikipedia/) | [`en:Majorization`](https://en.wikipedia.org/wiki/Majorization) | broader external class | (observed) | enwiki sitelink of Q1994695 ([`research/inventory/concept-majorization/data/authority-pins.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/concept-majorization/data/authority-pins.tsv)) |
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-33/classifications/msc2020/) | [`05A17`](https://zbmath.org/classification/?q=cc%3A05A17) | broader external class | (provisional) | [`inventory/vocabularies/msc2020/codes.tsv:`](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/vocabularies/msc2020/codes.tsv:) code exists with this label; classification judgement |
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-33/classifications/msc2020/) | [`06A07`](https://zbmath.org/classification/?q=cc%3A06A07) | broader external class | (provisional) | [`inventory/vocabularies/msc2020/codes.tsv:`](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/vocabularies/msc2020/codes.tsv:) code exists with this label; classification judgement (a lattice on partitions) |

A provisional mapping is a classification judgement not yet checked against the authority's pinned file; its link is offered for checking, not as a verified entry.
