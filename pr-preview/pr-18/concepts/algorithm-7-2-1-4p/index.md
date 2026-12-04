# Algorithm 7.2.1.4P (Partitions in reverse lexicographic order)

> Visits all partitions of n from 'n' down to '11...1', tracking the last part q that exceeds 1; the common case just splits a trailing 2 into 1+1 (pf3b p.2, steps P1-P6, following J. K. S. McKay, 1970). Its step counts are expressed exactly through p(n) on pp.13-14.

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-18/concepts/algorithm-7-2-1-4p/

Concept `algorithm-7-2-1-4p`, type algorithm.

# Algorithm 7.2.1.4P (Partitions in reverse lexicographic order)

Visits all partitions of n from 'n' down to '11...1', tracking the last part q that exceeds 1; the common case just splits a trailing 2 into 1+1 (pf3b p.2, steps P1-P6, following J. K. S. McKay, 1970). Its step counts are expressed exactly through p(n) on pp.13-14.

- **Record**: `algorithm-7-2-1-4p` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/algorithm-7-2-1-4p.toml))
- **Type**: algorithm
- **Aliases**: McKay's partition algorithm

## Where it is treated

| How | Section |
|---|---|
| defined | pf3b [§7.2.1.4 Generating all partitions](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-18/works/pf3b/7.2.1.4/) |

## Neighbourhood

| Relation | Concept | Standing | Evidence |
|---|---|---|---|
| → requires | [Partition of an integer](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-18/concepts/integer-partition/) | (observed) | pf3b p.2 |

Outgoing relations (→) are recorded in this concept's record; incoming ones (←) in the other concept's. Dashed lines in the diagram are provisional.

## Classifications

| Scheme | Code | Match | Standing | Evidence |
|---|---|---|---|---|
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-18/classifications/msc2020/) | [`68R05`](https://zbmath.org/classification/?q=cc%3A68R05) | broader external class | (provisional) | MSC_2020.csv ([`research/inventory/concepts-combinations-partitions/data/authority-pins.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/concepts-combinations-partitions/data/authority-pins.tsv)): code exists with this label; classification judgement |
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-18/classifications/msc2020/) | [`05A17`](https://zbmath.org/classification/?q=cc%3A05A17) | related | (provisional) | MSC_2020.csv ([`research/inventory/concepts-combinations-partitions/data/authority-pins.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/concepts-combinations-partitions/data/authority-pins.tsv)): code exists with this label; classification judgement |

A provisional mapping is a classification judgement not yet checked against the authority's pinned file; its link is offered for checking, not as a verified entry.
