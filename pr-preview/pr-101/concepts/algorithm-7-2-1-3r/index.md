# Algorithm 7.2.1.3R (Revolving-door combinations)

> Generates all t-combinations in the alternating lexicographic order of the revolving-door Gray code, with separate step variants for odd and even t; due to W. H. Payne (1979) (pf3a p.9, steps R1-R5).

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-101/concepts/algorithm-7-2-1-3r/

Concept `algorithm-7-2-1-3r`, type algorithm.

# Algorithm 7.2.1.3R (Revolving-door combinations)

Generates all t-combinations in the alternating lexicographic order of the revolving-door Gray code, with separate step variants for odd and even t; due to W. H. Payne (1979) (pf3a p.9, steps R1-R5).

- **Record**: `algorithm-7-2-1-3r` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/algorithm-7-2-1-3r.toml))
- **Type**: algorithm
- **Aliases**: Payne's algorithm

## Where it is treated

| How | Section |
|---|---|
| defined | pf3a [§7.2.1.3 Generating all combinations](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-101/works/pf3a/7.2.1.3/) |

## Neighbourhood

| Relation | Concept | Standing | Evidence |
|---|---|---|---|
| → requires | [Revolving-door Gray code for combinations](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-101/concepts/revolving-door-gray-code/) | (observed) | pf3a p.9: visits combinations in the order (28) of the revolving-door code |

Outgoing relations (→) are recorded in this concept's record; incoming ones (←) in the other concept's. Dashed lines in the diagram are provisional.

## Errata

Knuth's corrections that the inventory's structured errata rows attach to this concept, summarised in the inventory's own words; the corrections themselves are in his errata files.

| Erratum | Work | Where | Nature | Summary | Standing |
|---|---|---|---|---|---|
| [`all4a-pre.ps.gz:186`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-101/errata/#all4a-pre-ps-gz-186) | [v4a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-101/works/v4a/) | p. 363, line 11 | algorithm | The input condition of Algorithm R allows n >= t and mentions an auxiliary variable c. | (observed) |
| [`all4a-pre.ps.gz:187`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-101/errata/#all4a-pre-ps-gz-187) | [v4a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-101/works/v4a/) | p. 363, last line of Algorithm R | algorithm | The last line of Algorithm R adds that the algorithm otherwise terminates. | (observed) |
| [`err4a.textxt:33`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-101/errata/#err4a-textxt-33) | [v4a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-101/works/v4a/) | p. 363, first line of step R4 | algorithm | First line of step R4 restates c_j = c_(j-1) + 1 as c_(j-1) = c_j - 1. | (observed) |

## Research

Investigations whose working records this concept's record cites as evidence: their findings, checks and executable tools. They are independent research, kept apart from Knuth's text and from the canonical records.

| Investigation | Record | Findings | Tools |
|---|---|---|---|
| [concepts-combinations-partitions](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-101/research/inventory/concepts-combinations-partitions/) | `research/inventory/concepts-combinations-partitions/` | 3 observation, 1 oracle, 1 operation, 1 obstruction | 2 |

## Classifications

| Scheme | Code | Match | Standing | Evidence |
|---|---|---|---|---|
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-101/classifications/msc2020/) | [`68R05`](https://zbmath.org/classification/?q=cc%3A68R05) Combinatorics in computer science | broader external class | (provisional) | MSC_2020.csv ([`research/inventory/concepts-combinations-partitions/data/authority-pins.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/concepts-combinations-partitions/data/authority-pins.tsv)): code exists with this label; classification judgement |

A provisional mapping is a classification judgement not yet checked against the authority's pinned file; its link is offered for checking, not as a verified entry.
