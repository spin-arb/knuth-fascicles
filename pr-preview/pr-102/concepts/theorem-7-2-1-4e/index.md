# Theorem 7.2.1.4E (Erdos-Lehner distribution of the number of parts)

> With C = pi/sqrt(6), the fraction of partitions of n with at most m = sqrt(n) ln n/(2C) + x sqrt(n) parts tends to the double-exponential distribution F(x) = exp(-e^(-Cx)/C); so almost all partitions have about sqrt(n) ln n/(2C) parts (equivalently, largest part). Discovered by P. Erdos and J. Lehne

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-102/concepts/theorem-7-2-1-4e/

Concept `theorem-7-2-1-4e`, type theorem.

# Theorem 7.2.1.4E (Erdos-Lehner distribution of the number of parts)

With C = pi/sqrt(6), the fraction of partitions of n with at most m = sqrt(n) ln n/(2C) + x sqrt(n) parts tends to the double-exponential distribution F(x) = exp(-e^(-Cx)/C); so almost all partitions have about sqrt(n) ln n/(2C) parts (equivalently, largest part). Discovered by P. Erdos and J. Lehner (1941); proved by inclusion-exclusion with bracketing partial sums (pf3b pp.10-11, Fig. 29).

- **Record**: `theorem-7-2-1-4e` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/theorem-7-2-1-4e.toml))
- **Type**: theorem
- **Aliases**: Erdos-Lehner theorem

## Where it is treated

| How | Section |
|---|---|
| defined | pf3b [§7.2.1.4 Generating all partitions](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-102/works/pf3b/7.2.1.4/) |

## Neighbourhood

| Relation | Concept | Standing | Evidence |
|---|---|---|---|
| → requires | [Partitions of n into m parts](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-102/concepts/partition-into-m-parts/) | (observed) | pf3b pp.9-10 |

Outgoing relations (→) are recorded in this concept's record; incoming ones (←) in the other concept's. Dashed lines in the diagram are provisional.

## Exercises

Exercises that the inventory's exercise-semantics records link to this concept, with what each asks. Problems and results are summarised on the exercise pages, in the inventory's own words.

| Exercise | Link | Task | Standing |
|---|---|---|---|
| pf3b [§7.2.1.4 exercise 35](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-102/works/pf3b/7.2.1.4/exercises/#ex-35-about) | concerns | compute | (observed) |
| pf3b [§7.2.1.4 exercise 36](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-102/works/pf3b/7.2.1.4/exercises/#ex-36-about) | establishes | prove | (observed) |
| pf3b [§7.2.1.4 exercise 37](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-102/works/pf3b/7.2.1.4/exercises/#ex-37-about) | concerns | prove | (provisional) |

## Research

Investigations whose working records this concept's record cites as evidence: their findings, checks and executable tools. They are independent research, kept apart from Knuth's text and from the canonical records.

| Investigation | Record | Findings | Tools |
|---|---|---|---|
| [concepts-combinations-partitions](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-102/research/inventory/concepts-combinations-partitions/) | `research/inventory/concepts-combinations-partitions/` | 3 observation, 1 oracle, 1 operation, 1 obstruction | 2 |

## Classifications

| Scheme | Code | Match | Standing | Evidence |
|---|---|---|---|---|
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-102/classifications/msc2020/) | [`05A16`](https://zbmath.org/classification/?q=cc%3A05A16) Asymptotic enumeration | broader external class | (provisional) | MSC_2020.csv ([`research/inventory/concepts-combinations-partitions/data/authority-pins.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/concepts-combinations-partitions/data/authority-pins.tsv)): code exists with this label; classification judgement |
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-102/classifications/msc2020/) | [`11P82`](https://zbmath.org/classification/?q=cc%3A11P82) Analytic theory of partitions | related | (provisional) | MSC_2020.csv ([`research/inventory/concepts-combinations-partitions/data/authority-pins.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/concepts-combinations-partitions/data/authority-pins.tsv)): code exists with this label; classification judgement |

A provisional mapping is a classification judgement not yet checked against the authority's pinned file; its link is offered for checking, not as a verified entry.
