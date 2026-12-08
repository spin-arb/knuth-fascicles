# Chase's sequence C_st

> The near-perfect genlex listings A_st, B_st found by Phillip J. Chase in 1976 (pf3a p.11), combined into the sequence C_st that Algorithm 7.2.1.3C generates (pp.12-13); its index form expands into 'endo-order' (even numbers decreasing, then odd, Stanley's name, p.14), and it yields near-perfect perm

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-109/concepts/chases-sequence/

Concept `chases-sequence`, type mathematical-object.

# Chase's sequence C_st

The near-perfect genlex listings A_st, B_st found by Phillip J. Chase in 1976 (pf3a p.11), combined into the sequence C_st that Algorithm 7.2.1.3C generates (pp.12-13); its index form expands into 'endo-order' (even numbers decreasing, then odd, Stanley's name, p.14), and it yields near-perfect permutations of any multiset (pp.14-15).

- **Record**: `chases-sequence` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/chases-sequence.toml))
- **Type**: mathematical-object
- **Aliases**: Chase's near-perfect sequence, A_st and B_st listings

## Where it is treated

| How | Section |
|---|---|
| defined | v4f3 [§7.2.1.3 Generating all combinations](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-109/works/v4f3/7.2.1.3/) |
| defined | pf3a [§7.2.1.3 Generating all combinations](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-109/works/pf3a/7.2.1.3/) |

## Neighbourhood

| Relation | Concept | Standing | Evidence |
|---|---|---|---|
| → specialises | [Near-perfect (and homogeneous, perfect) schemes for combinations](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-109/concepts/near-perfect-combination-scheme/) | (observed) | pf3a p.11: Chase's listings are near-perfect |
| ← required by | [Algorithm 7.2.1.3C (Chase's sequence)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-109/concepts/algorithm-7-2-1-3c/) | (observed) | pf3a p.13 |

Outgoing relations (→) are recorded in this concept's record; incoming ones (←) in the other concept's. Dashed lines in the diagram are provisional.

## Research

Investigations whose working records this concept's record cites as evidence: their findings, checks and executable tools. They are independent research, kept apart from Knuth's text and from the canonical records.

| Investigation | Record | Findings | Tools |
|---|---|---|---|
| [concepts-combinations-partitions](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-109/research/inventory/concepts-combinations-partitions/) | `research/inventory/concepts-combinations-partitions/` | 3 observation, 1 oracle, 1 operation, 1 obstruction | 2 |
| [v4f3-concepts-printed: Fascicle 3 concepts located in print, facets second-read](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-109/research/inventory/v4f3-concepts-printed/) | `research/inventory/v4f3-concepts-printed/` | 3 observation | 2 |

## Classifications

| Scheme | Code | Match | Standing | Evidence |
|---|---|---|---|---|
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-109/classifications/msc2020/) | [`68R05`](https://zbmath.org/classification/?q=cc%3A68R05) Combinatorics in computer science | broader external class | (observed) | MSC_2020.csv ([`research/inventory/concepts-combinations-partitions/data/authority-pins.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/concepts-combinations-partitions/data/authority-pins.tsv)): code exists with this label; classification judgement; second reading 2026-12-07 ([`research/inventory/v4f3-concepts-printed/data/facet-review.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/v4f3-concepts-printed/data/facet-review.tsv)): scope 'Combinatorics in computer science' covers it, broadMatch confirmed |
| [ACM CCS 2012](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-109/classifications/acm-ccs-2012/) | `10002950.10003624.10003625.10003627` | broader external class | (provisional) | concept 'Mathematics of computing → Discrete mathematics → Combinatorics → Permutations and combinations' read in the ACM CCS 2012 SKOS file (dl.acm.org, sha256 49f791172553…, 2026-12-07); first placement ([`research/inventory/v4f3-concepts-printed/data/ccs-placements.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/v4f3-concepts-printed/data/ccs-placements.tsv)): an ordering of combinations; match strength is a classification judgement |

A provisional mapping is a classification judgement not yet checked against the authority's pinned file; its link is offered for checking, not as a verified entry.
