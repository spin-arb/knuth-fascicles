# Near-perfect (and homogeneous, perfect) schemes for combinations

> A hierarchy of Gray-code conditions on listings of (s,t)-combinations: genlex (common prefixes consecutive; name from Timothy Walsh, pf3a p.9), homogeneous (one index c_j changes per step, p.10), near-perfect (every step is 01<->10 or 001<->100, i.e. one c_j moves by at most 2, p.11) and perfect (ev

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-101/concepts/near-perfect-combination-scheme/

Concept `near-perfect-combination-scheme`, type mathematical-object.

# Near-perfect (and homogeneous, perfect) schemes for combinations

A hierarchy of Gray-code conditions on listings of (s,t)-combinations: genlex (common prefixes consecutive; name from Timothy Walsh, pf3a p.9), homogeneous (one index c_j changes per step, p.10), near-perfect (every step is 01<->10 or 001<->100, i.e. one c_j moves by at most 2, p.11) and perfect (every step 01<->10, p.15). Theorem 7.2.1.3N counts the near-perfect genlex listings; Theorem 7.2.1.3P says when perfect ones exist.

- **Record**: `near-perfect-combination-scheme` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/near-perfect-combination-scheme.toml))
- **Type**: mathematical-object
- **Aliases**: near-perfect Gray code for combinations, homogeneous scheme, perfect scheme, genlex order

## Where it is treated

| How | Section |
|---|---|
| defined | pf3a [§7.2.1.3 Generating all combinations](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-101/works/pf3a/7.2.1.3/) |
| uses (unit record) | pf4a [§7.2.1.6 Generating all trees](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-101/works/pf4a/7.2.1.6/) |

## Neighbourhood

| Relation | Concept | Standing | Evidence |
|---|---|---|---|
| → requires | [Combination ((s,t)-combination)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-101/concepts/combination/) | (observed) | pf3a pp.9-15 |
| ← implemented by | [Algorithm 7.2.1.6N (Near-perfect nested parentheses)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-101/concepts/algorithm-7-2-1-6n/) | (observed) | pf4a p.6 (sense of Section 7.2.1.3) ([fasc4a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-101/sources/#src-fasc4a-ps-gz)) |
| ← specialised by | [Chase's sequence C_st](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-101/concepts/chases-sequence/) | (observed) | pf3a p.11: Chase's listings are near-perfect |
| ← proved by | [Theorem 7.2.1.3N (near-perfect genlex listings)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-101/concepts/theorem-7-2-1-3n/) | (observed) | pf3a p.11 |
| ← required by | [Theorem 7.2.1.3P (perfect schemes)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-101/concepts/theorem-7-2-1-3p/) | (observed) | pf3a p.15: perfect schemes are the strictest level of the hierarchy |

Outgoing relations (→) are recorded in this concept's record; incoming ones (←) in the other concept's. Dashed lines in the diagram are provisional.

## Research

Investigations whose working records this concept's record cites as evidence: their findings, checks and executable tools. They are independent research, kept apart from Knuth's text and from the canonical records.

| Investigation | Record | Findings | Tools |
|---|---|---|---|
| [concepts-combinations-partitions](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-101/research/inventory/concepts-combinations-partitions/) | `research/inventory/concepts-combinations-partitions/` | 3 observation, 1 oracle, 1 operation, 1 obstruction | 2 |

## Classifications

| Scheme | Code | Match | Standing | Evidence |
|---|---|---|---|---|
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-101/classifications/msc2020/) | [`68R05`](https://zbmath.org/classification/?q=cc%3A68R05) Combinatorics in computer science | broader external class | (provisional) | MSC_2020.csv ([`research/inventory/concepts-combinations-partitions/data/authority-pins.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/concepts-combinations-partitions/data/authority-pins.tsv)): code exists with this label; classification judgement |
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-101/classifications/msc2020/) | [`94B25`](https://zbmath.org/classification/?q=cc%3A94B25) Combinatorial codes | related | (provisional) | MSC_2020.csv ([`research/inventory/concepts-combinations-partitions/data/authority-pins.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/concepts-combinations-partitions/data/authority-pins.tsv)): code exists with this label; classification judgement |

A provisional mapping is a classification judgement not yet checked against the authority's pinned file; its link is offered for checking, not as a verified entry.
