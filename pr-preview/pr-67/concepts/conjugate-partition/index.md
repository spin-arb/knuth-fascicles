# Conjugate of a partition

> The partition obtained by transposing the rows and columns of a Ferrers diagram, so conjugation swaps 'number of parts' with 'largest part' (pf3b p.4, Fig. 28(b)); it explains Algorithm 7.2.1.4H's behaviour and makes H a dual of Algorithm 7.2.1.4P.

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-67/concepts/conjugate-partition/

Concept `conjugate-partition`, type mathematical-object.

# Conjugate of a partition

The partition obtained by transposing the rows and columns of a Ferrers diagram, so conjugation swaps 'number of parts' with 'largest part' (pf3b p.4, Fig. 28(b)); it explains Algorithm 7.2.1.4H's behaviour and makes H a dual of Algorithm 7.2.1.4P.

- **Record**: `conjugate-partition` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/conjugate-partition.toml))
- **Type**: mathematical-object
- **Aliases**: transpose partition, alpha^T

## Where it is treated

| How | Section |
|---|---|
| defined | pf3b [§7.2.1.4 Generating all partitions](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-67/works/pf3b/7.2.1.4/) |

## Neighbourhood

| Relation | Concept | Standing | Evidence |
|---|---|---|---|
| → requires | [Ferrers diagram](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-67/concepts/ferrers-diagram/) | (observed) | pf3b p.4 |
| ← required by | [Algorithm 7.2.1.4H (Partitions into m parts)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-67/concepts/algorithm-7-2-1-4h/) | (observed) | pf3b p.4: its behaviour is explained by conjugation |
| ← required by | [Majorization of partitions](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-67/concepts/majorization/) | (observed) | pf3b p.59, answer 54(b),(d): conjugation reverses the order and gives the join |

Outgoing relations (→) are recorded in this concept's record; incoming ones (←) in the other concept's. Dashed lines in the diagram are provisional.

## Exercises

Exercises that the inventory's exercise-semantics records link to this concept, with what each asks. Problems and results are summarised on the exercise pages, in the inventory's own words.

| Exercise | Link | Task | Standing |
|---|---|---|---|
| pf3b [§7.2.1.4 exercise 6](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-67/works/pf3b/7.2.1.4/exercises/#ex-6-about) | concerns | design | (observed) |
| pf3b [§7.2.1.4 exercise 7](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-67/works/pf3b/7.2.1.4/exercises/#ex-7-about) | concerns | prove | (observed) |
| pf3b [§7.2.1.4 exercise 8](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-67/works/pf3b/7.2.1.4/exercises/#ex-8-about) | concerns | derive | (observed) |
| pf3b [§7.2.1.4 exercise 9](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-67/works/pf3b/7.2.1.4/exercises/#ex-9-about) | concerns | prove | (observed) |
| pf3b [§7.2.1.4 exercise 15](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-67/works/pf3b/7.2.1.4/exercises/#ex-15-about) | concerns | derive | (observed) |
| pf3b [§7.2.1.4 exercise 43](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-67/works/pf3b/7.2.1.4/exercises/#ex-43-about) | uses | derive | (observed) |
| pf3b [§7.2.1.4 exercise 53](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-67/works/pf3b/7.2.1.4/exercises/#ex-53-about) | concerns | compute | (observed) |
| pf3b [§7.2.1.4 exercise 54](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-67/works/pf3b/7.2.1.4/exercises/#ex-54-about) | concerns | decide, prove, design | (observed) |
| pf3b [§7.2.1.4 exercise 55](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-67/works/pf3b/7.2.1.4/exercises/#ex-55-about) | concerns | prove, characterise | (observed) |
| pf3b [§7.2.1.4 exercise 56](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-67/works/pf3b/7.2.1.4/exercises/#ex-56-about) | concerns | design | (observed) |
| pf3b [§7.2.1.4 exercise 57](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-67/works/pf3b/7.2.1.4/exercises/#ex-57-about) | concerns | prove | (observed) |
| pf3b [§7.2.1.4 exercise 59](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-67/works/pf3b/7.2.1.4/exercises/#ex-59-about) | concerns | characterise, compute | (observed) |

## Research

Investigations whose working records this concept's record cites as evidence: their findings, checks and executable tools. They are independent research, kept apart from Knuth's text and from the canonical records.

| Investigation | Record | Findings | Tools |
|---|---|---|---|
| [concepts-combinations-partitions](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-67/research/inventory/concepts-combinations-partitions/) | `research/inventory/concepts-combinations-partitions/` | 3 observation, 1 oracle, 1 operation, 1 obstruction | 2 |

## Classifications

| Scheme | Code | Match | Standing | Evidence |
|---|---|---|---|---|
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-67/classifications/msc2020/) | [`05A17`](https://zbmath.org/classification/?q=cc%3A05A17) Combinatorial aspects of partitions of integers | broader external class | (provisional) | MSC_2020.csv ([`research/inventory/concepts-combinations-partitions/data/authority-pins.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/concepts-combinations-partitions/data/authority-pins.tsv)): code exists with this label; classification judgement |

A provisional mapping is a classification judgement not yet checked against the authority's pinned file; its link is offered for checking, not as a verified entry.
