# Euler's pentagonal number theorem

> Euler's identity that prod (1 - z^k) has only coefficients 0 and +-1, at the generalised pentagonal exponents (pf3b p.5, eq. (18)), with a Ferrers-diagram proof in exercise 5.1.1-14; it yields the recurrence (20) for p(n) (p.6).

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-69/concepts/pentagonal-number-theorem/

Concept `pentagonal-number-theorem`, type theorem.

# Euler's pentagonal number theorem

Euler's identity that prod (1 - z^k) has only coefficients 0 and +-1, at the generalised pentagonal exponents (pf3b p.5, eq. (18)), with a Ferrers-diagram proof in exercise 5.1.1-14; it yields the recurrence (20) for p(n) (p.6).

- **Record**: `pentagonal-number-theorem` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/pentagonal-number-theorem.toml))
- **Type**: theorem
- **Aliases**: Euler's identity (18) of Section 7.2.1.4

## Where it is treated

| How | Section |
|---|---|
| defined | pf3b [§7.2.1.4 Generating all partitions](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-69/works/pf3b/7.2.1.4/) |

## Neighbourhood

| Relation | Concept | Standing | Evidence |
|---|---|---|---|
| ← required by | [Partition numbers p(n)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-69/concepts/partition-function/) | (observed) | pf3b p.6: the recurrence (20) for p(n) follows from Euler's identity (18) |

Outgoing relations (→) are recorded in this concept's record; incoming ones (←) in the other concept's. Dashed lines in the diagram are provisional.

## Exercises

Exercises that the inventory's exercise-semantics records link to this concept, with what each asks. Problems and results are summarised on the exercise pages, in the inventory's own words.

| Exercise | Link | Task | Standing |
|---|---|---|---|
| pf3b [§7.2.1.4 exercise 20](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-69/works/pf3b/7.2.1.4/exercises/#ex-20-about) | uses | analyse | (observed) |
| pf3b [§7.2.1.4 exercise 21](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-69/works/pf3b/7.2.1.4/exercises/#ex-21-about) | uses | derive | (observed) |
| pf3b [§7.2.1.4 exercise 22](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-69/works/pf3b/7.2.1.4/exercises/#ex-22-about) | uses | prove | (observed) |
| pf3b [§7.2.1.4 exercise 24](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-69/works/pf3b/7.2.1.4/exercises/#ex-24-about) | uses | prove | (observed) |

## Research

Investigations whose working records this concept's record cites as evidence: their findings, checks and executable tools. They are independent research, kept apart from Knuth's text and from the canonical records.

| Investigation | Record | Findings | Tools |
|---|---|---|---|
| [concepts-combinations-partitions](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-69/research/inventory/concepts-combinations-partitions/) | `research/inventory/concepts-combinations-partitions/` | 3 observation, 1 oracle, 1 operation, 1 obstruction | 2 |

## Classifications

| Scheme | Code | Match | Standing | Evidence |
|---|---|---|---|---|
| [Wikidata](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-69/classifications/wikidata/) | [`Q282649`](https://www.wikidata.org/wiki/Q282649) | exact match | (observed) | Wikidata SPARQL ([`research/inventory/concepts-combinations-partitions/data/authority-pins.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/concepts-combinations-partitions/data/authority-pins.tsv)); item 'pentagonal number theorem' |
| [Wikipedia](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-69/classifications/wikipedia/) | [`en:Pentagonal_number_theorem`](https://en.wikipedia.org/wiki/Pentagonal_number_theorem) | exact match | (observed) | enwiki sitelink of the Wikidata item (Wikidata SPARQL, [`research/inventory/concepts-combinations-partitions/data/authority-pins.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/concepts-combinations-partitions/data/authority-pins.tsv)); same theorem |
| [OEIS](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-69/classifications/oeis/) | [`A010815`](https://oeis.org/A010815) | exact match | (observed) | oeis.org A010815 JSON ([`research/inventory/concepts-combinations-partitions/data/authority-pins.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/concepts-combinations-partitions/data/authority-pins.tsv)); coefficients of prod (1-q^m), named from Euler's pentagonal theorem |
| [OEIS](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-69/classifications/oeis/) | [`A001318`](https://oeis.org/A001318) | related | (observed) | oeis.org A001318 JSON ([`research/inventory/concepts-combinations-partitions/data/authority-pins.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/concepts-combinations-partitions/data/authority-pins.tsv)); generalized pentagonal numbers; cites Section 7.2.1.4 equation (18) |
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-69/classifications/msc2020/) | [`11P84`](https://zbmath.org/classification/?q=cc%3A11P84) Partition identities; identities of Rogers-Ramanujan type | broader external class | (provisional) | MSC_2020.csv ([`research/inventory/concepts-combinations-partitions/data/authority-pins.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/concepts-combinations-partitions/data/authority-pins.tsv)): code exists with this label; classification judgement (partition identities) |

A provisional mapping is a classification judgement not yet checked against the authority's pinned file; its link is offered for checking, not as a verified entry.
