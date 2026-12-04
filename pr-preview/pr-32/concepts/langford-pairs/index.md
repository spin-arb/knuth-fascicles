# Langford pairs

> Arrange two copies of each of 1..n in a row of 2n so that the two k's have exactly k entries between them. In 7.2.2 it is recast as a permutation problem on {1..n} union {-1..-n} and solved by Algorithm 7.2.2L, whose list-undo step is the germ of dancing links.

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-32/concepts/langford-pairs/

Concept `langford-pairs`, type problem.

# Langford pairs

Arrange two copies of each of 1..n in a row of 2n so that the two k's have exactly k entries between them. In 7.2.2 it is recast as a permutation problem on {1..n} union {-1..-n} and solved by Algorithm 7.2.2L, whose list-undo step is the germ of dancing links.

- **Record**: `langford-pairs` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/langford-pairs.toml))
- **Type**: problem
- **Aliases**: Langford pairing, Langford-Skolem problem

## Where it is treated

| How | Section |
|---|---|
| occurs | pf5b [§7.2.2 Backtrack programming](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-32/works/pf5b/7.2.2/) |
| uses (unit record) | pf5c [§7.2.2.1 Dancing links](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-32/works/pf5c/7.2.2.1/) |

## Neighbourhood

| Relation | Concept | Standing | Evidence |
|---|---|---|---|
| → exemplifies | [Backtrack programming](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-32/concepts/backtracking/) | (observed) | pf5b:7.2.2 pp.6-8 ([fasc5b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-32/sources/#src-fasc5b-ps-gz)) |
| → counts | `oeis:A014552` (no concept record yet) | (observed) | OEIS A014552 counts solutions up to reversal; pf5b counts both a solution and its dual (n=4: 2 = 2 x a(4)) ([`research/inventory/concepts-backtracking/authorities.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/concepts-backtracking/authorities.tsv)) |
| ← solved by | [Algorithm 7.2.2L (Langford pairs)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-32/concepts/algorithm-7-2-2l/) | (observed) | pf5b:7.2.2 p.7 ([fasc5b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-32/sources/#src-fasc5b-ps-gz)) |
| ← approached by | [Backtrack programming](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-32/concepts/backtracking/) | (observed) | pf5b:7.2.2 pp.6-8 ([fasc5b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-32/sources/#src-fasc5b-ps-gz)) |

Outgoing relations (→) are recorded in this concept's record; incoming ones (←) in the other concept's. Dashed lines in the diagram are provisional.

## Classifications

| Scheme | Code | Match | Standing | Evidence |
|---|---|---|---|---|
| [OEIS](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-32/classifications/oeis/) | [`A014552`](https://oeis.org/A014552) | close match | (observed) | A014552 counts Langford pairings up to reversal, a(4) = 1; Section 7.2.2 counts both members of a dual pair (two for n = 4); pinned in [`research/inventory/concepts-backtracking/authorities.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/concepts-backtracking/authorities.tsv) (oeis) |
| [Wikidata](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-32/classifications/wikidata/) | [`Q3503249`](https://www.wikidata.org/wiki/Q3503249) | exact match | (provisional) | Wikidata search API 2026-12-04: label 'Langford pairing' ([`research/inventory/concepts-backtracking/authorities.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/concepts-backtracking/authorities.tsv)); entity not pinned |
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-32/classifications/msc2020/) | [`05A05`](https://zbmath.org/classification/?q=cc%3A05A05) | broader external class | (observed) | MSC2020 'Permutations, words, matrices'; code and label verified in [`research/inventory/concepts-backtracking/authorities.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/concepts-backtracking/authorities.tsv) (msc2020); match strength is our judgement |
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-32/classifications/msc2020/) | [`00A08`](https://zbmath.org/classification/?q=cc%3A00A08) | broader external class | (observed) | MSC2020 'Recreational mathematics'; code and label verified in authorities.tsv (msc2020); match strength is our judgement |

A provisional mapping is a classification judgement not yet checked against the authority's pinned file; its link is offered for checking, not as a verified entry.
