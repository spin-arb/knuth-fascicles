# Algorithm 7.2.1.3F (Filling a rucksack)

> Visits every subset of n weighted items whose total weight fits a capacity N, exploring the binomial tree in preorder and pruning infeasible subtrees, in time proportional to the number of feasible subsets (pf3a p.7, steps F1-F4 and following). Knuth contrasts it with the classical knapsack optimisa

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-106/concepts/algorithm-7-2-1-3f/

Concept `algorithm-7-2-1-3f`, type algorithm.

# Algorithm 7.2.1.3F (Filling a rucksack)

Visits every subset of n weighted items whose total weight fits a capacity N, exploring the binomial tree in preorder and pruning infeasible subtrees, in time proportional to the number of feasible subsets (pf3a p.7, steps F1-F4 and following). Knuth contrasts it with the classical knapsack optimisation problem, for which it is not a good method.

- **Record**: `algorithm-7-2-1-3f` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/algorithm-7-2-1-3f.toml))
- **Type**: algorithm

## Where it is treated

| How | Section |
|---|---|
| defined | pf3a [§7.2.1.3 Generating all combinations](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-106/works/pf3a/7.2.1.3/) |

## Neighbourhood

| Relation | Concept | Standing | Evidence |
|---|---|---|---|
| → implements | [Binomial tree T_n](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-106/concepts/binomial-tree/) | (observed) | pf3a p.7: the algorithm implicitly visits nodes of T_n in preorder |

Outgoing relations (→) are recorded in this concept's record; incoming ones (←) in the other concept's. Dashed lines in the diagram are provisional.

## Research

Investigations whose working records this concept's record cites as evidence: their findings, checks and executable tools. They are independent research, kept apart from Knuth's text and from the canonical records.

| Investigation | Record | Findings | Tools |
|---|---|---|---|
| [concepts-combinations-partitions](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-106/research/inventory/concepts-combinations-partitions/) | `research/inventory/concepts-combinations-partitions/` | 3 observation, 1 oracle, 1 operation, 1 obstruction | 2 |

## Classifications

| Scheme | Code | Match | Standing | Evidence |
|---|---|---|---|---|
| [Wikidata](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-106/classifications/wikidata/) | [`Q864457`](https://www.wikidata.org/wiki/Q864457) | related | (observed) | Wikidata SPARQL ([`research/inventory/concepts-combinations-partitions/data/authority-pins.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/concepts-combinations-partitions/data/authority-pins.tsv)); knapsack problem; pf3a p.7 distinguishes it from Algorithm F's all-feasible-subsets task |
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-106/classifications/msc2020/) | [`90C27`](https://zbmath.org/classification/?q=cc%3A90C27) Combinatorial optimization | related | (provisional) | MSC_2020.csv ([`research/inventory/concepts-combinations-partitions/data/authority-pins.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/concepts-combinations-partitions/data/authority-pins.tsv)): code exists with this label; classification judgement |
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-106/classifications/msc2020/) | [`68R05`](https://zbmath.org/classification/?q=cc%3A68R05) Combinatorics in computer science | broader external class | (provisional) | MSC_2020.csv ([`research/inventory/concepts-combinations-partitions/data/authority-pins.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/concepts-combinations-partitions/data/authority-pins.tsv)): code exists with this label; classification judgement |

A provisional mapping is a classification judgement not yet checked against the authority's pinned file; its link is offered for checking, not as a verified entry.
