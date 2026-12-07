# Algorithm 7.2.1.3C (Chase's sequence)

> Visits all (s,t)-combinations as bit strings in the near-perfect order of Chase's sequence C_st, using an auxiliary table w of 'active' bits and a pointer r, with a four-way branch on the parity of j and bit a_j (pf3a p.13, steps C1-C7); the generic loop it rests on does less than one increment per 

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-102/concepts/algorithm-7-2-1-3c/

Concept `algorithm-7-2-1-3c`, type algorithm.

# Algorithm 7.2.1.3C (Chase's sequence)

Visits all (s,t)-combinations as bit strings in the near-perfect order of Chase's sequence C_st, using an auxiliary table w of 'active' bits and a pointer r, with a four-way branch on the parity of j and bit a_j (pf3a p.13, steps C1-C7); the generic loop it rests on does less than one increment per step on average (p.12, exercise 36).

- **Record**: `algorithm-7-2-1-3c` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/algorithm-7-2-1-3c.toml))
- **Type**: algorithm

## Where it is treated

| How | Section |
|---|---|
| defined | pf3a [§7.2.1.3 Generating all combinations](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-102/works/pf3a/7.2.1.3/) |

## Neighbourhood

| Relation | Concept | Standing | Evidence |
|---|---|---|---|
| → requires | [Chase's sequence C_st](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-102/concepts/chases-sequence/) | (observed) | pf3a p.13 |

Outgoing relations (→) are recorded in this concept's record; incoming ones (←) in the other concept's. Dashed lines in the diagram are provisional.

## Errata

Knuth's corrections that the inventory's structured errata rows attach to this concept, summarised in the inventory's own words; the corrections themselves are in his errata files.

| Erratum | Work | Where | Nature | Summary | Standing |
|---|---|---|---|---|---|
| [`err4f3.textxt:19`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-102/errata/#err4f3-textxt-19) | [v4f3](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-102/works/v4f3/) | p. 13, in step C3 | algorithm | Step C3's repeat-until instruction is recast as a while loop. | (observed) |
| [`err4f3.textxt:20`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-102/errata/#err4f3-textxt-20) | [v4f3](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-102/works/v4f3/) | p. 13, in steps C4 and C6 | algorithm | In steps C4 and C6 the compound condition r=j>1 is written out as two conditions. | (observed) |

## Research

Investigations whose working records this concept's record cites as evidence: their findings, checks and executable tools. They are independent research, kept apart from Knuth's text and from the canonical records.

| Investigation | Record | Findings | Tools |
|---|---|---|---|
| [concepts-combinations-partitions](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-102/research/inventory/concepts-combinations-partitions/) | `research/inventory/concepts-combinations-partitions/` | 3 observation, 1 oracle, 1 operation, 1 obstruction | 2 |

## Classifications

| Scheme | Code | Match | Standing | Evidence |
|---|---|---|---|---|
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-102/classifications/msc2020/) | [`68R05`](https://zbmath.org/classification/?q=cc%3A68R05) Combinatorics in computer science | broader external class | (provisional) | MSC_2020.csv ([`research/inventory/concepts-combinations-partitions/data/authority-pins.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/concepts-combinations-partitions/data/authority-pins.tsv)): code exists with this label; classification judgement |

A provisional mapping is a classification judgement not yet checked against the authority's pinned file; its link is offered for checking, not as a verified entry.
