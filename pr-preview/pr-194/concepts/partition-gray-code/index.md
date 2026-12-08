# Gray codes for integer partitions

> Listings of all partitions of n in which each step adds 1 to one part and subtracts 1 from another, i.e. moves one Ferrers dot (pf3b p.15); there are 52 for n = 7 and 2,291,100,484 for n = 10, and Carla D. Savage (1989) gave recursive paths L(m,n), M(m,n), patched around the anomaly L(4,6) (pp.15-17

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-194/concepts/partition-gray-code/

Concept `partition-gray-code`, type mathematical-object.

# Gray codes for integer partitions

Listings of all partitions of n in which each step adds 1 to one part and subtracts 1 from another, i.e. moves one Ferrers dot (pf3b p.15); there are 52 for n = 7 and 2,291,100,484 for n = 10, and Carla D. Savage (1989) gave recursive paths L(m,n), M(m,n), patched around the anomaly L(4,6) (pp.15-17, Theorem 7.2.1.4S).

- **Record**: `partition-gray-code` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/partition-gray-code.toml))
- **Type**: mathematical-object
- **Aliases**: Savage's Gray code for partitions, L(m,n) and M(m,n) paths

## Where it is treated

| How | Section |
|---|---|
| defined | v4f3 [§7.2.1.4 Generating all partitions](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-194/works/v4f3/7.2.1.4/) |
| defined | pf3b [§7.2.1.4 Generating all partitions](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-194/works/pf3b/7.2.1.4/) |
| defined | v4a [§7.2.1.4 Generating all partitions](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-194/works/v4a/7.2.1.4/) |

## Neighbourhood

| Relation | Concept | Standing | Evidence |
|---|---|---|---|
| → requires | [Partition of an integer](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-194/concepts/integer-partition/) | (observed) | pf3b p.15 |
| ← proved by | [Theorem 7.2.1.4S (Savage's Gray paths for partitions)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-194/concepts/theorem-7-2-1-4s/) | (observed) | pf3b p.17 |

Outgoing relations (→) are recorded in this concept's record; incoming ones (←) in the other concept's. Dashed lines in the diagram are provisional.

## Exercises

Exercises that the inventory's exercise-semantics records link to this concept, with what each asks. Problems and results are summarised on the exercise pages, in the inventory's own words.

| Exercise | Link | Task | Standing |
|---|---|---|---|
| pf3b [§7.2.1.4 exercise 59](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-194/works/pf3b/7.2.1.4/exercises/#ex-59-about) | concerns | characterise, compute | (observed) |
| pf3b [§7.2.1.4 exercise 60](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-194/works/pf3b/7.2.1.4/exercises/#ex-60-about) | concerns | construct | (observed) |
| pf3b [§7.2.1.4 exercise 61](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-194/works/pf3b/7.2.1.4/exercises/#ex-61-about) | concerns | design | (observed) |
| pf3b [§7.2.1.4 exercise 62](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-194/works/pf3b/7.2.1.4/exercises/#ex-62-about) | concerns | open problem | (observed) |
| pf3b [§7.2.1.4 exercise 63](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-194/works/pf3b/7.2.1.4/exercises/#ex-63-about) | concerns | open problem | (observed) |
| pf3b [§7.2.1.4 exercise 64](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-194/works/pf3b/7.2.1.4/exercises/#ex-64-about) | concerns | design | (provisional) |
| pf3b [§7.2.1.4 exercise 65](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-194/works/pf3b/7.2.1.4/exercises/#ex-65-about) | uses | design | (observed) |

## Research

Investigations whose working records this concept's record cites as evidence: their findings, checks and executable tools. They are independent research, kept apart from Knuth's text and from the canonical records.

| Investigation | Record | Findings | Tools |
|---|---|---|---|
| [concepts-combinations-partitions](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-194/research/inventory/concepts-combinations-partitions/) | `research/inventory/concepts-combinations-partitions/` | 3 observation, 1 oracle, 1 operation, 1 obstruction | 2 |
| [printed-7-2-1-concept-locators](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-194/research/inventory/printed-7-2-1-concept-locators/) | `research/inventory/printed-7-2-1-concept-locators/` | 5  | 4 |
| [v4f3-concepts-printed: Fascicle 3 concepts located in print, facets second-read](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-194/research/inventory/v4f3-concepts-printed/) | `research/inventory/v4f3-concepts-printed/` | 3 observation | 2 |

## Classifications

| Scheme | Code | Match | Standing | Evidence |
|---|---|---|---|---|
| [OEIS](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-194/classifications/oeis/) | [`A095988`](https://oeis.org/A095988) | related | (observed) | oeis.org A095988 JSON ([`research/inventory/concepts-combinations-partitions/data/authority-pins.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/concepts-combinations-partitions/data/authority-pins.tsv)); number of Gray codes for partitions of n; data 52, 652, 298896, 2291100484 for n = 7..10 agree with pf3b p.15 |
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-194/classifications/msc2020/) | [`05A17`](https://zbmath.org/classification/?q=cc%3A05A17) Combinatorial aspects of partitions of integers | broader external class | (observed) | MSC_2020.csv ([`research/inventory/concepts-combinations-partitions/data/authority-pins.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/concepts-combinations-partitions/data/authority-pins.tsv)): code exists with this label; classification judgement; second reading 2026-12-07 ([`research/inventory/v4f3-concepts-printed/data/facet-review.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/v4f3-concepts-printed/data/facet-review.tsv)): scope 'Combinatorial aspects of partitions of integers' covers it, broadMatch confirmed |
