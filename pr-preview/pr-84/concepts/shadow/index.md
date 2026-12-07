# Shadow (and upper shadow) of a set of combinations

> The shadow of a t-combination is the set of its (t-1)-element subsets, and the shadow of a family A the union of its members' shadows; the upper shadow adds one element from a universe U; both apply to multicombinations too (pf3a p.18). Minimal shadow sizes are given by Kruskal's function kappa_t N 

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-84/concepts/shadow/

Concept `shadow`, type mathematical-object.

# Shadow (and upper shadow) of a set of combinations

The shadow of a t-combination is the set of its (t-1)-element subsets, and the shadow of a family A the union of its members' shadows; the upper shadow adds one element from a universe U; both apply to multicombinations too (pf3a p.18). Minimal shadow sizes are given by Kruskal's function kappa_t N (p.19) and approximated with Takagi's function (p.20, Fig. 27).

- **Record**: `shadow` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/shadow.toml))
- **Type**: mathematical-object
- **Aliases**: lower shadow, upper shadow, Kruskal's function kappa_t N

## Where it is treated

| How | Section |
|---|---|
| defined | pf3a [§7.2.1.3 Generating all combinations](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-84/works/pf3a/7.2.1.3/) |

## Neighbourhood

| Relation | Concept | Standing | Evidence |
|---|---|---|---|
| → requires | [Combination ((s,t)-combination)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-84/concepts/combination/) | (observed) | pf3a p.18 |
| → requires | [Combinatorial number system](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-84/concepts/combinatorial-number-system/) | (observed) | pf3a p.19: kappa_t N is defined from the degree-t representation of N |
| ← proved by | [Theorem 7.2.1.3K (Kruskal-Katona theorem)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-84/concepts/theorem-7-2-1-3k/) | (observed) | pf3a pp.18-19 |
| ← proved by | [Theorem 7.2.1.3M (Macaulay's theorem for multicombinations)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-84/concepts/theorem-7-2-1-3m/) | (observed) | pf3a p.19 |

Outgoing relations (→) are recorded in this concept's record; incoming ones (←) in the other concept's. Dashed lines in the diagram are provisional.

## Errata

Knuth's corrections that the inventory's structured errata rows attach to this concept, summarised in the inventory's own words; the corrections themselves are in his errata files.

| Erratum | Work | Where | Nature | Summary | Standing |
|---|---|---|---|---|---|
| [`err4f3.textxt:22`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-84/errata/#err4f3-textxt-22) | [v4f3](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-84/works/v4f3/) | p. 19, line $-2$ | math | Adds the initial condition on the sequence before the argument in the shadow material. | (observed) |
| [`err4f3.textxt:23`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-84/errata/#err4f3-textxt-23) | [v4f3](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-84/works/v4f3/) | p. 20, line $-2$ | wording | "In cross order" becomes "in increasing cross order". | (observed) |
| [`err4f3.textxt:24`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-84/errata/#err4f3-textxt-24) | [v4f3](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-84/works/v4f3/) | p. 22, line $-5$ | wording | Marks the start of the proof explicitly with a proof label. | (observed) |

## Research

Investigations whose working records this concept's record cites as evidence: their findings, checks and executable tools. They are independent research, kept apart from Knuth's text and from the canonical records.

| Investigation | Record | Findings | Tools |
|---|---|---|---|
| [concepts-combinations-partitions](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-84/research/inventory/concepts-combinations-partitions/) | `research/inventory/concepts-combinations-partitions/` | 3 observation, 1 oracle, 1 operation, 1 obstruction | 2 |

## Classifications

| Scheme | Code | Match | Standing | Evidence |
|---|---|---|---|---|
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-84/classifications/msc2020/) | [`05D05`](https://zbmath.org/classification/?q=cc%3A05D05) Extremal set theory | broader external class | (provisional) | MSC_2020.csv ([`research/inventory/concepts-combinations-partitions/data/authority-pins.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/concepts-combinations-partitions/data/authority-pins.tsv)): code exists with this label; classification judgement (extremal set theory) |
| [OEIS](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-84/classifications/oeis/) | [`A123572`](https://oeis.org/A123572) | related | (observed) | oeis.org A123572 JSON ([`research/inventory/concepts-combinations-partitions/data/authority-pins.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/concepts-combinations-partitions/data/authority-pins.tsv)); Kruskal-Macaulay function K_3(n), citing Section 7.2.1.3 Table 3; its data 0,3,5,6,6,8,9,9,10,10,10,12,... equal Table 3's kappa_3 row (pf3a p.21) |

A provisional mapping is a classification judgement not yet checked against the authority's pinned file; its link is offered for checking, not as a verified entry.
