# Theorem 7.2.1.4H (cost bound for Algorithm H)

> The accumulated cost measure c_m(n) of Algorithm 7.2.1.4H, the sum of j - 1 over its outputs, is at most 3 times the number of partitions it generates plus m, so H's time per partition is bounded although the ratio of cost to output can be m in degenerate cases (pf3b p.14).

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-106/concepts/theorem-7-2-1-4h/

Concept `theorem-7-2-1-4h`, type theorem.

# Theorem 7.2.1.4H (cost bound for Algorithm H)

The accumulated cost measure c_m(n) of Algorithm 7.2.1.4H, the sum of j - 1 over its outputs, is at most 3 times the number of partitions it generates plus m, so H's time per partition is bounded although the ratio of cost to output can be m in degenerate cases (pf3b p.14).

- **Record**: `theorem-7-2-1-4h` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/theorem-7-2-1-4h.toml))
- **Type**: theorem

## Where it is treated

| How | Section |
|---|---|
| defined | pf3b [§7.2.1.4 Generating all partitions](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-106/works/pf3b/7.2.1.4/) |

## Neighbourhood

| Relation | Concept | Standing | Evidence |
|---|---|---|---|
| → analyses | [Algorithm 7.2.1.4H (Partitions into m parts)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-106/concepts/algorithm-7-2-1-4h/) | (observed) | pf3b p.14 |

Outgoing relations (→) are recorded in this concept's record; incoming ones (←) in the other concept's. Dashed lines in the diagram are provisional.

## Exercises

Exercises that the inventory's exercise-semantics records link to this concept, with what each asks. Problems and results are summarised on the exercise pages, in the inventory's own words.

| Exercise | Link | Task | Standing |
|---|---|---|---|
| pf3b [§7.2.1.4 exercise 50](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-106/works/pf3b/7.2.1.4/exercises/#ex-50-about) | establishes | prove, derive | (observed) |
| pf3b [§7.2.1.4 exercise 51](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-106/works/pf3b/7.2.1.4/exercises/#ex-51-about) | concerns | analyse, open problem | (observed) |

## Research

Investigations whose working records this concept's record cites as evidence: their findings, checks and executable tools. They are independent research, kept apart from Knuth's text and from the canonical records.

| Investigation | Record | Findings | Tools |
|---|---|---|---|
| [concepts-combinations-partitions](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-106/research/inventory/concepts-combinations-partitions/) | `research/inventory/concepts-combinations-partitions/` | 3 observation, 1 oracle, 1 operation, 1 obstruction | 2 |

## Classifications

| Scheme | Code | Match | Standing | Evidence |
|---|---|---|---|---|
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-106/classifications/msc2020/) | [`68W40`](https://zbmath.org/classification/?q=cc%3A68W40) Analysis of algorithms | broader external class | (provisional) | MSC_2020.csv ([`research/inventory/concepts-combinations-partitions/data/authority-pins.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/concepts-combinations-partitions/data/authority-pins.tsv)): code exists with this label; classification judgement |

A provisional mapping is a classification judgement not yet checked against the authority's pinned file; its link is offered for checking, not as a verified entry.
